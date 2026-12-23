"""Theo dõi chênh lệch xu hướng. Không ước tính thiếu hoặc thừa nhân lực."""
import json
from pathlib import Path
from itertools import product

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent

EDU = ['ridge','drift_3y','random_forest']
ECON = ['unchanged','last_change','ridge','rf_history','rf_full','rf_rate']
LABELS = {
    'NO_REFERENCE':'Thiếu ngành tham chiếu',
    'INCOMPLETE':'Thiếu dữ liệu đối chiếu',
    'FLIP':'Đổi chiều giữa các kịch bản',
    'QUOTA_FASTER':'Theo dõi chỉ tiêu tăng nhanh hơn',
    'EMPLOYMENT_FASTER':'Theo dõi việc làm tăng nhanh hơn',
    'EQUAL':'Các tốc độ bằng nhau',
    'TOUCH_ZERO':'Có kịch bản bằng nhau'
}


def classify(values):
    if not len(values):
        return 'NO_REFERENCE'
    a = np.asarray(values, dtype=float).round(8)
    if not np.isfinite(a).all():
        return 'INCOMPLETE'
    if a.min()<0<a.max():
        return 'FLIP'
    if a.min()>0:
        return 'QUOTA_FASTER'
    if a.max()<0:
        return 'EMPLOYMENT_FASTER'
    return 'EQUAL' if a.min()==a.max() else 'TOUCH_ZERO'


def read(folder, name, keys):
    d = pd.read_csv(folder/(name+'.csv'))
    if d.duplicated(keys).any() or d[keys].isna().any().any():
        raise ValueError(f'{name} có khóa trống hoặc lặp {keys}')
    return d


def pairs(raw):
    out = {}
    for industry,g in raw.groupby('industry_id'):
        y = g.set_index('target_year')
        if 2027 not in y.index:
            continue
        last = y.loc[2027]
        observed = last.year==2026
        if not observed and (last.year!=2025 or 2026 not in y.index or y.loc[2026,'year']!=last.year):
            continue
        if last.model not in ECON or (not observed and y.loc[2026,'model'] not in ECON):
            raise ValueError('Tên mô hình Economic không thuộc phiên bản V2.')
        start = last.employment_by_industry if observed else y.loc[2026,'forecast_thousands']
        def rate(a,b):
            return 100*(b/a-1) if np.isfinite([a,b]).all() and a>0 and b>=0 else np.nan
        rates = {m:rate(last.employment_by_industry if observed else y.loc[2026,m],last[m]) for m in ECON}
        selected = rate(start,last.forecast_thousands)
        out[industry] = (last.industry, int(last.year), last.model, selected, rates)
    return out


def industry_view(raw, forecasts):
    current = raw.loc[raw.target_year.eq(2027)].set_index('industry_id')
    prev = raw.loc[raw.target_year.eq(2026)].set_index('industry_id')
    rows = []
    for key, row in current.iterrows():
        name, base, model, rate, rates = forecasts[key]
        observed = base == 2026
        rows.append(dict(industry_id=key, industry=name, target_year=2027, base_year=base,
                         base_2026='Quan sát' if observed else 'Dự báo',
                         employment_2026_thousands=row.employment_by_industry if observed else prev.at[key,'forecast_thousands'],
                         employment_2027_thousands=row.forecast_thousands, model_2027=model,
                         employment_yoy_pct=rate, rf_scenario_yoy_pct=rates['rf_full']))
    return pd.DataFrame(rows).sort_values('employment_2027_thousands', ascending=False)


def analyze(edu, mapping, economic, refs, output):
    from .report import render
    e = read(edu,'education_forecast',['field_code']).set_index('field_code')
    bt = read(edu,'backtest',['field_code','target_year'])
    test = bt[bt.target_year.eq(2026)].set_index('field_code')
    raw = read(economic,'ml_employment_forecast',['industry_id','target_year'])
    f = pairs(raw)
    if not f:
        raise ValueError('Không có cặp năm Economic phù hợp từ V2.')
    links = pd.DataFrame(json.loads(refs.read_text(encoding='utf-8-sig')))
    if links.duplicated(['field_code','industry_id']).any():
        raise ValueError('Lặp cặp lĩnh vực và ngành tham chiếu.')
    gap = read(mapping,'ml_training_gap',['field_code','source','lag_years'])
    # Coverage of Jobs must never reduce the Education forecast universe.
    pooled = gap.query("source=='pooled' and job_year==2026 and lag_years==0")
    scope = e.reset_index()[['field_code','quota_2026']].merge(
        pooled[['field_code','jobs','quota']], on='field_code', how='left', validate='1:1')
    if not scope.quota.dropna().eq(scope.loc[scope.quota.notna(),'quota_2026']).all():
        raise ValueError('Chỉ tiêu không khớp với Education.')
    sites = read(mapping,'common_fields_check',['source','field_code'])
    sites = sites[(sites.source!='pooled') & sites.in_scope].copy()
    matched = read(mapping,'matched_months',['source','field_code','month'])
    matched = matched[matched.source!='pooled'].copy()
    audit = pd.read_csv(mapping/'category_audit.csv')
    nsites = audit.source_name.nunique()
    results, scenarios = [], []
    for job in scope.itertuples():
        code = job.field_code
        a = e.loc[code]
        t = test.loc[code]
        if (t.actual!=a.quota_2026 or a.model not in EDU+['unchanged']
                or a[a.model]!=a.quota_2027 or a.quota_2026<=0):
            raise ValueError(f'Kiểm tra tính đồng nhất của Education và Mapping ở {code}.')
        models = list(dict.fromkeys([a.model]+EDU))
        if not np.isfinite([a[m] for m in models]+[t[a.model]]).all():
            raise ValueError('Thiếu kết quả Education ở '+code)
        audit_c = audit[audit.field_code.eq(code)]
        if audit_c.jobs.sum()!=(0 if pd.isna(job.jobs) else job.jobs):
            raise ValueError('Tổng tin không khớp category_audit.csv ở '+code)
        direct = audit_c[audit_c.rule.isin(['CATEGORY','CATEGORY_TITLE'])].source_name.nunique()
        s = sites[sites.field_code.eq(code)]
        monthly = matched[matched.field_code.eq(code)]
        flips = sum(classify(g.gap_pp)=='FLIP' for _,g in monthly.groupby('month'))
        sector = links[links.field_code.eq(code)]
        growth = {m:100*(a[m]/a.quota_2026-1) for m in models}
        selected, checks, unavailable = [], [], []
        for ref in sector.itertuples():
            econ = f.get(ref.industry_id)
            if econ is None or econ[0]!=ref.industry or not np.isfinite([econ[3],*econ[4].values()]).all():
                unavailable.append(ref.industry)
                continue
            name, base, chosen, value, rates = econ
            selected.append(growth[a.model]-value)
            for em, xm in product(models,ECON):
                delta = growth[em]-rates[xm]
                checks.append(delta)
                scenarios.append(dict(target_year=2027,field_code=code,industry_id=ref.industry_id,
                    industry=name,education_model=em,economic_model=xm,economic_base_year=base,
                    quota_yoy_pct=growth[em],employment_yoy_pct=rates[xm],delta_pp=delta,
                    selected_edu=a.model,selected_econ_2027=chosen,selected_employment_yoy_pct=value,
                    selected_delta_pp=selected[-1]))
        status = 'INCOMPLETE' if unavailable else classify(checks)
        err = abs(t[a.model]-t.actual)
        change = a.quota_2027-a.quota_2026
        direction = classify(list(growth.values()))
        edu_label = {'QUOTA_FASTER':'UP','EMPLOYMENT_FASTER':'DOWN','EQUAL':'FLAT'}.get(direction,direction)
        notes = []
        if status=='NO_REFERENCE':
            notes.append('Chưa có ngành kinh tế tham chiếu')
        if unavailable:
            notes.append('Thiếu dữ liệu ngành '+', '.join(unavailable))
        if classify(list(growth.values()))=='FLIP':
            notes.append('Dự báo chỉ tiêu có cả tăng và giảm')
        if abs(change)<=err:
            notes.append('Mức thay đổi không vượt sai số tuyệt đối khi dự báo 2026')
        if flips:
            notes.append(f'Chênh lệch tỷ trọng trái dấu giữa các nguồn trong {flips}/{monthly.month.nunique()} tháng đối chiếu')
        if pd.isna(job.jobs):
            notes.append('Chưa có tin được gán trong mẫu 2026')
        elif direct<nsites:
            notes.append(f'Chỉ {direct}/{nsites} nguồn có tin gán theo danh mục trực tiếp')
        if monthly.empty:
            notes.append('Chưa có tháng đối chiếu chung')
        results.append(dict(target_year=2027,field_code=code,field_name=a.field_name,
            quota_2026=int(a.quota_2026),quota_2027=int(a.quota_2027),quota_change=int(change),
            quota_yoy_pct=growth[a.model],education_model=a.model,test_abs_error_2026=int(err),
            edu_direction=edu_label,sample_jobs_2026=job.jobs,
            direct_sources=direct,total_sources=nsites,matched_months=monthly.month.nunique(),
            opposite_months=flips,annual_source_flip=(classify(s.gap_pp)=='FLIP' if len(s)>=2 else None),
            referenced_sectors=len(sector),valid_sectors=len(selected),scenario_count=len(checks),
            selected_min_pp=min(selected,default=None),selected_max_pp=max(selected,default=None),
            scenario_min_pp=min(checks,default=None),scenario_max_pp=max(checks,default=None),
            status=status,signal=LABELS[status],notes='. '.join(notes)))
    summary = pd.DataFrame(results)
    summary["sample_jobs_2026"] = summary.sample_jobs_2026.astype("Int64")
    grid = pd.DataFrame(scenarios,columns=['target_year','field_code','industry_id','industry',
        'education_model','economic_model','economic_base_year','quota_yoy_pct','employment_yoy_pct',
        'delta_pp','selected_edu','selected_econ_2027','selected_employment_yoy_pct','selected_delta_pp'])
    output.mkdir(exist_ok=True,parents=True)
    for name,table in [('gold_field_watch',summary),('gold_sector_scenarios',grid),
                       ('gold_job_sources',sites),('gold_job_months',matched)]:
        table.to_csv(output/(name+'.csv'),index=False,encoding='utf-8-sig',float_format='%.8f')
        table.to_parquet(output/(name+'.parquet'),index=False)
    # Independent sector universe, including industries without any field mapping.
    sectors = industry_view(raw, f)
    sectors.to_csv(output/'gold_industry_outlook.csv',index=False,encoding='utf-8-sig',float_format='%.8f')
    sectors.to_parquet(output/'gold_industry_outlook.parquet',index=False)
    render(output,summary,grid,matched,sectors)
    print(summary[['field_code','quota_change','test_abs_error_2026','scenario_count','status']].to_string(index=False))
    print(output.resolve())
