"""Extract registered Gold, fit individual ML models and optionally publish."""
import argparse
from pathlib import Path
from datetime import datetime, timezone
from uuid import uuid4
import json
import joblib
import pandas as pd
from .inputs import connect, extract, save_inputs, load_inputs, load_config, prepare
from . import forecast, gap, potential
from .publish import publish
from .errors import InsufficientDataError


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--config', default='configs/ml/config.json')
    p.add_argument('--inputs', help='Folder of offline extracts')
    p.add_argument('--extract-only', help='Export raw Gold inputs to this folder, then stop')
    p.add_argument('--output', default='data/ml_results', help='Folder to save run outputs')
    p.add_argument('--model', choices=['all', 'forecast', 'gap', 'potential'], default='all')
    p.add_argument('--publish', action='store_true')
    p.add_argument('--skip-insufficient', action='store_true',
                   help='For one model only: record insufficient data and exit 99 (Airflow skip)')
    a = p.parse_args()
    if a.skip_insufficient and a.model == 'all':
        p.error('--skip-insufficient requires an individual --model')
    conn = None
    try:
        if a.extract_only or not a.inputs or a.publish:
            conn = connect()
        data = extract(conn) if not a.inputs or a.extract_only else load_inputs(a.inputs)
        if a.extract_only:
            save_inputs(data, a.extract_only)
            return 0
        config = load_config(a.config)
        prepared = prepare(data, config)
        stamp = datetime.now(timezone.utc).isoformat()
        run_id = uuid4().hex
        folder = Path(a.output) / run_id
        folder.mkdir(parents=True)
        save_inputs(data, folder / 'inputs')
        (folder / 'config.json').write_text(json.dumps(config, ensure_ascii=False, indent=2), encoding='utf-8')
        tables, models = {}, {}
        status, reason = 'completed', None
        try:
            if a.model in ('all', 'forecast'):
                tables['ml_labor_demand_forecast'], tables['ml_forecast_metrics'], models['forecast'] = forecast.run(prepared, config)
            if a.model in ('all', 'gap'):
                tables['ml_training_gap'], tables['ml_skill_gap'] = gap.run(prepared, config)
            if a.model in ('all', 'potential'):
                tables['ml_career_potential'], models['potential'] = potential.run(prepared, config)
        except InsufficientDataError as exc:
            if not a.skip_insufficient:
                raise
            status, reason = 'insufficient_data', str(exc)
            print(f'SKIPPED {a.model}: {reason}', flush=True)
        for name, df in tables.items():
            if 'analysis_mode' not in df:
                df['analysis_mode']='observed_comparison'
                df['limitation']='Observed postings and admission quota; not a labor shortage estimate.'
        cov = prepared['coverage'].copy()
        cov['month'] = cov.month.astype(str)
        tables['ml_mapping_coverage'] = cov
        for df in tables.values():
            df['run_id'] = run_id
            df['mapping_version'] = config['mapping_version']
            df['created_at'] = stamp
        # Preserve the existing Trino ml_runs schema. Reason is in local status.json/log.
        tables['ml_runs'] = pd.DataFrame([dict(run_id=run_id,
            mapping_version=config['mapping_version'], created_at=stamp,
            model_selection=a.model, status=status, first_month=str(prepared['months'][0]),
            last_month=str(prepared['months'][-1]), economy_feature_count=len(config.get('economy_series', [])))])
        for name, df in tables.items():
            df.to_csv(folder / (name + '.csv'), index=False)
        joblib.dump(models, folder / 'models.joblib')
        if a.publish:
            publish(conn, tables)
        (folder / 'status.json').write_text(json.dumps(dict(run_id=run_id, model=a.model,
            status=status, reason=reason), ensure_ascii=False, indent=2), encoding='utf-8')
        (folder / ('_SUCCESS' if status == 'completed' else '_SKIPPED')).write_text(stamp, encoding='utf-8')
        print(folder, flush=True)
        return 0 if status == 'completed' else 99
    finally:
        if conn:
            conn.close()


if __name__ == '__main__':
    raise SystemExit(main())