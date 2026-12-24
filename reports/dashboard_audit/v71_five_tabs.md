# Dashboard V7.1 · Năm tab · 22/12/2026

## Trước thay đổi

|Chart|Loại|Dataset|Metric|Câu hỏi|
|---|---|---|---|---|
|08 · Lao động qua đào tạo (%)|echarts_timeseries_scatter|v7_economic|MAX(val)|Địa phương nào có tỷ lệ lao động qua đào tạo cao nhất năm 2025?|
|09 · Thu nhập bình quân (nghìn đồng/tháng)|echarts_timeseries_scatter|v7_economic|MAX(val)|Mười địa phương nào có thu nhập bình quân cao nhất năm 2025?|
|21 · 10 kỹ năng cứng theo số tin|table|v71_skill_pairs|COUNT(DISTINCT job_id)|Mười kỹ năng cứng nào xuất hiện trong nhiều tin nhất?|
|22 · 10 kỹ năng mềm theo số tin|table|v71_skill_pairs|COUNT(DISTINCT job_id)|Mười kỹ năng mềm nào xuất hiện trong nhiều tin nhất?|
|23 · Số tin đã phân nhóm theo tháng|echarts_timeseries_line|v71_history_forecast|SUM(forecast_postings)|Số tin đã phân nhóm biến động thế nào từ năm quan sát sang ba tháng dự báo?|

## Bố cục mới

|Vị trí|Các hàng biểu đồ|
|---|---|
|Phía trên Tabs|01, 02, 03, 04|
|Kinh tế và Lao động|05 · Lực lượng lao động và việc làm (nghìn người) • 06 · Cơ cấu lao động theo ngành (%)<br>07 · Tỷ lệ thất nghiệp (%) • 08 · Lao động qua đào tạo (%)<br>09 · Phân bố thu nhập bình quân của các địa phương theo vùng năm 2025 (nghìn đồng/tháng)|
|Tuyển dụng|10 · 10 địa phương có nhiều tin nhất • 11 · Trình độ học vấn trong tin tuyển dụng<br>12 · Lương theo trình độ (triệu đồng) • 13 · 10 doanh nghiệp có nhiều tin nhất|
|Đào tạo|14 · Chỉ tiêu tuyển sinh theo năm • 15 · Chỉ tiêu theo nhóm ngành năm 2026<br>15A · Cơ cấu chỉ tiêu tuyển sinh theo năm (%) • 15B · Học phí theo nhóm ngành năm 2026 (triệu đồng/năm)|
|Phân tích tích hợp|16 · Lương đăng tuyển và thu nhập thống kê (triệu đồng)<br>17 · Chỉ tiêu tuyển sinh và tỷ lệ lao động qua đào tạo (cỡ điểm theo số trường)<br>18 · Tỷ trọng tin tuyển dụng và chỉ tiêu đào tạo theo nhóm ngành (%)<br>23 · Doanh nghiệp hoạt động và tin thu thập năm 2025 (cỡ điểm theo số doanh nghiệp đăng tin)|
|Nhu cầu kỹ năng|19 · Cơ cấu liên kết tin và kỹ năng • 20 · 15 kỹ năng được nhiều tin đề cập nhất<br>21 · 10 kỹ năng cứng theo số tin • 22 · 10 kỹ năng mềm theo số tin|

## Phạm vi và lựa chọn

**08 và 09.** Giữ 08. Chart 09 đổi từ xếp hạng 10 địa phương sang phân bố của đủ 63 địa phương năm 2025. MAX(val) theo location_code trong economic_region trả một giá trị mỗi địa phương. Hộp Tukey so sánh độ phân tán, không dùng trọng số dân số hay suy ra bình quân chính thức của vùng. Đơn vị nghìn đồng/tháng theo dim_economic_indicator.

|Vùng|Địa phương Chart 09|Địa phương Chart 23|Tin Chart 23|
|---|---:|---:|---:|
|Đồng bằng sông Hồng|11|11|460|
|Trung du và miền núi phía Bắc|14|5|17|
|Bắc Trung Bộ và duyên hải miền Trung|14|11|58|
|Tây Nguyên|5|4|5|
|Đông Nam Bộ|6|6|352|
|Đồng bằng sông Cửu Long|13|6|25|

**21 và 22.** Hai chart thuộc tab kỹ năng. Giữ 21 dạng bảng cho nhãn dài và tra cứu số chính xác. Chart 22 dùng điểm ngang theo skill_name và COUNT(DISTINCT job_id), lọc skill_type = 'Kỹ năng mềm', giới hạn 10 giảm dần. Trino cho thấy giao tiếp có 5.362 tin và đàm phán 2.633, khoảng cách dễ thấy trên thang điểm chung. Giữ nguyên các nhãn gần nghĩa. Không cộng số tin giữa các kỹ năng.

**23.** Biểu đồ gốc là dự báo, có ích để giải thích thí nghiệm nhưng không đủ cơ sở suy ra xu hướng. Xem [đánh giá dự báo](../dashboard_forecast_review.md). Chọn B để khảo sát mức hiện diện của tin đăng tại nơi có quy mô doanh nghiệp khác nhau. A chỉ có 5 địa phương đạt ngưỡng 10 mẫu lương theo cách lọc 16, kỳ trả lương chưa thống nhất. C dùng lại cùng 9 địa phương khảo sát như 17. D đã có hai tỷ trọng trên 18.

Chart 23 mới dùng bubble_v2. X = MAX(firms) là doanh nghiệp hoạt động theo thống kê. Y = MAX(postings) là số tin riêng biệt. Cỡ điểm = MAX(advertisers) là số mã công ty có tin trong mẫu, màu theo vùng. Các MAX giữ nguyên giá trị tại từng điểm duy nhất. Cả hai trục dùng logarit để đọc được các địa phương có ít tin. Năm và địa phương nằm trong nhãn điểm.

Hai miền tổng hợp riêng trước khi ghép theo năm và location_key. Trino xác nhận 63 khóa kinh tế, 957 tin riêng biệt năm 2025 cùng từ Timviec365, 40 tin không xác định địa phương. Còn 917 tin tại 43 mã địa phương, mỗi mã một điểm và đều có vùng. Không gán 0 cho 20 địa phương thiếu điểm. Có 24 địa phương dưới 5 tin. Hà Nội có 164.783 doanh nghiệp và 371 tin, TP.HCM có 241.425 doanh nghiệp và 277 tin. Hai địa phương chiếm 648/917 tin. Thứ hạng doanh nghiệp và tin đăng có thể khác nhau. Không suy ra nhân quả, tỷ lệ doanh nghiệp tuyển dụng hoặc tổng nhu cầu thị trường. Địa giới theo khóa lịch sử của kho, chưa xác nhận độc lập mọi địa chỉ sau sáp nhập.

**Nguồn.** Một kết nối Trino. Đã đọc các dataset của delta.jobs, education, economic, shared và ml. Truy vấn mới chỉ dùng bảng Delta có tên đầy đủ. Không truy vấn trực tiếp tệp mẫu hay database examples. Trino xác nhận 936 dòng tuyển sinh năm 2025, 93.165 chỉ tiêu trong 9 địa phương. [Đối soát nguồn trước đây](../dashboard_data_source_verification.md) phát hiện dữ liệu tuyển sinh 2025 giao với tệp sample cũ. Chưa đủ chứng cứ kết luận nguồn nào sao chép nguồn nào. Chưa có chứng từ phát hành độc lập cho toàn bộ CSV kinh tế và tuyển sinh. Không phát hiện dữ liệu giả đã xác nhận trong phần kiểm tra này.

## SQL Virtual Dataset đã kiểm tra bằng Trino

### 09 · v71_income_regions

```sql
SELECT d.year_number AS yr,l.location_code,l.province_name AS province,l.economic_region,CAST(f.indicator_value AS double) AS val
FROM delta.economic.fact_economic_statistics f
JOIN delta.shared.dim_date d ON d.date_key=f.date_key
JOIN delta.shared.dim_location l ON l.location_key=f.location_key
JOIN delta.economic.dim_economic_indicator i ON i.indicator_key=f.indicator_key
WHERE d.year_number=2025 AND i.indicator_code='average_monthly_income' AND l.location_code<>'VN'
```

### 22 · v71_skill_pairs

```sql
WITH pairs AS (
 SELECT DISTINCT f.job_id, f.skill_id, f.skill_key
 FROM delta.jobs.fact_job_skill f
 WHERE f.job_id IS NOT NULL AND f.skill_id IS NOT NULL
), labels AS (
 SELECT p.job_id,p.skill_id,
        COALESCE(NULLIF(TRIM(s.canonical_name),''),p.skill_id) AS skill_name,
        CASE UPPER(TRIM(s.skill_type))
          WHEN 'HARD_SKILL' THEN 'Kỹ năng cứng'
          WHEN 'SOFT_SKILL' THEN 'Kỹ năng mềm'
          WHEN 'LANGUAGE' THEN 'Ngoại ngữ'
          ELSE 'Khác hoặc chưa rõ' END AS skill_type
 FROM pairs p LEFT JOIN delta.jobs.dim_skill s
 ON p.skill_key=s.skill_key AND p.skill_id=s.skill_id
)
SELECT job_id,skill_id,skill_type,
 CASE WHEN MIN(skill_id) OVER (PARTITION BY skill_name) <> MAX(skill_id) OVER (PARTITION BY skill_name)
 THEN concat(skill_name,' (',skill_type,')') ELSE skill_name END AS skill_name
FROM labels
```

### 23 · v71_enterprises_postings

```sql
WITH jobs AS (
 SELECT year(posted_date) AS yr, location_key, count(DISTINCT job_id) AS postings,count(DISTINCT company_id) AS advertisers
 FROM delta.jobs.fact_job_posting WHERE year(posted_date)=2025
 GROUP BY 1,2
), eco AS (
 SELECT d.year_number AS yr,f.location_key,MAX(CAST(f.indicator_value AS double)) AS firms
 FROM delta.economic.fact_economic_statistics f
 JOIN delta.shared.dim_date d ON d.date_key=f.date_key
 JOIN delta.economic.dim_economic_indicator i ON i.indicator_key=f.indicator_key
 WHERE d.year_number=2025 AND i.indicator_code='enterprise_count'
 GROUP BY 1,2 HAVING COUNT(*)=1 AND COUNT(f.indicator_value)=1
)
SELECT l.location_code,concat(l.province_name,' (',CAST(e.yr AS varchar),')') AS province,l.economic_region,e.yr,e.firms,j.postings,j.advertisers
FROM eco e JOIN jobs j ON j.location_key=e.location_key AND j.yr=e.yr
JOIN delta.shared.dim_location l ON l.location_key=e.location_key
WHERE l.location_code<>'VN' AND j.postings>0
```

## Kiểm tra gói

25 → 25 chart, 12 → 13 dataset. Bỏ dataset dự báo khỏi ZIP, thêm hai dataset. UUID và slug Dashboard mới, ba chart thay đổi có UUID mới. 22 YAML chart khác giữ nguyên từng byte. Kiểm CRC, 41 YAML, JSON lồng, 40 UUID duy nhất, 25 vị trí đúng tab và hàng rộng 12. Bộ lọc nguồn, địa phương và năm đăng tin vẫn chỉ áp dụng 01–03 và 10–13. Không còn tab dự báo, 21.2, 21.4 hoặc dataset thừa.

Dùng plugin đã có trong bản trước, đối chiếu [MainPreset 4.1.2](https://github.com/apache/superset/blob/4.1.2/superset-frontend/src/visualizations/presets/MainPreset.js) và [kiểm tra plugin trước đó](v71_visual_refresh.md). Chưa import hoặc kiểm tra nhãn, tooltip, bộ lọc và trục log trên trình duyệt.

Bản sao `Labor_Market_Dashboard_V7.1.before_five_tabs.zip` · SHA-256 `4384e24d3c07c56fb09e67062844ecb8539bcd8ffb664487c2265429d1511ecc`

Gói `Labor_Market_Dashboard_V7.1.zip` · SHA-256 `826a18255157e3c808e4097e89d5131584f6649fb89a9cd730f1bf396b79ea59`
