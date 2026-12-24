from __future__ import annotations
import hashlib
import io
import json
import os
import re
from datetime import datetime, timezone
from uuid import uuid4

import pyarrow as pa
import pyarrow.parquet as pq

RAW_FIELDS = ('category_name','job_id','job_title','company','salary','location',
              'expiration_date','posted_date','job_url','experience','education',
              'description','requirements','source_name','crawled_at')
RAW_SCHEMA = pa.schema([pa.field(k, pa.string()) for k in RAW_FIELDS] + [
    pa.field('skills', pa.list_(pa.string())), pa.field('payload_json', pa.string(), nullable=False),
    pa.field('run_id', pa.string(), nullable=False), pa.field('ingested_at', pa.string(), nullable=False)])
TRACKER_SCHEMA = pa.schema([
    ('file_id', pa.string()), ('file_path', pa.string()), ('source_name', pa.string()),
    ('run_id', pa.string()), ('etag', pa.string()), ('record_count', pa.int64()),
    ('created_at', pa.string()), ('silver_process', pa.bool_()), ('processed_at', pa.string()),
    ('retry_count', pa.int64()), ('error_message', pa.string())])


def now():
    return datetime.now(timezone.utc).isoformat().replace('+00:00','Z')


def canonical_hash(value):
    return hashlib.sha256(json.dumps(value, ensure_ascii=False, sort_keys=True,
        separators=(',', ':'), allow_nan=False).encode()).hexdigest()


def get_bytes(client, bucket, key, optional=False):
    from minio.error import S3Error
    try:
        response = client.get_object(bucket, key)
    except S3Error as exc:
        if optional and exc.code in {'NoSuchKey', 'NoSuchObject'}:
            return None
        raise
    try:
        return response.read()
    finally:
        response.close()
        response.release_conn()


def put_table(client, bucket, key, rows, schema, metadata=None):
    buffer = io.BytesIO()
    pq.write_table(pa.Table.from_pylist(rows, schema=schema), buffer, compression='snappy')
    payload = buffer.getvalue()
    client.put_object(bucket, key, io.BytesIO(payload), len(payload),
                      content_type='application/octet-stream', metadata=metadata)


def scalar(value):
    if value is None or isinstance(value, str): return value
    return json.dumps(value, ensure_ascii=False, allow_nan=False)


# Each source has its own sequential namespace. Do not delete or overwrite raw objects.
PART_PATTERN = re.compile(r'part-(\d{8,})\.parquet')
SOURCE_PATTERN = re.compile(r'[a-z0-9][a-z0-9_-]*')
RESERVED_SOURCES = {'raw', 'metadata'}


def source_name(value):
    source = str(value).strip().lower()
    if not SOURCE_PATTERN.fullmatch(source) or source in RESERVED_SOURCES:
        raise ValueError(f'Invalid Bronze source: {value!r}')
    return source


def next_part(client, bucket, prefix):
    start = prefix.rstrip('/') + '/'
    highest = -1
    for obj in client.list_objects(bucket, prefix=start, recursive=True):
        if not obj.object_name.startswith(start):
            continue
        match = PART_PATTERN.fullmatch(obj.object_name[len(start):])
        if match:
            highest = max(highest, int(match.group(1)))
    return highest + 1


def ensure_new_object(client, bucket, key):
    """Detect existing objects before upload (not a distributed atomic lock)."""
    from minio.error import S3Error
    try:
        client.stat_object(bucket, key)
    except S3Error as exc:
        if exc.code in {'NoSuchKey', 'NoSuchObject'}:
            return
        raise
    raise FileExistsError(f'Bronze object already exists: s3://{bucket}/{key}')


def parse_bronze_key(key, prefix):
    """Return (source, legacy_run_id), or None for non-job data objects."""
    start = prefix.strip('/') + '/'
    if not key.startswith(start):
        return None
    parts = key[len(start):].split('/')
    # New layout: job_posting/<source>/part-00000000.parquet
    if len(parts) == 2 and PART_PATTERN.fullmatch(parts[1]):
        source = parts[0]
        if SOURCE_PATTERN.fullmatch(source) and source not in RESERVED_SOURCES:
            return source, ''
    # Legacy layout: continue discovering existing raw/source/.../run_id=.../*.parquet.
    if len(parts) >= 3 and parts[0] == 'raw' and parts[-1].endswith('.parquet'):
        run = next((p.split('=', 1)[1] for p in parts if p.startswith('run_id=')), '')
        return parts[1], run
    return None


def object_run_id(client, bucket, key):
    # New objects carry run-id as user metadata, so discovery does not download Parquet.
    metadata = client.stat_object(bucket, key).metadata or {}
    for name, value in metadata.items():
        if str(name).lower() in {'x-amz-meta-run-id', 'run-id'}:
            return str(value)
    return ''  # External uploads without metadata are resolved by read_pending().


class BronzeSink:
    """One active crawler per source; sources may run concurrently."""
    def __init__(self, source, client=None, batch_size=None):
        from .minio_utils import create_minio_client, ensure_bucket
        self.client = client or create_minio_client()
        self.bucket = os.getenv('JOBS_BRONZE_BUCKET', 'bronze')
        ensure_bucket(self.client, self.bucket)
        self.source = source_name(source)
        self.run_id = uuid4().hex
        self.prefix = f'job_posting/{self.source}'
        self.batch_size = int(batch_size if batch_size is not None else os.getenv('JOBS_CRAWL_BATCH_SIZE', '1'))
        if self.batch_size < 1: raise ValueError('batch_size must be positive')
        self.rows = []
        self.part = next_part(self.client, self.bucket, self.prefix)

    def add(self, record):
        # Preserve every observation, including identical IDs and repeated skills.
        row = {k: scalar(record.get(k)) for k in RAW_FIELDS}
        skills = record.get('skills')
        row['skills'] = [scalar(x) for x in skills] if isinstance(skills, list) else None
        row.update(payload_json=json.dumps(record, ensure_ascii=False, allow_nan=False),
                   run_id=self.run_id, ingested_at=now())
        self.rows.append(row)
        if len(self.rows) >= self.batch_size: self.flush()

    def flush(self):
        if not self.rows: return
        key = f'{self.prefix}/part-{self.part:08d}.parquet'
        ensure_new_object(self.client, self.bucket, key)
        put_table(self.client, self.bucket, key, self.rows, RAW_SCHEMA,
                  metadata={'run-id': self.run_id})
        self.part += 1
        self.rows.clear()


class FileTracker:
    """One Silver writer discovers immutable objects; register before reading.

    Failed work is retried. No crawler updates the shared tracker, avoiding lost updates
    when both crawlers run simultaneously. Discovery also recovers unregistered uploads.
    """
    def __init__(self, client, bucket='bronze', prefix='job_posting'):
        self.client, self.bucket, self.prefix = client, bucket, prefix.strip('/')
        self.key = f'{self.prefix}/metadata/file_tracker.parquet'
        data = get_bytes(client, bucket, self.key, optional=True)
        self.rows = {} if data is None else {r['file_path']: r for r in pq.read_table(io.BytesIO(data)).to_pylist()}

    def save(self):
        put_table(self.client, self.bucket, self.key,
                  [self.rows[k] for k in sorted(self.rows)], TRACKER_SCHEMA)

    def discover(self):
        for obj in self.client.list_objects(self.bucket, prefix=f'{self.prefix}/', recursive=True):
            key = obj.object_name
            parsed = parse_bronze_key(key, self.prefix)
            if parsed is None:
                continue
            source, legacy_run = parsed
            etag = str(obj.etag).strip('"')
            if key in self.rows:
                if self.rows[key]['etag'] != etag:
                    raise ValueError(f'Bronze object changed unexpectedly: {key}')
                continue
            run = legacy_run or object_run_id(self.client, self.bucket, key)
            self.rows[key] = dict(file_id=canonical_hash([self.bucket,key,etag]), file_path=key,
                source_name=source, run_id=run, etag=etag,
                record_count=None, created_at=obj.last_modified.isoformat(), silver_process=False,
                processed_at=None, retry_count=0, error_message=None)
        self.save()
        return [r for r in self.rows.values() if not r['silver_process']]

    def read_pending(self, pending):
        records, inputs = [], []
        for item in pending:
            key = item['file_path']
            data = get_bytes(self.client, self.bucket, key)
            file_hash = hashlib.sha256(data).hexdigest()
            rows = pq.read_table(io.BytesIO(data)).to_pylist()
            run_ids = {row['run_id'] for row in rows}
            if rows:
                if len(run_ids) != 1 or not next(iter(run_ids)):
                    raise ValueError(f'Invalid or mixed run_id in {key}')
                run = next(iter(run_ids))
                if item['run_id'] and item['run_id'] != run:
                    raise ValueError(f'Bronze run_id mismatch: {key}')
                item['run_id'] = run
            for i, row in enumerate(rows, 1):
                payload = json.loads(row['payload_json'])
                if not isinstance(payload, dict): raise ValueError(f'Invalid payload in {key}')
                records.append({'raw_payload': payload, '_metadata': dict(run_id=row['run_id'],
                    source_file=f's3://{self.bucket}/{key}', row_number=i, ingested_at=row['ingested_at'],
                    source_file_sha256=file_hash, record_sha256=canonical_hash(payload))})
            item['record_count'] = len(rows)
            inputs.append(dict(path=key, sha256=file_hash, run_id=item['run_id'], records=len(rows)))
        self.save()
        return records, inputs

    def complete(self, pending):
        for item in pending:
            item.update(silver_process=True, processed_at=now(), error_message=None)
        self.save()

    def fail(self, pending, exc):
        for item in pending:
            item.update(silver_process=False, retry_count=item['retry_count']+1, error_message=str(exc)[:2000])
        self.save()
