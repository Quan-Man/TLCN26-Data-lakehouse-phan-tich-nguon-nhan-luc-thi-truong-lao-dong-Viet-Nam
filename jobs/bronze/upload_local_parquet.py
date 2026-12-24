"""Import existing crawler Parquet into the flat Bronze Jobs layout.

Run one writer per source. Input files are never modified. A repeated import
of the same file bytes with the same batch size resumes completed parts.
Requires jobs/common/job_parquet.py from TLCN26_bronze_flat_layout.zip.
"""
from __future__ import annotations

import argparse
from datetime import date, datetime, time
from decimal import Decimal
import hashlib
import json
import os
from pathlib import Path
import re

import pyarrow.parquet as pq
from jobs.common.job_parquet import (
    RAW_FIELDS, RAW_SCHEMA, canonical_hash, ensure_new_object, next_part,
    now, put_table, scalar,
)

SOURCES = ('careerviet', 'timviec365')
PART = re.compile(r'part-\d{8,}\.parquet')
VERSION = 'local-parquet-v1'


def file_hash(path):
    digest = hashlib.sha256()
    with path.open('rb') as f:
        for block in iter(lambda: f.read(1024 * 1024), b''):
            digest.update(block)
    return digest.hexdigest()


def json_default(value):
    if isinstance(value, (datetime, date, time)):
        return value.isoformat()
    if isinstance(value, Decimal):
        return str(value)
    raise TypeError(f'Unsupported value in raw payload: {type(value).__name__}')


def normalized_source(value):
    if not isinstance(value, str):
        raise ValueError('source_name must be a string')
    key = value.strip().casefold()
    return {'careerviet.vn': 'careerviet', 'timviec365.vn': 'timviec365'}.get(key, key)


def raw_payload(row, source):
    # Native Bronze files already store the authoritative raw JSON object.
    if 'payload_json' in row:
        if not isinstance(row['payload_json'], str):
            raise ValueError('payload_json must be a non-null JSON string')
        payload = json.loads(row['payload_json'])
        if not isinstance(payload, dict):
            raise ValueError('payload_json must contain a JSON object')
    else:
        payload = dict(row)
        # Some flat exporters store an array as JSON text. Silver expects a list.
        for key in ('skills', 'skills_raw'):
            if isinstance(payload.get(key), str):
                try:
                    values = json.loads(payload[key])
                except json.JSONDecodeError as exc:
                    raise ValueError(f'{key} string is not a JSON array') from exc
                if not isinstance(values, list) and values is not None:
                    raise ValueError(f'{key} string is not a JSON array')
                payload[key] = values
    for value in (row.get('source_name'), payload.get('source_name'), payload.get('source')):
        if value is not None and value != '':
            if normalized_source(value) != source:
                raise ValueError(f'Input source {value!r} does not match --source {source}')
    if not payload.get('source_name'):
        payload['source_name'] = source
    # JSON-compatible representation of Arrow dates/decimals, without dropping fields.
    return json.loads(json.dumps(payload, ensure_ascii=False, allow_nan=False, default=json_default))


def batches(path, source, batch_size):
    parquet = pq.ParquetFile(path, memory_map=False, pre_buffer=False)
    try:
        names = set(parquet.schema_arrow.names)
        if 'payload_json' not in names:
            if 'source_job_id' in names and 'job_description' in names:
                raise ValueError('Silver schema detected; use the original crawler Parquet instead')
            if not (names & {'job_title', 'job_title_raw'}) or not (names & {'job_id', 'job_url'}):
                raise ValueError(f'Expected raw job schema, got columns {sorted(names)}')
            if not (names & {'description', 'requirements', 'description_raw', 'requirements_raw'}):
                raise ValueError('Expected raw description/requirements columns')
        if parquet.metadata.num_rows < 1:
            raise ValueError('Input Parquet is empty')
        total = 0
        buffer = []
        for batch in parquet.iter_batches(batch_size=batch_size, use_threads=False):
            for row in batch.to_pylist():
                total += 1
                try:
                    buffer.append(raw_payload(row, source))
                except (ValueError, TypeError) as exc:
                    raise ValueError(f'{path.name}, row {total}: {exc}') from exc
                if len(buffer) == batch_size:
                    yield buffer
                    buffer = []
        if buffer:
            yield buffer
        if total != parquet.metadata.num_rows:
            raise ValueError(f'Record count mismatch: {total} != {parquet.metadata.num_rows}')
    finally:
        parquet.close()


def bronze_row(payload, run_id):
    row = {k: scalar(payload.get(k)) for k in RAW_FIELDS}
    skills = payload.get('skills')
    row['skills'] = [scalar(x) for x in skills] if isinstance(skills, list) else None
    row.update(payload_json=json.dumps(payload, ensure_ascii=False, allow_nan=False),
               run_id=run_id, ingested_at=now())
    return row


def user_metadata(metadata):
    return {str(k).lower().removeprefix('x-amz-meta-'): str(v)
            for k, v in (metadata or {}).items()}


def import_index(client, bucket, prefix):
    """Index completed import batches using object metadata, not tracker edits."""
    result = {}
    start = prefix + '/'
    for obj in client.list_objects(bucket, prefix=start, recursive=True):
        key = obj.object_name
        if not key.startswith(start) or not PART.fullmatch(key[len(start):]):
            continue
        meta = user_metadata(client.stat_object(bucket, key).metadata)
        digest = meta.get('local-file-sha256')
        if not digest:
            continue
        identity = (digest, int(meta['local-batch-index']))
        if identity in result:
            raise ValueError(f'Duplicate import batch metadata: {key}')
        result[identity] = (key, meta)
    return result


def upload_file(client, bucket, source, path, batch_size, existing, part):
    prefix = f'job_posting/{source}'
    digest = file_hash(path)
    run_id = canonical_hash([VERSION, source, digest, batch_size])[:32]
    for (old_digest, _), (_, meta) in existing.items():
        if old_digest == digest and (meta.get('local-batch-size') != str(batch_size)
                                     or meta.get('run-id') != run_id):
            raise ValueError(f'{path.name}: resume using original batch size '
                             f'{meta.get("local-batch-size")} and same importer version')
    uploaded = skipped = read = 0
    seen = set()
    for index, payloads in enumerate(batches(path, source, batch_size)):
        read += len(payloads)
        meta = {
            'run-id': run_id,
            'local-file-sha256': digest,
            'local-batch-index': str(index),
            'local-batch-size': str(batch_size),
            'local-batch-rows': str(len(payloads)),
            'local-batch-sha256': canonical_hash(payloads),
        }
        identity = (digest, index)
        seen.add(identity)
        if identity in existing:
            key, previous = existing[identity]
            if any(previous.get(k) != v for k, v in meta.items()):
                raise ValueError(f'Import metadata differs from input: {key}')
            skipped += 1
            print(f'[SKIP] s3://{bucket}/{key} ({len(payloads)} rows)', flush=True)
            continue
        key = f'{prefix}/part-{part:08d}.parquet'
        ensure_new_object(client, bucket, key)
        put_table(client, bucket, key, [bronze_row(p, run_id) for p in payloads],
                  RAW_SCHEMA, metadata=meta)
        existing[identity] = (key, meta)
        part += 1
        uploaded += 1
        print(f'[UPLOAD] s3://{bucket}/{key} ({len(payloads)} rows)', flush=True)
    if any(k[0] == digest and k not in seen for k in existing):
        raise ValueError(f'Unexpected existing batches for {path.name}')
    print(f'[DONE] {path.name}: {read} rows; {uploaded} new parts; {skipped} skipped', flush=True)
    return part, read, uploaded, skipped


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--source', required=True, choices=SOURCES)
    parser.add_argument('--input', required=True, nargs='+', type=Path, help='Raw Parquet file(s) of one source')
    parser.add_argument('--batch-size', type=int, default=500)
    parser.add_argument('--dry-run', action='store_true', help='Validate local files without contacting MinIO')
    args = parser.parse_args(argv)
    if args.batch_size < 1:
        parser.error('--batch-size must be positive')
    paths = [p.expanduser().resolve(strict=True) for p in args.input]
    if len(paths) != len(set(paths)):
        parser.error('Duplicate input path')
    for path in paths:
        if not path.is_file() or path.suffix.lower() != '.parquet':
            parser.error(f'Expected a Parquet file: {path}')
    if args.dry_run:
        for path in paths:
            count = sum(len(batch) for batch in batches(path, args.source, args.batch_size))
            print(f'[DRY RUN OK] {path.name}: {count} rows', flush=True)
        return 0
    from jobs.common.minio_utils import create_minio_client, ensure_bucket
    client = create_minio_client()
    bucket = os.getenv('JOBS_BRONZE_BUCKET', 'bronze')
    ensure_bucket(client, bucket)
    prefix = f'job_posting/{args.source}'
    existing = import_index(client, bucket, prefix)
    part = next_part(client, bucket, prefix)
    totals = [0, 0, 0]
    for path in paths:
        part, read, uploaded, skipped = upload_file(client, bucket, args.source, path, args.batch_size, existing, part)
        for i, n in enumerate((read, uploaded, skipped)):
            totals[i] += n
    print(f'Total: {totals[0]} rows; {totals[1]} new parts; {totals[2]} skipped')
    print(f'Output: s3://{bucket}/{prefix}/')
    print('Next: python -m jobs.bronze.sync_job_tracker')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
