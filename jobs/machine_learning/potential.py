"""Exploratory clustering; not predicted employment or career probabilities."""
import numpy as np
import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score
from .gap import annual

class InsufficientDataError(ValueError):
    pass


def run(prepared, config):
    out, _, year = annual(prepared, config)
    months = prepared['months']
    short = sum(months.year == year - 1) != 12
    if not short:
        prev = (prepared['panel'].query('year == @year - 1').groupby('group_code')
                .posting_count.sum().rename('previous_postings').reset_index())
        out = out.merge(prev, on='group_code', validate='1:1')
    else:
        out['previous_postings'] = np.nan
    out['growth_pct'] = 100 * (out.posting_count / out.previous_postings.replace(0, np.nan) - 1)

    min_postings = int(config.get('potential_min_postings', 10))
    min_salary = int(config.get('potential_min_salary_observations', 5))
    min_salary_cov = float(config.get('min_salary_coverage', .2))
    min_tuition_cov = float(config.get('min_tuition_coverage', .5))
    if min_postings < 1 or min_salary < 1 or not 0 < min_salary_cov <= 1 or not 0 < min_tuition_cov <= 1:
        raise ValueError('Invalid potential coverage/minimum observations')
    out['salary_vnd'] = out.salary_vnd.where(
        (out.salary_coverage >= min_salary_cov) & (out.salary_count.fillna(0) >= min_salary))
    out['tuition'] = out.tuition.where(out.tuition_coverage >= min_tuition_cov)
    out['log_postings'] = np.log1p(out.posting_count)
    out['log_quota'] = np.log1p(out.quota)
    directions = {'log_postings': 1, 'growth_pct': 1, 'salary_vnd': 1}
    if config.get('tuition_unit'):
        directions['tuition'] = -1
    for name, direction in config.get('potential_economy_directions', {}).items():
        if direction not in [-1, 1] or 'eco_' + name not in out:
            raise ValueError('Invalid economy direction ' + name)
        directions['eco_' + name] = direction

    # A 100% salary-coverage ratio from two postings is still weak evidence.
    eligible = out.posting_count.ge(min_postings) & out.quota.notna()
    valid = out.loc[eligible].copy()
    if len(valid) < 4:
        raise InsufficientDataError(f'K-means needs >=4 groups with >= {min_postings} observed postings')

    def usable(col):
        v = valid[col]
        return v.notna().all() and np.isfinite(v.astype(float)).all() and v.nunique() > 1

    # Compare a common feature set for all eligible groups; optional missing
    # features are excluded in BOTH historical modes rather than imputed.
    directions = {k: v for k, v in directions.items()
                  if not (short and k == 'growth_pct') and usable(k)}
    if not directions:
        raise InsufficientDataError('No variable, complete directional features for K-means')
    features = list(directions) + (['log_quota'] if usable('log_quota') else [])
    scaler = StandardScaler()
    x = scaler.fit_transform(valid[features])
    # Try 2 or 3 clusters and require >=2 members per cluster. Do not force
    # three labels onto four or six observations with singleton clusters.
    candidates = []
    for k in range(2, min(3, len(valid) // 2) + 1):
        model = KMeans(n_clusters=k, n_init=20, random_state=42)
        labels = model.fit_predict(x)
        sizes = np.bincount(labels, minlength=k)
        if len(set(labels)) == k and sizes.min() >= 2:
            candidates.append((float(silhouette_score(x, labels)), model, labels))
    if not candidates:
        raise InsufficientDataError('No K-means solution with at least two groups per cluster')
    silhouette, model, labels = max(candidates, key=lambda item: item[0])
    # Rank by declared directional score; quota affects clustering, not rank.
    sign = np.array([directions.get(f, 0) for f in features])
    score = x @ sign / np.count_nonzero(sign)
    order = sorted(set(labels), key=lambda k: float(score[labels == k].mean()))
    names = dict(zip(order, ['monitor', 'high'] if len(order) == 2 else ['monitor', 'medium', 'high']))
    out['cluster_id'] = pd.Series(pd.NA, index=out.index, dtype='Int64')
    out['potential_group'] = 'insufficient_data'
    out['potential_score'] = np.nan
    out.loc[valid.index, 'cluster_id'] = labels
    out.loc[valid.index, 'potential_group'] = [names[k] for k in labels]
    out.loc[valid.index, 'potential_score'] = score
    # Individual rank and cluster-level label answer different questions.
    out['cluster_mean_score'] = out.groupby('cluster_id').potential_score.transform('mean')
    out['potential_rank'] = out.potential_score.rank(method='dense', ascending=False)
    out['analysis_mode'] = 'exploratory_single_year' if short else 'exploratory_multi_year'
    out['limitation'] = ('Relative clusters of observed postings only; not employment probabilities. '
                         'Small group sample; missing features excluded; silhouette measures internal separation only. '
                         'Cluster labels use cluster means, while potential_rank ranks individual scores.')
    out['comparison_year'] = year
    out['silhouette'] = silhouette
    out['n_clusters'] = len(order)
    out['eligible_group_count'] = len(valid)
    out['features_used'] = ','.join(features)
    return out.drop(columns=['eligible', 'log_postings', 'log_quota']), dict(
        model=model, scaler=scaler, features=features, directions=directions, cluster_labels=names)
