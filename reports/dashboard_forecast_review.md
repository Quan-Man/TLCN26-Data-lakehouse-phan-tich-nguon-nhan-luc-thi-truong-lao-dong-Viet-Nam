# Đánh giá dự báo số tin tuyển dụng · V7.1

Ngày kiểm tra 22/12/2026. **Chọn phương án B, bỏ phần dự báo khỏi Dashboard chính.** Thực nghiệm cho thấy có thể dùng dữ liệu đã chuẩn hóa để lập chuỗi thời gian. Lịch sử ngắn, độ phủ thu thập chưa xác minh và kết quả kiểm thử thiếu nhất quán giới hạn khả năng dự báo. Mã nguồn, bảng Delta, mô hình và tệp kết quả đều được giữ nguyên.

## Dữ liệu và phạm vi

Mục tiêu là dự báo số tin thu thập có thể gán cho từng nhóm ngành trong ba tháng sau tháng gốc. Một tin có thể tuyển nhiều người. Số tin không đo trực tiếp số chỗ làm hay toàn bộ nhu cầu lao động.

Chọn từ delta.ml.ml_runs theo model_selection='forecast', status='completed', sắp created_at rồi run_id giảm dần. Lần chạy bda67041274e41fcb9e2475ae058e516 tạo ngày 19/12/2026 UTC. Tháng gốc mô phỏng là 12/2025. Quý I/2026 đã qua khi chạy mô hình. Đây là đánh giá hồi cứu.

- Tệp gốc trong `data/ml_results/bda67041274e41fcb9e2475ae058e516/` gồm config.json, inputs/jobs.csv, ml_runs.csv, ml_mapping_coverage.csv, ml_forecast_metrics.csv và ml_labor_demand_forecast.csv. Đã đối chiếu với các bảng tương ứng trong delta.ml và delta.jobs.fact_job_posting.
- Theo `jobs/machine_learning/inputs.py` dòng 10–22 và 77–149, kiểm tra job_fact_key duy nhất rồi gán tiêu đề khớp đúng một nhóm. Cấu hình candidate-local-groups-2025-title-review-v3. Trên 957 tin Timviec365 năm 2025 có 785 tin phân nhóm được (82,0%). Tổng tháng 01–12 lần lượt là 4, 58, 104, 83, 92, 58, 90, 81, 86, 53, 41, 35. Không có tin khớp trong một ô nhóm–tháng được mã hóa 0 trong mô hình. Độ phủ thu thập chưa được xác minh.
- Dấu kiểm tra trên chuỗi khóa, tiêu đề và ngày đăng sắp theo khóa giữa tệp và Trino trùng khớp cho 957 dòng năm 2025 và 132 dòng quý I/2026. Cả hai tập cùng nguồn. Không thấy dấu giả lập đã biết. Xem [truy vết Gold về dữ liệu thu thập](dashboard_data_source_verification.md). Không có căn cứ bảo đảm độ phủ ổn định giữa các kỳ.

## Lựa chọn mô hình

`jobs/machine_learning/forecast.py` dòng 48–155 dùng các tháng gốc trượt theo thời gian. Mỗi kỳ +1, +2, +3 có mục tiêu riêng. So sánh giữ nguyên tháng gốc, trung bình ba tháng và Random Forest (RF) khi đủ dữ liệu. Các biến đào tạo và kinh tế được ghép trễ hai năm cho mô hình ứng viên. Mô hình được chọn cuối cùng chỉ sử dụng số tin của ba tháng gần nhất.

Chọn MAE xác thực thấp nhất trước khi kiểm thử. Giữ hai tháng gốc cuối để kiểm thử, mỗi kỳ có 16 quan sát nhóm–tháng. Sai số theo tin mỗi nhóm, không phải sai số của tổng toàn thị trường. Dấu — chỉ trường hợp không có điểm đánh giá.

|Kỳ|Gốc xác thực 2025|MAE giữ nguyên|MAE RF|MAE trung bình 3 tháng|Gốc kiểm thử 2025|MAE giữ nguyên|MAE RF|MAE được chọn|RMSE được chọn|
|---|---|---:|---:|---:|---|---:|---:|---:|---:|
|+1|06–09|3,594|2,880|2,865|10–11|2,375|2,827|3,833|6,636|
|+2|03–07|4,250|—|3,133|09–10|4,188|—|5,438|10,100|
|+3|03–05|5,083|—|3,042|08–09|5,938|—|5,625|10,781|

Cả ba kỳ chọn moving_average_3, bản thân là phương pháp cơ sở. Trên kiểm thử, cách giữ nguyên có MAE thấp hơn ở +1 và +2. Trung bình ba tháng chỉ hơn ở +3 khoảng 0,313 tin mỗi nhóm. RF chỉ có kết quả ở +1. Không dùng điểm kiểm thử để chọn lại mô hình.

## Đối chiếu hồi cứu

Trino trả 24 cặp nhóm–tháng duy nhất. Mỗi nhóm có cùng dự báo trong cả ba tháng. Cột gốc lấy một lần. Đã áp lại quy tắc phân nhóm tiêu đề trong config.json để đếm tin quan sát cùng nguồn, không chạy mô hình. Không làm tròn trước khi cộng.

|Nhóm|Gốc 12/2025|Dự báo mỗi tháng 01–03/2026|Quan sát 01|02|03|
|---|---:|---:|---:|---:|---:|
|Kỹ thuật và công nghệ|21|22,33|14|12|38|
|Kinh doanh và quản lý|9|9,67|2|3|7|
|Máy tính và công nghệ thông tin|2|5,33|4|2|4|
|Khoa học xã hội|3|5,00|5|2|4|
|Nông lâm thủy sản và môi trường|0|0,67|1|0|1|
|Khoa học giáo dục|0|0|0|0|0|
|Nghệ thuật|0|0|0|0|0|
|Khoa học tự nhiên|0|0|0|0|0|
|Tổng|35|43|26|19|54|

Có 31, 32, 69 tin trước phân nhóm. Sau phân nhóm còn 99/132. Dự báo mỗi tháng bằng (53 + 41 + 35) / 3 = 43. Sai lệch dự báo trừ quan sát lần lượt +17, +24, −11 tin. Đây là đối chiếu bổ sung, tách biệt với kiểm thử trong bảng trên. Cả quý nằm trong tệp đầu vào lưu trữ nhưng nằm ngoài complete_months. Chưa chứng minh ánh xạ được xây dựng độc lập với dữ liệu quý này.

## Giá trị trình bày

- Biểu đồ đường theo nhóm có thể minh họa quy trình nhưng cả tám chuỗi đều phẳng trong ba tháng dự báo. Bảng coverage chỉ có tổng lịch sử tháng.
- Biểu đồ chênh lệch phần trăm không ổn định vì bốn nhóm có gốc bằng 0, hai nhóm khác chỉ có 2 và 3 tin. Không tính tăng trưởng khi mẫu số bằng 0.
- Bản đồ nhiệt lặp lại cùng một cột ba lần. Khác biệt về mức giữa các nhóm chủ yếu phản ánh cơ cấu ba tháng cuối. Không đủ căn cứ để kết luận khác biệt có ý nghĩa thống kê.

Khi bảo vệ, nên dùng ví dụ này để giải thích cách tạo tập phân tích từ Gold, tách thời gian và kiểm tra phương pháp cơ sở. Mở rộng số tháng và xác minh độ bao phủ từng nguồn là điều kiện cần trước khi dùng dự báo để hỗ trợ quyết định.