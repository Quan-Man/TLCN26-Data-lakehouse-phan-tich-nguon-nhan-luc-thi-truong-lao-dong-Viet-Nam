"""Direct multi-horizon RF with chronological holdout and naive baseline."""
import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error
from .errors import InsufficientDataError


def run(prepared, config):
    panel = prepared['panel'].sort_values(['group_code','month']).copy()
    months = prepared['months']; horizon = int(config.get('forecast_horizon',3))
    if not 1 <= horizon <= 6:
        raise ValueError('forecast_horizon must be between 1 and 6')
    minimum = max(18, 12 + 2*horizon)
    short = len(months) < minimum
    if short and len(months) < max(8, 5+horizon):
        raise InsufficientDataError(f'Exploratory forecast needs at least {max(8, 5+horizon)} months; got {len(months)}')
    p = panel.groupby('group_code').posting_count
    panel['lag1']=p.shift(1); panel['lag2']=p.shift(2); panel['rolling3']=p.transform(lambda s:s.rolling(3).mean())
    panel['month_number']=panel.month.dt.month; panel['month_sin']=np.sin(2*np.pi*panel.month_number/12); panel['month_cos']=np.cos(2*np.pi*panel.month_number/12)
    # Conservative two-year lag; publication dates not known. No future quota/economy inputs.
    lag = panel.assign(feature_year=panel.year-2)
    edu = prepared['annual_education'][['group_code','year','quota','quota_coverage','school_count']].rename(columns={'year':'feature_year'})
    lag = lag.merge(edu,on=['group_code','feature_year'],how='left',validate='m:1')
    lag['quota']=lag.quota.where(lag.quota_coverage>=float(config.get('min_quota_coverage',.7)))
    eco = prepared['economy'].rename(columns={'year':'feature_year'})
    if len(eco): lag=lag.merge(eco,on=['group_code','feature_year'],how='left',validate='m:1')
    features=['posting_count','lag1','lag2','rolling3','month_sin','month_cos','quota','school_count']+[c for c in lag if c.startswith('eco_')]
    scores=[]; predictions=[]; estimators={}
    cutoff=months[-max(4,horizon+2)]
    for h in range(1,horizon+1):
        d=lag.copy(); d['target']=d.groupby('group_code').posting_count.shift(-h); d['target_month']=d.month+h
        valid=d.dropna(subset=['lag2','target']).copy()
        # Fixed historical holdout, with training targets strictly before first
        # validation origin. Short history uses a smaller but still temporal holdout.
        if short:
            cutoff=months[-(h+2)]
        train=valid[valid.target_month<cutoff]
        test=valid[valid.month>=cutoff]
        if len(train)<12 or not len(test):
            if not short: raise InsufficientDataError(f'Insufficient chronological train/test data at horizon {h}')
            # Baseline can be assessed at historical origins without fitting RF.
            test=valid[valid.month>=cutoff]
        if test.empty: raise InsufficientDataError(f'No historical holdout at horizon {h}')
        used=[f for f in features if train[f].notna().any()]
        base=test.posting_count.to_numpy(); moving=test.rolling3.to_numpy()
        naive=float(mean_absolute_error(test.target,base)); moving_mae=float(mean_absolute_error(test.target,moving))
        mae=rmse=np.nan; model=None
        x=['group_code']+used
        if len(train)>=12 and used:
            prep=ColumnTransformer([('group',OneHotEncoder(handle_unknown='ignore'),['group_code']),('num',SimpleImputer(strategy='median',add_indicator=True),used)])
            model=Pipeline([('prep',prep),('rf',RandomForestRegressor(n_estimators=200,min_samples_leaf=2,random_state=42,n_jobs=1))])
            model.fit(train[x],train.target)
            pred=np.maximum(0,model.predict(test[x]))
            mae=float(mean_absolute_error(test.target,pred)); rmse=float(np.sqrt(mean_squared_error(test.target,pred)))
        candidates={'naive_last_observation':naive}
        if short: candidates['moving_average_3']=moving_mae
        if model is not None: candidates['random_forest']=mae
        selected=min(candidates,key=candidates.get)
        scores.append(dict(horizon=h,train_rows=len(train),test_rows=len(test),test_start=str(cutoff),rf_mae=mae,rf_rmse=rmse,naive_mae=naive,moving_average_mae=moving_mae,selected_model=selected,features=','.join(used) if model is not None else ''))
        if model is not None:
            model.fit(valid[x],valid.target); estimators[h]=model
        last=d[d.month==months[-1]].copy()
        if selected=='random_forest': last_pred=np.maximum(0,model.predict(last[x]))
        elif selected=='moving_average_3': last_pred=last.rolling3.to_numpy()
        else: last_pred=last.posting_count.to_numpy()
        for row,y in zip(last.itertuples(),last_pred):
            previous=float(row.posting_count)
            predictions.append(dict(group_code=row.group_code,origin_month=str(row.month),forecast_month=str(row.month+h),horizon=h,forecast_postings=float(y),last_month_postings=previous,growth_pct=(100*(y/previous-1) if previous>0 else None),selected_model=selected,validation_mae=candidates[selected],lagged_quota=row.quota,lagged_quota_year=row.feature_year))
    result=pd.DataFrame(predictions)
    names=prepared['annual_education'].sort_values('year').drop_duplicates('group_code',keep='last')[['group_code','group_name']]
    result=result.merge(names,on='group_code',how='left',validate='m:1')
    result['spearman_forecast_lagged_quota']=result.groupby('horizon')['forecast_postings'].transform(lambda x: x.corr(result.loc[x.index,'lagged_quota'],method='spearman') if x.notna().sum()>=3 and result.loc[x.index,'lagged_quota'].notna().sum()>=3 else np.nan)
    metrics=pd.DataFrame(scores)
    for frame in (result,metrics):
        frame['analysis_mode']='exploratory_short_history' if short else 'standard_history'
        frame['limitation']='Observed postings only; historical crawl coverage not established; not a labor-market forecast. Holdout used for model selection.'
    return result,metrics,estimators
