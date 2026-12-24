# Phạm vi và giới hạn dữ liệu · Dashboard V7.1

Bản 5 tab với KPI phía trên, kiểm tra ngày 22/12/2026. Thống kê dưới đây phản ánh lần kiểm tra trong repository và Trino. Các truy vấn động có thể trả kết quả khác sau khi dữ liệu được cập nhật.

**Cách đọc.** Dashboard đối chiếu số liệu kinh tế, tuyển sinh và tin đăng trong Data Lakehouse. Ba nguồn có đơn vị quan sát và mức độ bao phủ khác nhau. Việc dùng chung khóa địa phương, năm hoặc nhóm ngành giúp đối chiếu, chưa đủ để kết luận quan hệ nhân quả.

## 1. KPI phía trên thanh tab

- Tin và doanh nghiệp tính theo job_id và company_id riêng biệt. Có thể có nhiều tin cho một vị trí và nhiều vị trí trong một tin. Không dùng số tin đã thu thập làm quy mô toàn thị trường.
- Trường khảo sát được đếm theo university_key khi có bản ghi tuyển sinh trong cả kỳ, loại tên hoặc mã không xác định. Kiểm tra trước đó ghi nhận 21 trường trong giai đoạn 2019–2026. KPI truy vấn động. Không áp dụng bộ lọc tin tuyển dụng lên số trường.
- Lương là trung vị xấp xỉ của điểm giữa khoảng lương có đủ cận, đổi sang triệu đồng. Thiếu mức lương không được thay bằng 0. Chưa xác minh kỳ trả lương đồng nhất giữa các tin. Không gắn đơn vị tháng cho lương đăng tuyển. Xem `jobs/gold/build_jobs_gold.py:231–239`.

## 2. Kinh tế – Lao động

- Chuỗi thống kê dùng địa giới lịch sử 63 tỉnh, thành. Không diễn giải theo địa giới hiện tại. So sánh địa phương cố định năm 2025. Các đường xu hướng dùng năm có trong nguồn.
- Chart 05 cộng giá trị theo năm và chỉ báo, loại mã VN. Chart 06 lấy tỷ trọng công bố ở cấp quốc gia, không tự chuẩn hóa lại nếu thiếu ngành. Hai biểu đồ 07–08 lấy MAX theo tên địa phương và chỉ báo, giới hạn 10 dòng. Cần kiểm tra lại cấp địa lý nếu nguồn bổ sung dòng tổng. Thu nhập bình quân là chỉ báo thống kê theo tháng.
- Bộ lọc năm đăng tuyển chỉ áp dụng ngày đăng tin, không thay năm thống kê.

## 3. Tuyển dụng

- Trình độ lấy từ tin đăng. Phân bố lương theo trình độ dùng mẫu theo tin, có giới hạn truy vấn 50.000 dòng. Ngoại lệ trên biểu đồ hộp không tự động là dữ liệu sai.
- Chart 13 hiện tại là chart 17 gốc. Chart 13 gốc về địa phương nay là chart 10. Biểu đồ doanh nghiệp vẫn đếm COUNT(DISTINCT job_id) theo từng tên doanh nghiệp như bản trước. Tên trùng trong nguồn có thể đã gộp từ trước. KPI doanh nghiệp dùng mã nên số nhóm tên có thể khác số mã.
- Dataset `v71_company_labels` giữ cột company và thêm company_display riêng cho trục. Nhãn dài được viết tắt hoặc rút về 17 ký tự và dấu ba chấm. Khi có trùng nhãn, thêm thứ tự # theo tên gốc trước khi áp bộ lọc. Hậu tố có thể thay đổi nếu danh sách doanh nghiệp thay đổi. Nhãn viết tắt chỉ phục vụ đọc biểu đồ, không xác nhận pháp nhân.
- So sánh Trino trên toàn bộ mẫu cho 4.104 nhóm tên và 4.104 nhãn khác nhau, không nhóm nào đổi số tin. Độ dài tối đa sau rút gọn là 22 ký tự trên toàn bộ mẫu, 13 ký tự trong top 10. ECharts Timeseries Bar 4.1.2 dùng cùng giá trị danh mục dạng chuỗi cho nhãn và tooltip. Xem cột company khi cần tên đầy đủ.

|Nhãn hiển thị|Tên trong nguồn ở lần kiểm tra|Số tin|
|---|---|---:|
|NH Quân Đội|Ngân Hàng TMCP Quân Đội|1.863|
|GD Đại Dương|Công Ty CP Giáo Dục Đại Dương|388|
|VPBank|Ngân Hàng TMCP Việt Nam Thịnh Vượng - VPBANK|313|
|LPBank|Ngân hàng TMCP Lộc Phát Việt Nam (LPBank)|213|
|HDBank|Ngân hàng TMCP Phát triển TP.HCM (HDBank)|176|
|NH Quốc Tế VN|Ngân Hàng TMCP Quốc Tế Việt Nam|107|
|Sacombank|NGÂN HÀNG THƯƠNG MẠI CỔ PHẦN SÀI GÒN TÀI LỘC (SACOMBANK)|104|
|Bảo mật|Bảo mật|92|
|PVcomBank|Ngân hàng TMCP Đại Chúng Việt Nam - PVcomBank|87|
|HRchannels|Headhunter HRchannels Group|85|

## 4. Đào tạo

Số liệu phản ánh các trường được thu thập, không đại diện toàn bộ cơ sở đào tạo. Chỉ tiêu dùng chung chỉ đóng góp một lần qua quota_total_contribution. Không dùng chỉ tiêu để suy ra số người nhập học, tốt nghiệp hoặc lực lượng lao động thực tế. Xu hướng dùng các năm có dữ liệu, treemap dùng năm 2026. Xem `jobs/gold/build_education_gold.py:243–246`.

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

## 5. Phân tích tích hợp

- **Kinh tế và tuyển dụng.** Năm 2025, tổng hợp riêng từng nguồn theo location_key rồi nối. Thu nhập bình quân tháng chuyển từ nghìn sang triệu đồng. Lương đăng tuyển là trung vị điểm giữa, không rõ kỳ trả. Không lấy hiệu hai cột để kết luận chênh lệch thu nhập. Đợt kiểm tra trước ghi nhận 957 tin từ Timviec365, 588 có điểm giữa, còn 474 mẫu tại 5 địa phương có ít nhất 10 mẫu và ghép được dữ liệu kinh tế. Hà Nội và Hồ Chí Minh chiếm 432 mẫu.
- **Kinh tế và đào tạo.** Mỗi miền tổng hợp theo năm và location_key trước khi ghép. Năm 2025 có 9 địa phương và 93.165 chỉ tiêu, 7 địa phương chỉ có một trường trong mẫu. Nơi đặt trường không xác định nơi làm việc của sinh viên. Tỷ lệ qua đào tạo và chỉ tiêu phản ánh hai quần thể khác nhau.
- **Đào tạo và tuyển dụng.** Năm 2025, 8 nhóm ngành đã ánh xạ. demand_share dùng tổng 785 tin phân nhóm. training_share dùng 92.925 chỉ tiêu trực tiếp, loại chỉ tiêu dùng chung. Chênh 240 so với tổng Education xuất phát từ khác biệt phạm vi tính. Chênh lệch tỷ trọng không phải số lao động thiếu. Xem `jobs/machine_learning/inputs.py:121–125` và `jobs/machine_learning/gap.py:17–36`.
- Dataset v7_gap chọn lần chạy gap hoàn thành gần nhất theo created_at và run_id giảm dần. Mốc đã kiểm chứng là `f8decafa095a417c94ed72ac31da190f`, mapping `candidate-local-groups-2025-title-review-v3`. Khi có lần chạy mới, rà lại năm, phiên bản ánh xạ và mẫu số. Xem [đối soát liên miền](dashboard_audit/v71_research.md).

## 6. Kỹ năng

NER trích xuất và phân loại kỹ năng. Quy tắc hậu xử lý kiểm tra thực thể và SBERT gom tên tương tự cùng loại. Gold còn giữ 334 liên kết lịch sử. Không quy toàn bộ kết quả cho NER, không coi mọi kỹ năng được đề cập là bắt buộc.

- Top kỹ năng đếm tin duy nhất theo kỹ năng. Donut tính số cặp tin và kỹ năng. Một tin có thể đóng góp nhiều cặp. Giữ ngoại ngữ riêng, không ép vào cứng hoặc mềm.
- Các KPI đã chuyển ra khỏi giao diện. Lần kiểm tra Skills ghi nhận 17.204 trong 17.508 tin có liên kết, 3.717 mã kỹ năng và 138.518 cặp. Tỷ lệ 98,26% là độ phủ.
- Kết quả kiểm định riêng trên 84 văn bản và 825 thực thể ở checkpoint round_000500 là Precision 59,71%, Recall 80,48%, F1 68,56%. Chưa đánh giá toàn bộ chuỗi xử lý trên Gold. Xem [hồ sơ NER](dashboard_audit/v71_skills_ner.md).

## 7. Phạm vi sau khi chuyển sang năm tab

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

**23.** Biểu đồ gốc là dự báo, có ích để giải thích thí nghiệm nhưng không đủ cơ sở suy ra xu hướng. Xem [đánh giá dự báo](dashboard_forecast_review.md). Chọn B để khảo sát mức hiện diện của tin đăng tại nơi có quy mô doanh nghiệp khác nhau. A chỉ có 5 địa phương đạt ngưỡng 10 mẫu lương theo cách lọc 16, kỳ trả lương chưa thống nhất. C dùng lại cùng 9 địa phương khảo sát như 17. D đã có hai tỷ trọng trên 18.

Chart 23 mới dùng bubble_v2. X = MAX(firms) là doanh nghiệp hoạt động theo thống kê. Y = MAX(postings) là số tin riêng biệt. Cỡ điểm = MAX(advertisers) là số mã công ty có tin trong mẫu, màu theo vùng. Các MAX giữ nguyên giá trị tại từng điểm duy nhất. Cả hai trục dùng logarit để đọc được các địa phương có ít tin. Năm và địa phương nằm trong nhãn điểm.

Hai miền tổng hợp riêng trước khi ghép theo năm và location_key. Trino xác nhận 63 khóa kinh tế, 957 tin riêng biệt năm 2025 cùng từ Timviec365, 40 tin không xác định địa phương. Còn 917 tin tại 43 mã địa phương, mỗi mã một điểm và đều có vùng. Không gán 0 cho 20 địa phương thiếu điểm. Có 24 địa phương dưới 5 tin. Hà Nội có 164.783 doanh nghiệp và 371 tin, TP.HCM có 241.425 doanh nghiệp và 277 tin. Hai địa phương chiếm 648/917 tin. Thứ hạng doanh nghiệp và tin đăng có thể khác nhau. Không suy ra nhân quả, tỷ lệ doanh nghiệp tuyển dụng hoặc tổng nhu cầu thị trường. Địa giới theo khóa lịch sử của kho, chưa xác nhận độc lập mọi địa chỉ sau sáp nhập.

**Nguồn.** Một kết nối Trino. Đã đọc các dataset của delta.jobs, education, economic, shared và ml. Truy vấn mới chỉ dùng bảng Delta có tên đầy đủ. Không truy vấn trực tiếp tệp mẫu hay database examples. Trino xác nhận 936 dòng tuyển sinh năm 2025, 93.165 chỉ tiêu trong 9 địa phương. [Đối soát nguồn trước đây](dashboard_data_source_verification.md) phát hiện dữ liệu tuyển sinh 2025 giao với tệp sample cũ. Chưa đủ chứng cứ kết luận nguồn nào sao chép nguồn nào. Chưa có chứng từ phát hành độc lập cho toàn bộ CSV kinh tế và tuyển sinh. Không phát hiện dữ liệu giả đã xác nhận trong phần kiểm tra này.

|Vị trí|Các hàng biểu đồ|
|---|---|
|Phía trên Tabs|01, 02, 03, 04|
|Kinh tế và Lao động|05 · Lực lượng lao động và việc làm (nghìn người) • 06 · Cơ cấu lao động theo ngành (%)<br>07 · Tỷ lệ thất nghiệp (%) • 08 · Lao động qua đào tạo (%)<br>09 · Phân bố thu nhập bình quân của các địa phương theo vùng năm 2025 (nghìn đồng/tháng)|
|Tuyển dụng|10 · 10 địa phương có nhiều tin nhất • 11 · Trình độ học vấn trong tin tuyển dụng<br>12 · Lương theo trình độ (triệu đồng) • 13 · 10 doanh nghiệp có nhiều tin nhất|
|Đào tạo|14 · Chỉ tiêu tuyển sinh theo năm • 15 · Chỉ tiêu theo nhóm ngành năm 2026<br>15A · Cơ cấu chỉ tiêu tuyển sinh theo năm (%) • 15B · Học phí theo nhóm ngành năm 2026 (triệu đồng/năm)|
|Phân tích tích hợp|16 · Lương đăng tuyển và thu nhập thống kê (triệu đồng)<br>17 · Chỉ tiêu tuyển sinh và tỷ lệ lao động qua đào tạo (cỡ điểm theo số trường)<br>18 · Tỷ trọng tin tuyển dụng và chỉ tiêu đào tạo theo nhóm ngành (%)<br>23 · Doanh nghiệp hoạt động và tin thu thập năm 2025 (cỡ điểm theo số doanh nghiệp đăng tin)|
|Nhu cầu kỹ năng|19 · Cơ cấu liên kết tin và kỹ năng • 20 · 15 kỹ năng được nhiều tin đề cập nhất<br>21 · 10 kỹ năng cứng theo số tin • 22 · 10 kỹ năng mềm theo số tin|

Xem [SQL và kiểm tra cấu trúc](dashboard_audit/v71_five_tabs.md).
