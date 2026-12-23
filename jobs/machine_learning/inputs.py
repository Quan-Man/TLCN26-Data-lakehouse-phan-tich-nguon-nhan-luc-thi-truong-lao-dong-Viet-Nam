"""Read current registered Gold tables; avoid obsolete analytics views."""
import os
import re
import json
from pathlib import Path
import pandas as pd

SQL = {
    'jobs': '''SELECT job_fact_key, job_title, posted_date, source_name,
        CASE WHEN salary_min_vnd > 0 AND salary_max_vnd >= salary_min_vnd
          AND salary_midpoint_vnd = (salary_min_vnd + salary_max_vnd)/2
          THEN CAST(salary_midpoint_vnd AS DOUBLE) END salary_vnd
        FROM delta.jobs.fact_job_posting WHERE posted_date IS NOT NULL''',
    'education': '''SELECT f.admission_fact_key, f.admission_year AS year,
        m.field_group_code AS group_code, m.field_group_name AS group_name,
        m.major_name, f.university_key, f.quota_group_id,
        CAST(f.quota AS DOUBLE) quota, CAST(f.tuition_avg AS DOUBLE) tuition,
        f.tuition_unit FROM delta.education.fact_admission f
        JOIN delta.education.dim_major m ON f.major_key=m.major_key''',
    'skills': '''SELECT s.job_fact_key, s.skill_id, k.canonical_name AS skill_name,
        s.is_required FROM delta.jobs.fact_job_skill s
        JOIN delta.jobs.dim_skill k ON s.skill_key=k.skill_key''',
    'economy': '''SELECT CAST(floor(f.date_key/10000.0) AS INTEGER) AS year,
        i.indicator_code, i.unit, l.location_id, d.industry_id, o.occupation_id,
        CAST(f.indicator_value AS DOUBLE) AS value, f.value_status
        FROM delta.economic.fact_economic_statistics f
        JOIN delta.economic.dim_economic_indicator i ON f.indicator_key=i.indicator_key
        JOIN delta.shared.dim_location l ON f.location_key=l.location_key
        JOIN delta.economic.dim_industry d ON f.industry_key=d.industry_key
        JOIN delta.economic.dim_occupation o ON f.occupation_key=o.occupation_key''',
}

def connect():
    import trino
    scheme = os.getenv('TRINO_HTTP_SCHEME', 'http')
    user = os.getenv('TRINO_USER', 'publisher')
    kw = dict(host=os.getenv('TRINO_HOST', 'trino'), port=int(os.getenv('TRINO_PORT', '8080')), user=user, http_scheme=scheme, catalog='delta')
    if os.getenv('TRINO_PASSWORD'):
        if scheme != 'https': raise ValueError('Password requires HTTPS')
        kw['auth'] = trino.auth.BasicAuthentication(user, os.environ['TRINO_PASSWORD'])
    return trino.dbapi.connect(**kw)

def query(conn, sql):
    cur = conn.cursor()
    try:
        cur.execute(sql)
        rows = cur.fetchall()
        return pd.DataFrame(rows, columns=[c[0] for c in cur.description] if cur.description else [])
    finally:
        cur.close()

def extract(conn):
    # Inspect deployed schema, not just the repository builder.
    columns = query(conn, 'DESCRIBE delta.jobs.fact_job_skill')
    names = set(columns.iloc[:, 0].astype(str).str.lower())
    sqls = dict(SQL)
    if 'is_required' not in names:
        sqls['skills'] = sqls['skills'].replace(
            's.is_required', 'CAST(NULL AS BOOLEAN) AS is_required')
        print('WARNING: fact_job_skill.is_required unavailable; requirement status unknown', flush=True)
    return {name: query(conn, sql) for name, sql in sqls.items()}

def save_inputs(data, folder):
    folder = Path(folder); folder.mkdir(parents=True, exist_ok=True)
    for name, df in data.items(): df.to_csv(folder / (name+'.csv'), index=False)

def load_inputs(folder):
    # Preserve IDs, codes and leading zeros. Convert numerical columns separately.
    return {name: pd.read_csv(Path(folder)/(name+'.csv'), dtype=str, keep_default_na=False).replace('', pd.NA) for name in SQL}

def load_config(path):
    return json.loads(Path(path).read_text(encoding='utf-8'))

def prepare(data, config):
    if not config.get('mapping_version') or not config.get('mapping_approved'):
        raise ValueError('Approve and version title-to-field mappings first')
    months = pd.PeriodIndex(config['complete_months'], freq='M').sort_values()
    if len(months)<1 or months.has_duplicates or not months.equals(pd.period_range(months[0], months[-1], freq='M')):
        raise ValueError('complete_months must be a contiguous, reviewed list')
    if months[-1] >= pd.Timestamp.now(tz='Asia/Ho_Chi_Minh').tz_localize(None).to_period('M'):
        raise ValueError('Current/future month is incomplete')
    patterns = {str(g): [re.compile(p, re.I) for p in pats] for g,pats in config['title_patterns'].items()}
    if not patterns or any(not v for v in patterns.values()): raise ValueError('Empty title mapping')
    # Normalize both live Trino frames and CSV extracts identically.
    jobs, edu, skills, eco = (
        data[name].copy().replace(r'^\s*$', pd.NA, regex=True)
        for name in ('jobs', 'education', 'skills', 'economy'))
    for frame, cols in ((jobs, ['job_fact_key']), (skills, ['job_fact_key', 'skill_id']),
                        (edu, ['admission_fact_key', 'group_code', 'university_key', 'quota_group_id'])):
        for col in cols:
            frame[col] = frame[col].astype('string').str.strip()
    for df, cols in [(jobs,['job_fact_key']), (edu,['admission_fact_key']), (skills,['job_fact_key','skill_id'])]:
        if df[cols].isna().any().any() or df.duplicated(cols).any(): raise ValueError(f'Invalid grain: {cols}')
    jobs['month'] = pd.to_datetime(jobs.posted_date, errors='raise').dt.to_period('M')
    jobs = jobs[jobs.month.isin(months)].copy()
    if not len(jobs): raise ValueError('No postings in reviewed months')
    def classify(title):
        hits = [g for g,p in patterns.items() if any(x.search(str(title)) for x in p)]
        return hits[0] if len(hits)==1 else None
    jobs['group_code'] = jobs.job_title.map(classify)
    jobs['salary_vnd'] = pd.to_numeric(jobs.salary_vnd, errors='raise')
    # Missing/invalid salary must not enter the median as a real zero salary.
    jobs['salary_vnd'] = jobs.salary_vnd.where(jobs.salary_vnd.gt(0) & jobs.salary_vnd.lt(float('inf')))
    # Report coverage for all jobs, including ambiguous/unmatched ones.
    coverage = jobs.groupby('month').group_code.agg(total_jobs='size', mapped_jobs='count').reindex(months,fill_value=0)
    coverage['mapping_coverage'] = coverage.mapped_jobs / coverage.total_jobs.replace(0,float('nan'))
    coverage['source_count'] = jobs.groupby('month').source_name.nunique().reindex(months,fill_value=0)
    coverage['sources'] = jobs.groupby('month').source_name.agg(
        lambda names: ' | '.join(sorted(set(names.dropna().astype(str))))).reindex(months,fill_value='')
    coverage['crawl_coverage_verified'] = bool(config.get('crawl_coverage_verified', False))
    min_cov = float(config.get('min_mapping_coverage',.7))
    if not 0 < min_cov <= 1: raise ValueError('Invalid min_mapping_coverage')
    if coverage.mapping_coverage.isna().any() or (coverage.mapping_coverage < min_cov).any():
        raise ValueError('Mapping coverage below approved threshold:\n'+coverage.to_string())
    edu['group_code'] = edu.group_code.astype('string'); edu['year'] = pd.to_numeric(edu.year, errors='raise').astype(int)
    for c in ['quota','tuition']: edu[c] = pd.to_numeric(edu[c],errors='raise')
    if not set(patterns) <= set(edu.group_code.dropna()): raise ValueError('Mapping includes unknown Education group codes')
    if ((edu.quota.dropna() < 0) | (edu.quota.dropna() == float('inf'))).any():
        raise ValueError('Invalid quota')
    # Shared quotas are deliberately excluded; no arbitrary allocation to a major.
    edu['direct_quota'] = edu.quota.where(edu.quota_group_id.isna())
    unit = config.get('tuition_unit')
    edu['comparable_tuition'] = edu.tuition.where(edu.tuition_unit.eq(unit)) if unit else float('nan')
    edu = edu[edu.group_code.isin(patterns)].copy()
    e = edu.groupby(['group_code','year']).agg(group_name=('group_name','first'), quota=('direct_quota',lambda s:s.sum(min_count=1)), quota_rows=('direct_quota','count'), admission_rows=('admission_fact_key','size'), school_count=('university_key','nunique'), tuition=('comparable_tuition','median'), tuition_rows=('comparable_tuition','count')).reset_index()
    e['quota_coverage'] = e.quota_rows / e.admission_rows
    e['tuition_coverage'] = e.tuition_rows / e.admission_rows
    # Economy selectors are explicit exact series keys; do not sum unlike units/scopes.
    eco['year'] = pd.to_numeric(eco.year,errors='raise').astype(int)
    eco['value'] = pd.to_numeric(eco.value, errors='raise')
    selectors = config.get('economy_series', [])
    cols = ['indicator_code','unit','location_id','industry_id','occupation_id']
    if len({(s['group_code'],s['feature']) for s in selectors}) != len(selectors): raise ValueError('Duplicate economy selector')
    parts=[]
    for s in selectors:
        if s['group_code'] not in patterns or not re.fullmatch(r'[a-z][a-z0-9_]*',s['feature']): raise ValueError('Invalid economy selector')
        match = eco[eco.value_status.eq('ACTUAL')]
        for c in cols: match = match[match[c].eq(s[c])]
        if not len(match) or match.year.duplicated().any(): raise ValueError(f'Invalid/empty economy series: {s}')
        part = match[['year','value']].copy(); part['group_code']=s['group_code']; part['feature']='eco_'+s['feature']; parts.append(part)
    economic = pd.concat(parts).pivot(index=['group_code','year'],columns='feature',values='value').reset_index() if parts else pd.DataFrame(columns=['group_code','year'])
    economic.columns.name=None
    mapped = jobs.dropna(subset=['group_code']).copy()
    panel = pd.MultiIndex.from_product([sorted(patterns), months],names=['group_code','month']).to_frame(index=False)
    counts = mapped.groupby(['group_code','month']).agg(posting_count=('job_fact_key','nunique'), salary_vnd=('salary_vnd','median'), salary_count=('salary_vnd','count')).reset_index()
    panel = panel.merge(counts,how='left',on=['group_code','month'],validate='1:1')
    panel[['posting_count','salary_count']] = panel[['posting_count','salary_count']].fillna(0)
    panel['year'] = panel.month.dt.year
    return dict(jobs=mapped,education=edu,annual_education=e,economy=economic,skills=skills,panel=panel,coverage=coverage.reset_index(names='month'),months=months)

