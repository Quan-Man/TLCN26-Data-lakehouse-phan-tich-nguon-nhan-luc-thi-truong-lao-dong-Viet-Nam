"""Dự báo chỉ tiêu trực tiếp trong mẫu năm 2027. Chạy trên CPU."""
import json
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.linear_model import Ridge

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "configs"
KEY = 'admission_fact_key'
FIELDS = json.loads((DATA/'fields.json').read_text('utf-8'))
METHODS = ['unchanged', 'drift_3y', 'ridge', 'random_forest']


def prepare(folder, raw_path):
    mapped = pd.read_csv(folder/'education_mapping.csv')
    raw = pd.read_csv(raw_path)
    if set(mapped[KEY]) != set(raw[KEY]) or raw[KEY].isna().any():
        raise ValueError('Cần cung cấp đúng education.csv đã dùng chạy mapping.py.')
    cols = [KEY, 'year', 'major_name', 'group_code', 'quota']
    d = raw.merge(mapped[cols+['field_code','direct_quota','rule']], on=cols, validate='1:1')
    if len(d) != len(raw) or d[KEY].duplicated().any() or d.university_key.isna().any():
        raise ValueError('Khóa, năm, ngành hoặc chỉ tiêu không khớp.')
    if not set(d.field_code.dropna()) <= set(FIELDS):
        raise ValueError('Cần cập nhật fields.json.')
    d = d[d.year.between(2019,2026)].copy()
    same = [c for c in raw.columns if c != KEY]
    d['similar'] = d.duplicated(same, keep=False)
    d['alternate'] = d.direct_quota.mask(d.duplicated(same), 0)
    d['mapped_quota'] = d.direct_quota.where(d.field_code.notna())
    coverage = d.groupby('year').agg(rows=(KEY,'size'),schools=('university_key','nunique'),
        eligible=('direct_quota','count'),direct=('direct_quota','sum'),mapped=('mapped_quota','sum'),
        similar_rows=('similar','sum'),sensitivity_total=('alternate','sum')).reset_index()
    def nschools(x):
        return x[d.loc[x.index,'direct_quota'].notna()].nunique()
    history = d.groupby(['year','field_code']).agg(quota=('direct_quota',lambda x:x.sum(min_count=1)),
        schools=('university_key',nschools),excluded_rows=('direct_quota',lambda x:x.isna().sum()),
        sensitivity_quota=('alternate','sum')).reset_index()
    matrix = history.pivot(index='year',columns='field_code',values='quota').reindex(
        index=range(2019,2027),columns=list(FIELDS))
    if not np.isfinite(matrix).all().all() or (matrix<=0).any().any():
        raise ValueError('Thiếu hoặc sai chỉ tiêu ở ít nhất một lĩnh vực/năm. Không tự điền 0.')
    return matrix, history, coverage


def predict(hist):
    """Chỉ sử dụng những năm có trong hist. Mỗi cột là một lĩnh vực."""
    y = hist.to_numpy(float)
    t = np.arange(len(y),dtype=float)[:,None]
    ridge = Ridge(alpha=1.0).fit(t,y).predict([[len(y)]])[0]
    def features(i):
        return np.column_stack([np.log(y[i]), y[i]/y[i-1]-1, y[i-1]/y[i-2]-1])
    # Học chung các lĩnh vực. Nhãn là tốc độ thay đổi của năm kế tiếp.
    X = np.vstack([features(i) for i in range(2,len(y)-1)])
    target = np.concatenate([y[i+1]/y[i]-1 for i in range(2,len(y)-1)])
    rf = RandomForestRegressor(n_estimators=200, min_samples_leaf=4, max_depth=4,
                               n_jobs=1, random_state=42).fit(X,target)
    pred = pd.DataFrame(dict(unchanged=y[-1], drift_3y=y[-1]+(y[-1]-y[-4])/3,
                             ridge=ridge, random_forest=y[-1]*(1+rf.predict(features(len(y)-1)))),
                        index=hist.columns)
    pred.index.name = 'field_code'
    return pred.clip(lower=0).round().astype(int)


def evaluate(matrix):
    rows = []
    for year in range(2023,2027):
        part = predict(matrix.loc[:year-1])
        part['actual'] = matrix.loc[year]
        part['target_year'] = year
        part['phase'] = 'validation' if year < 2026 else 'test'
        rows.append(part.reset_index())
    detail = pd.concat(rows, ignore_index=True)
    scores = []
    for phase in ['validation','test']:
        d = detail[detail.phase.eq(phase)]
        for m in METHODS:
            err = d[m] - d.actual
            scores.append(dict(phase=phase,model=m,n=len(d),mae=err.abs().mean(),
                               rmse=np.sqrt((err**2).mean()),wape_pct=100*err.abs().sum()/d.actual.sum(),
                               bias=err.mean()))
    scores = pd.DataFrame(scores)
    val = scores[scores.phase.eq('validation')]
    best = val.loc[val.mae.idxmin(),'model']
    scores['selected'] = scores.model.eq(best)
    detail['abs_error'] = (detail[best]-detail.actual).abs()
    detail['ape_pct'] = detail.abs_error/detail.actual*100
    return best, scores, detail


def context(path):
    refs = pd.DataFrame(json.loads((DATA/'economic_references.json').read_text('utf-8')))
    econ = pd.read_csv(path)
    if econ.duplicated(['industry_id','target_year']).any():
        raise ValueError('Trùng ngành và năm dự báo Economic.')
    rows = []
    for r in refs.itertuples():
        s = econ[(econ.industry_id==r.industry_id)&(econ.industry==r.industry)].set_index('target_year')
        item = dict(field_code=r.field_code,industry=r.industry,industry_id=r.industry_id,
                    status='NO_COMPARABLE_PAIR')
        if 2027 in s.index:
            end = s.loc[2027]
            if end.year == 2026:
                start, rf_start, base_kind = end.employment_by_industry, end.employment_by_industry, 'observed'
            elif 2026 in s.index and s.loc[2026,'year']==end.year:
                start, rf_start, base_kind = s.loc[2026,'forecast_thousands'], s.loc[2026,'rf_full'], 'forecast'
            else:
                rows.append(item)
                continue
            if start>0 and rf_start>0 and np.isfinite([start,rf_start,end.forecast_thousands,end.rf_full]).all():
                item.update(status='CONTEXT_ONLY',base_2026=base_kind,model_2027=end.model,
                    model_2026=s.loc[2026,'model'] if base_kind=='forecast' else 'observed',
                    employment_2026_thousands=start,employment_2027_thousands=end.forecast_thousands,
                    employment_yoy_pct=100*(end.forecast_thousands/start-1),
                    rf_scenario_yoy_pct=100*(end.rf_full/rf_start-1))
        rows.append(item)
    result = pd.DataFrame(rows)
    if not result.status.eq('CONTEXT_ONLY').any():
        raise ValueError('Cần dự báo Economic 2027 với gốc 2026, hoặc cặp dự báo 2026 và 2027 cùng năm gốc.')
    return result


def run(folder, raw, economic, output):
    matrix, history, coverage = prepare(folder,raw)
    best,scores,detail = evaluate(matrix)
    forecast = predict(matrix)
    forecast['field_name'] = forecast.index.map(FIELDS)
    forecast['quota_2026'] = matrix.loc[2026].astype(int)
    forecast['quota_2027'] = forecast[best]
    forecast['model'] = best
    forecast['change'] = forecast.quota_2027 - forecast.quota_2026
    forecast['yoy_pct'] = 100*forecast.change/forecast.quota_2026
    forecast['test_2026_ape_pct'] = detail[detail.phase.eq('test')].set_index('field_code').ape_pct
    forecast['schools_2026'] = history[history.year.eq(2026)].set_index('field_code').schools
    alt = history.pivot(index='year',columns='field_code',values='sensitivity_quota')[matrix.columns]
    forecast['sensitivity_2027'] = predict(alt)[best] if (alt>0).all().all() else np.nan
    forecast = forecast.reset_index()
    econ = context(economic)
    gap = pd.read_csv(folder/'ml_training_gap.csv')
    j = gap.query("source=='pooled' and lag_years==0 and job_year==2026 and in_scope")
    if j.empty or not j.quota.eq(j.field_code.map(matrix.loc[2026])).all():
        raise ValueError('Kiểm tra ml_training_gap.csv và education_mapping.csv có cùng lần chạy năm 2026.')
    scope = j[['field_code','jobs']].rename(columns={'jobs':'sample_posts_2026'}).merge(
        forecast, on='field_code', validate='1:1')
    ref = econ[econ.status.eq('CONTEXT_ONLY')].groupby('field_code').agg(
        sector_count=('industry_id','nunique'),econ_min_pct=('employment_yoy_pct','min'),
        econ_max_pct=('employment_yoy_pct','max'),rf_min_pct=('rf_scenario_yoy_pct','min'),
        rf_max_pct=('rf_scenario_yoy_pct','max')).reset_index()
    summary = scope.merge(ref,on='field_code',how='left',validate='1:1')
    summary['status'] = np.where(summary.sector_count.isna(),'NO_REFERENCE','CONTEXT_ONLY')
    output.mkdir(parents=True,exist_ok=True)
    for name,df in dict(education_history=history,coverage=coverage,
                        backtest=detail,metrics=scores,education_forecast=forecast,
                        economic_context=econ,field_outlook=summary).items():
        df.to_csv(output/(name+'.csv'),index=False,encoding='utf-8-sig',float_format='%.8f')
    print(scores.round(2).to_string(index=False))
    print(summary[['field_code','quota_2026','quota_2027','yoy_pct','status']].round(2).to_string(index=False))
    print(output.resolve())
