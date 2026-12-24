# Ghi chú bàn giao · V4 25 slide

Bản này có thứ tự khác V4 20 slide. Dùng số slide trong tài liệu này khi chỉnh ảnh và tập thuyết trình. Kịch bản nằm trong Speaker Notes và SPEAKER_NOTES_V4_25Slides.md. Các mốc thời gian là dự kiến, chưa đo bằng buổi tập nói.

## Ảnh cần bổ sung nếu muốn trình chiếu giao diện thật

| Vị trí | Bằng chứng hiện có | Ảnh còn thiếu và cách chụp |
|---|---|---|
| 06 · khối navy bên trái | Số dịch vụ từ docker compose ps ngày 23/12/2026, đối chiếu docker-compose.yml. | Docker Desktop → Containers → mở dự án Compose. Chụp tên và trạng thái các dịch vụ, không chụp thông tin kết nối. Nếu số lượng thay đổi, thêm ngày chụp. |
| 08 · nửa trái | MinIO Object Browser, BC Hình 3.2, image15.png. | Đã có ảnh thật. Nếu muốn cập nhật, mở bucket bronze và giữ tên ba thư mục. |
| 14 · nửa trái | Hình 3.12, image32.png của DAG Silver và trích log Hình 3.15, image35.png, xác nhận bước kiểm tra thống kê. | Muốn minh chứng ứng dụng Spark đầy đủ, mở Airflow → 02_silver_transformation → check_economic_silver → Logs. Lấy tên ứng dụng Spark, thời điểm, kết quả và mã thoát trong cùng lần chạy. Ảnh hiện có chỉ là đoạn log, không phải Spark UI. |
| 14 · nửa phải | Quy trình Gold dựng từ mã. | Nếu bổ sung ảnh, mở 03_gold_analytics → Graph, chọn lần chạy, giữ rõ nút build_fact_job_posting. Các bước Python bên trong không phải các nút Airflow độc lập. |
| 16 · vùng KPI ở giữa | Bốn số dựng lại từ truy vấn. Không có ảnh Superset V7.2 được xác nhận. dashboard.docx là V7.1. | Superset → Phân tích nguồn nhân lực và thị trường lao động Việt Nam, bản V7.2 → Tổng quan. Bỏ lọc tạm, giữ dòng tên phiên bản và dải 01–04. Không thay bằng ảnh toàn Dashboard. |

Các vị trí này đã có nội dung thay thế để có thể trình chiếu ngay. Cắt ảnh theo tỉ lệ gốc, ẩn dữ liệu kết nối và tài khoản. Không gán ngày của truy vấn mới cho ảnh trong báo cáo cũ.

## Điểm cần xác nhận hoặc lưu ý khi phản biện

- Bìa dùng đúng tên nhóm, trường, khoa, GVHD trong Bao_Cao_Do_An_Hoan_Thien.docx (BC). Báo cáo gốc ghi “Tiểu luận chuyên ngành”, nên không thêm tên loại học phần trên bìa mới. Không tìm thấy báo cáo ngắn độc lập trong thư mục. Có dashboard_report_content.md tóm lược mục 4.2.
- Số liệu hiện tại lấy từ Trino và báo cáo kiểm tra ngày 23/12/2026. BC ghi 7 dịch vụ, đợt kiểm tra thực tế có 8 gồm Streamlit. Số cặp kỹ năng thay từ 138.518 thành 137.143, số mã từ 3.717 thành 3.841, giao tiếp từ 5.362 thành 7.426 tin. Chưa kết luận nguyên nhân khi chưa đối chiếu từng phiên bản.
- Nhánh nghề ở slide 18 là kết quả nhãn đề xuất. Không đồng nhất với quy tắc phân nhóm tin ở slide 22. Tám nhóm đối chiếu tuyển sinh dùng phần chỉ tiêu trực tiếp của năm 2025. Theo BC, một phần hồ sơ năm 2025 vẫn cần kiểm tra lại với thông báo của trường.
- Chưa có kết quả kiểm thử NER độc lập trong BC. DAG tổng có mã đích không khớp các DAG trong thư mục, cần xác minh vận hành tự động toàn chuỗi. Không chạy lại huấn luyện hay thay đổi pipeline để dựng slide.
- Khi trình chiếu ở máy khác, cài sẵn Segoe UI và kiểm tra định dạng số phần trăm theo thiết lập vùng của PowerPoint. Bản ảnh xuất là mốc đối chiếu.

## Nguồn theo slide

Tên biểu đồ theo slice_name của Labor_Market_Dashboard_V7.2.zip, thư mục dashboard_export_v7_2/charts. Dùng bảng ảo trong datasets/Trino để xác định công thức. Các kết quả tự truy vấn được ghi riêng. Dùng [tài liệu thiết kế](DESIGN_REFERENCE_V4.md) làm tham khảo phong cách, số slide cũ trong tài liệu đó chỉ dành cho bản 20 trang.

| Slide | Căn cứ và điều kiện tính |
|---|---|
| 01–03 | BC bìa, mở đầu, Hình 4.15. Đơn vị quan sát là tin và chỉ tiêu. |
| 04–07 | BC Bảng 3.1, 4.1, Hình 2.1–2.3. docker-compose.yml, jobs/common/spark_session.py và jobs/silver/clean_jobs.py. V7.2 03 · Mức lương trung vị (triệu VNĐ). |
| 08–09 | BC Hình 3.2, Bảng 3.9, mục 3.3.1–3.3.3. jobs/crawlers/bronze_sink.py, jobs/bronze/sync_job_tracker.py, data/silver/jobs/latest.json. Chênh 78 tin lịch sử theo lần đối chiếu trong BC. |
| 10 | BC Hình 3.13, 3.14, 4.11. jobs/silver/clean_economic.py, jobs/gold/build_education_gold.py. Cộng quota_total_contribution, 101.658 + 150 = 101.808. |
| 11–12 | BC Bảng 3.19, 3.23, 3.30, 3.32, 3.33. jobs/nlp/train_ner.py và ner.py. Ví dụ nhãn minh họa. TP 664, FP 448, FN 161. F1 = 1.328 / 1.937. |
| 13 | BC Hình 2.5–2.8, jobs/gold/build_fact_job_skill.py, build_job_bridges.py, build_education_gold.py và build_economy_gold.py. Cặp kỹ năng theo job_fact_key và skill_key. Địa điểm theo job_fact_key và location_id, nối chiều qua location_key. Sơ đồ lược nhánh nghề. |
| 14–15 | dags/02_silver_transformation.py, dags/03_gold_analytics.py, jobs/gold/run_jobs_gold_checked.py, data/dq_reports/jobs_silver/7c5c5a1c6ed04afab32cd4cff6fb0957.json. Trino kiểm tra khóa tham chiếu, đếm cặp phân biệt và nhóm province_name. |
| 16 | 01 · Tổng tin tuyển dụng, 02 · Doanh nghiệp tuyển dụng, 03 · Mức lương trung vị (triệu VNĐ), 04 – Số trường khảo sát. Xấp xỉ trung vị trên 9.498 trung điểm hợp lệ, không gán kỳ tháng. |
| 17 | 05 · Lực lượng lao động và việc làm (nghìn người), 06 · Cơ cấu lao động theo ngành (%). Quy mô cộng địa phương bỏ VN, chia 1.000 ra triệu người. Tỷ trọng lấy dòng VN. BC Hình 4.6 và Trino. |
| 18 | 14 · Top 10 địa phương tuyển dụng, trích 4 địa phương, tính (5.996 + 4.416) / 17.508. Biểu đồ nghề là truy vấn riêng, nối delta.jobs.bridge_job_occupation với delta.jobs.dim_occupation bằng occupation_id, lọc PROPOSED, đếm job_id phân biệt. Còn 6.936 UNRESOLVED, 448 HOLD_REVIEW, 78 NOT_EVALUATED. |
| 19 | 25 · Đối chiếu lương đăng tuyển và thu nhập 2025. Truy vấn theo v7_regional.yaml. Ghép theo location_key sau khi tổng hợp riêng hai bên. 274 + 158 + 18 + 13 + 11 = 474. |
| 20 | 26 · Cơ cấu lượt ghi nhận kỹ năng, 28 · Top 10 kỹ năng theo số tin đề cập. Trích 5 tên. Chuẩn hóa hoa thường skill_type ra 99.004 chuyên môn, 38.137 mềm, 2 ngoại ngữ. Tỷ lệ hiển thị làm tròn. Đếm job_id phân biệt theo tên kỹ năng. |
| 21 | 19 · Xu hướng chỉ tiêu tuyển sinh, 20 · Chỉ tiêu theo nhóm ngành 2026, 21 · Chỉ tiêu theo nhóm ngành qua các năm. Trino fact_admission nối dim_major. (101.808 − 74.822) / 74.822 = 36,07%. |
| 22 | 23 · Tỷ trọng tuyển dụng và đào tạo, 24 · Chênh lệch cơ cấu (điểm phần trăm). data/ml_results/f8decafa095a417c94ed72ac31da190f/ml_training_gap.csv. 100 × (442/785 − 31.714/92.925). Khoa học xã hội dùng 82 tin, 15.493 chỉ tiêu. |
| 23 | data/ml_results/bda67041274e41fcb9e2475ae058e516/ml_forecast_metrics.csv, horizon = 1. jobs/machine_learning/forecast.py và BC Bảng 3.36. Đây là đánh giá lịch sử, không phải giá trị dự báo quý I trên biểu đồ 31. |
| 24–25 | BC phần kết luận, đối chiếu dags/00_master_pipeline.py và các DAG riêng. Phân biệt kết quả đã quan sát với việc cần làm. |
