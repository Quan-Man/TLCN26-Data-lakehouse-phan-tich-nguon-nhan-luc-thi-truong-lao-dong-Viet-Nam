from __future__ import annotations

import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
import tempfile

from .annotation import prepare, writer_lock


def discover(inputs):
    result = set()
    for item in inputs:
        path = Path(item).expanduser().resolve()
        if path.is_file() and path.suffix.lower() == '.parquet':
            result.add(path)
        elif path.is_dir():
            result.update(p.resolve() for p in path.rglob('*.parquet') if p.is_file())
        else:
            raise ValueError(f'Not a Parquet file or directory: {path}')
    if not result:
        raise ValueError('No local Parquet files found')
    return sorted(result)


def value(row, *names):
    for name in names:
        v = row.get(name)
        if v is not None and v != '':
            return v
    return None


def source_name(row, path, forced=None):
    source = value(row, 'source_name', 'source')
    if source is None:
        source = forced
    if source is None:
        path_text = str(path).casefold()
        found = [s for s in ('careerviet', 'timviec365') if s in path_text]
        if len(found) == 1:
            source = found[0]
    source = str(source or '').strip().casefold()
    source = {'careerviet.vn': 'careerviet', 'timviec365.vn': 'timviec365'}.get(source, source)
    if source not in {'careerviet', 'timviec365'}:
        raise ValueError(f'Unrecognized recruitment source {source!r} in {path}; specify --source for files from one source only')
    if forced and forced != source:
        raise ValueError(f'--source {forced} disagrees with source {source} in {path}')
    return source


def project(row, path, silver, clean_text, forced=None):
    payload = row.get('payload_json')
    if payload is not None:
        decoded = json.loads(payload)
        if not isinstance(decoded, dict):
            raise ValueError('payload_json must contain a JSON object')
        row = {**row, **decoded}
    description = clean_text(value(row, 'job_description', 'description', 'description_raw'))
    requirements = clean_text(value(row, 'job_requirements', 'requirements', 'requirements_raw'))
    if not description and not requirements:
        return None
    source = source_name(row, path, forced)
    raw_id = value(row, 'job_id', 'source_job_id')
    if silver:
        if not raw_id:
            raise ValueError('Silver row has no job_id')
        job_id = str(raw_id)
    else:
        url = value(row, 'job_url', 'source_url')
        raw_id = str(raw_id).strip() if raw_id is not None else ''
        if raw_id:
            identity = ['job', source, 'source_id', raw_id]
        elif url:
            identity = ['job', source, 'url', str(url).strip()]
        else:
            return None
        job_id = hashlib.sha256(json.dumps(identity, ensure_ascii=False, sort_keys=True, separators=(',', ':'), allow_nan=False).encode('utf-8')).hexdigest()
    category = value(row, 'category_name', 'category')
    return dict(job_id=job_id, job_description=description,
                job_requirements=requirements, source_name=source,
                category_name=str(category) if category is not None else None)


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--input', nargs='+', required=True, help='Local Parquet files or directories containing job postings only')
    p.add_argument('--data', required=True, help='Output annotations JSONL (existing samples are preserved)')
    p.add_argument('--limit', type=int, default=800, help='Maximum new samples, positive integer')
    p.add_argument('--source', choices=['careerviet', 'timviec365'], help='For single-source files only; used if source_name is absent')
    args = p.parse_args(argv)
    if args.limit < 1:
        p.error('--limit must be positive')
    import pyarrow as pa
    import pyarrow.parquet as pq
    from jobs.silver.clean_jobs import clean_multiline
    files = discover(args.input)
    fields = ('job_id', 'source_job_id', 'job_url', 'source_url', 'source_name', 'source',
              'category_name', 'category', 'description', 'requirements', 'description_raw',
              'requirements_raw', 'job_description', 'job_requirements', 'payload_json')
    schema = pa.schema([(k, pa.string()) for k in ('job_id','job_description','job_requirements','source_name','category_name')])
    counts = Counter()
    mode = None
    with writer_lock(args.data), tempfile.TemporaryDirectory(prefix='jobs_local_training_') as directory:
        staging = Path(directory) / 'projected.parquet'
        with pq.ParquetWriter(staging, schema, compression='snappy') as writer:
            for i, path in enumerate(files, 1):
                parquet = pq.ParquetFile(path, memory_map=False, pre_buffer=False)
                try:
                    names = set(parquet.schema_arrow.names)
                    silver = {'job_description', 'job_requirements', 'job_id'}.issubset(names) and 'payload_json' not in names
                    current_mode = 'silver' if silver else 'raw'
                    if mode is None:
                        mode = current_mode
                    elif mode != current_mode:
                        raise ValueError('Do not mix raw and Silver files in one run')
                    if not (names & {'description','requirements','description_raw','requirements_raw','job_description','job_requirements','payload_json'}):
                        raise ValueError(f'Not a job-text Parquet file: {path}')
                    cols = [k for k in fields if k in names]
                    for batch in parquet.iter_batches(batch_size=64, columns=cols, use_threads=False):
                        output = []
                        for row in batch.to_pylist():
                            counts['read'] += 1
                            item = project(row, path, silver, clean_multiline, args.source)
                            if item is None:
                                counts['skipped_empty_or_no_identity'] += 1
                                continue
                            output.append(item)
                            counts['eligible'] += 1
                        if output:
                            writer.write_table(pa.Table.from_pylist(output, schema=schema))
                finally:
                    parquet.close()
                if i == 1 or i % 100 == 0 or i == len(files):
                    print(f'Files: {i}/{len(files)}, rows: {counts["read"]:,}, eligible: {counts["eligible"]:,}', flush=True)
        print(dict(counts), flush=True)
        if not counts['eligible']:
            raise ValueError('No eligible recruitment text with identity; annotations unchanged')
        # Use the existing bounded-memory, source/category-balanced sampler.
        # Keep the writer lock throughout staging and prepare; prepare itself does not lock.
        prepare(staging, args.data, args.limit)


if __name__ == '__main__':
    main()
