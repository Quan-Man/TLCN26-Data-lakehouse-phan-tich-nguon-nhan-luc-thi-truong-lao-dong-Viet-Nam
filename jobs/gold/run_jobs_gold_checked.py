"""Run existing Gold jobs and DQ in order, then acknowledge exactly that Silver snapshot."""
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'jobs'))
from common.job_snapshot_state import read_pointer, acknowledge
from silver import clean_jobs


def main():
    client = clean_jobs.minio_client()
    bucket, prefix = 'silver', 'jobs'
    expected = read_pointer(client,bucket,prefix)['snapshot']
    # Preserve full-snapshot reads for activity status, shared dimension changes,
    # deletions and fact-skill reconciliation. Existing Delta MERGE writes only changes.
    steps = [
        ['jobs.gold.build_jobs_gold','--no-bridges','--replace-fact-schema'],
        ['jobs.gold.build_fact_job_skill','--replace-fact-schema'],
        ['jobs.gold.build_job_bridges'],
        ['jobs.dq.check_job_skill_gold'],
    ]
    # Occupation remains opt-in; use incremental mode for evolving snapshots.
    if os.getenv('JOBS_OCCUPATION_ENABLED', '0') == '1':
        mode = ['--incremental'] if os.getenv('JOBS_OCCUPATION_INCREMENTAL','0') == '1' else []
        steps.extend([
            ['jobs.gold.build_job_occupations', *mode],
            ['jobs.dq.check_job_occupation_gold', *mode],
        ])
    for step in steps:
        if read_pointer(client,bucket,prefix)['snapshot'] != expected:
            raise RuntimeError('Silver changed during Gold')
        subprocess.run([sys.executable,'-m',*step], cwd=ROOT, check=True)
    if read_pointer(client,bucket,prefix)['snapshot'] != expected:
        raise RuntimeError('Silver changed during Gold')
    print('Gold acknowledged rows:', acknowledge(client,bucket,prefix,expected,clean_jobs))

if __name__ == '__main__': main()
