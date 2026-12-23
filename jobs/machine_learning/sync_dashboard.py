import argparse
import json
import os
from pathlib import Path
from zipfile import ZipFile, is_zipfile

from .inputs import connect, query

TABLES = {
    'ml_labor_demand_forecast': 'forecast',
    'ml_forecast_metrics': 'forecast',
    'ml_training_gap': 'gap',
    'ml_skill_gap': 'gap',
    'ml_career_potential': 'potential',
}


def view_sql(table, model):
    extra = ''
    if model == 'forecast' and table == 'ml_labor_demand_forecast':
        extra = ", CAST(CONCAT(SUBSTR(CAST(t.forecast_month AS VARCHAR), 1, 7), '-01') AS DATE) AS forecast_date"
    if table == 'ml_career_potential':
        extra = (", CASE t.potential_group WHEN 'high' THEN 'Ti\u1ec1m n\u0103ng cao' "
                 "WHEN 'medium' THEN 'Ti\u1ec1m n\u0103ng trung b\u00ecnh' "
                 "WHEN 'monitor' THEN 'C\u1ea7n theo d\u00f5i' "
                 "WHEN 'insufficient_data' THEN 'Ch\u01b0a \u0111\u1ee7 d\u1eef li\u1ec7u' "
                 "ELSE 'Kh\u00f4ng x\u00e1c \u0111\u1ecbnh' END AS potential_group_vi")
    return f"""CREATE OR REPLACE VIEW delta.ml.vw_latest_{table} AS
WITH latest AS (
    SELECT run_id, status
    FROM delta.ml.ml_runs
    WHERE model_selection IN ('{model}', 'all')
    ORDER BY TRY(from_iso8601_timestamp(CAST(created_at AS VARCHAR))) DESC NULLS LAST, run_id DESC
    LIMIT 1
)
SELECT t.*{extra}
FROM delta.ml.{table} t
JOIN latest r ON t.run_id = r.run_id AND r.status = 'completed'"""


def create_views():
    conn = connect()
    try:
        available=set(query(conn,'SHOW TABLES FROM delta.ml').iloc[:,0].astype(str))
        missing=[]
        for table, model in TABLES.items():
            if table not in available:
                missing.append(table)
                print(f'WARNING: {table} does not exist yet; model may have insufficient data', flush=True)
                continue
            query(conn, view_sql(table, model))
            print(f'View ready: delta.ml.vw_latest_{table}', flush=True)
        return missing
    finally:
        conn.close()


def import_dashboard(path):
    import requests
    path = Path(path)
    if not path.is_file() or not is_zipfile(path):
        raise ValueError(f'Export the real dashboard ZIP first: {path}')
    with ZipFile(path) as bundle:
        if not any('/dashboards/' in '/' + n and n.endswith(('.yaml', '.yml')) for n in bundle.namelist()):
            raise ValueError('ZIP does not contain exported dashboard YAML')
    base = os.getenv('SUPERSET_URL', 'http://superset:8088').rstrip('/')
    username = os.getenv('SUPERSET_ADMIN_USERNAME', 'admin')
    password = os.environ['SUPERSET_ADMIN_PASSWORD']
    # Do not print authentication tokens or credentials.
    with requests.Session() as session:
        r = session.post(base + '/api/v1/security/login', json={
            'username': username, 'password': password,
            'provider': 'db', 'refresh': False}, timeout=30)
        r.raise_for_status()
        session.headers.update({'Authorization': 'Bearer ' + r.json()['access_token']})
        r = session.get(base + '/api/v1/security/csrf_token/', timeout=30)
        r.raise_for_status()
        session.headers.update({'X-CSRFToken': r.json()['result'], 'Referer': base + '/'})
        form = {'overwrite': 'true'}
        if os.getenv('SUPERSET_IMPORT_PASSWORDS_JSON'):
            form['passwords'] = json.dumps(json.loads(os.environ['SUPERSET_IMPORT_PASSWORDS_JSON']))
        with path.open('rb') as f:
            r = session.post(base + '/api/v1/dashboard/import/',
                             files={'formData': (path.name, f, 'application/zip')},
                             data=form, timeout=(30, 180))
        r.raise_for_status()
        print('Superset dashboard import succeeded.', flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--views-only', action='store_true')
    parser.add_argument('--bundle', default='configs/superset/dashboard_ml.zip')
    args = parser.parse_args()
    missing=create_views()
    if not args.views_only and missing:
        print('Dashboard import deferred until all datasets exist; successful model views were refreshed.', flush=True)
    elif not args.views_only:
        import_dashboard(args.bundle)


if __name__ == '__main__':
    main()

