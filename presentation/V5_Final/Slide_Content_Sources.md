# Nguồn và đối soát · 25 slide V5

Ngày đối soát tại dự án là 23/12/2026. **BC** là [báo cáo hoàn thiện](../../Bao_Cao_Do_An_Hoan_Thien.docx). **V7.2** là [Dashboard xuất từ Superset](../../Labor_Market_Dashboard_V7.2.zip). Mã NN theo slice_name trong dashboard_export_v7_2/charts/v72_NN.yaml. SQL của tập ảo nằm trong datasets/Trino. Đây là số thứ tự hiển thị, không dùng ID nội bộ khi nhập lại Dashboard.

Tham khảo [phân tích đã kiểm tra](../../dashboard_analysis_verified.md), [nội dung mục 4.2](../../dashboard_report_content.md), [giới hạn](../../reports/dashboard_data_limitations.md), [đánh giá dự báo](../../reports/dashboard_forecast_review.md) và số liệu tổng hợp đọc trực tiếp từ Trino. Các truy vấn kiểm tra được thực hiện ở những thời điểm riêng, không phải một giao dịch xuyên tất cả bảng. Ảnh và dữ liệu trong bản trình chiếu là bản ghi tại lúc đối chiếu, không tự cập nhật.

## Các điểm khác phiên bản

- BC Hình 4.17–4.18 ghi 138.518 liên kết, 3.717 mã và 5.362 tin có giao tiếp. Bảng Gold được truy vấn lại cho **137.143 liên kết, 3.841 mã và 7.426 tin có giao tiếp**. Vẫn có 17.204 tin liên kết kỹ năng. V5 dùng kết quả mới. Chưa đủ bằng chứng để quy toàn bộ thay đổi cho một bước xử lý cụ thể.
- BC và dashboard.docx minh họa số biểu đồ cũ, còn V7.2 có 32 cấu hình kể cả KPI. Đã xác minh phiên bản bằng slug labor-market-v7-2 và UUID của gói. Ảnh thật ở slide 18 được chụp từ bản nhập riêng. Không ghi vào cơ sở dữ liệu Superset chính. Xem Missing_Assets.md.
- Superset_Outlook_2027.zip và Superset_Outlook_2027_v2.zip thuộc hướng khác. jobs/machine_learning/outlook/README.md và dags/06_outlook_2027.py cho thấy đây là quy trình độc lập. Không trộn dự báo số người có việc làm và chỉ tiêu 2027 vào dự báo số tin theo tháng của V7.2.
- BC ghi nhận 7 dịch vụ lúc nghiệm thu. docker compose ps cho thấy 8 dịch vụ chạy tại lần kiểm tra gồm PostgreSQL, MinIO, Hive Metastore, Airflow webserver, scheduler, Trino, Superset và Streamlit. Spark nằm trong môi trường Airflow. Không đưa Streamlit vào luồng Dashboard Superset.
- configs/tables.yml liệt kê một số tên fact kinh tế khác với bảng do jobs/gold/build_economy_gold.py ghi và SQL của V7.2 đọc. V5 dùng fact_economic_statistics thực tế. Ngoài mô hình BC còn có delta.jobs.bridge_job_occupation nối dim_occupation bằng occupation_id. Không giới hạn mô hình hiện tại ở một bảng nối. Không thay thế quy tắc ngành đào tạo bằng nhãn nghề thử nghiệm.
- Bản mẫu [Presentation.pptx](../../Presentation.pptx) chỉ định hướng nhịp trình bày. Nội dung chuyên môn, bằng chứng và số liệu theo dự án này.

## Đối chiếu từng trang

| Slide | Nguồn và cách hiểu |
|---|---|
| 01 | BC trang bìa. Trần Thảo Tiến 23133076, Nguyễn Thị Ngọc Trinh 23133079, Quan Gia Mẫn 23133042. ThS. Trần Trọng Bình. Hình isometric tự dựng, không phải số liệu. |
| 02 | Mục lục biên tập thành sáu phần từ cấu trúc nghiên cứu trong BC và yêu cầu bảo vệ. |
| 03 | BC mở đầu, Chương 3 và diễn giải sau Hình 4.15. Khác kỳ, đơn vị, hình thức dữ liệu. |
| 04 | BC mục tiêu và phạm vi, kết luận và Bảng 4.1. Mẫu hai cổng tin, 21 trường. |
| 05 | BC Chương 1, phần Data Warehouse, Data Lake và Lakehouse. Sơ đồ so sánh khái niệm. |
| 06 | BC Hình 1.4, 2.3, 3.3.1.2. jobs/silver/clean_jobs.py, v7_jobs.yaml. Trung điểm theo tin, trung vị khi truy vấn. |
| 07 | docker-compose.yml, docker/superset/Dockerfile, jobs/common/spark_session.py, jobs/common/delta_registration.py và dags. Vai trò vận hành theo BC 4.1. |
| 08 | BC Hình 1.6, Bảng 3.19, 3.32, 3.33. Ví dụ rút gọn theo từ để giải thích BIO. Tokenizer thực tế có thể tách thành từ con. |
| 09 | BC Hình 2.1. dags/01_bronze_ingestion.py, 02_silver_transformation.py, 03_gold_analytics.py. Đường dữ liệu và tra siêu dữ liệu khác nhau. |
| 10 | BC Bảng 3.1, 3.9, 3.13, 4.1, sau Hình 4.16. Trino đếm mã tin, trường và chỉ tiêu thống kê phân biệt. 957 tin đăng 2025 đều từ Timviec365, thu thập muộn năm 2026. |
| 11 | BC Hình 3.2, word/media/image15.png. jobs/crawlers/bronze_sink.py, jobs/bronze/sync_job_tracker.py và jobs/common/job_snapshot_state.py. Theo dõi tệp mới riêng với hợp nhất snapshot. |
| 12 | BC 3.3.1 và Hình 4.11. jobs/silver/clean_jobs.py, clean_economic.py, clean_admissions.py, jobs/gold/build_education_gold.py. 805 dòng thống kê thành 8.976 quan sát. Năm 2026 có 12 dòng chung 150 chỉ tiêu. Chỉ dòng đại diện đóng góp tại Gold. |
| 13 | jobs/nlp/train_ner.py, ner.py, jobs/silver/clean_jobs.py. Cửa sổ tối đa 512 token, chồng 64. Mặc định lọc NER 0,75, so tên bằng sentence-transformers/paraphrase-multilingual-mpnet-base-v2 với ngưỡng 0,85. Chỉ hai loại thực thể BIO. |
| 14 | BC Hình 2.5–2.8. jobs/gold/build_jobs_gold.py, build_fact_job_skill.py, build_job_bridges.py, build_education_gold.py, build_economy_gold.py. Grain tin là job_id, liên kết là job_fact_key × skill_key, địa điểm là job_fact_key × location_id nối chiều qua location_key. Tuyển sinh dùng admission_id. Thống kê dùng date_key, location_key, industry_key, occupation_key, indicator_key. Sơ đồ rút gọn. |
| 15 | BC Hình 3.12 và 3.15, word/media/image32.png và image35.png. DAG 02, 03 và jobs/gold/run_jobs_gold_checked.py. DAG 03 bật nhánh nghề. Chuỗi kiểm tra con trỏ thuộc một tác vụ Airflow. |
| 16 | BC Bảng 3.9 và 4.1. Lịch sử 17/12 so 30/11/2026. 19.596 − 2.166 = 17.430, thêm 78 = 17.508. data/silver/jobs/latest.json và data/dq_reports/jobs_silver/7c5c5a1c6ed04afab32cd4cff6fb0957.json. Trino kiểm tra 137.143 cặp phân biệt, 0 liên kết thiếu dòng tham chiếu tin, kỹ năng, ngày, địa phương. 1.792 thuộc địa phương chưa xác định, 682 thiếu ngày. |
| 17 | BC Bảng 3.23 và 3.30. TP 664, FP 448, FN 161. Precision = 664/1.112, Recall = 664/825, F1 = 1.328/1.937. Chuyên môn có 462 TP, 376 FP, 129 FN. Kỹ năng mềm 202 TP, 72 FP, 32 FN. Điểm xác thực, không chạy lại huấn luyện. |
| 18 | 01 · Tổng tin tuyển dụng, 02 · Doanh nghiệp tuyển dụng, 03 · Mức lương trung vị (triệu VNĐ), 04 – Số trường khảo sát. v7_jobs.yaml và v72_survey_universities.yaml. 17.508 mã tin, 4.117 mã nhà tuyển dụng, 9.498/17.508 có trung điểm, trung vị xấp xỉ 16,93 triệu đồng, 21 trường. Ảnh source/superset72.png. |
| 19 | 06 · Cơ cấu lao động theo ngành (%). v7_economic.yaml. Lọc VN và employment_share_by_industry, bỏ ALL, UNKNOWN, NOT_APPLICABLE. 43,60 − 15,90 = 27,70 và 25,76 − 23,85 = 1,91 điểm phần trăm. Hai mốc, không nội suy năm giữa. |
| 20 | 14 · Top 10 địa phương tuyển dụng và 25 · Đối chiếu lương đăng tuyển và thu nhập 2025. v7_jobs.yaml và v7_regional.yaml. (5.996 + 4.416) / 17.508 = 59,47%. Năm 2025 có 588/957 tin có lương, còn 474 tin ở 5 địa phương sau ngưỡng 10 và ghép thống kê. Trích 4 nơi theo cỡ mẫu. Phần lời thoại về nghề là truy vấn riêng trên bridge_job_occupation, lọc PROPOSED, nối dim_occupation bằng occupation_id và đếm job_id phân biệt. |
| 21 | 26 · Cơ cấu lượt ghi nhận kỹ năng, 28 · Top 10 kỹ năng theo số tin đề cập. v7_skills.yaml. Tên theo COALESCE(canonical_name,skill_id). Gộp hoa thường cho loại. Chuyên môn 99.004, mềm 38.137, ngoại ngữ 2. Kiểm tra tên sau lower(trim(...)) có bán hàng 3.035 tin và không có bán riêng. Không tự cộng các tên gần nghĩa. |
| 22 | 19 · Xu hướng chỉ tiêu tuyển sinh, 23 · Tỷ trọng tuyển dụng và đào tạo, 24 · Chênh lệch cơ cấu (điểm phần trăm), 31 · Tháng gốc 12/2025 và dự báo quý I/2026. Xem chi tiết dưới bảng. |
| 23 | Truy vấn chỉ đọc trên bảng Gold và KPI 01 trong Superset. Mốc toàn kỳ trước khi lọc. Không giả định dữ liệu không đổi sau khi xây lại pipeline. |
| 24 | BC kết luận, hạn chế và hướng phát triển. dags/00_master_pipeline.py gọi sáu tên đích không khớp tập DAG thành phần trong thư mục. Cần thử toàn chuỗi trước khi nghiệm thu lịch. |
| 25 | Tổng kết đóng góp có thể đối soát, không tuyên bố đã đo hiệu năng khi mở rộng. |

## Slide 22 · Ba bài toán khác đơn vị

1. v7_education.yaml dùng SUM(quota_total_contribution) theo năm. 2019–2026 lần lượt 74.822, 76.744, 82.142, 83.543, 83.564, 91.470, 93.165 và 101.808. Tăng 26.986 / 74.822 ≈ 36,07%. Năm 2026 có 101.658 riêng và 150 chung, còn 4 dòng chưa xác định.
2. jobs/machine_learning/inputs.py phân nhóm tiêu đề tin và chỉ dùng chỉ tiêu trực tiếp. gap.py tính 100 × (442/785 − 31.714/92.925) ≈ 22,18 điểm phần trăm. 240 chỉ tiêu sức khỏe ngoài đối chiếu. Một phần hồ sơ trường cần đối chiếu thông báo gốc theo BC. Lần chạy data/ml_results/f8decafa095a417c94ed72ac31da190f/ml_training_gap.csv.
3. data/ml_results/bda67041274e41fcb9e2475ae058e516/ml_labor_demand_forecast.csv và ml_forecast_metrics.csv. Kỹ thuật và công nghệ có 21 tin gốc, ước tính 22,3333 tin tháng 01/2026 qua trung bình ba tháng. Đây là giá trị dự báo kỳ vọng, không phải số tin quan sát tháng 01. MAE là trung bình trị tuyệt đối sai số, càng thấp càng tốt. Đánh giá chung một tháng, 32 quan sát xác thực và 16 kiểm thử. MAE xác thực trung bình ba tháng 2,865, giữ tháng cuối 3,594, Random Forest 2,880. MAE kiểm thử tương ứng 3,833, 2,375, 2,827. Không gán sai số chung cho riêng ngành kỹ thuật.

## SQL đối chiếu tối thiểu

```sql
SELECT count(DISTINCT job_id), count(DISTINCT company_id),
       count(salary_midpoint_vnd),
       approx_percentile(cast(salary_midpoint_vnd AS double), 0.5) / 1000000
FROM delta.jobs.fact_job_posting;

SELECT coalesce(s.canonical_name, f.skill_id) AS skill_name,
       count(DISTINCT f.job_id) AS postings
FROM delta.jobs.fact_job_skill f
LEFT JOIN delta.jobs.dim_skill s ON s.skill_key = f.skill_key
GROUP BY 1 ORDER BY 2 DESC LIMIT 5;

SELECT upper(s.skill_type), count(*) AS links
FROM delta.jobs.fact_job_skill f
LEFT JOIN delta.jobs.dim_skill s ON s.skill_key = f.skill_key
GROUP BY 1;
```
