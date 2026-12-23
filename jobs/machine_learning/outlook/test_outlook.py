"""Contract tests without a live cluster. Run with python -m unittest."""
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import numpy as np
import pandas as pd

from .. import publish
from . import mapping, risk, run


class OutlookTest(unittest.TestCase):
    def test_direction_and_missing_reference(self):
        for values, expected in [([], "NO_REFERENCE"), ([np.nan], "INCOMPLETE"),
                                 ([1,-1], "FLIP"), ([0], "EQUAL"), ([1,0], "TOUCH_ZERO")]:
            self.assertEqual(risk.classify(values), expected)

    def test_economic_base(self):
        def row(year, target, n):
            return dict(industry_id="i", industry="t", year=year, target_year=target,
                        employment_by_industry=100, model="unchanged", forecast_thousands=100,
                        **{k: (100 if k=="unchanged" else n) for k in risk.ECON})
        for sample in [[row(2025,2026,200), row(2025,2027,220)], [row(2026,2027,110)]]:
            pair = risk.pairs(pd.DataFrame(sample))["i"]
            self.assertEqual(pair[3], 0)
            self.assertAlmostEqual(pair[4]["rf_full"], 10)

            sectors = risk.industry_view(pd.DataFrame(sample), risk.pairs(pd.DataFrame(sample)))
            self.assertEqual(len(sectors), 1)
            self.assertEqual(sectors.iloc[0].base_2026, "Quan sát" if len(sample)==1 else "Dự báo")
            self.assertAlmostEqual(sectors.iloc[0].rf_scenario_yoy_pct, 10)

    def test_fields_without_job_coverage(self):
        fields = list(mapping.FIELDS)
        self.assertEqual(len(fields), 9)
        self.assertEqual(set(mapping.config("scope")), set(fields))
        frame = pd.DataFrame({"field_code":fields,"year":2026,"direct_quota":100})
        jobs = pd.DataFrame({"field_code":["IT","ECO"],"source_name":["s","s"]})
        gap = mapping.compare(jobs, frame, 2026, 0, fields)
        pooled = gap[gap.source.eq("pooled")]
        self.assertEqual(len(pooled),9)
        self.assertEqual(pooled.jobs.isna().sum(),7)
        self.assertTrue(pooled.loc[pooled.jobs.isna(),"gap_pp"].isna().all())
        self.assertAlmostEqual(pooled.jobs_pct.sum(),100)

    def test_complete_watch_without_any_posts(self):
        fields = list(mapping.FIELDS)
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            links = root/"links.json"
            links.write_text('[{"field_code":"IT","industry_id":"i","industry":"tech"}]')
            def save(name, data):
                pd.DataFrame(data).to_csv(root/(name+".csv"), index=False)
            save("education_forecast", dict(field_code=fields, field_name=fields, model="ridge",
                 quota_2026=100, quota_2027=102, ridge=102, drift_3y=103, random_forest=101))
            save("backtest", dict(field_code=fields, target_year=2026, actual=100, ridge=98))
            save("ml_employment_forecast", [dict(industry_id=k, industry=n, year=2026,
                 target_year=2027, model="unchanged", employment_by_industry=100,
                 forecast_thousands=100, **{m:100 for m in risk.ECON})
                 for k,n in [("i","tech"),("j","other")]])
            save("ml_training_gap", dict(field_code=fields, quota=100, jobs=np.nan, job_year=2026,
                 lag_years=0, source="pooled", in_scope=False))
            save("category_audit", dict(field_code=[], source_name=[], jobs=[], rule=[]))
            save("common_fields_check",dict(source=["pooled"], field_code=["IT"],in_scope=False,gap_pp=np.nan))
            save("matched_months",dict(source=[], field_code=[], month=[], gap_pp=[]))
            with patch("jobs.machine_learning.outlook.report.render"):
                risk.analyze(root,root,root,links,root)
            watch = pd.read_parquet(root/"gold_field_watch.parquet")
            self.assertEqual(len(watch), 9)
            self.assertTrue(watch.sample_jobs_2026.isna().all())
            self.assertEqual(watch.status.eq("NO_REFERENCE").sum(),8)
            self.assertEqual(watch.scenario_count.sum(),18)
            self.assertEqual(len(pd.read_parquet(root/"gold_industry_outlook.parquet")),2)

    def test_silver_dates_and_conflict(self):
        jobs = pd.DataFrame(dict(source_name=["careerviet"]*3,job_id=["01","01","02"],
            job_title=["Cũ","Trưởng phòng Kinh doanh","Mới"],category_name=["Xây dựng"]*3,
            posted_date=[pd.Timestamp("2026-11-01").date()]*3,
            crawled_at=pd.to_datetime(["2026-11-01","2026-11-02",None])))
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp)/"jobs.parquet"
            jobs.to_parquet(path,index=False)
            result = mapping.load_jobs([path]).set_index("job_id")
        self.assertEqual(len(result),2)
        self.assertEqual(result.loc["01","rule"],"CONFLICT")
        self.assertTrue(result.loc["02","bad_date"])

    def test_completion_marker_last(self):
        statements = []
        frames = {"gold_field_watch":pd.DataFrame({"field_code":["IT"],"selected_min_pp":[None]})}
        with patch.object(publish,"query",side_effect=lambda conn,sql: statements.append(sql)):
            run.publish_run(None,frames,"test","v1","2026-12-23")
        self.assertIn('INSERT INTO delta.ml."outlook_runs"',statements[-1])
        self.assertTrue(any('"selected_min_pp" DOUBLE' in s for s in statements))
        statements.clear()

        def fail(conn,sql):
            statements.append(sql)
            if sql.startswith("INSERT"):
                raise RuntimeError("interrupted")

        with patch.object(publish,"query",side_effect=fail), self.assertRaises(RuntimeError):
            run.publish_run(None,frames,"test","v1","2026-12-23")
        self.assertFalse(any("outlook_runs" in s for s in statements))


if __name__=="__main__":
    unittest.main()
