# Đối soát nguồn V4

## Cách đọc

- **BC** là [báo cáo hoàn thiện](Bao_Cao_Do_An_Hoan_Thien.docx). Đối chiếu [kịch bản cũ](SLIDE_CONTENT.md), [tài liệu phân tích](dashboard_analysis_verified.md), [giới hạn](reports/dashboard_data_limitations.md) và [kiểm tra dự báo](reports/dashboard_forecast_review.md). V3 là bản cần sửa, không dùng làm bằng chứng độc lập.
- **V7.2** là [gói xuất Superset](Labor_Market_Dashboard_V7.2.zip). Đường dẫn tương đối tính từ dashboard_export_v7_2, biểu đồ trong charts, tập dữ liệu trong datasets/Trino. Số lấy từ slice_name, không lấy ID nội bộ. Gói chứa 32 cấu hình. Chưa xác nhận phiên bản đang mở trên trình duyệt. Ảnh trong dashboard.docx thuộc V7.1. Slide 14–17 không mô phỏng màn hình.
- **Trino** là truy vấn SELECT chỉ đọc ngày 23/12/2026 qua dịch vụ trino trong Docker Compose của dự án. Các truy vấn riêng không tạo một giao dịch snapshot chung. Chỉ dùng số liệu tổng hợp. Dữ liệu đang chạy và phép tính đã lưu theo lần chạy có thể khác thời điểm.
- **ML** chỉ mã lần chạy rút gọn. Các lần gap và forecast nêu dưới đây có tệp riêng. Phép tính gap là so sánh tỷ lệ, không phải suy luận của mô hình dự báo.

## Sai khác phải giữ khi tái sử dụng

| Hạng mục | Bằng chứng cũ | Quan sát và quyết định |
|---|---|---|
| Gold kỹ năng | BC có 138.518 cặp, 3.717 mã, giao tiếp 5.362 tin | Trino có 137.143 cặp, 3.841 mã, giao tiếp 7.426 tin. Vẫn 17.204 tin có liên kết. Dùng đồng bộ số mới ở 13 và 15. Chưa cô lập được nguyên nhân thay đổi, không quy cho một mô hình cụ thể. |
| Silver | BC ngày 17/12 ghi 138.184 liên kết | latest.json trỏ snapshot 20261222T172141_446e4967a144_gold_ee3fb5c2 có 136.809 liên kết và 17.430 tin. Phần cộng 78 tin dựa trên đối soát lịch sử trong BC, không phỏng đoán từ số liên kết. |
| Mô hình Gold | BC ghi 10 chiều, 4 fact và 1 bridge trong phạm vi nghiệm thu | Hiện có thêm delta.jobs.dim_occupation và bridge_job_occupation. Bảng nối nghề có 17.508 dòng, không chứng minh mọi nghề đã được gán đúng. configs/tables.yml có tên fact kinh tế khác. Ưu tiên build_economy_gold.py và bảng thực tế. Không lấy DDL cũ sql/03_create_facts.sql làm mô hình hiện hành. |
| Hạ tầng | BC nêu 7 dịch vụ | docker compose ps cho thấy 8 dịch vụ chạy gồm cả Streamlit. Không suy ra phạm vi chức năng của ứng dụng. Ảnh MinIO và Airflow lấy theo thời điểm trong báo cáo, không chứng minh lịch tự động hiện nay. |
| Chỉ tiêu | Dashboard 19 cộng quota_total_contribution | inputs.py của ML loại nhóm chung khi tính direct_quota. 101.808 là toàn mẫu năm 2026. 92.925 là tám nhóm chấp nhận năm 2025. |
| Địa phương | BC ghi 1.792 tin thiếu địa phương | Trino nhóm theo province_name cho 1.792 dòng “Không xác định”. Đã kiểm tra mã UTF-8 bằng to_hex(to_utf8(province_name)) sau khi phép so trực tiếp chuỗi tiếng Việt qua dòng lệnh không khớp. Dùng số theo nhóm, khớp BC. |

## Truy vấn tái kiểm hai kết quả chính

```sql
SELECT coalesce(s.canonical_name, f.skill_id) AS skill_name,
       count(DISTINCT f.job_id) AS n
FROM delta.jobs.fact_job_skill f
LEFT JOIN delta.jobs.dim_skill s ON f.skill_key = s.skill_key
GROUP BY 1 ORDER BY 2 DESC LIMIT 5;

SELECT group_name, posting_count, quota, demand_share, training_share, gap_pp
FROM delta.ml.ml_training_gap
WHERE run_id = 'f8decafa095a417c94ed72ac31da190f';
```

Tính chênh lệch từ tỷ lệ chưa làm tròn. Thang phần trăm của biểu đồ PowerPoint có thể dùng dấu thập phân theo thiết lập vùng của máy. Chú thích viết tay dùng dấu phẩy thập phân.

## 01 · Xây dựng Data Lakehouse phân tích nguồn nhân lực và thị trường lao động tại Việt Nam

Tên đề tài và tác giả theo bìa Bao_Cao_Do_An_Hoan_Thien.docx (BC). Lược tên loại học phần để tránh đổi tên hành chính của đề tài.

**Hình và lý do bố trí** · Hình chiếu ba tầng tự dựng bằng vector để giới thiệu cấu trúc trước khi trình bày luồng.

## 02 · Đối chiếu đào tạo với tuyển dụng

BC, sau Hình 4.15. Đơn vị là tin đăng và chỉ tiêu tuyển sinh, dùng năm đăng và năm tuyển sinh.

**Hình và lý do bố trí** · Hai cột đối ứng giữ rõ đơn vị, câu hỏi chung bên dưới nối hai miền.

## 03 · Ba nguồn dữ liệu, ba cách ghi nhận

BC, Bảng 3.1, 3.9, 3.13, 4.1. Trino đếm job_id, university_key phân biệt và indicator_key phân biệt. Năm thu thập theo BC, không đồng nhất với năm đăng.

**Hình và lý do bố trí** · Ba hàng chung lưới giúp so sánh nguồn, thời gian và quy mô mà không đặt ba đơn vị lên cùng một trục.

## 04 · Kiến trúc Data Lakehouse

BC, Hình 2.1 và mục 4.1. docker-compose.yml, jobs/common/spark_session.py, jobs/common/delta_registration.py, dags/01–03. Đường truy vấn theo Superset → Trino → bảng trên MinIO. Hive Metastore dùng PostgreSQL.

**Hình và lý do bố trí** · Sơ đồ theo hàng phân biệt xử lý, đọc, siêu dữ liệu và điều phối. Mũi tên biểu thị thao tác từ bên gọi đến đích, riêng hàng ghi đi theo dữ liệu.

## 05 · Bronze lưu dấu vết từng lô dữ liệu

BC, Hình 3.2. jobs/crawlers/bronze_sink.py, jobs/bronze/sync_job_tracker.py, dags/01_bronze_ingestion.py. Tệp CSV tuyển sinh và thống kê vào Delta theo BC 4.1.2.

**Hình và lý do bố trí** · Ảnh thật BC word/media/image15.png, cắt phần điều hướng và danh sách thư mục. Không dùng số đối tượng trong ảnh lịch sử làm số nghiệm thu.

## 06 · Từ 19.596 quan sát đến 17.508 tin

BC, Bảng 3.9 và mục 3.3.2. Đối soát lịch sử 17/12/2026 với 30/11/2026. jobs/silver/clean_jobs.py và jobs/gold/build_jobs_gold.py. Số cuối đối chiếu data/silver/jobs/latest.json và Trino.

**Hình và lý do bố trí** · Phép tính phân hai bước, cộng lịch sử ở bước riêng để tránh hiểu Gold là một bước lọc tiếp.

## 07 · Chuẩn hóa bảng thống kê theo năm

BC, Hình 3.13–3.14 và Bảng 4.1. jobs/silver/clean_economic.py, jobs/gold/build_economy_gold.py. Trino đếm 8.976 tổ hợp năm khóa trên 8.976 dòng.

**Hình và lý do bố trí** · Dựng bảng chỉnh sửa được từ image33.png và image34.png của BC. Chỉ trích 2015, 2016, 2025 của Hà Nội, đơn vị nghìn người. Không nội suy.

## 08 · Một nhóm 12 dòng chỉ đóng góp 150 chỉ tiêu

jobs/gold/build_education_gold.py, dòng 227–260. Trino, năm 2026, đếm dòng quota_group_id khác null, cộng quota_total_contribution theo trạng thái nhóm. BC xác định một nhóm. V7.2 19 · Xu hướng chỉ tiêu tuyển sinh.

**Hình và lý do bố trí** · Phóng lớn số dùng chung, đặt phép cộng dọc bên cạnh để thấy tác động vào tổng.

## 09 · Trích xuất kỹ năng từ văn bản tuyển dụng

jobs/nlp/train_ner.py, jobs/nlp/ner.py và jobs/silver/clean_jobs.py. XLM-RoBERTa Large, BIO, stride 64, tham số mặc định nhận diện 0,75 và so khớp tên 0,85. BC Bảng 3.32 chỉ minh họa.

**Hình và lý do bố trí** · Hai cụm từ minh họa từ Bảng 3.32 được đặt cạnh nhãn. Không sử dụng điểm ví dụ như kết quả dự đoán thực.

## 10 · NER đạt F1 68,56% trên tập xác thực

BC, Bảng 3.23, 3.30. 500 văn bản huấn luyện. TP 664, FP 448, FN 161. P = 664/1.112, R = 664/825, F1 = 1.328/1.937. Chưa có kết quả kiểm thử độc lập.

**Hình và lý do bố trí** · Số F1 lớn cạnh các phân số, giúp truy ngược được từng phép đo. Tách khỏi độ phủ dữ liệu Gold.

## 11 · Mô hình Gold giữ đúng đơn vị từng bảng

jobs/gold/build_jobs_gold.py, build_fact_job_skill.py, build_job_bridges.py, build_education_gold.py, build_economy_gold.py. Tin duy nhất theo job_id. Cặp kỹ năng theo job_fact_key và skill_key. Bridge theo job_fact_key và location_id, nối dim_location qua location_key. Tuyển sinh theo admission_id. Thống kê theo date_key, location_key, industry_key, occupation_key, indicator_key.

**Hình và lý do bố trí** · Lược đồ quan hệ rút gọn, đường nối là quan hệ khóa, không phải luồng ghi. Chỉ vẽ nhánh tin và các chiều liên quan, hai fact còn lại có chú thích mức chi tiết. Không khẳng định toàn kho chỉ có một bridge.

## 12 · Điều phối và kiểm tra từng bước bằng Airflow

BC Hình 3.12, dags/02_silver_transformation.py, dags/03_gold_analytics.py, jobs/gold/run_jobs_gold_checked.py. Biến JOBS_OCCUPATION_ENABLED được DAG 03 đặt bằng 1. Bước kiểm tra và ghi nhận con trỏ nằm trong build_fact_job_posting.

**Hình và lý do bố trí** · Ảnh thật BC word/media/image32.png. Cắt viền và phóng phần Jobs trong ảnh DAG Silver. Phần Gold là diễn giải mã, không gán ảnh Silver cho Gold.

## 13 · Khóa hợp lệ vẫn có thể trỏ đến dữ liệu thiếu

data/dq_reports/jobs_silver/7c5c5a1c6ed04afab32cd4cff6fb0957.json. Gold qua Trino, COUNT DISTINCT cặp job_fact_key và skill_key, LEFT JOIN bảng tin, kỹ năng, ngày, địa phương. Nhóm theo province_name và lấy dòng “Không xác định” và posted_date null. BC Bảng 4.1.

**Hình và lý do bố trí** · Ba dòng đối soát tách cấp Silver, quan hệ Gold và giá trị nghiệp vụ. Không cộng cảnh báo với số tin thiếu.

## 14 · Dashboard truy vấn Gold qua Trino

V7.2 v72_01–04.yaml, v7_jobs.yaml và v72_survey_universities.yaml. 01 · Tổng tin tuyển dụng, 02 · Doanh nghiệp tuyển dụng, 03 · Mức lương trung vị (triệu VNĐ), 04 – Số trường khảo sát. BC Hình 4.5. Trino approx_percentile của trung điểm, chia 10⁶.

**Hình và lý do bố trí** · Bốn chỉ số dựng lại từ truy vấn, không phải giao diện. Nêu riêng phần tin có lương ngay cạnh trung vị.

## 15 · Giao tiếp xuất hiện trong 7.426 tin

28 · Top 10 kỹ năng theo số tin đề cập. v7_skills.yaml và v72_28.yaml. COUNT(DISTINCT f.job_id) theo COALESCE(s.canonical_name,f.skill_id), toàn kỳ. Tỷ lệ 17.204/17.508. Khác số cũ ở BC Hình 4.17–4.18.

**Hình và lý do bố trí** · Biểu đồ PowerPoint có bảng dữ liệu nhúng, trích năm kỹ năng dẫn đầu, trục từ 0. Ghi riêng độ phủ.

## 16 · Xác định phạm vi đối chiếu năm 2025

jobs/machine_learning/inputs.py và gap.py. data/ml_results/f8decafa095a417c94ed72ac31da190f/ml_mapping_coverage.csv và ml_training_gap.csv. BC Hình 4.15. 93.165 − 92.925 = 240 chỉ tiêu sức khỏe. Một phần hồ sơ trường 2025 cần so lại thông báo gốc.

**Hình và lý do bố trí** · Hai luồng giữ riêng mẫu số trước khi nối theo năm và mã nhóm. Không ghép từng tin với chương trình.

## 17 · Kỹ thuật và công nghệ chiếm tỷ trọng lớn hơn trong mẫu tin

23 · Tỷ trọng tuyển dụng và đào tạo, 24 · Chênh lệch cơ cấu (điểm phần trăm). v7_gap.yaml chọn lần gap completed gần nhất. ml_training_gap.csv. 100 × (442/785 − 31.714/92.925) = 22,18 điểm phần trăm. Khoa học xã hội 82 tin, 15.493 chỉ tiêu.

**Hình và lý do bố trí** · Hai cặp thanh dùng chung gốc và thang. Nhãn làm tròn sau phép chia. Nêu số chênh riêng để tránh hiểu thành phần trăm tăng trưởng.

## 18 · Giữ số tin tháng cuối cho sai số kiểm thử thấp nhất

data/ml_results/bda67041274e41fcb9e2475ae058e516/ml_forecast_metrics.csv, horizon = 1. jobs/machine_learning/forecast.py. MAE = trung bình trị tuyệt đối của sai số theo quan sát nhóm ngành và tháng. Xác thực 32, kiểm thử 16.

**Hình và lý do bố trí** · Bảng số chỉnh sửa được cho cả ba phương pháp. Tô đậm giá trị nhỏ nhất theo cột để thấy đảo thứ tự.

## 19 · Ba việc cần kiểm chứng tiếp

BC mục 4.1.2, Bảng 3.30 và sau Hình 4.16. Sáu trigger_dag_id trong DAG tổng không khớp các DAG thành phần đang có trong dự án. Không khẳng định hệ thống bên ngoài chỉ có các DAG này.

**Hình và lý do bố trí** · Bảng hai vế nối từng giới hạn với hành động dự kiến. Giữ toàn bộ ở thì đề xuất.

## 20 · Từ dữ liệu gốc đến kết quả có thể đối soát

Tổng hợp các slide 04–17. Mốc 22,18 chỉ áp dụng cho hai cơ cấu trong tám nhóm chung năm 2025.

**Hình và lý do bố trí** · Trở lại hình ba tầng của bìa để kết nối công trình kỹ thuật với phép đo. Không thêm KPI mới.
