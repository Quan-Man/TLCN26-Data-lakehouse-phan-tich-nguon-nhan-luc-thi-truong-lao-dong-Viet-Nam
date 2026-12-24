# Dashboard V7.1 · Phân tích liên miền

Đối chiếu ngày 22/12/2026. Nguồn chọn chart là `Labor_Market_Dashboard_V7.zip`, nền chỉnh sửa là `Labor_Market_Dashboard_V7.1.before_integration.zip`. Gói mới `Labor_Market_Dashboard_V7.1.zip` có một dashboard, 22 biểu đồ và 9 virtual dataset. Bản gốc có 34 biểu đồ và 13 dataset. Bản sao lưu có 32 biểu đồ và 12 dataset.

- SHA-256 bản sao lưu `15419758f32bc5131427880c799b007707929b6769c7b7f3b8e920b75e571d0f`
- SHA-256 bản mới `27e5d23a58649d466072aae9712472c948090089a4edc0969f48bb3d7b278de6`
- Dashboard `07ffb25e-054a-488a-8e8f-e3f01659ab4f`, slug `labor-market-v7-1-research`. Giữ trạng thái chưa xuất bản của V7.1. Cấp UUID mới cho dashboard và chart để tách khỏi bản cũ. Bảy dataset giữ nguyên từng byte. Hai dataset riêng phục vụ KPI 04 và phần kinh tế – đào tạo.
- Trong V7, dùng position.chartId và meta.uuid để tra YAML. Đối chiếu tên bỏ tiền tố số, UUID dataset, loại biểu đồ và toàn bộ cấu hình với V7.1 sau khi bỏ tham chiếu dashboards cũ. Kiểm tra khớp cả 32 chart trước chỉnh sửa.

## Đối chiếu biểu đồ

|V7|V7.1 cũ|V7.1 mới và tên|Dataset mới hoặc tái sử dụng|UUID chart gốc V7|UUID mới|
|---|---|---|---|---|---|
|1|01|01 · Tổng tin tuyển dụng|v7_jobs|e7241722-941b-41d6-96da-c16957094f14|470b37e1-a064-4bc6-9126-96b9173c62d2|
|2|02|02 · Doanh nghiệp tuyển dụng|v7_jobs|b76e4181-8c26-4fac-9b02-b058fd0661da|572688cb-e9c4-479d-a256-69c16c39c38d|
|3|03|03 · Mức lương trung vị (triệu VNĐ)|v7_jobs|72a439e2-79bc-46fe-8f88-f7bec8894e0e|17f8a547-5d4c-480a-b30e-5692c0b0daec|
|4|04|04 · Số trường khảo sát|v71_survey_schools|b988109d-e8cf-4d5f-8043-8f6d0428cf3c|5afd05a0-fbd4-4236-bebb-3b81c222e7ab|
|5|05|05 · Lực lượng lao động và việc làm (nghìn người)|v7_economic|7abe1fdf-8e86-4355-85df-6bc82551651c|db7be1b4-6bb2-454b-a50e-2a41b353e12f|
|6|06|06 · Cơ cấu lao động theo ngành (%)|v7_economic|9a7ef7fd-55d4-433f-9efa-2c7482318ecf|82d439f6-afd2-41f8-a19e-533d789e8b17|
|7|07|07 · Top 10 tỷ lệ thất nghiệp 2025 (%)|v7_economic|b406491f-bfac-4146-80d5-7efd94b45094|f8251f2f-fcd7-471c-befc-c0c9f91cf70b|
|8|08|08 · Top 10 tỷ lệ lao động qua đào tạo 2025 (%)|v7_economic|233827f4-32d7-46f6-83fe-37f15c98f675|213af27f-cae0-468b-abb2-07687d45f56e|
|9|09|09 · Top 10 thu nhập bình quân 2025 (nghìn đồng)|v7_economic|ede3f8a4-b455-4cca-92f0-be9db218e35c|d1fed50d-44e8-47fb-850d-a69876cc22e0|
|13|14|10 · Top 10 địa phương tuyển dụng|v7_jobs|99ba53e8-b8df-4bbc-a816-0453de966ff5|de5a196f-f777-4e1d-99f2-f57d1e329cd0|
|14|15|11 · Trình độ học vấn trong tin tuyển dụng|v7_jobs|8fca14b0-4b12-4abb-9a54-4d42c489e6df|da683d8f-86f7-4b5a-92e8-5737415baeb9|
|16|17|12 · Lương phân bố theo trình độ (triệu VNĐ)|v7_jobs|b4636048-f99e-4abf-9095-5a2da108888e|d85b839f-ca10-4781-b152-7eb17cf4cb25|
|17|18|13 · Doanh nghiệp có nhiều tin tuyển dụng nhất|v7_jobs|13b1c5d3-e79c-4a0b-b097-59443750e618|3037655a-619a-49eb-8e10-6caec41fcb71|
|18|19|14 · Xu hướng chỉ tiêu tuyển sinh|v7_education|91982221-f05c-4949-add7-401c244eaee0|5a4aa159-f4e1-46ae-b75c-1b94486a390c|
|19|20|15 · Chỉ tiêu theo nhóm ngành 2026|v7_education|b8f087a2-9ed3-4524-a755-e0a993763499|65883a5c-52ce-4fb2-b463-a9ce0da22bd7|
|25|25|16 · Lương đăng tuyển và thu nhập thống kê theo địa phương năm 2025 (triệu đồng)|v7_regional|da354ca9-4d42-4045-b980-6601c8718d17|800a5e8e-d80b-43c0-9111-44e0277d8105|
|Mới|—|17 · Chỉ tiêu tuyển sinh và tỷ lệ lao động qua đào tạo theo địa phương năm 2025|v71_education_economy|—|9d6dd7a3-b6e2-4542-ad72-378e836d13f2|
|23|23|18 · Tỷ trọng tin tuyển dụng và chỉ tiêu đào tạo theo nhóm ngành (%)|v7_gap|cbc99ce0-9419-4f45-a481-a56c83da5bff|571dbc36-5a15-4ad7-a6d8-e86a480949eb|
|26|26|19 · Cơ cấu lượt ghi nhận kỹ năng|v7_skills|586e66ae-4107-4d97-8f34-3f08b6723f3b|9e274df1-a701-4c79-8177-bb843cf9195a|
|27|27|20 · Kỹ năng phổ biến trong tin tuyển dụng|v7_skills|a69084f8-17f7-4fcf-8b62-244cceef64df|167673d5-90bc-4efc-b21f-43e230b2d34f|
|34|28|21 · Top 10 kỹ năng theo số tin đề cập|v7_skills|5fe15489-e893-45c6-9c3a-486628d81eb8|9e361453-977c-4b34-abd8-cf54be5a793b|
|30|31|22 · Số tin theo nhóm ngành · Quan sát tháng 12/2025 và dự báo cho tháng 01–03/2026|v7_forecast|9050eb2f-4daf-423d-ac08-55327547bf3d|3c718f76-c75f-4ee8-8741-dae7623f22b5|

### Chart V7 không đưa vào gói

|Tên gốc|Trạng thái so với V7.1 cũ|
|---|---|
|10 · Chuyển dịch cơ cấu GDP 2015–2025 (%)|Loại khỏi gói mới|
|11 · Năng suất lao động 2025 (triệu đồng/lao động)|Loại khỏi gói mới|
|12 · Tin tuyển dụng theo tháng và nguồn từ 2025|Loại khỏi gói mới|
|15 · Phân bố mức lương (triệu VNĐ)|Loại khỏi gói mới|
|20 · Chỉ tiêu theo nhóm ngành qua các năm|Loại khỏi gói mới|
|21 · Học phí năm phân bố theo nhóm ngành 2026 (triệu VNĐ)|Loại khỏi gói mới|
|22 · Top trường theo chỉ tiêu 2026|Đã bỏ ở V7.1 trước đó|
|24 · Chênh lệch cơ cấu (điểm phần trăm)|Loại khỏi gói mới|
|28 · Top 15 kỹ năng theo nhóm ngành (% tin đề cập)|Loại khỏi gói mới|
|29 · Kỹ năng và bằng chứng đào tạo|Loại khỏi gói mới|
|31 · Điểm tiềm năng nhóm ngành|Loại khỏi gói mới|
|32 · So sánh MAE validation theo horizon|Đã bỏ ở V7.1 trước đó|
|33 · Đối chiếu đào tạo và thu nhập theo địa phương 2025|Loại khỏi gói mới|

## Kiểm chứng dữ liệu bằng Trino

### 16 · Kinh tế và tuyển dụng

Tái sử dụng chart 25, bảng raw theo tỉnh. Trino ghi nhận 957 tin riêng biệt năm 2025 từ timviec365 trên 44 khóa địa phương, 588 dòng có điểm giữa lương. Gold chỉ tính điểm giữa khi đủ hai cận, xem `jobs/gold/build_jobs_gold.py:235`. Mỗi địa phương cần ít nhất 10 mẫu. Nguồn thu nhập năm có 63 dòng, 63 khóa địa phương. SQL tổng hợp riêng từng phía với cùng năm rồi ghép location_key. Kết quả có 474 mẫu ở 5 tỉnh, thành, trong đó Hà Nội và Hồ Chí Minh chiếm 432 mẫu. Đây là mẫu lệch về hai đô thị. Không suy rộng thành tổng nhu cầu tuyển dụng.

|Địa phương|Mẫu|Trung vị xấp xỉ điểm giữa lương đăng tuyển, triệu đồng|Thu nhập bình quân, triệu đồng/tháng|
|---|---:|---:|---:|
|Hà Nội|274|17,67|12,13|
|Hồ Chí Minh|158|15,00|10,68|
|Bình Dương|18|15,00|10,24|
|Bắc Ninh|13|15,00|9,59|
|Đà Nẵng|11|10,00|9,83|

Metric SQL gồm COUNT(*), approx_percentile ở 0,5 chia 1.000.000 và MAX thu nhập gốc nghìn đồng/tháng chia 1.000. Hai cột tiền có định nghĩa khác nhau và kỳ trả lương chưa xác minh. Chọn bảng để thấy cỡ mẫu, tránh suy luận tương quan từ năm điểm.

### 17 · Kinh tế và đào tạo

Bảng raw theo địa phương năm 2025. Mỗi miền tổng hợp theo năm và location_key trước khi ghép. Đếm trường riêng biệt và cộng quota_total_contribution, lấy tỷ lệ lao động qua đào tạo theo đơn vị % tại nguồn. Điều kiện HAVING bảo đảm chỉ dùng một giá trị kinh tế trên mỗi khóa. Trino ghi nhận 63 giá trị tỷ lệ cho 63 địa phương. Cả 9 địa phương có trường đều ghép được, tổng 21 trường và 93.165 chỉ tiêu. Không có dòng tuyển sinh năm 2025 lệch location_key so với dimension trường. Bảy địa phương chỉ có một trường khảo sát nên bảng có cột số trường thay vì ước lượng quan hệ từ mẫu không đều.

Địa chỉ trường không xác định nơi làm việc sau tốt nghiệp. Tỷ lệ qua đào tạo đo lực lượng lao động hiện có, chỉ tiêu đo kế hoạch tuyển sinh. Không dùng hai đại lượng này để kết luận quan hệ nhân quả. Xem `jobs/gold/build_education_gold.py:211,243–246` về địa chỉ trường và phân bổ chỉ tiêu chung đúng một lần.

### 18 · Đào tạo và tuyển dụng

Giữ chart 23. Hai metric MAX(demand_share), MAX(training_share) theo group_name. Trino trả đúng một dòng cho mỗi nhóm AGR, ART, ECO, EDU, ENG, IT, SCI và SOC. Truy vấn chọn lần chạy gap hoàn thành mới nhất theo created_at rồi run_id giảm dần. Tại thời điểm kiểm tra, run `f8decafa095a417c94ed72ac31da190f`, comparison_year và year cùng 2025, mapping `candidate-local-groups-2025-title-review-v3`.

- demand_share bằng posting_count chia 785. Mã nguồn đếm job_fact_key riêng trong từng nhóm và tháng rồi cộng cả năm.
- training_share bằng quota chia 92.925. Chỉ tính chỉ tiêu trực tiếp trong nhóm ánh xạ, loại các dòng có quota_group_id. Phần Education dùng quota_total_contribution nên tổng năm 2025 là 93.165. Chênh 240 giữa hai tổng không đo thiếu hụt nhân lực.
- Đối chiếu từng tỷ trọng với phép chia từ hai tổng cho sai số tuyệt đối lớn nhất dưới 2 × 10⁻¹⁷. Tổng mỗi dãy bằng 100% trong sai số số học. Nguồn `jobs/machine_learning/inputs.py:121–125,143–145` và `jobs/machine_learning/gap.py:17,34–36`.

### 22 · Dự báo lập tại tháng 12/2025

Giữ chart 30, SUM(forecast_postings) theo forecast_month và group_name. Run forecast hoàn thành mới nhất là `bda67041274e41fcb9e2475ae058e516` cùng mapping trên. Có 8 nhóm mỗi tháng. SQL ghép điểm gốc từ MAX(last_month_postings) với ba tháng dự báo bằng UNION ALL. Tổng quan sát tháng 12/2025 là 35 tin, dự báo mỗi tháng quý I/2026 là 43 tin. Mô hình moving_average_3 chỉ dùng phạm vi tin đã ánh xạ. Đây là dự báo lịch sử, không phải thực tế quý I. Tiêu đề và chú thích chỉ rõ vai trò từng mốc, đường biểu diễn vẫn nối các điểm theo nhóm như V7. Nếu có lần chạy mới, cần rà lại chú thích kỳ và tên mô hình vì SQL chọn run động.

### Kiểm tra gói

- SQL của cả 9 dataset được đọc qua truy vấn Trino. KPI 04 đếm động 21 khóa trường có bản ghi tuyển sinh, không giới hạn năm. KPI 01–03 lần lượt cho 17.508 tin, 4.117 doanh nghiệp và khoảng 16,93 triệu đồng. Bảng kỹ năng sau ghép có 138.518 dòng trên 17.204 tin, do đó phân biệt lượt ghi nhận và số tin.
- ZIP có 34 YAML, kiểm CRC, khóa YAML trùng, JSON round-trip, 33 UUID tài sản duy nhất, 22 vị trí chart, 23 hàng kể cả tiêu đề. Không có hàng rỗng, tab, dataset dư hay tham chiếu chart cũ. Ba Native Filter nguồn, địa phương và năm chỉ áp dụng cho 01–03, 10–13. KPI trường và bảng liên miền có phạm vi độc lập.
- Tương thích tĩnh theo định dạng 1.0.0 và các plugin đã đối chiếu với Superset 4.1.2 trong `reports/dashboard_audit/01_zip_structure.md`. Bảng mới dùng cấu hình table raw của chart 25. Chưa import, chưa xác minh các giá trị ID do Superset cấp, nhãn trục, biểu tượng màu, độ tương phản hay kết xuất trên các kích thước màn hình. Không chạy pipeline hoặc ghi vào hệ thống dữ liệu.

## SQL nguyên văn trong ZIP

### 16 · Lương đăng tuyển và thu nhập thống kê theo địa phương năm 2025 (triệu đồng)

`v7_regional`

```sql
WITH j AS (SELECT location_key,COUNT(*) AS salary_samples,approx_percentile(CAST(salary_midpoint_vnd AS double),0.5)/1000000 AS advertised FROM delta.jobs.fact_job_posting WHERE year(posted_date)=2025 AND salary_midpoint_vnd IS NOT NULL GROUP BY 1 HAVING COUNT(*)>=10), e AS (SELECT f.location_key,MAX(CAST(f.indicator_value AS double))/1000 AS income FROM delta.economic.fact_economic_statistics f JOIN delta.economic.dim_economic_indicator i ON f.indicator_key=i.indicator_key JOIN delta.shared.dim_date d ON f.date_key=d.date_key WHERE i.indicator_code='average_monthly_income' AND d.year_number=2025 GROUP BY 1) SELECT l.province_name province,j.salary_samples,round(j.advertised,2) AS advertised,round(e.income,2) AS income FROM j JOIN e ON j.location_key=e.location_key JOIN delta.shared.dim_location l ON j.location_key=l.location_key
```

### 17 · Chỉ tiêu tuyển sinh và tỷ lệ lao động qua đào tạo theo địa phương năm 2025

`v71_education_economy`

```sql
WITH edu AS (
 SELECT admission_year AS yr, location_key,
        COUNT(DISTINCT university_key) AS schools,
        SUM(quota_total_contribution) AS places
 FROM delta.education.fact_admission
 WHERE admission_year = 2025
 GROUP BY admission_year, location_key
), eco AS (
 SELECT d.year_number AS yr, f.location_key,
        MAX(CAST(f.indicator_value AS double)) AS trained_pct
 FROM delta.economic.fact_economic_statistics f
 JOIN delta.shared.dim_date d ON d.date_key = f.date_key
 JOIN delta.economic.dim_economic_indicator i ON i.indicator_key = f.indicator_key
 WHERE d.year_number = 2025 AND i.indicator_code = 'trained_labour_rate'
 GROUP BY d.year_number, f.location_key
 HAVING COUNT(*) = 1 AND COUNT(f.indicator_value) = 1
)
SELECT l.province_name AS province, a.schools, a.places, e.trained_pct
FROM edu a JOIN eco e ON a.yr = e.yr AND a.location_key = e.location_key
JOIN delta.shared.dim_location l ON a.location_key = l.location_key
WHERE l.location_code <> 'VN' AND a.places IS NOT NULL
```

### 18 · Tỷ trọng tin tuyển dụng và chỉ tiêu đào tạo theo nhóm ngành (%)

`v7_gap`

```sql
SELECT group_name, group_code, demand_share, training_share, gap_pp, posting_count, quota FROM delta.ml.ml_training_gap WHERE run_id=(SELECT run_id FROM delta.ml.ml_runs WHERE model_selection='gap' AND status='completed' ORDER BY created_at DESC,run_id DESC LIMIT 1)
```

### 22 · Số tin theo nhóm ngành · Quan sát tháng 12/2025 và dự báo cho tháng 01–03/2026

`v7_forecast`

```sql
WITH b AS (SELECT group_name, forecast_month, origin_month, forecast_postings, last_month_postings FROM delta.ml.ml_labor_demand_forecast WHERE run_id=(SELECT run_id FROM delta.ml.ml_runs WHERE model_selection='forecast' AND status='completed' ORDER BY created_at DESC,run_id DESC LIMIT 1)) SELECT group_name, forecast_month, origin_month, forecast_postings, 'Dự báo' AS period_type FROM b UNION ALL SELECT group_name, origin_month AS forecast_month, origin_month, MAX(last_month_postings) AS forecast_postings, 'Quan sát tháng gốc' AS period_type FROM b GROUP BY group_name,origin_month
```

### 04 · Số trường khảo sát

`v71_survey_schools`

```sql
SELECT DISTINCT a.university_key
FROM delta.education.fact_admission a
JOIN delta.education.dim_university u
  ON u.university_key = a.university_key
WHERE lower(trim(u.university_key)) NOT IN ('', 'unknown', '0', '-1')
  AND lower(trim(u.university_id)) NOT IN ('', 'unknown', 'uni_unknown', 'university_unknown')
  AND lower(trim(u.university_name)) NOT IN ('', 'unknown', 'không xác định')
  AND lower(trim(coalesce(u.university_code, ''))) <> 'unknown'
```

Truy vấn ngoài cho KPI 04 là `SELECT COUNT(DISTINCT university_key) FROM (<SQL dataset>) t`.