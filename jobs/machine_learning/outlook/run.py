"""Run the 2027 outlook independently of the three existing ML products."""
import argparse
from datetime import datetime, timezone
import hashlib
from pathlib import Path
import tempfile
from uuid import uuid4

import pandas as pd

from ..inputs import SQL, connect, query
from ..publish import publish
from . import economic, education, mapping, risk

CONFIG = Path(__file__).parent / "configs"


def extract(folder, root):
    # Gold job facts drop category_name. Use the same Silver resolver as the Gold builder.
    from jobs.gold.build_jobs_gold import load_silver_table, shared

    spark = shared.make_spark("outlook-2027", root.startswith(("s3:", "s3a:")))
    try:
        jobs = load_silver_table(spark, root, "job_postings")
        jobs.select("source_name", "job_id", "job_title", "category_name",
                    "posted_date", "crawled_at").toPandas().to_parquet(folder/"jobs.parquet", index=False)
    finally:
        spark.stop()
    conn = connect()
    try:
        for key in ("education", "economy"):
            query(conn, SQL[key]).to_csv(folder/(key+".csv"), index=False)
    finally:
        conn.close()


def config_version():
    h = hashlib.sha256()
    for file in sorted(CONFIG.iterdir()):
        if file.is_file():
            h.update(file.name.encode())
            h.update(file.read_bytes())
    return h.hexdigest()[:16]


def compute(source, out, scratch):
    eco, edu, mapped = out/"economic", out/"education", scratch/"mapping"
    economic.run(source/"economy.csv", eco)
    mapping.run([source/"jobs.parquet"], source/"education.csv", mapped)
    education.run(mapped, source/"education.csv", eco/"ml_employment_forecast.csv", edu)
    risk.analyze(edu, mapped, eco, CONFIG/"economic_references.json", out)
    # Raw titles, row-level mappings and identifiers stay in the temporary directory.
    for name in ("jobs_coverage", "education_coverage", "category_audit"):
        (out/(name+".csv")).write_bytes((mapped/(name+".csv")).read_bytes())


def results(out):
    frames = {name: pd.read_parquet(out/(name+".parquet")) for name in
              ("gold_field_watch", "gold_sector_scenarios", "gold_job_sources", "gold_job_months",
               "gold_industry_outlook")}
    watch = frames["gold_field_watch"]
    grid = frames["gold_sector_scenarios"]
    if watch.empty or watch.field_code.duplicated().any() or not watch.target_year.eq(2027).all():
        raise ValueError("Missing or duplicate field outlook")
    if grid.duplicated(["field_code","industry_id","education_model","economic_model"]).any():
        raise ValueError("Duplicate sector scenario")
    if len(grid)!=watch.scenario_count.sum() or not watch.scenario_count.eq(
            watch.field_code.map(grid.groupby("field_code").size()).fillna(0)).all():
        raise ValueError("Scenario counts do not reconcile")
    for table, file in {
        "outlook_education": "education/education_forecast.csv",
        "outlook_employment": "economic/ml_employment_forecast.csv",
        "outlook_education_metrics": "education/metrics.csv",
        "outlook_employment_metrics": "economic/ml_forecast_metrics.csv",
    }.items():
        frames[table] = pd.read_csv(out/file)
    sectors = frames["gold_industry_outlook"]
    eligible = pd.read_csv(out/"economic/coverage.csv").query("included")
    if set(watch.field_code) != set(education.FIELDS):
        raise ValueError("Missing Education fields")
    if (sectors.industry_id.duplicated().any() or not sectors.target_year.eq(2027).all()
            or set(sectors.industry_id) != set(eligible.industry_id)):
        raise ValueError("Economic coverage does not reconcile")
    print(f"Đủ {len(watch)} lĩnh vực, {len(sectors)} ngành kinh tế, {len(grid)} kịch bản.")
    return frames


def publish_run(conn, frames, run_id, version, stamp):
    # Isolate from ml_runs so legacy dashboard queries cannot pick up a partial or unrelated run.
    tables = {}
    metadata = dict(run_id=run_id, mapping_version=version, created_at=stamp,
                    analysis_mode="exploratory_2027_v3")
    for name, frame in frames.items():
        data = frame.copy()
        # Pin nullable columns to prevent an all-null sample defining a VARCHAR metric.
        for c in data:
            if c.endswith(("_pp","_pct")) or c in (
                    "sectors","sector_count","reference_year","sample_jobs_2026",
                    "job_year","admission_year","lag_years","jobs","quota","n_fields",
                    "quota_denominator","jobs_denominator","target_year","economic_base_year"):
                data[c] = pd.to_numeric(data[c], errors="raise").astype(float)
            if c in ("annual_source_flip","in_scope"):
                data[c] = data[c].astype("boolean")
        tables[name] = data.assign(**metadata)
    tables["outlook_runs"] = pd.DataFrame([dict(**metadata, status="completed",
                                                completed_at=datetime.now(timezone.utc).isoformat())])
    publish(conn,tables)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--inputs",type=Path,help="Offline folder with jobs.parquet, education.csv and economy.csv")
    parser.add_argument("--output",type=Path,default=Path("data/ml/outlook_2027"))
    parser.add_argument("--silver-root",default="s3a://silver/jobs")
    parser.add_argument("--publish",action="store_true")
    args = parser.parse_args()
    if args.inputs and args.publish:
        parser.error("Offline data cannot be published to the shared catalog")
    run_id = uuid4().hex
    stamp = datetime.now(timezone.utc).isoformat()
    version = config_version()
    out = args.output/run_id
    out.mkdir(parents=True,exist_ok=False)
    print("Outlook run:", out.resolve(), flush=True)
    with tempfile.TemporaryDirectory() as tmp:
        scratch = Path(tmp)
        if not args.inputs:
            extract(scratch,args.silver_root)
        compute(args.inputs or scratch,out,scratch)
    frames = results(out)
    if args.publish:
        conn = connect()
        try:
            publish_run(conn,frames,run_id,version,stamp)
        finally:
            conn.close()
    (out/"_SUCCESS").write_text(stamp+" "+version,encoding="utf-8")


if __name__=="__main__":
    main()
