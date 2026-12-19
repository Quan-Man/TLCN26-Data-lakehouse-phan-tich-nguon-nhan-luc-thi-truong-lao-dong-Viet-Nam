from pathlib import Path
import os
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from common.minio_utils import create_minio_client, ensure_bucket
from common.job_parquet import FileTracker

if __name__ == '__main__':
    client=create_minio_client()
    bucket=os.getenv('JOBS_BRONZE_BUCKET','bronze')
    ensure_bucket(client,bucket)
    tracker=FileTracker(client,bucket)
    pending=tracker.discover()
    print(f'Bronze tracker: {len(tracker.rows)} files, {len(pending)} pending')
