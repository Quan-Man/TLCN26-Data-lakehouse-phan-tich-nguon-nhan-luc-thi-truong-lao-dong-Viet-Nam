WITH latest AS (
    SELECT run_id FROM delta.ml.outlook_runs
    WHERE status = 'completed' AND analysis_mode = 'exploratory_2027_v3'
    ORDER BY completed_at DESC, run_id DESC LIMIT 1
)
SELECT w.*, abs(w.quota_change) AS change_magnitude
FROM delta.ml.gold_field_watch w JOIN latest USING (run_id);
WITH latest AS (
    SELECT run_id FROM delta.ml.outlook_runs
    WHERE status = 'completed' AND analysis_mode = 'exploratory_2027_v3'
    ORDER BY completed_at DESC, run_id DESC LIMIT 1
)
SELECT s.* FROM delta.ml.gold_sector_scenarios s JOIN latest USING (run_id);
WITH latest AS (
    SELECT run_id FROM delta.ml.outlook_runs
    WHERE status = 'completed' AND analysis_mode = 'exploratory_2027_v3'
    ORDER BY completed_at DESC, run_id DESC LIMIT 1
)
SELECT m.* FROM delta.ml.gold_job_months m JOIN latest USING (run_id);
WITH latest AS (
    SELECT run_id FROM delta.ml.outlook_runs
    WHERE status = 'completed' AND analysis_mode = 'exploratory_2027_v3'
    ORDER BY completed_at DESC, run_id DESC LIMIT 1
)
SELECT j.* FROM delta.ml.gold_job_sources j JOIN latest USING (run_id);
WITH latest AS (
    SELECT run_id FROM delta.ml.outlook_runs
    WHERE status = 'completed' AND analysis_mode = 'exploratory_2027_v3'
    ORDER BY completed_at DESC, run_id DESC LIMIT 1
)
SELECT i.* FROM delta.ml.gold_industry_outlook i JOIN latest USING (run_id)
ORDER BY employment_2027_thousands DESC;
WITH latest AS (
    SELECT run_id FROM delta.ml.outlook_runs
    WHERE status = 'completed' AND analysis_mode = 'exploratory_2027_v3'
    ORDER BY completed_at DESC, run_id DESC LIMIT 1
)
SELECT
    (SELECT count(*) FROM delta.ml.gold_field_watch JOIN latest USING (run_id)) AS fields,
    (SELECT count(*) FROM delta.ml.gold_industry_outlook JOIN latest USING (run_id)) AS industries,
    (SELECT count(*) FROM delta.ml.gold_sector_scenarios JOIN latest USING (run_id)) AS scenarios;
