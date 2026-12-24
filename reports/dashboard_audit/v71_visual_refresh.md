# Dashboard V7.1 · Đối chiếu thay đổi ngày 22/12/2026

23 → 25 chart, 10 → 12 Virtual Dataset, 7 → 6 tab. UUID dashboard và chart mới để tách bản cũ. Giữ 9 dataset nguyên trạng, thay v7_forecast và bổ sung hai dataset đào tạo.

## Bố cục

|Vùng|Các hàng, từ trái sang phải|
|---|---|
|Trên thanh tab|01, 02, 03, 04|
|Kinh tế – Lao động|05, 06<br>07, 08, 09|
|Tuyển dụng|10, 11<br>12, 13|
|Đào tạo|14, 15<br>15A, 15B|
|Phân tích tích hợp|16<br>17<br>18|
|Kỹ năng|19, 20<br>21, 22|
|Dự báo|23|

## Danh mục trước khi chỉnh sửa

|Số và tên|Loại|Metric hoặc cột thô|Dimension|Dataset|
|---|---|---|---|---|
|01 · Tổng số tin tuyển dụng|big_number_total|COUNT(DISTINCT job_id)|Toàn mẫu|v7_jobs|
|02 · Doanh nghiệp tuyển dụng|big_number_total|COUNT(DISTINCT company_id)|Toàn mẫu|v7_jobs|
|03 · Lương trung vị (triệu đồng)|big_number_total|approx_percentile(salary_million,0.5)|Toàn mẫu|v7_jobs|
|04 · Trường khảo sát|big_number_total|COUNT(DISTINCT university_key)|Toàn mẫu|v71_survey_schools|
|05 · Lực lượng lao động và việc làm (nghìn người)|echarts_timeseries_line|SUM(val)|year_label, indicator_name|v7_economic|
|06 · Cơ cấu lao động theo ngành (%)|echarts_timeseries_line|MAX(val)|year_label, industry_name|v7_economic|
|07 · Tỷ lệ thất nghiệp (%)|echarts_timeseries_bar|MAX(val)|province|v7_economic|
|08 · Lao động qua đào tạo (%)|echarts_timeseries_bar|MAX(val)|province|v7_economic|
|09 · Thu nhập bình quân (nghìn đồng/tháng)|echarts_timeseries_bar|MAX(val)|province|v7_economic|
|10 · 10 địa phương có nhiều tin nhất|echarts_timeseries_bar|COUNT(DISTINCT job_id)|province|v7_jobs|
|11 · Trình độ học vấn trong tin tuyển dụng|pie|COUNT(DISTINCT job_id)|education|v7_jobs|
|12 · Lương theo trình độ (triệu đồng)|box_plot|AVG(salary_million)|education, job_id|v7_jobs|
|13 · 10 doanh nghiệp có nhiều tin nhất|echarts_timeseries_bar|COUNT(DISTINCT job_id)|company_display|v71_company_labels|
|14 · Chỉ tiêu tuyển sinh theo năm|echarts_timeseries_line|SUM(quota)|year_label|v7_education|
|15 · Chỉ tiêu theo nhóm ngành năm 2026|treemap_v2|SUM(quota)|major_group|v7_education|
|16 · Lương đăng tuyển và thu nhập thống kê (triệu đồng)|table|Cột SQL · province, salary_samples, advertised, income|province|v7_regional|
|17 · Chỉ tiêu tuyển sinh và lao động qua đào tạo theo địa phương|table|Cột SQL · province, schools, places, trained_pct|province|v71_education_economy|
|18 · Tỷ trọng tin tuyển dụng và chỉ tiêu đào tạo theo nhóm ngành (%)|echarts_timeseries_bar|MAX(demand_share), MAX(training_share)|group_name|v7_gap|
|19 · Cơ cấu liên kết tin và kỹ năng|pie|COUNT(*)|skill_type|v71_skill_pairs|
|20 · 15 kỹ năng được nhiều tin đề cập nhất|echarts_timeseries_bar|COUNT(DISTINCT job_id)|skill_name|v71_skill_pairs|
|21 · 10 kỹ năng cứng theo số tin|echarts_timeseries_bar|COUNT(DISTINCT job_id)|skill_name|v71_skill_pairs|
|22 · 10 kỹ năng mềm theo số tin|echarts_timeseries_bar|COUNT(DISTINCT job_id)|skill_name|v71_skill_pairs|
|23 · Số tin theo ngành từ tháng 12/2025 đến tháng 03/2026|echarts_timeseries_line|SUM(forecast_postings)|forecast_month, group_name|v7_forecast|

## Thay đổi và kiểm chứng

|Chart|Loại cũ|Loại mới|Lý do|Dataset|Metric|Kiểm chứng|
|---|---|---|---|---|---|---|
|01 · Tổng số tin tuyển dụng|big_number_total|big_number_total|Giữ nội dung và cách đo|v7_jobs|COUNT(DISTINCT job_id)|Cấu hình khớp bản sao, trừ UUID|
|02 · Doanh nghiệp tuyển dụng|big_number_total|big_number_total|Giữ nội dung và cách đo|v7_jobs|COUNT(DISTINCT company_id)|Cấu hình khớp bản sao, trừ UUID|
|03 · Lương trung vị (triệu đồng)|big_number_total|big_number_total|Giữ nội dung và cách đo|v7_jobs|approx_percentile(salary_million,0.5)|Cấu hình khớp bản sao, trừ UUID|
|04 · Trường khảo sát|big_number_total|big_number_total|Giữ nội dung và cách đo|v71_survey_schools|COUNT(DISTINCT university_key)|Cấu hình khớp bản sao, trừ UUID|
|05 · Lực lượng lao động và việc làm (nghìn người)|echarts_timeseries_line|echarts_area|Hai đường có lớp màu nhẹ, không cộng chồng hai tập bao hàm nhau|v7_economic|SUM(val)|Năm 2025 có 53.559,66 và 52.474,99 nghìn người theo thứ tự lực lượng và việc làm|
|06 · Cơ cấu lao động theo ngành (%)|echarts_timeseries_line|echarts_timeseries_line|Giữ nội dung và cách đo|v7_economic|MAX(val)|Cấu hình khớp bản sao, trừ UUID|
|07 · Tỷ lệ thất nghiệp (%)|echarts_timeseries_bar|echarts_timeseries_bar|Giữ cột để xếp hạng thất nghiệp|v7_economic|MAX(val)|63 địa phương năm 2025, lấy 10|
|08 · Lao động qua đào tạo (%)|echarts_timeseries_bar|echarts_timeseries_scatter|So sánh vị trí điểm theo cùng thang tỷ lệ|v7_economic|MAX(val)|63 địa phương năm 2025, lấy 10|
|09 · Thu nhập bình quân (nghìn đồng/tháng)|echarts_timeseries_bar|echarts_timeseries_scatter|So sánh mức thu nhập theo địa phương mà không cộng các mức bình quân|v7_economic|MAX(val)|63 địa phương năm 2025, lấy 10|
|10 · 10 địa phương có nhiều tin nhất|echarts_timeseries_bar|echarts_timeseries_bar|Giữ nội dung và cách đo|v7_jobs|COUNT(DISTINCT job_id)|Cấu hình khớp bản sao, trừ UUID|
|11 · Trình độ học vấn trong tin tuyển dụng|pie|pie|Giữ nội dung và cách đo|v7_jobs|COUNT(DISTINCT job_id)|Cấu hình khớp bản sao, trừ UUID|
|12 · Lương theo trình độ (triệu đồng)|box_plot|box_plot|Giữ nội dung và cách đo|v7_jobs|AVG(salary_million)|Cấu hình khớp bản sao, trừ UUID|
|13 · 10 doanh nghiệp có nhiều tin nhất|echarts_timeseries_bar|echarts_timeseries_bar|Giữ nội dung và cách đo|v71_company_labels|COUNT(DISTINCT job_id)|Cấu hình khớp bản sao, trừ UUID|
|14 · Chỉ tiêu tuyển sinh theo năm|echarts_timeseries_line|echarts_timeseries_line|Giữ nội dung và cách đo|v7_education|SUM(quota)|Cấu hình khớp bản sao, trừ UUID|
|15 · Chỉ tiêu theo nhóm ngành năm 2026|treemap_v2|treemap_v2|Giữ nội dung và cách đo|v7_education|SUM(quota)|Cấu hình khớp bản sao, trừ UUID|
|15A · Cơ cấu chỉ tiêu tuyển sinh theo năm (%)|Thêm mới|echarts_area|Diện tích chồng theo tỷ trọng trong năm, mẫu số gồm mọi nhóm|v71_quota_shares|SUM(quota_share)|72 ô, 9 nhóm mỗi năm, tổng 100%|
|15B · Học phí theo nhóm ngành năm 2026 (triệu đồng/năm)|Thêm mới|box_plot|Hộp thể hiện phân bố giữa chương trình theo nhóm ngành|v71_program_fees|AVG(tuition_million)|885 chương trình, 9 nhóm, chỉ học phí năm 2026|
|16 · Lương đăng tuyển và thu nhập thống kê (triệu đồng)|table|table|Giữ bảng để đọc cả cỡ mẫu và hai mức với kỳ đo khác nhau|v7_regional|Cột SQL · province, salary_samples, advertised, income|Cột và SQL giữ nguyên|
|17 · Chỉ tiêu tuyển sinh và tỷ lệ lao động qua đào tạo (cỡ điểm theo số trường)|table|bubble_v2|Trục X là chỉ tiêu, Y là tỷ lệ qua đào tạo, cỡ điểm theo số trường|v71_education_economy|MAX(places), MAX(trained_pct), MAX(schools)|9 dòng, 9 địa phương, 21 trường và 93.165 chỉ tiêu|
|18 · Tỷ trọng tin tuyển dụng và chỉ tiêu đào tạo theo nhóm ngành (%)|echarts_timeseries_bar|echarts_timeseries_bar|Giữ nội dung và cách đo|v7_gap|MAX(demand_share), MAX(training_share)|Cấu hình khớp bản sao, trừ UUID|
|19 · Cơ cấu liên kết tin và kỹ năng|pie|pie|Giữ nội dung và cách đo|v71_skill_pairs|COUNT(*)|Cấu hình khớp bản sao, trừ UUID|
|20 · 15 kỹ năng được nhiều tin đề cập nhất|echarts_timeseries_bar|echarts_timeseries_bar|Giữ cột để so sánh nhanh độ lớn của 15 kỹ năng|v71_skill_pairs|COUNT(DISTINCT job_id)|Giữ COUNT DISTINCT và giới hạn 15|
|21 · 10 kỹ năng cứng theo số tin|echarts_timeseries_bar|table|Bảng xếp hạng đọc đủ tên và số tin. Một tin có thể đề cập nhiều kỹ năng|v71_skill_pairs|COUNT(DISTINCT job_id)|3.407 nhãn cứng, lấy 10, cao nhất 3.814 tin|
|22 · 10 kỹ năng mềm theo số tin|echarts_timeseries_bar|table|Bảng song song với 21, tránh hiểu nhầm các nhóm cộng được|v71_skill_pairs|COUNT(DISTINCT job_id)|309 nhãn mềm, lấy 10, cao nhất 5.362 tin|
|23 · Số tin đã phân nhóm theo tháng|echarts_timeseries_line|echarts_timeseries_line|Tách hai chuỗi theo loại kỳ, dùng tổng các nhóm cùng lần chạy|v71_history_forecast|SUM(forecast_postings)|12 tháng quan sát và 3 tháng dự báo|

Chart 17 tổng hợp riêng hai miền theo năm và location_key rồi mới nối. MAX trả đúng giá trị duy nhất của từng địa phương. Tỷ lệ qua đào tạo từ 16,47% đến 54,89%. Quy mô mẫu trường không đại diện toàn tỉnh. Không suy ra quan hệ nhân quả.

## Đào tạo

**15A.** Tính tổng quota_total_contribution theo năm và nhóm ngành rồi chia cho tổng của mọi nhóm cùng năm. Không tính lại tỷ trọng ở bước vẽ. Không giới hạn series, giới hạn truy vấn 50.000 dòng. JOIN trái giữ 7.081 khóa tuyển sinh riêng biệt. Có 4 đóng góp NULL năm 2026, không gán bằng 0. Tỷ trọng chỉ phản ánh chỉ tiêu có giá trị. Trino trả 9 nhóm mỗi năm, tổng tỷ trọng sai lệch dưới 10⁻¹² so với 1.

|Năm|2019|2020|2021|2022|2023|2024|2025|2026|
|---|---:|---:|---:|---:|---:|---:|---:|---:|
|Tổng chỉ tiêu|74.822|76.744|82.142|83.543|83.564|91.470|93.165|101.808|

**15B.** Học phí là trung điểm khoảng theo jobs/gold/build_education_gold.py dòng 249–256. Chỉ lấy YEAR và PARSED năm 2026, chia một triệu. Trong 1.081 dòng, 886 dòng theo năm có đủ mức phí, không có NULL. Loại 163 theo tín chỉ, 28 theo tháng, 2 toàn khóa và 2 miễn phí thiếu đơn vị năm. Một mã chương trình có hai dòng cùng trường, ngành và mức phí. AVG theo program_key trong nhóm chỉ tính một lần. Từ 18,836 đến 100 triệu đồng/năm. Kiểm tra ngoại lệ bằng tứ phân vị gần đúng trên Trino, ngoài 1,5 IQR ở hai phía. Giữ các điểm này. Số điểm vẽ có thể khác do thuật toán phân vị.

|Nhóm|Chương trình|Ngoại lệ ước tính|
|---|---:|---:|
|Kỹ thuật và công nghệ|329|28|
|Kinh doanh và quản lý|215|18|
|Khoa học xã hội|121|14|
|Máy tính và công nghệ thông tin|93|7|
|Khoa học giáo dục|45|1|
|Khoa học tự nhiên|43|1|
|Nông lâm thủy sản và môi trường|34|4|
|Nghệ thuật|4|0|
|Sức khỏe|1|0|

Sức khỏe chỉ có một điểm, không thể suy ra độ phân tán. Nghệ thuật có bốn mẫu. Hai biểu đồ kế thừa cấu hình 20 và 21 của V7 gốc, thay SQL để tính tỷ trọng và tránh đếm lặp chương trình. Số 15A và 15B giữ nguyên cách tra cứu các chart hiện có.

## Dự báo

Lần forecast hoàn thành gần nhất theo created_at và run_id giảm dần là `bda67041274e41fcb9e2475ae058e516`. Tham chiếu `data/ml_results/bda67041274e41fcb9e2475ae058e516/` gồm config.json, inputs/jobs.csv và ml_labor_demand_forecast.csv. Đối chiếu jobs/machine_learning/inputs.py dòng 77–110, 144–149, forecast.py dòng 68–155 và các bảng Trino ml_runs, ml_mapping_coverage, ml_labor_demand_forecast, ml_forecast_metrics thuộc delta.ml.

957 tin Timviec365 trong năm 2025 có khóa riêng. Đối chiếu quy tắc khớp đúng một nhóm cho 785 tin, tổng theo 12 tháng khớp Trino lần lượt 4, 58, 104, 83, 92, 58, 90, 81, 86, 53, 41, 35. Tám nhóm dự báo trùng tập ánh xạ, gồm các nhóm ở bảng học phí trừ Sức khỏe. Kiểm tra tháng gốc từng nhóm khớp cả 24 dòng. Không lọc nhóm ngành vì lịch sử mapped_jobs chỉ tổng hợp theo tháng.

Tháng gốc 12/2025 có 35 tin. Cả ba kỳ tháng 01–03/2026 đều có tổng dự báo 43 tin, đúng bằng (53 + 41 + 35) / 3. Mô hình moving_average_3 có MAE xác thực thấp nhất trong các phương án đủ điều kiện cho từng kỳ. Dự báo phẳng do dùng cùng cửa sổ gốc. Chưa xác minh độ phủ thu thập, tháng đầu chỉ có 4 tin đã phân nhóm. Đây là minh họa lịch sử, không dùng để khẳng định xu hướng thị trường hiện nay.

|Kỳ|Tháng gốc xác thực 2025|MAE RF / giữ nguyên / trung bình 3 tháng|Bắt đầu kiểm thử 2025|MAE kiểm thử|RMSE kiểm thử|
|---|---|---|---|---:|---:|
|+1|06–09|2,880 / 3,594 / 2,865|10|3,833|6,636|
|+2|03–07|Không có / 4,250 / 3,133|09|5,438|10,100|
|+3|03–05|Không có / 5,083 / 3,042|08|5,625|10,781|

Mỗi kỳ có 16 dòng kiểm thử từ hai tháng gốc, sai số theo nhóm và kỳ, không phải sai số của tổng quý I. Plugin dùng nét đứt tự động cho chuỗi dịch thời gian. Hai chuỗi thực tế ở đây dùng màu khác và dấu điểm, không nội suy giữa hai kỳ hay thêm khoảng tin cậy. Cần rà lại tiêu đề khi có lần chạy mới.

## SQL mới trên Trino

### v71_quota_shares

```sql
WITH grouped AS (
 SELECT CAST(a.admission_year AS varchar) AS year_label,
        COALESCE(m.field_group_name,'Chưa phân nhóm') AS major_group,
        SUM(a.quota_total_contribution) AS places
 FROM delta.education.fact_admission a
 LEFT JOIN delta.education.dim_major m ON a.major_key=m.major_key
 GROUP BY 1,2
)
SELECT year_label, major_group, places,
       CAST(places AS double) / NULLIF(SUM(places) OVER (PARTITION BY year_label),0) AS quota_share
FROM grouped
```

### v71_program_fees

```sql
SELECT CAST(a.admission_year AS varchar) AS year_label, a.program_key,
 CASE m.field_group_name
 WHEN 'Máy tính và công nghệ thông tin' THEN 'Máy tính & CNTT'
 WHEN 'Nông lâm thủy sản và môi trường' THEN 'Nông lâm, TS & MT'
 WHEN 'Kinh doanh và quản lý' THEN 'Kinh doanh & QL'
 WHEN 'Kỹ thuật và công nghệ' THEN 'Kỹ thuật & CN'
 ELSE COALESCE(m.field_group_name,'Chưa phân nhóm') END AS major_group,
 a.tuition_avg / 1000000.0 AS tuition_million
FROM delta.education.fact_admission a
LEFT JOIN delta.education.dim_major m ON a.major_key=m.major_key
WHERE a.tuition_unit='YEAR' AND a.tuition_status='PARSED'
 AND a.tuition_avg IS NOT NULL AND a.program_key IS NOT NULL
```

### v71_history_forecast

```sql
WITH latest AS (SELECT run_id FROM delta.ml.ml_runs WHERE model_selection='forecast' AND status='completed' ORDER BY created_at DESC,run_id DESC LIMIT 1),
f AS (
 SELECT origin_month, forecast_month, SUM(forecast_postings) AS postings
 FROM delta.ml.ml_labor_demand_forecast WHERE run_id IN (SELECT run_id FROM latest)
 GROUP BY 1,2
)
SELECT month AS forecast_month, 'Quan sát' AS period_type, mapped_jobs AS forecast_postings
FROM delta.ml.ml_mapping_coverage
WHERE run_id IN (SELECT run_id FROM latest) AND month <= (SELECT MAX(origin_month) FROM f)
UNION ALL
SELECT forecast_month, 'Dự báo' AS period_type, postings AS forecast_postings FROM f
```

## Kiểm tra gói

Đã mở lại ZIP, kiểm CRC và 40 YAML không trùng khóa, dữ liệu JSON lồng, 39 UUID duy nhất, 1 database, 12 dataset đều dùng, 25 chart và 1 dashboard. Đối chiếu đủ 25 vị trí duy nhất, 6 tab, tổ tiên, mỗi hàng rộng 12 đơn vị, không hàng trống, không còn 21.2 hoặc 21.4. Bốn KPI ở hàng con trực tiếp của GRID trước TABS. CSS giữ sáu nền pastel theo ID Markdown, bỏ hai selector cũ. Ba bộ lọc nguồn, địa phương và năm đăng tuyển chỉ áp dụng 01–03 và 10–13. KPI trường và các miền khác độc lập.

Đối chiếu mã [MainPreset](https://github.com/apache/superset/blob/4.1.2/superset-frontend/src/visualizations/presets/MainPreset.js), [isValidChild](https://github.com/apache/superset/blob/4.1.2/superset-frontend/src/dashboard/util/isValidChild.ts), [Timeseries](https://github.com/apache/superset/blob/4.1.2/superset-frontend/plugins/plugin-chart-echarts/src/Timeseries/transformProps.ts), [Bubble](https://github.com/apache/superset/blob/4.1.2/superset-frontend/plugins/plugin-chart-echarts/src/Bubble/buildQuery.ts) và [BoxPlot](https://github.com/apache/superset/blob/4.1.2/superset-frontend/plugins/plugin-chart-echarts/src/BoxPlot/buildQuery.ts). Chưa import, chưa kiểm tra ánh xạ ID sau import, trình duyệt, nhãn, tooltip, màu và thao tác chuyển tab. Đã dùng SELECT trên Trino cho SQL mới. Không chạy lại pipeline hoặc mô hình. Xem [truy vết nguồn trước lần đổi bố cục](../dashboard_data_source_verification.md) về giới hạn chứng từ gốc. Không đưa dữ liệu mẫu vào gói.

Bản sao `Labor_Market_Dashboard_V7.1.before_visual_refresh.zip` · SHA-256 `b987e7f28e530d1b29d7cdfc10df7b7d5b52b833a5146b7c2acde0281733ce54`

Kết quả `Labor_Market_Dashboard_V7.1.zip` · SHA-256 `4384e24d3c07c56fb09e67062844ecb8539bcd8ffb664487c2265429d1511ecc`
