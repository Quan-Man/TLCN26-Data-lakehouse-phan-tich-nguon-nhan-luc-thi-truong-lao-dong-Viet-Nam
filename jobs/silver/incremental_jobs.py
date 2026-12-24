"""Read only unprocessed Bronze Parquet objects; reuse existing Silver transformer."""
from pathlib import Path
from urllib.parse import urlsplit
from common.job_parquet import FileTracker
from common.job_snapshot_state import restore_latest


def run(clean_jobs, uri, options, reprocess=False):
    if not options['upload']:
        raise ValueError('Incremental MinIO ingestion requires --minio')
    parsed = urlsplit(uri)
    if parsed.scheme != 's3' or not parsed.netloc: raise ValueError('Expected s3://bucket/prefix')
    client = clean_jobs.minio_client()
    output = Path(options['output_dir'])
    output.mkdir(parents=True,exist_ok=True)
    # Shared Airflow pipeline must serialize Silver and Gold. This protects local workers.
    lock = output/'.incremental.lock'
    lock.mkdir()
    try:
        tracker = FileTracker(client, parsed.netloc, parsed.path.strip('/'))
        previous = restore_latest(client,options['bucket'],options['prefix'],output)
        pending = tracker.discover()
        if previous is not None and not pending and not reprocess:
            import json
            schema = json.loads((previous/'manifest.json').read_text())
            import pyarrow.parquet as pq
            path=previous/'job_postings.parquet'
            pointer = json.loads((output/'latest.json').read_text())
            reprocess = (not pointer.get('delta_tables') or not path.exists()
                         or 'gold_process' not in pq.read_schema(path).names)
        if not pending and previous is None:
            raise ValueError('No Bronze Parquet and no previous Silver state')
        if not pending and not reprocess:
            print('No pending Bronze objects; use --reprocess for model/schema migration')
            return previous
        try:
            incoming = tracker.read_pending(pending)
            final,_ = clean_jobs.run_pipeline(incoming_batch=incoming, **options)
            tracker.complete(pending)
            return final
        except Exception as exc:
            tracker.fail(pending, exc)
            raise
    finally:
        lock.rmdir()
