"""Đối chiếu cơ cấu lĩnh vực tuyển sinh và tin đăng. Economic chỉ là nguồn tham chiếu."""

import json
import re
import unicodedata
from pathlib import Path
import pandas as pd
import numpy as np

ROOT = Path(__file__).resolve().parent

KEY = ["source_name", "job_id"]
UNRESOLVED = "REVIEW"


def config(name):
    return json.loads((ROOT / "configs" / (name + ".json")).read_text(encoding="utf-8-sig"))


FIELDS = config("fields")


def clean(x):
    return " ".join(unicodedata.normalize("NFC", str(x)).lower().split())


def lookup(name, keys):
    out = {}
    for row in config(name):
        k = tuple(clean(row[c]) for c in keys)
        f = row["field_code"]
        if k in out or (f is not None and f not in FIELDS):
            raise ValueError(f"Trùng khóa hoặc sai mã trong {name}: {k} {f}")
        out[k] = row
    return out


def load_jobs(paths):
    cols = KEY + ["job_title", "category_name", "posted_date", "crawled_at"]
    d = pd.concat([pd.read_parquet(p, columns=cols) for p in paths], ignore_index=True)
    for c in KEY:
        d[c] = d[c].astype("string").str.strip()
        if d[c].isna().any() or d[c].eq("").any():
            raise ValueError("Thiếu khóa tin tuyển dụng")
    d["source_name"] = d.source_name.map(clean)
    d["crawled_at"] = pd.to_datetime(d.crawled_at, utc=True, errors="raise", format="mixed")
    if d.crawled_at.isna().all():
        print("Không có thời điểm crawl hợp lệ, chưa thể đối chiếu Jobs.")
    d = d.sort_values("crawled_at", kind="stable", na_position="first").drop_duplicates(KEY, keep="last").copy()
    raw = d.posted_date.astype("string").str.strip()
    a = raw.str.extract(r"^(\d{1,2}[-/]\d{1,2}[-/]\d{4})", expand=False)
    b = raw.str.extract(r"^(\d{4}-\d{2}-\d{2})", expand=False)
    parsed = pd.to_datetime(a.str.replace("/", "-", regex=False), format="%d-%m-%Y", errors="coerce")
    d["posted"] = parsed.fillna(pd.to_datetime(b, format="%Y-%m-%d", errors="coerce"))
    d["bad_date"] = d.crawled_at.isna() | d.posted.isna() | d.posted.gt(d.crawled_at.dt.tz_convert("Asia/Ho_Chi_Minh").dt.tz_localize(None))
    rules = lookup("job_categories", ["source_name", "category_name"])
    custom = lookup("job_overrides", KEY)
    terms = {f: re.compile(r"(?<!\w)(?:" + "|".join(re.escape(clean(t)) for t in words) + r")(?!\w)")
             for f, words in config("title_terms").items() if words}
    if not set(terms) <= set(FIELDS):
        raise ValueError("Sai mã lĩnh vực trong title_terms")
    def assign(r):
        key = (r.source_name, clean(r.job_id))
        cat = rules.get((r.source_name, clean(r.category_name)), {}).get("field_code")
        title = clean(r.job_title)
        hits = {f: m.group() for f, pattern in terms.items() if (m := pattern.search(title))}
        if key in custom:
            f, rule = custom[key]["field_code"], "MANUAL"
        elif len(hits)>1 or (cat and hits and cat not in hits):
            f, rule = None, "CONFLICT"
        elif cat:
            f, rule = cat, "CATEGORY_TITLE" if hits else "CATEGORY"
        elif hits:
            f, rule = next(iter(hits)), "TITLE_ONLY"
        else:
            f, rule = None, UNRESOLVED
        return cat, "|".join(f"{k}={v}" for k,v in hits.items()), f, rule
    d[["category_field","evidence","field_code","rule"]] = pd.DataFrame(
        [assign(r) for r in d.itertuples()], index=d.index, columns=range(4))
    return d


def load_education(path):
    d = pd.read_csv(path, dtype={"admission_fact_key":"string","quota_group_id":"string"})
    if d.admission_fact_key.isna().any() or d.admission_fact_key.duplicated().any():
        raise ValueError("Kiểm tra khóa tuyển sinh")
    rules = lookup("education_fields", ["group_code","major_name"])
    pairs = [rules.get((clean(g),clean(n)),{}) for g,n in zip(d.group_code,d.major_name)]
    d["field_code"] = [r.get("field_code") for r in pairs]
    d["rule"] = [r.get("rule","NEW") for r in pairs]
    valid = d.quota_group_id.fillna("").str.strip().eq("") & d.quota.ge(0) & np.isfinite(d.quota)
    d["direct_quota"] = d.quota.where(valid)
    return d


def compare(jobs, edu, year, lag, scope):
    """Tính lại cả hai mẫu số sau khi chọn cùng tập lĩnh vực."""
    q = edu[edu.year.eq(year-lag)]
    quota = q.groupby("field_code").direct_quota.sum(min_count=1)
    result = []
    for src,j in [("pooled",jobs),*jobs.groupby("source_name")]:
        counts = j.groupby("field_code").size()
        t = pd.DataFrame({"field_name":FIELDS})
        t.index.name = "field_code"
        t["quota"] = quota
        t["jobs"] = counts
        t["source"] = src
        t["job_year"] = year
        t["admission_year"] = year-lag
        t["lag_years"] = lag
        t["in_scope"] = t.index.isin(scope) & t.quota.gt(0) & t.jobs.gt(0)
        use = t.in_scope
        t["n_fields"] = int(use.sum())
        t["quota_denominator"] = t.loc[use,"quota"].sum()
        t["jobs_denominator"] = t.loc[use,"jobs"].sum()
        for c in ["quota","jobs"]:
            t[c+"_pct"] = np.nan
            if use.sum()>=2:
                t.loc[use,c+"_pct"] = 100*t.loc[use,c]/t.loc[use,c].sum()
        t["gap_pp"] = t.quota_pct-t.jobs_pct
        if use.sum()>=2 and abs(t.gap_pp.sum())>1e-7:
            raise ValueError("Tổng gap sai")
        result.append(t.reset_index())
    return pd.concat(result, ignore_index=True)


def run(jobs,education,output,year=2026):
    output.mkdir(parents=True,exist_ok=True)
    def save(d,name):
        d.to_csv(output/(name+".csv"), index=False, encoding="utf-8-sig",float_format="%.8f")
    d=load_jobs(jobs)
    edu=load_education(education)
    d["in_period"]=d.posted.dt.year.eq(year) & ~d.bad_date
    j=d[d.in_period].copy()
    if year not in set(edu.year):
        raise ValueError("Thiếu Education cho năm đã chọn")
    save(d[KEY+["category_name","posted","bad_date","in_period","category_field","field_code","rule","evidence"]],"job_mapping")
    review=d[d.field_code.isna()].copy()
    review["job_title"]=review.job_title.astype("string").str.replace(r"^([\s]*[=+@-])",r"'\1",regex=True)
    save(review[KEY+["category_name","job_title","in_period","category_field","rule","evidence"]],"review_jobs")
    save(edu[["admission_fact_key","year","group_code","major_name","field_code","rule","quota","direct_quota"]],"education_mapping")
    save(edu[edu.field_code.isna() | edu.rule.ne("SOURCE") | edu.direct_quota.isna()].groupby(
        ["group_code","major_name","field_code","rule"],dropna=False).agg(
        n_rows=("year","size"),missing_or_shared=("direct_quota",lambda s:s.isna().sum())).reset_index(),"review_education")
    audit=[]
    for src,g in d.groupby("source_name"):
        a=g[g.in_period]
        audit.append(dict(source=src,total=len(g),invalid_date=int(g.bad_date.sum()),other_year=int((~g.bad_date & ~g.in_period).sum()),
                         in_year=len(a),mapped=int(a.field_code.count()),review=int(a.field_code.isna().sum()),
                         first_date=a.posted.min(),last_date=a.posted.max()))
    save(pd.DataFrame(audit, columns=["source","total","invalid_date","other_year","in_year",
                                    "mapped","review","first_date","last_date"]),"jobs_coverage")
    save(edu.groupby("year").agg(records=("year","size"),universities=("university_key","nunique"),
        direct_rows=("direct_quota","count"),direct_quota=("direct_quota","sum"),
        mapped_direct_quota=("direct_quota",lambda s:s[edu.loc[s.index,"field_code"].notna()].sum())).reset_index(),"education_coverage")
    save(j.groupby(["source_name","category_name","rule","field_code"],dropna=False).size().reset_index(name="jobs"),"category_audit")
    scope=config("scope")
    if set(scope)!=set(FIELDS):
        raise ValueError("Kiểm tra scope.json")
    tables=[compare(j,edu,year,lag,scope) for lag in [0,4] if year-lag in set(edu.year)]
    gap=pd.concat(tables,ignore_index=True)
    save(gap,"ml_training_gap")
    # Kịch bản đồng nhất mẫu số cho từng nguồn.
    common=set(scope)
    for src,g in j.groupby("source_name"):
        common &= set(g.field_code.dropna())
    save(compare(j,edu,year,0,common),"common_fields_check")
    # Đối chứng cùng tháng và cùng nhóm có danh mục trực tiếp ở mọi nguồn.
    direct=set(scope)
    for src,part in j.groupby("source_name"):
        direct &= set(part.category_field.dropna())
    month_check=[]
    for month,part in j.groupby(j.posted.dt.to_period("M")):
        if part.source_name.nunique()!=j.source_name.nunique() or j.source_name.nunique()<2:
            continue
        matched=part[part.rule.isin(["CATEGORY","CATEGORY_TITLE","MANUAL"])]
        shared=direct.copy()
        for src in j.source_name.unique():
            shared &= set(matched.loc[matched.source_name.eq(src),"field_code"].dropna())
        if len(shared)<2:
            continue
        t=compare(matched,edu,year,0,shared)
        t=t[t.gap_pp.notna()].copy()
        t["month"]=str(month)
        month_check.append(t)
    check=(pd.concat(month_check) if month_check else gap.iloc[0:0].assign(month=""))
    save(check,"matched_months")
