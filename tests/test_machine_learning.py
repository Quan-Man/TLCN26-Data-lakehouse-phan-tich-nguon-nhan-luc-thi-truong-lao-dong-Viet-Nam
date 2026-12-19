"""Offline regression tests for the ML pipeline. No running Trino needed."""
import unittest
from unittest.mock import patch
import numpy as np
import pandas as pd

from jobs.machine_learning import forecast, gap, potential
from jobs.machine_learning.errors import InsufficientDataError
from jobs.machine_learning.inputs import prepare
from jobs.machine_learning.publish import publish
from jobs.machine_learning.sync_dashboard import view_sql


def make_forecast_input(n=12):
    months = pd.period_range('2023-01', periods=n, freq='M')
    groups = ['A', 'B', 'C', 'D']
    panel = pd.MultiIndex.from_product([groups, months], names=['group_code', 'month']).to_frame(index=False)
    panel['year'] = panel.month.dt.year
    panel['posting_count'] = [float((i % n) * 2 + (i // n) * 10 + 1) for i in range(len(panel))]
    edu = pd.DataFrame([dict(group_code=g, group_name=g, year=y, quota=10,
                             quota_coverage=1., school_count=1)
                        for y in range(2021, 2026) for g in groups])
    return dict(panel=panel, months=months, annual_education=edu,
                economy=pd.DataFrame(columns=['group_code', 'year']))


class ForecastTests(unittest.TestCase):
    def test_selection_and_test_do_not_use_same_targets(self):
        data = make_forecast_input(24)
        pred, metrics, _ = forecast.run(data, {'forecast_horizon': 3})
        for row in metrics.itertuples():
            self.assertLessEqual(pd.Period(row.validation_end, 'M') + row.horizon,
                                 pd.Period(row.test_start, 'M'))
            self.assertEqual(row.test_origins, 2)
            self.assertEqual(row.test_rows, 8)
            self.assertEqual(row.selected_validation_mae, min(v for v in
                [row.validation_rf_mae, row.validation_naive_mae, row.validation_moving_average_mae]
                if pd.notna(v)))
        self.assertEqual(len(pred), 12)

    def test_last_target_cannot_change_selection(self):
        data = make_forecast_input(12)
        _, old, _ = forecast.run(data, {'forecast_horizon': 3})
        data['panel'].loc[data['panel'].month == data['months'][-1], 'posting_count'] = 999
        _, new, _ = forecast.run(data, {'forecast_horizon': 3})
        pd.testing.assert_series_equal(old.selected_model, new.selected_model)
        pd.testing.assert_series_equal(old.selected_validation_mae, new.selected_validation_mae)
        self.assertFalse(old.selected_test_mae.equals(new.selected_test_mae))

    def test_short_history_does_not_fit_rf_on_too_few_origins(self):
        _, metrics, models = forecast.run(make_forecast_input(), {'forecast_horizon': 3})
        self.assertTrue(pd.isna(metrics.loc[metrics.horizon == 3, 'rf_mae']).all())
        self.assertNotIn(3, models)
        self.assertTrue(metrics.selected_test_mae.notna().all())

    def test_insufficient_history_uses_shared_exception(self):
        with self.assertRaises(InsufficientDataError):
            forecast.run(make_forecast_input(6), {'forecast_horizon': 3})


class ComparisonTests(unittest.TestCase):
    def test_partial_year_is_insufficient(self):
        with self.assertRaises(InsufficientDataError):
            gap.annual(make_forecast_input(6), {})

    def test_small_groups_cannot_be_ranked(self):
        months = pd.period_range('2025-01', periods=12, freq='M')
        annual = pd.DataFrame(dict(group_code=list('ABCDEF'), posting_count=[2,3,30,31,100,101],
                                   quota=[2,3,30,31,100,101], salary_count=[2,3,10,10,20,20],
                                   salary_vnd=[100,100,100,101,500,510], salary_coverage=[1.]*6,
                                   tuition=[np.nan]*6, tuition_coverage=[0.]*6, eligible=[True]*6))
        with patch.object(potential, 'annual', return_value=(annual, None, 2025)):
            out, _ = potential.run({'months': months}, {})
        self.assertEqual(out.loc[:1, 'potential_group'].tolist(), ['insufficient_data']*2)
        self.assertTrue(out.loc[:1, 'potential_rank'].isna().all())
        self.assertTrue(out.n_clusters.eq(2).all())
        self.assertEqual(out.cluster_id.dropna().value_counts().min(), 2)

    def test_missing_skill_flags_are_not_false(self):
        months = pd.period_range('2025-01', periods=12, freq='M')
        annual = pd.DataFrame(dict(group_code=['A'], posting_count=[2], quota=[5], gap_pp=[0.],
                                   eligible=[True]))
        jobs = pd.DataFrame(dict(job_fact_key=['1','2'], group_code=['A','A'], job_title=['Teacher','Teacher']))
        skills = pd.DataFrame(dict(job_fact_key=['1','2'], skill_id=['s','s'], skill_name=['skill','skill'], is_required=['true',None]))
        education = pd.DataFrame(dict(group_code=['A'], year=[2025], major_name=['Education']))
        with patch.object(gap, 'annual', return_value=(annual, jobs, 2025)):
            _, out = gap.run(dict(months=months, education=education, skills=skills), {})
        self.assertEqual(out.requirement_unknown_postings.iloc[0], 1)
        self.assertTrue(out.required_share_is_lower_bound.iloc[0])
        self.assertEqual(out.curriculum_evidence.iloc[0], 'unknown_no_curriculum_data')
        skills['is_required'] = None
        with patch.object(gap, 'annual', return_value=(annual, jobs, 2025)):
            _, out = gap.run(dict(months=months, education=education, skills=skills), {})
        self.assertTrue(pd.isna(out.required_postings.iloc[0]))


class PublishTests(unittest.TestCase):
    def test_schema_migrates_and_completion_marker_is_last(self):
        calls = []
        def fake_query(conn, sql):
            calls.append(sql)
            return pd.DataFrame({'Column': ['run_id']})
        tables = {
            'ml_runs': pd.DataFrame({'run_id':['r'], 'status':['completed']}),
            'ml_forecast_metrics': pd.DataFrame({'run_id':['r'], 'selected_test_mae':[1.2],
                                                'validation_origins':[2]})
        }
        with patch('jobs.machine_learning.publish.query', side_effect=fake_query):
            publish(None, tables)
        self.assertTrue(any('ADD COLUMN IF NOT EXISTS "selected_test_mae" DOUBLE' in s for s in calls))
        self.assertTrue(any('ADD COLUMN IF NOT EXISTS "validation_origins" BIGINT' in s for s in calls))
        self.assertIn('INSERT INTO delta.ml."ml_runs"', calls[-1])

    def test_view_does_not_revive_old_run_after_skip(self):
        sql = view_sql('ml_forecast_metrics', 'forecast')
        self.assertIn("SELECT run_id, status", sql)
        self.assertIn("AND r.status = 'completed'", sql)
        self.assertNotIn("WHERE status = 'completed'", sql)


if __name__ == '__main__':
    unittest.main()
