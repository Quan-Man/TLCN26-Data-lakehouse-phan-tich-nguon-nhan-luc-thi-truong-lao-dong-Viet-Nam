"""Local, dependency-free HITL review server. Run via annotation review."""
from __future__ import annotations

import hashlib
import json
import secrets
import webbrowser
from collections import Counter
from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from threading import Lock
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

from .annotation import load, save, validate, typed_approved

HTML = Path(__file__).with_name('review_web.html')
MAX_REQUEST = 2 * 1024 * 1024


def revision(row):
    return hashlib.sha256(json.dumps(row, sort_keys=True, ensure_ascii=False).encode('utf-8')).hexdigest()


class ReviewSession:
    def __init__(self, path, reviewer, limit=0):
        self.path = Path(path)
        self.reviewer = reviewer.strip()
        self.limit = limit
        self.approved = 0
        self.token = secrets.token_hex(32)
        self.lock = Lock()
        if not self.reviewer or limit < 0:
            raise ValueError('Reviewer required; limit must be nonnegative')
        if not self.path.is_file():
            raise FileNotFoundError(self.path)
        self.rows()  # Fail before starting if the data is invalid.

    def rows(self):
        rows = load(self.path)
        ids = [r['doc_id'] for r in rows]
        if len(set(ids)) != len(ids):
            raise ValueError('Duplicate doc_id in annotations')
        return rows

    def state(self):
        rows = self.rows()
        counts = Counter(r['split'] for r in rows if typed_approved(r))
        pending = [r for r in rows if not typed_approved(r)]
        # AI proposals and failed proposals first; preserve file order within groups.
        pending.sort(key=lambda r: 1 if r.get('status') == 'pending' else 0)
        return {'total': len(rows), 'approved': sum(counts.values()),
                'train': counts['train'], 'validation': counts['validation'], 'test': counts['test'],
                'pending': len(pending), 'queue': [r['doc_id'] for r in pending],
                'reviewer': self.reviewer, 'session_approved': self.approved, 'limit': self.limit,
                'limit_reached': bool(self.limit and self.approved >= self.limit)}

    def document(self, doc_id):
        row = next((r for r in self.rows() if r['doc_id'] == doc_id), None)
        if row is None:
            raise LookupError('Document not found')
        if typed_approved(row):
            raise RuntimeError('Document already approved; reload queue')
        return {**row, 'status': 'needs_review' if row.get('status') == 'approved' else row.get('status'), 'revision': revision(row)}

    def approve(self, body):
        if self.limit and self.approved >= self.limit:
            raise RuntimeError('Session approval limit reached')
        rows = self.rows()
        row = next((r for r in rows if r['doc_id'] == body['doc_id']), None)
        if row is None:
            raise LookupError('Document not found')
        if typed_approved(row) or revision(row) != body.get('revision'):
            raise RuntimeError('Document changed; reload queue')
        entities = validate(row['text'], body['entities'])
        if not entities and body.get('confirm_empty') is not True:
            raise ValueError('Explicit confirmation required for a document without skills')
        if row.get('status') == 'approved':
            row.setdefault('previous_approval', {k: row.get(k) for k in ('entities', 'reviewer', 'approved_at')})
        row.update(entities=entities, status='approved', reviewer=self.reviewer,
                   approved_at=datetime.now(timezone.utc).isoformat())
        save(self.path, rows)
        self.approved += 1
        return self.state()


def create_server(session, port=8765):
    class Handler(BaseHTTPRequestHandler):
        def send_payload(self, status, body, content_type='application/json; charset=utf-8'):
            if not isinstance(body, bytes):
                body = json.dumps(body, ensure_ascii=False).encode('utf-8')
            self.send_response(status)
            self.send_header('Content-Type', content_type)
            self.send_header('Content-Length', str(len(body)))
            self.send_header('Cache-Control', 'no-store')
            self.send_header('X-Content-Type-Options', 'nosniff')
            self.send_header('X-Frame-Options', 'DENY')
            self.send_header('Referrer-Policy', 'no-referrer')
            self.send_header('Content-Security-Policy', "default-src 'none'; script-src 'unsafe-inline'; style-src 'unsafe-inline'; connect-src 'self'; base-uri 'none'; frame-ancestors 'none'")
            self.end_headers()
            self.wfile.write(body)

        def check_host(self):
            port = self.server.server_port
            if self.headers.get('Host') not in {f'127.0.0.1:{port}', f'localhost:{port}'}:
                self.send_payload(403, {'error': 'Only localhost is allowed'})
                return False
            return True

        def handle_error(self, exc):
            status = 404 if isinstance(exc, LookupError) and not isinstance(exc, (KeyError, IndexError)) else 409 if isinstance(exc, RuntimeError) else 400 if isinstance(exc, (ValueError, KeyError, TypeError)) else 500
            self.send_payload(status, {'error': str(exc) if status != 500 else 'Cannot read or save the annotations file'})

        def do_GET(self):
            if not self.check_host():
                return
            try:
                url = urlsplit(self.path)
                if url.path == '/':
                    body = HTML.read_text(encoding='utf-8').replace('__CSRF_TOKEN__', session.token)
                    self.send_payload(200, body.encode('utf-8'), 'text/html; charset=utf-8')
                elif url.path == '/api/state':
                    with session.lock:
                        self.send_payload(200, session.state())
                elif url.path == '/api/doc':
                    with session.lock:
                        self.send_payload(200, session.document(parse_qs(url.query)['id'][0]))
                else:
                    self.send_payload(404, {'error': 'Not found'})
            except Exception as exc:
                self.handle_error(exc)

        def do_POST(self):
            if not self.check_host():
                return
            if self.path != '/api/approve':
                self.send_payload(404, {'error': 'Not found'})
                return
            if not secrets.compare_digest(self.headers.get('X-Review-Token', ''), session.token):
                self.send_payload(403, {'error': 'Invalid review token; reload page'})
                return
            try:
                if self.headers.get_content_type() != 'application/json':
                    raise ValueError('Expected application/json')
                length = int(self.headers.get('Content-Length', '0'))
                if not 0 < length <= MAX_REQUEST:
                    raise ValueError('Invalid request size')
                body = json.loads(self.rfile.read(length))
                with session.lock:
                    self.send_payload(200, session.approve(body))
            except Exception as exc:
                self.handle_error(exc)

    # Browser preconnects are handled in threads; session lock serializes writes.
    return ThreadingHTTPServer(('127.0.0.1', port), Handler)


def review(path, reviewer, limit=0, port=8765, open_browser=True):
    session = ReviewSession(path, reviewer, limit)
    with create_server(session, port) as server:
        url = f'http://127.0.0.1:{server.server_port}/'
        print(f'HITL review: {url}\nData: {session.path.resolve()}\nCtrl+C to stop.', flush=True)
        if open_browser:
            webbrowser.open(url)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            print('\nReview server stopped.')
