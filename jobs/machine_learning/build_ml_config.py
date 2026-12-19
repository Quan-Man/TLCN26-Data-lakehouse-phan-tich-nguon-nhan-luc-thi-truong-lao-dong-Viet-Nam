"""Generate a REVIEW candidate using the actual exported CSV files.
Run from repository root. Never asserts crawler coverage or mapping approval.
"""
import argparse
import json
import re
import unicodedata
from pathlib import Path
import pandas as pd


# Names used only to propose mappings, never to certify them.
GROUP_NAMES = {
    '714': ['Khoa học giáo dục và đào tạo giáo viên', 'Khoa học giáo dục', 'Đào tạo giáo viên', 'Giáo dục và đào tạo'],
    '721': ['Nghệ thuật'],
    '722': ['Nhân văn'],
    '731': ['Khoa học xã hội và hành vi', 'Khoa học xã hội'],
    '732': ['Báo chí và thông tin'],
    '734': ['Kinh doanh và quản lý', 'Kinh doanh và quản trị'],
    '738': ['Pháp luật', 'Luật'],
    '742': ['Khoa học sự sống'],
    '744': ['Khoa học tự nhiên'],
    '746': ['Toán và thống kê', 'Toán học và thống kê'],
    '748': ['Máy tính và công nghệ thông tin', 'Máy tính và CNTT', 'Công nghệ thông tin'],
    '751': ['Công nghệ kỹ thuật'],
    '752': ['Kỹ thuật'],
    '754': ['Sản xuất và chế biến'],
    '758': ['Kiến trúc và xây dựng'],
    '762': ['Nông, lâm nghiệp và thủy sản', 'Nông lâm nghiệp và thủy sản'],
    '764': ['Thú y'],
    '772': ['Sức khỏe', 'Sức khoẻ'],
    '776': ['Dịch vụ xã hội'],
    '781': ['Du lịch, khách sạn, thể thao và dịch vụ cá nhân', 'Du lịch khách sạn', 'Du lịch và khách sạn'],
    '784': ['Dịch vụ vận tải', 'Vận tải'],
    '785': ['Môi trường và bảo vệ môi trường', 'Môi trường'],
}

def normalized_name(value):
    if pd.isna(value): return ''
    text = unicodedata.normalize('NFKD', str(value).casefold()).replace('đ', 'd')
    text = ''.join(c for c in text if not unicodedata.combining(c))
    text = re.sub(r'[^a-z0-9]+', ' ', text).strip()
    return re.sub(r'^nhom nganh ', '', text)

def resolve_patterns(edu, rules):
    aliases = {normalized_name(n): code for code, names in GROUP_NAMES.items() for n in names}
    result, rows = {}, []
    for raw, group in edu.dropna(subset=['group_code']).groupby('group_code', sort=True):
        names = sorted(set(group.group_name.dropna().astype(str)))
        name_hits = {aliases[normalized_name(n)] for n in names if normalized_name(n) in aliases}
        code = str(raw).strip()
        numeric = re.fullmatch(r'(?:0*)([0-9]{2,3})(?:\.0+)?', code)
        canonical = numeric.group(1) if numeric else None
        if canonical and len(canonical)==2: canonical = '7'+canonical
        if canonical not in rules: canonical = None
        exact = raw if raw in rules else None
        chosen, status = None, 'unmatched'
        if len(name_hits)>1 or (canonical and name_hits and canonical not in name_hits):
            status = 'conflict_review'
        elif exact:
            chosen, status = exact, 'exact_code'
        elif len(name_hits)==1 and next(iter(name_hits)) in rules:
            chosen, status = next(iter(name_hits)), 'name_candidate'
        elif canonical:
            chosen, status = canonical, 'code_format_candidate'
        if chosen is not None:
            result[raw] = rules[chosen]
        rows.append(dict(group_code=raw,group_names=' | '.join(names),candidate_code=chosen,mapping_status=status,admission_rows=len(group)))
    # Multiple real codes matching the same candidate create ambiguous job matches.
    report = pd.DataFrame(rows, columns=['group_code','group_names','candidate_code','mapping_status','admission_rows'])
    dup = report.candidate_code.notna() & report.candidate_code.duplicated(keep=False)
    for raw in report.loc[dup,'group_code']:
        result.pop(raw,None)
    report.loc[dup,'mapping_status']='duplicate_candidate_review'
    return result, report

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--inputs', default='data/ml_inputs')
    p.add_argument('--rules', default='configs/ml/config.candidate.json')
    p.add_argument('--output', default='configs/ml/config.json')
    p.add_argument('--review-dir', default='data/ml_config_review')
    p.add_argument('--year', type=int, help='Candidate comparison year; does not certify coverage')
    p.add_argument('--approve', action='store_true', help='Use ONLY after reviewing mapping and verified crawler coverage for all 12 months')
    p.add_argument('--force', action='store_true')
    a = p.parse_args()
    folder = Path(a.inputs)
    cfg = json.loads(Path(a.rules).read_text(encoding='utf-8'))
    edu = pd.read_csv(folder/'education.csv', dtype=str, keep_default_na=False).replace('', pd.NA)
    jobs = pd.read_csv(folder/'jobs.csv', dtype=str, keep_default_na=False).replace('', pd.NA)
    # Preserve exact codes for prepare(); normalize only for candidate lookup.
    edu['year'] = pd.to_numeric(edu.year, errors='raise').astype(int)
    jobs['month'] = pd.to_datetime(jobs.posted_date, errors='raise').dt.to_period('M')
    jobs = jobs.dropna(subset=['month']).copy()
    if jobs.job_fact_key.isna().any() or jobs.job_fact_key.duplicated().any():
        raise ValueError('Invalid job_fact_key grain')
    if edu.admission_fact_key.isna().any() or edu.admission_fact_key.duplicated().any():
        raise ValueError('Invalid admission_fact_key grain')
    report = Path(a.review_dir); report.mkdir(parents=True,exist_ok=True)
    edu[['group_code','group_name']].drop_duplicates().sort_values('group_code').to_csv(report/'education_groups.csv',index=False)
    cfg['title_patterns'], code_review = resolve_patterns(edu, cfg['title_patterns'])
    code_review.to_csv(report/'group_mapping_review.csv',index=False)
    print(code_review.to_string(index=False), flush=True)
    if not cfg['title_patterns']:
        raise ValueError(f'No candidate group codes match; see {report}/education_groups.csv and group_mapping_review.csv; add actual codes to --rules')
    patterns = {g:[re.compile(x,re.I) for x in pp] for g,pp in cfg['title_patterns'].items()}
    def hits(title):
        return [g for g,ps in patterns.items() if any(p.search(str(title)) for p in ps)]
    matches = jobs.job_title.map(hits)
    jobs['matches'] = matches.map(lambda x:'|'.join(x))
    jobs['group_code'] = matches.map(lambda x:x[0] if len(x)==1 else None)
    jobs['mapping_status'] = matches.map(lambda x:'mapped' if len(x)==1 else 'ambiguous' if x else 'unmatched')
    monthly = jobs.groupby('month').group_code.agg(total_jobs='size',mapped_jobs='count')
    monthly['mapping_coverage'] = monthly.mapped_jobs/monthly.total_jobs
    now = pd.Timestamp.now(tz='Asia/Ho_Chi_Minh').tz_localize(None).to_period('M')
    observed = set(monthly.index)
    candidates = [int(y) for y in sorted(set(edu.year)) if set(pd.period_range(f'{y}-01',f'{y}-12',freq='M')) <= observed and pd.Period(f'{y}-12',freq='M') < now]
    year = a.year if a.year is not None else (max(candidates) if candidates else None)
    edu['direct_quota'] = pd.to_numeric(edu.quota, errors='raise').where(edu.quota_group_id.isna() | edu.quota_group_id.eq(''))
    quota = edu.groupby(['year','group_code']).direct_quota.agg(admission_rows='size',quota_rows='count',quota=lambda x:x.sum(min_count=1)).reset_index()
    quota['quota_coverage'] = quota.quota_rows/quota.admission_rows
    report = Path(a.review_dir); report.mkdir(parents=True,exist_ok=True)
    edu[['group_code','group_name']].drop_duplicates().sort_values('group_code').to_csv(report/'education_groups.csv',index=False)
    monthly.to_csv(report/'monthly_coverage.csv')
    jobs.groupby(['month','job_title','mapping_status','matches'],dropna=False).size().rename('posting_count').reset_index().to_csv(report/'title_review.csv',index=False)
    quota.to_csv(report/'quota_coverage.csv',index=False)
    cfg['mapping_approved'] = False
    cfg['crawl_coverage_verified'] = False
    cfg['comparison_year'] = year
    cfg['complete_months'] = []
    if year in candidates:
        months = pd.period_range(f'{year}-01',f'{year}-12',freq='M')
        cov = monthly.reindex(months)
        q = quota[quota.year.eq(year)].set_index('group_code').reindex(list(patterns))
        print('Candidate year:',year,'(observed months only; not verified complete)')
        print(cov.to_string()); print(q.to_string())
        ok = (cov.mapping_coverage.ge(cfg['min_mapping_coverage']).all() and q.quota.notna().all() and q.quota_coverage.ge(cfg['min_quota_coverage']).all() and q.quota.sum()>0 and not q.quota.lt(0).any())
        if a.approve:
            if not ok: raise ValueError('Coverage gate failed; review reports and improve mappings/data, do not lower thresholds blindly')
            cfg['complete_months'] = [str(m) for m in months]
            cfg['mapping_approved'] = True
            # Approval is an explicit human attestation, not inference from row counts.
            cfg['crawl_coverage_verified'] = True
    elif a.approve:
        raise ValueError('No selected complete past calendar year observed in both Jobs and Education')
    out = Path(a.output)
    if out.exists() and not a.force: raise FileExistsError(f'{out} exists; use --force after backup or use another --output')
    out.parent.mkdir(parents=True,exist_ok=True)
    out.write_text(json.dumps(cfg,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print('Wrote',out,'; review reports:',report)
    if not a.approve: print('NOT APPROVED: review title mapping, data collection completeness, and quota coverage. Re-run with --year YEAR --approve --force only after review.')
    if not candidates: print('No full past calendar year observed. Gap cannot run with current data under the existing model contract.')

if __name__=='__main__':
    main()

