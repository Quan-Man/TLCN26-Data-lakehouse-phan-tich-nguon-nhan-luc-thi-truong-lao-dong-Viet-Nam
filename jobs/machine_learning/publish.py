"""Append versioned results to Delta via Trino; completion marker written last."""
import math
import re
import numpy as np
import pandas as pd
from .inputs import query


def ident(s):
    if not re.fullmatch(r'[a-z][a-z0-9_]*',s): raise ValueError('Invalid identifier: '+s)
    return '"'+s+'"'


def literal(v):
    if pd.isna(v): return 'NULL'
    if isinstance(v,(bool,np.bool_)): return 'TRUE' if v else 'FALSE'
    if isinstance(v,(int,np.integer)): return str(v)
    if isinstance(v,(float,np.floating)): return str(float(v)) if math.isfinite(v) else 'NULL'
    return "'"+str(v).replace("'","''")+"'"


def publish(conn, tables):
    query(conn,"CREATE SCHEMA IF NOT EXISTS delta.ml WITH (location = 's3://gold/ml/')")
    # Explicit type from semantic columns where empty/all-null frames cannot infer dtype.
    def dtype(col, series):
        if col in ('mentioned_postings','requirement_known_postings','requirement_unknown_postings','required_postings','comparison_year','horizon','train_rows','test_rows','lagged_quota_year','cluster_id','train_origin_months','test_origins','validation_origins','validation_rows','n_clusters','eligible_group_count'): return 'BIGINT'
        if col in ('mentioned_posting_share','required_posting_share','text_similarity','growth_pct','potential_score','potential_rank','validation_mae','forecast_postings','last_month_postings','lagged_quota','rf_mae','rf_rmse','naive_mae','moving_average_mae','previous_postings','salary_vnd','salary_count','salary_coverage','tuition','tuition_coverage','quota','posting_count','spearman_quota_postings','spearman_forecast_lagged_quota','validation_rf_mae','validation_naive_mae','validation_moving_average_mae','selected_validation_mae','selected_test_mae','selected_test_rmse','requirement_status_coverage','silhouette','cluster_mean_score'): return 'DOUBLE'
        if col in ('observed_posting_evidence','required_share_is_lower_bound') or pd.api.types.is_bool_dtype(series): return 'BOOLEAN'
        if pd.api.types.is_numeric_dtype(series): return 'DOUBLE'
        return 'VARCHAR'
    # Views use this marker to decide if a run is complete; never write it
    # before its data tables, even if callers provide a different dict order.
    for name in sorted(tables, key=lambda n: n == 'ml_runs'):
        df=tables[name]
        table='delta.ml.'+ident(name); cols=list(df.columns); types=[dtype(c,df[c]) for c in cols]
        ddl=', '.join(ident(c)+' '+t for c,t in zip(cols,types))
        query(conn,f'CREATE TABLE IF NOT EXISTS {table} ({ddl})')
        # Existing deployments may be missing columns (new metrics, metadata
        # or reviewed economy features). Add only missing columns.
        existing=query(conn,f'DESCRIBE {table}')
        present=set(existing.iloc[:,0].astype(str).str.lower())
        for c,t in zip(cols,types):
            if c not in present:
                query(conn,f'ALTER TABLE {table} ADD COLUMN IF NOT EXISTS {ident(c)} {t}')
        for start in range(0,len(df),100):
            block=df.iloc[start:start+100]; vals=[]
            for row in block.itertuples(index=False,name=None):
                vals.append('('+', '.join(f'CAST({literal(v)} AS {t})' for v,t in zip(row,types))+')')
            query(conn,f'INSERT INTO {table} ({", ".join(map(ident,cols))}) VALUES '+', '.join(vals))

