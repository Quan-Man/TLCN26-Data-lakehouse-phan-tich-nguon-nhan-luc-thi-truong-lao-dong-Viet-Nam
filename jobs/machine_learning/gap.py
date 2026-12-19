import numpy as np
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from .errors import InsufficientDataError

def annual(prepared, config):
    panel=prepared['panel']
    months=prepared['months']
    years=[int(y) for y in sorted(set(months.year)) if sum(months.year==y)==12]
    if not years: 
        raise InsufficientDataError('Gap/potential require a complete calendar year')
    e=prepared['annual_education']
    year=int(config.get('comparison_year') or max(years))
    if year not in years: 
        raise InsufficientDataError('Comparison year not fully covered')
    p=panel[panel.year==year].groupby('group_code').posting_count.sum().rename('posting_count').reset_index()
    jobs=prepared['jobs']
    j=jobs[jobs.month.dt.year==year]
    salary=j.groupby('group_code').salary_vnd.agg(salary_vnd='median',salary_count='count').reset_index()
    out=p.merge(e[e.year==year],
                on='group_code',
                how='left',validate='1:1'
                ).merge(salary,on='group_code',how='left',validate='1:1')
    out['salary_coverage']=out.salary_count.fillna(0)/out.posting_count.replace(0,np.nan)
    threshold=float(config.get('min_quota_coverage',.7))
    if not 0 < threshold <= 1:
        raise ValueError('Invalid min_quota_coverage')
    out['eligible']=out.quota.notna() & (out.quota_coverage>=threshold)
    if not out.eligible.all(): 
        raise InsufficientDataError('Missing/low coverage direct quota for mapped groups: '+str(out.loc[~out.eligible,'group_code'].tolist()))
    if out.quota.sum()<=0 or out.posting_count.sum()<=0: 
        raise InsufficientDataError('No denominator for comparison')
    out['demand_share']=out.posting_count/out.posting_count.sum()
    out['training_share']=out.quota/out.quota.sum()
    out['gap_pp']=100*(out.demand_share-out.training_share)
    if len(prepared['economy']): out=out.merge(prepared['economy'][prepared['economy'].year==year].drop(columns='year'),on='group_code',how='left',validate='1:1')
    return out,j,year

def run(prepared, config):
    out,j,year=annual(prepared,config)
    threshold=float(config.get('gap_threshold_pp',3))
    out['gap_label']=np.select([out.gap_pp>threshold,
                                out.gap_pp < -threshold],
                                ['higher_demand_share','higher_training_share'],
                                default='similar_share')
    corr=out[['posting_count','quota']].corr(method='spearman').iloc[0,1] if len(out)>2 else np.nan
    out['spearman_quota_postings']=corr
    out['comparison_year']=year
    out['observed_posting_evidence']=out.posting_count.gt(0)
    out.loc[~out.observed_posting_evidence,'gap_label']='no_observed_postings'
    # Zero observed postings is not evidence of zero market demand.
    out['analysis_mode']='observed_comparison'
    out['limitation']='Shares of mapped observed postings and direct admission quotas only; zero postings may reflect collection coverage, not zero demand.'

    edu=prepared['education']; curricula=config.get('curriculum_text',{})
    # Fit a single TF-IDF vocabulary/IDF across groups (not separately per pair).
    pairs=[]
    for row in out.itertuples():
        group=row.group_code
        study=curricula.get(group) or ' '.join(edu.loc[(edu.group_code==group)&(edu.year==year),'major_name'].dropna().astype(str).unique())
        titles=j.loc[j.group_code==group,'job_title'].dropna().astype(str)
        text=' '.join(titles.unique())
        pairs.append((group, study, text))
    valid_pairs=[pair for pair in pairs if pair[1].strip() and pair[2].strip()]
    values={}
    if valid_pairs:
        corpus=[doc for _, study, text in valid_pairs for doc in (study,text)]
        try:
            matrix=TfidfVectorizer(analyzer='char', ngram_range=(2,4),
                                   max_features=20000, sublinear_tf=True).fit_transform(corpus)
            for i,(group,_,_) in enumerate(valid_pairs):
                left,right=matrix[2*i],matrix[2*i+1]
                if left.nnz and right.nnz:
                    values[group]=float(cosine_similarity(left,right)[0,0])
        except ValueError:
            pass  # Empty vocabulary: similarity is unknown, not zero.
    similarities=[dict(group_code=g,text_similarity=values.get(g),
        similarity_basis='curriculum_vs_titles' if curricula.get(g) else 'major_names_vs_titles_proxy')
        for g,_,_ in pairs]
    out=out.merge(pd.DataFrame(similarities),on='group_code',validate='1:1')
    skills=prepared['skills']
    s=skills.merge(j[['job_fact_key','group_code']],on='job_fact_key',how='inner',validate='m:1')
    flags=s.is_required.astype('string').str.strip().str.lower()
    s=s.copy()
    s['skill_name']=s.skill_name.astype('string')
    s['_required']=flags.isin(['true','1'])
    s['_known']=flags.isin(['true','1','false','0'])
    rows=[]; 
    reviewed={g: {str(skill) for skill in ids} for g,ids in config.get('curriculum_skill_ids',{}).items()}
    for (g,skill_id), part in s.groupby(['group_code','skill_id']):
        total=int(out.loc[out.group_code==g,'posting_count'].iloc[0])
        mentions=part.job_fact_key.nunique()
        known=part.loc[part._known,'job_fact_key'].nunique()
        required=part.loc[part._required,'job_fact_key'].nunique() if known else None
        has_curr=g in reviewed
        rows.append(dict(group_code=g,comparison_year=year,skill_id=skill_id,
            skill_name=' | '.join(sorted(set(part.skill_name.dropna()))),
            mentioned_postings=mentions,
            mentioned_posting_share=mentions/total,
            requirement_known_postings=known,
            requirement_unknown_postings=mentions-known,
            requirement_status_coverage=known/mentions,
            required_share_is_lower_bound=(known<mentions) if known else None,
            required_postings=required,
            required_posting_share=required/total if required is not None else None,
            curriculum_evidence='present' if has_curr and skill_id in reviewed[g] else 'not_listed_in_reviewed_curriculum' if has_curr else 'unknown_no_curriculum_data'))
    skill_columns=['group_code','comparison_year','skill_id','skill_name','mentioned_postings','mentioned_posting_share','requirement_known_postings','requirement_unknown_postings','required_postings','required_posting_share','curriculum_evidence']
    skill_columns += ['requirement_status_coverage','required_share_is_lower_bound']
    result=pd.DataFrame(rows,columns=skill_columns)
    result['analysis_mode']='observed_comparison'
    result['limitation']=('Observed skill mentions; unknown requirement flags are not false. '
        'Required share is a lower bound when flags are missing; no curriculum evidence means '
        'a skill gap cannot be determined.')
    return out.drop(columns='eligible'),result

