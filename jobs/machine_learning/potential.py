"""Exploratory K-means clusters; ordered by explicit, directional score."""
import numpy as np
import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score
from .gap import annual
from .errors import InsufficientDataError


def run(prepared, config):
    out,_,year=annual(prepared,config)
    months=prepared['months']
    short=sum(months.year==year-1)!=12
    if not short:
        prev=prepared['panel'].query('year == @year - 1').groupby('group_code').posting_count.sum().rename('previous_postings').reset_index()
        out=out.merge(prev,on='group_code',validate='1:1')
    else:
        out['previous_postings']=np.nan
    out['growth_pct']=100*(out.posting_count/out.previous_postings.replace(0,np.nan)-1)
    out['salary_vnd']=out.salary_vnd.where(out.salary_coverage>=float(config.get('min_salary_coverage',.2)))
    out['tuition']=out.tuition.where(out.tuition_coverage>=float(config.get('min_tuition_coverage',.5)))
    out['log_postings']=np.log1p(out.posting_count)
    out['log_quota']=np.log1p(out.quota)
    # Clusters use size/scale in addition to directional potential features.
    # Tuition optional (must share reviewed unit); economy direction explicitly reviewed.
    directions={'log_postings':1,'growth_pct':1,'salary_vnd':1}
    if config.get('tuition_unit'): directions['tuition']=-1
    for name,direction in config.get('potential_economy_directions',{}).items():
        if direction not in [-1,1] or 'eco_'+name not in out: raise ValueError('Invalid economy direction '+name)
        directions['eco_'+name]=direction
    # For one observed year, never manufacture growth or salary. Keep a common
    # feature set across all positive-evidence groups; optional columns are
    # dropped when coverage is insufficient rather than filled with zero.
    if short:
        eligible=out.posting_count.gt(0) & out.quota.notna()
        valid=out.loc[eligible].copy()
        directions={k:v for k,v in directions.items() if k!='growth_pct' and valid[k].notna().all() and np.isfinite(valid[k].astype(float)).all() and valid[k].nunique()>1}
        directions['log_postings']=1
        features=list(directions)+['log_quota']
    else:
        features=list(directions)+['log_quota']
        eligible=out[features].notna().all(axis=1) & np.isfinite(out[features].astype(float)).all(axis=1)
        valid=out.loc[eligible].copy()

    if len(valid)<4: raise InsufficientDataError('K-means needs at least four complete groups (three clusters + silhouette)')
    scaler=StandardScaler(); x=scaler.fit_transform(valid[features]); model=KMeans(n_clusters=3,n_init=20,random_state=42)
    labels=model.fit_predict(x)
    if len(set(labels))!=3: raise InsufficientDataError('Fewer than 3 distinct clusters; insufficient variation')
    # Rank clusters by equal-weight directional z-score, not the arbitrary cluster ID.
    sign=np.array([directions.get(f,0) for f in features]); score=x@sign / np.count_nonzero(sign)
    order=sorted(set(labels),key=lambda k:float(score[labels==k].mean()))
    names={k:n for k,n in zip(order,['monitor','medium','high'])}
    out['cluster_id']=pd.Series(pd.NA,index=out.index,dtype='Int64'); out['potential_group']='insufficient_data'; out['potential_score']=np.nan
    out.loc[valid.index,'cluster_id']=labels; out.loc[valid.index,'potential_group']=[names[k] for k in labels]; out.loc[valid.index,'potential_score']=score
    out['potential_rank']=out.potential_score.rank(method='dense',ascending=False)
    out['analysis_mode']='exploratory_single_year' if short else 'standard_history'
    out['limitation']='Relative clusters of observed postings; not predicted employment probabilities. Missing salary/growth not imputed.'
    out['comparison_year']=year; out['silhouette']=float(silhouette_score(x,labels)); out['features_used']=','.join(features)
    return out.drop(columns=['eligible','log_postings','log_quota']),dict(model=model,scaler=scaler,features=features,directions=directions,cluster_labels=names)
