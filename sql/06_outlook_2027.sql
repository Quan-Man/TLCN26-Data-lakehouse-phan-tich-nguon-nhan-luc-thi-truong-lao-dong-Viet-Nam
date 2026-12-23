-- Trino / Superset. Lưu từng SELECT riêng dưới dạng virtual dataset.
-- Chỉ lấy lần chạy hoàn tất gần nhất. Không cộng các lần huấn luyện.
WITH latest AS (
    SELECT run_id FROM delta.ml.outlook_runs
    WHERE status = 'completed'
    ORDER BY completed_at DESC, run_id DESC LIMIT 1
)
SELECT w.*, abs(w.quota_change) AS change_magnitude
FROM delta.ml.gold_field_watch w JOIN latest USING (run_id);

-- Lọc 1 cặp mô hình trước khi so sánh theo ngành và lĩnh vực.
WITH latest AS (
    SELECT run_id FROM delta.ml.outlook_runs
    WHERE status = 'completed'
    ORDER BY completed_at DESC, run_id DESC LIMIT 1
)
SELECT s.* FROM delta.ml.gold_sector_scenarios s JOIN latest USING (run_id);

-- So sánh theo website trong cùng tháng và lĩnh vực.
WITH latest AS (
    SELECT run_id FROM delta.ml.outlook_runs
    WHERE status = 'completed'
    ORDER BY completed_at DESC, run_id DESC LIMIT 1
)
SELECT m.* FROM delta.ml.gold_job_months m JOIN latest USING (run_id);

-- Độ phủ theo nguồn trong tập lĩnh vực chung.
WITH latest AS (
    SELECT run_id FROM delta.ml.outlook_runs
    WHERE status = 'completed'
    ORDER BY completed_at DESC, run_id DESC LIMIT 1
)
SELECT j.* FROM delta.ml.gold_job_sources j JOIN latest USING (run_id);
