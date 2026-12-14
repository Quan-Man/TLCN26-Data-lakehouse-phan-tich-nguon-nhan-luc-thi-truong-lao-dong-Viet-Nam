"""Restore durable MinIO Silver state; acknowledge a checked Gold snapshot.
Keep existing Parquet snapshot contract and checksums. Single pipeline writer only.
"""
from __future__ import annotations
import hashlib
import json
import os
from pathlib import Path
from uuid import uuid4
from .job_parquet import get_bytes, now

STATE_COLUMNS = {'gold_process', 'gold_content_hash', 'gold_processed_at'}


def restore_latest(client, bucket, prefix, output_dir):
    if not client.bucket_exists(bucket): return None
    raw = get_bytes(client, bucket, f'{prefix}/latest.json', optional=True)
    if raw is None: return None
    pointer = json.loads(raw)
    relative = pointer['snapshot']
    if not relative.startswith('snapshots/') or '..' in Path(relative).parts:
        raise ValueError('Invalid Silver pointer')
    directory = Path(output_dir) / relative
    directory.mkdir(parents=True, exist_ok=True)
    manifest_raw = get_bytes(client, bucket, f'{prefix}/{relative}/manifest.json')
    manifest = json.loads(manifest_raw)
    if manifest.get('status') != 'completed': raise ValueError('Incomplete Silver snapshot')
    # Restore only state needed by incremental Silver, not historical snapshots.
    names = ['state/winners.jsonl', 'job_postings.parquet']
    if 'job_postings.parquet' not in manifest['files']: names[-1] = 'job_postings.jsonl'
    for name in names:
        data = get_bytes(client, bucket, f'{prefix}/{relative}/{name}')
        if hashlib.sha256(data).hexdigest() != manifest['files'][name]['sha256']:
            raise ValueError(f'Silver checksum mismatch: {name}')
        path = directory/name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)
    (directory/'manifest.json').write_bytes(manifest_raw)
    pointer_path = Path(output_dir)/'.restore_latest.json'
    pointer_path.write_bytes(raw)
    os.replace(pointer_path, Path(output_dir)/'latest.json')
    return directory


def prior_status(directory):
    if directory is None: return {}
    import pyarrow.parquet as pq
    path = Path(directory)/'job_postings.parquet'
    if path.exists():
        table = pq.read_table(path)
        if not STATE_COLUMNS.issubset(table.column_names): return {}
        rows = table.select(['job_id', *sorted(STATE_COLUMNS)]).to_pylist()
    else:
        path = Path(directory)/'job_postings.jsonl'
        if not path.exists(): return {}
        rows = [json.loads(line) for line in path.read_text(encoding='utf-8').splitlines() if line.strip()]
    return {r['job_id']: r for r in rows}


def apply_status(job, company, locations, skills, previous, canonical_hash):
    def ordered(rows): return sorted(rows, key=canonical_hash)
    digest = canonical_hash([job['business_hash'], job.get('record_status'), company,
                             ordered(locations), ordered(skills)])
    old = previous.get(job['job_id'], {})
    same = old.get('gold_content_hash') == digest and old.get('gold_process') is True
    job['gold_content_hash'] = digest
    job['gold_process'] = bool(same)
    value = old.get('gold_processed_at') if same else None
    job['gold_processed_at'] = value.isoformat() if hasattr(value,'isoformat') else value


def read_pointer(client, bucket, prefix):
    return json.loads(get_bytes(client, bucket, f'{prefix}/latest.json'))


def acknowledge(client, bucket, prefix, expected_snapshot, clean_jobs):
    """Create a new immutable status-only snapshot after Gold + DQ succeed."""
    import tempfile
    import pyarrow as pa
    import pyarrow.parquet as pq
    pointer = read_pointer(client, bucket, prefix)
    if pointer['snapshot'] != expected_snapshot:
        raise RuntimeError('Silver changed during Gold; do not acknowledge')
    relative = pointer['snapshot']
    manifest = json.loads(get_bytes(client,bucket,f'{prefix}/{relative}/manifest.json'))
    if manifest['format'] != 'parquet': raise ValueError('Expected MinIO Silver Parquet format')
    with tempfile.TemporaryDirectory(prefix='gold_ack_') as tmp:
        snapshot_id = f'{manifest["snapshot_id"]}_gold_{uuid4().hex[:8]}'
        directory = Path(tmp)/snapshot_id
        directory.mkdir()
        for name, meta in manifest['files'].items():
            path = clean_jobs.safe_child(directory, name)
            path.parent.mkdir(parents=True, exist_ok=True)
            data = get_bytes(client,bucket,f'{prefix}/{relative}/{name}')
            if hashlib.sha256(data).hexdigest() != meta['sha256']:
                raise ValueError(f'Snapshot checksum mismatch: {name}')
            path.write_bytes(data)
        path = directory/'job_postings.parquet'
        table = pq.read_table(path)
        if not STATE_COLUMNS.issubset(table.column_names): raise ValueError('Run new Silver pipeline first')
        rows = table.to_pylist()
        changed = 0
        from datetime import datetime, timezone
        for row in rows:
            if not row['gold_process']:
                row['gold_process'] = True
                row['gold_processed_at'] = datetime.now(timezone.utc)
                changed += 1
        if not changed: return 0
        pq.write_table(pa.Table.from_pylist(rows, schema=table.schema), path, compression='snappy')
        manifest['files']['job_postings.parquet'] = dict(sha256=hashlib.sha256(path.read_bytes()).hexdigest(), bytes=path.stat().st_size)
        manifest['snapshot_id'] = snapshot_id
        manifest['gold_acknowledged_at'] = now()
        clean_jobs.write_json(directory/'manifest.json', manifest)
        if read_pointer(client,bucket,prefix)['snapshot'] != expected_snapshot:
            raise RuntimeError('Silver pointer changed; refusing acknowledgement')
        pointer.update(snapshot=f'snapshots/{snapshot_id}',manifest=f'snapshots/{snapshot_id}/manifest.json')
        clean_jobs.upload_snapshot(directory,bucket,prefix,pointer,False)
        return changed
