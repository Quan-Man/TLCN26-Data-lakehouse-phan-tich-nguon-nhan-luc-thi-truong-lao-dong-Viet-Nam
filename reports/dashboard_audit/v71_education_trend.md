# V7.1 · Đối chiếu tuyển sinh và lao động qua đào tạo

Kiểm tra ngày 22/12/2026 bằng SELECT trên Trino. Chọn A. Chart 18A giúp xem trong cùng một địa phương, chỉ tiêu của các trường khảo sát và tỷ lệ lao động qua đào tạo có cùng tăng hay đi khác hướng qua các năm. Chart 08 chỉ xếp hạng tỷ lệ năm 2025. Chart 14 tổng hợp chỉ tiêu toàn mẫu. Cả hai chưa trả lời câu hỏi này.

## Khôi phục có điều chỉnh

- Nguồn khôi phục `Labor_Market_Dashboard_V7.1.before_remove_chart17.zip`, tệp `datasets/Trino/v71_education_economy.yaml`. UUID cũ `7ed17185-b153-4316-aa7a-038543a0eb29`. SQL cũ chỉ lấy 2025, 9 địa phương và 93.165 chỉ tiêu. Không tái sử dụng Bubble Chart.
- Giữ tên v71_education_economy, UUID database Trino, catalog delta, schema metadata jobs, metric COUNT(*) và bốn cột province, schools, places, trained_pct. Các bảng SQL đều ghi đủ catalog.schema.table. Bỏ hai điều kiện cố định năm 2025, thêm year_label và location_key. UUID mới `e5ee2a67-2bf5-45bc-90b4-e23c39e792c5` vì thay đổi cấu trúc và phạm vi. Không ghi đè dataset đang tồn tại trên máy chủ.
- Chart `charts/chart_18A.yaml` có UUID `25d2c68a-c76e-4d97-9e6e-18ea30530e6f`. Dashboard dùng UUID và slug mới. Giữ nguyên số của 24 chart trước. 18 và 18A cùng hàng, mỗi chart 6/12 cột. 19 và 20 mỗi chart một hàng để đủ chỗ cho nhãn nhóm ngành và điểm địa phương. CSS và toàn bộ Markdown được giữ nguyên. Header chung ghi 2025 cho ba phân tích cũ, riêng 18A ghi rõ 2019–2025. Nếu năm chung thay đổi, rà lại tiêu đề.
- KPI và năm tab giữ nguyên. Ba bộ lọc tuyển dụng loại trừ 18A. Bộ lọc mới chỉ chọn một địa phương cho 18A, mặc định Hồ Chí Minh vì có nhiều trường nhất. Không thêm biểu đồ dự báo hoặc NER.

## Kết quả bốn phương án

|Phương án|Địa phương, năm và số quan sát sau ghép|Kết quả và quyết định|
|---|---|---|
|A · Tỷ lệ qua đào tạo|9 × 7 = 63|Tỷ lệ 13,38–54,89%. Mẫu trường ổn định. Chọn vì đối chiếu được hai xu hướng theo thời gian trong cùng địa phương.|
|B · Thu nhập|9 × 7 = 63|3.811,84–12.133,15 nghìn đồng/tháng. Chỉ báo danh nghĩa, chưa điều chỉnh giá. Đã có phân tích thu nhập tại 09 và 18.|
|C · Học phí và thu nhập|8 địa phương, 7 năm, 41/63 ô|3.675 quan sát chương trình–địa phương–năm có học phí YEAR, PARSED. Mỗi ô có 18–351 chương trình, trung vị xấp xỉ 8,9–33,4 triệu đồng/năm. Có lần lượt 6, 6, 6, 7, 6, 6, 4 địa phương theo năm. Không thay 22 ô thiếu bằng 0. Thu nhập tháng không đo ngân sách hộ.|
|D · Chỉ tiêu trên 1.000 người trong lực lượng lao động|9 × 7 = 63|Lực lượng 579,5–5.029,17 nghìn người. Chia chỉ tiêu cho giá trị theo nghìn người, thu được 1,85–16,54 chỉ tiêu/1.000 người, riêng 2025 là 2,57–16,54. So sánh chéo bị ảnh hưởng mạnh bởi số trường khảo sát.|

Dữ liệu tuyển sinh 2019–2025 có 6.000 khóa admission_fact_key riêng biệt, 21 university_key khác nhau và 21 cặp trường–địa phương. Không có khóa trường NULL, đóng góp NULL hay âm, hoặc học phí YEAR thiếu tuition_avg trong kỳ. Mỗi chuỗi kinh tế có 441 dòng và 441 cặp địa phương–năm khác nhau, không NULL. Sau ghép 63/63 cặp A là duy nhất, chỉ tiêu từ 2.000 đến 36.396, không có tỷ lệ ngoài 0–100. Không loại giá trị cực trị vì kích thước mẫu. Không có mẫu số 0 ở D. Năm 2026 chưa có đủ dữ liệu chung.

Đã so sánh mảng mã trường sắp xếp theo địa phương qua 7 năm. Mỗi nơi chỉ có một tập mã. Tổng chỉ tiêu qua 7 năm lần lượt là 74.822, 76.744, 82.142, 83.543, 83.564, 91.470, 93.165. Dùng quota_total_contribution để tránh tính lặp chỉ tiêu chung.

|Địa phương|Trường mỗi năm|Chỉ tiêu 2019 → 2025|Tỷ lệ 2019 → 2025|
|---|---:|---:|---:|
|Hồ Chí Minh|9|28.654 → 36.098|37,10% → 39,39%|
|Hà Nội|5|15.740 → 22.305|48,10% → 54,89%|
|An Giang|1|2.420 → 2.790|14,60% → 16,47%|
|Bình Dương|1|4.100 → 6.111|21,90% → 24,62%|
|Bình Định|1|4.813 → 5.026|19,20% → 26,25%|
|Cần Thơ|1|9.500 → 10.460|16,40% → 25,67%|
|Nghệ An|1|4.605 → 4.200|20,70% → 27,87%|
|Vĩnh Long|1|2.100 → 2.540|15,30% → 17,20%|
|Đà Nẵng|1|2.890 → 3.635|44,60% → 52,36%|

Tại Hồ Chí Minh, từ 2020 đến 2021 chỉ tiêu tăng từ 29.879 lên 32.899, nhưng tỷ lệ giảm từ 38,71% xuống 35,55%. Từ 2024 đến 2025, chỉ tiêu giảm 298 và tỷ lệ tăng 1,93 điểm phần trăm. Đọc hướng thay đổi theo từng trục, không so độ cao của cột và đường. Tỷ lệ đã ở đơn vị phần trăm, không nhân thêm 100.

Nơi đặt trường không cho biết nơi sinh viên làm việc. Chỉ tiêu là kế hoạch. Tỷ lệ qua đào tạo phản ánh lực lượng lao động địa phương thuộc nhiều lứa tuổi và trình độ. Không suy ra nguyên nhân, hiệu quả đào tạo hoặc mức đại diện toàn tỉnh. Mã trường ổn định chưa đảm bảo chương trình không đổi. Mã địa phương theo địa giới lịch sử của kho. Xem [truy vết nguồn](../dashboard_data_source_verification.md) về giới hạn chứng từ CSV, gồm phần giao với tệp sample tuyển sinh 2025. Không đọc tệp sample cho biểu đồ này.

## SQL trong gói

```sql
WITH edu AS (
 SELECT admission_year AS yr, location_key,
        COUNT(DISTINCT university_key) AS schools,
        SUM(quota_total_contribution) AS places
 FROM delta.education.fact_admission
 GROUP BY admission_year, location_key
), eco AS (
 SELECT d.year_number AS yr, f.location_key,
        MAX(CAST(f.indicator_value AS double)) AS trained_pct
 FROM delta.economic.fact_economic_statistics f
 JOIN delta.shared.dim_date d ON d.date_key = f.date_key
 JOIN delta.economic.dim_economic_indicator i ON i.indicator_key = f.indicator_key
 WHERE i.indicator_code = 'trained_labour_rate'
 GROUP BY d.year_number, f.location_key
 HAVING COUNT(*) = 1 AND COUNT(f.indicator_value) = 1
)
SELECT l.province_name AS province, CAST(a.yr AS varchar) AS year_label,
       a.location_key, a.schools, a.places, e.trained_pct
FROM edu a JOIN eco e ON a.yr = e.yr AND a.location_key = e.location_key
JOIN delta.shared.dim_location l ON a.location_key = l.location_key
WHERE l.location_code <> 'VN' AND a.places IS NOT NULL
```

Hai metric theo year_label, lần lượt cho cột trục trái và đường trục phải.

```sql
CASE WHEN COUNT(DISTINCT location_key) = 1 THEN MAX(places) END
CASE WHEN COUNT(DISTINCT location_key) = 1 THEN MAX(trained_pct) END
```

Đã chạy hai biểu thức với điều kiện province = 'Hồ Chí Minh' và nhận 7 cặp giá trị. Khi bỏ lọc trên mẫu 9 địa phương, cả hai trả NULL cả 7 năm. MAX lấy đúng một giá trị sau tổng hợp. Không tính bình quân tỷ lệ tỉnh.

## SQL kiểm chứng A–D

```sql
WITH edu AS (
 SELECT admission_year yr,location_key,count(*) records,count(DISTINCT university_key) schools,
 array_sort(array_agg(DISTINCT university_key)) roster,
 sum(quota_total_contribution) places,count_if(quota_total_contribution IS NULL) missing
 FROM delta.education.fact_admission GROUP BY 1,2
), prog AS (
 SELECT admission_year yr,location_key,program_key,avg(tuition_avg)/1000000.0 fee
 FROM delta.education.fact_admission WHERE tuition_unit='YEAR' AND tuition_status='PARSED' AND tuition_avg IS NOT NULL AND program_key IS NOT NULL GROUP BY 1,2,3
), fees AS (
 SELECT yr,location_key,count(*) samples,approx_percentile(fee,0.5) tuition FROM prog GROUP BY 1,2
), eco AS (
 SELECT d.year_number yr,f.location_key,i.indicator_code code,MAX(CAST(f.indicator_value AS double)) val
 FROM delta.economic.fact_economic_statistics f JOIN delta.shared.dim_date d ON f.date_key=d.date_key
 JOIN delta.economic.dim_economic_indicator i ON f.indicator_key=i.indicator_key
 WHERE i.indicator_code IN ('trained_labour_rate','average_monthly_income','labour_force')
 GROUP BY 1,2,3 HAVING count(*)=1 AND count(f.indicator_value)=1
)
SELECT l.province_name province,a.*,e.code,e.val,b.samples,b.tuition
FROM edu a JOIN eco e ON a.location_key=e.location_key AND a.yr=e.yr
JOIN delta.shared.dim_location l ON a.location_key=l.location_key
LEFT JOIN fees b ON a.location_key=b.location_key AND a.yr=b.yr WHERE l.location_code<>'VN'
```

Phân tích riêng từng code. C chỉ dùng average_monthly_income với samples dương. D dùng places / NULLIF(val,0) khi code là labour_force.

## Kiểm tra xuất

CRC đạt, 41 YAML không trùng khóa, JSON lồng đọc được, 40 UUID riêng biệt, đủ 25 vị trí, 13 dataset đều được sử dụng, 4 bộ lọc. So sánh từng byte 24 chart và 12 dataset đầu vào. Đối chiếu mã Superset 4.1.2 [MainPreset](https://github.com/apache/superset/blob/4.1.2/superset-frontend/src/visualizations/presets/MainPreset.js), [controlPanel](https://github.com/apache/superset/blob/4.1.2/superset-frontend/plugins/plugin-chart-echarts/src/MixedTimeseries/controlPanel.tsx), [buildQuery](https://github.com/apache/superset/blob/4.1.2/superset-frontend/plugins/plugin-chart-echarts/src/MixedTimeseries/buildQuery.ts) và [transformProps](https://github.com/apache/superset/blob/4.1.2/superset-frontend/plugins/plugin-chart-echarts/src/MixedTimeseries/transformProps.ts). Chưa import để xác nhận ánh xạ bộ lọc, hai trục, tooltip và độ vừa nhãn trên màn hình.

Bản sao `Labor_Market_Dashboard_V7.1.before_education_trend.zip` · SHA-256 `c742c2bd2491c25b3b21737ced8ca259edadf50fee9023e740fdfcf1e9589bbd`

Đầu ra `Labor_Market_Dashboard_V7.1.zip` · SHA-256 `98c84fb37e68d00866423788c3c4ee7c6ecb028eec98a113d5f3e9e725258305`
