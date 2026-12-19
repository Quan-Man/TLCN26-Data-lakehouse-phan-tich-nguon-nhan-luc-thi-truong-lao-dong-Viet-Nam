"""Create the local MinIO machine-learning bucket and upload ML artifacts with verification."""
import argparse
from datetime import datetime, timezone
import hashlib
import hmac
import os
from pathlib import Path
from urllib.error import HTTPError
from urllib.parse import quote, urlsplit
from urllib.request import Request, urlopen

from dotenv import load_dotenv


def main():
    root = Path(__file__).resolve().parents[1]
    load_dotenv(root / '.env', encoding='utf-8-sig')
    endpoint = os.getenv('ML_UPLOAD_ENDPOINT',
                         'http://127.0.0.1:' + os.getenv('MINIO_API_PORT', '9000')).rstrip('/')
    host = urlsplit(endpoint).netloc
    access = os.getenv('MINIO_ACCESS_KEY') or os.getenv('MINIO_ROOT_USER', 'admin')
    secret = os.getenv('MINIO_SECRET_KEY') or os.environ['MINIO_ROOT_PASSWORD']
    region = os.getenv('AWS_REGION', 'us-east-1')

    def request(method, path, body=b''):
        now = datetime.now(timezone.utc)
        stamp, day = now.strftime('%Y%m%dT%H%M%SZ'), now.strftime('%Y%m%d')
        digest = hashlib.sha256(body).hexdigest()
        uri = quote(path, safe='/')
        headers = f'host:{host}\nx-amz-content-sha256:{digest}\nx-amz-date:{stamp}\n'
        signed = 'host;x-amz-content-sha256;x-amz-date'
        canonical = f'{method}\n{uri}\n\n{headers}\n{signed}\n{digest}'
        scope = f'{day}/{region}/s3/aws4_request'
        message = f'AWS4-HMAC-SHA256\n{stamp}\n{scope}\n' + hashlib.sha256(canonical.encode()).hexdigest()
        key = ('AWS4' + secret).encode()
        for value in (day, region, 's3', 'aws4_request'):
            key = hmac.new(key, value.encode(), hashlib.sha256).digest()
        signature = hmac.new(key, message.encode(), hashlib.sha256).hexdigest()
        auth = f'AWS4-HMAC-SHA256 Credential={access}/{scope}, SignedHeaders={signed}, Signature={signature}'
        req = Request(endpoint + uri, method=method,
                      data=body if method == 'PUT' else None,
                      headers={'Host': host, 'X-Amz-Date': stamp,
                               'X-Amz-Content-Sha256': digest, 'Authorization': auth})
        with urlopen(req, timeout=60) as response:
            return response.read()

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--source', type=Path, default=root / 'data' / 'ml_results',
                        help='Run output directory (only runs with a completion marker)')
    source = parser.parse_args().source
    # Never publish partially written runs.
    runs = [p for p in source.iterdir() if p.is_dir()
            and ((p / '_SUCCESS').is_file() or (p / '_SKIPPED').is_file())] if source.is_dir() else []
    files = sorted(p for run in runs for p in run.rglob('*') if p.is_file())
    if not files:
        raise RuntimeError(f'No ML artifacts found: {source}')
    try:
        request('HEAD', '/machine-learning')
        print('Bucket ready: machine-learning', flush=True)
    except HTTPError as exc:
        if exc.code != 404:
            raise
        request('PUT', '/machine-learning')
        print('Bucket created: machine-learning', flush=True)
    total = 0
    # Completion markers must arrive after the other artifacts in each run.
    files.sort(key=lambda p: (p.name in {'_SUCCESS', '_SKIPPED'}, str(p)))
    for path in files:
        key = path.relative_to(source).as_posix()
        body = path.read_bytes()
        target = '/machine-learning/' + key
        request('PUT', target, body)
        remote = request('GET', target)
        if hashlib.sha256(remote).digest() != hashlib.sha256(body).digest():
            raise RuntimeError(f'Upload verification failed: {key}')
        total += len(body)
        print(f'Verified: s3://machine-learning/{key} ({len(body)} bytes)', flush=True)
    print(f'Done: {len(files)} files, {total} bytes; all SHA-256 checks passed.', flush=True)


if __name__ == '__main__':
    main()

