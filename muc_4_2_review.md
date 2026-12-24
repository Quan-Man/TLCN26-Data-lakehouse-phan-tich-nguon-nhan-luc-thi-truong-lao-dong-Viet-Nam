# Hồ sơ đối chiếu mục 4.2

**Phạm vi ngày 23/12/2026.** Tệp độc lập `Bao_Cao_Muc_4_2_Ket_Qua_Phan_Tich.docx` thay phần 4.2, bắt đầu sau Bảng 4.1 và Hình 4.4. Có 21 hình (4.5–4.25) và hai bảng (4.2–4.3). Không tạo bìa, mục lục hoặc sửa báo cáo chính thức.

## Tài liệu và thứ tự ưu tiên

- `Bao_Cao_Hoan_Thien (1).docx`, §3.2, §3.4, §4.1 và §4.2. Dùng định dạng đoạn, Heading 2–4, kích thước trang, bảng và chú thích của bản này. Đối chiếu thêm `Bao_Cao_Do_An_Cap_Nhat_Dashboard.docx`, `Bao_Cao_Do_An_Hoan_Thien.docx`. Bản chính cũ trình bày Superset liên tục, chưa chia ba mục như bản mới.
- `KLTN - Xây dựng hệ thống phân tích việc làm tại Việt Nam (1).docx`, §4.2.1–4.2.2, các đoạn 1222–1251 trong document.xml (đếm w:p từ 0). Tham khảo cách đi từ tác vụ đến hình, ví dụ rồi nhận xét. Không đưa chức năng phân tích CV hoặc gợi ý việc làm của nhóm mẫu vào báo cáo này.
- `dashboard.docx` hiện có 26 ảnh. Đã xem trực tiếp toàn bộ theo quan hệ r:embed trong Word. Bản 14 ảnh quan sát trước khi tài liệu thay đổi không còn được dùng. Không căn cứ thứ tự tên tệp ZIP để chọn dashboard.
- Nguồn ưu tiên là Apache Superset trên máy, dashboard **Phân tích nguồn nhân lực và thị trường lao động Việt Nam Final**, id 32. Đọc quan hệ dashboards → dashboard_slices → slices → tables trong giao dịch chỉ đọc và lấy SQL các dataset. Truy vấn SELECT qua Trino 476 tại localhost:8085. Không thay đổi dashboard, SQL hay dữ liệu. Không sử dụng kết quả của dashboard Outlook 2027 thay thế cho ứng dụng.
- Đối chiếu `Labor_Market_Dashboard_V7.1.zip` và `Labor_Market_Dashboard_V7.2.zip`. Gói V7.2 có hệ mã 01–32 khác bản Final. Bản V7.1 trong ZIP cũng chưa đồng nhất với bản chạy. Trong Final, **17** là chỉ tiêu và lao động qua đào tạo. Tên bộ lọc địa phương vẫn có hậu tố cũ 18A, giá trị mặc định Hồ Chí Minh. **18A hiện là biểu đồ bong bóng doanh nghiệp**. Mã hình trong Word độc lập với mã chart.
- Hồ sơ cũ dùng để đối chứng phép tính gồm `dashboard_analysis_verified.md` (dòng 122–418 và các truy vấn từ dòng 658), `dashboard_report_content.md`, `reports/dashboard_data_limitations.md`, `reports/dashboard_data_source_verification.md`, `reports/dashboard_forecast_review.md`, `docs/ner_training_report.md`. Các bộ đếm cũ 138.518 cặp và 5.362 tin giao tiếp đã được thay bằng số liệu trực tiếp từ dataset Final.
- Đọc đối chiếu các lớp phân tích trong `sql/03_views_jobs.sql`, `sql/05_views_cross_source.sql`, `sql/07_views_job_skills.sql`. Định nghĩa dataset ảo là căn cứ trực tiếp vì không phải mọi biểu đồ đều truy vấn các view này. Nguồn Gold gồm delta.jobs, delta.education, delta.economic, delta.shared và delta.ml. Dữ liệu không lọc nguồn tuyển dụng, địa phương tuyển dụng hay năm đăng trừ điều kiện riêng của từng biểu đồ.

## Danh mục biểu đồ và bằng chứng

Các tên, ID và dataset sau lấy từ metadata đang chạy. Các điều kiện, đơn vị và nhận xét ở phần tiếp theo dùng cùng mã biểu đồ.

| ID | Tên trên Superset | Loại | Dataset |
|---:|---|---|---|
| 555 | 01 · Tổng số tin tuyển dụng | big_number_total | v7_jobs |
| 556 | 02 · Doanh nghiệp tuyển dụng | big_number_total | v7_jobs |
| 557 | 03 · Lương trung vị (triệu đồng) | big_number_total | v7_jobs |
| 558 | 04 · Trường khảo sát | big_number_total | v71_survey_schools |
| 560 | 06 · Cơ cấu lao động theo ngành (%) | echarts_timeseries_line | v7_economic |
| 561 | 07 · Tỷ lệ thất nghiệp (%) | echarts_timeseries_bar | v7_economic |
| 562 | 08 · Lao động qua đào tạo (%) | echarts_timeseries_scatter | v7_economic |
| 580 | 09 · Phân bố thu nhập bình quân của các địa phương theo vùng năm 2025 (nghìn đồng/tháng) | box_plot | v71_income_regions |
| 564 | 10 · 10 địa phương có nhiều tin nhất | echarts_timeseries_bar | v7_jobs |
| 565 | 11 · Trình độ học vấn trong tin tuyển dụng | pie | v7_jobs |
| 566 | 12 · Lương theo trình độ (triệu đồng) | box_plot | v7_jobs |
| 567 | 13 · Top 10 doanh nghiệp có nhiều tin nhất | echarts_timeseries_bar | v71_company_labels |
| 568 | 14 · Chỉ tiêu tuyển sinh theo năm | echarts_timeseries_line | v7_education |
| 578 | 15A · Cơ cấu chỉ tiêu tuyển sinh theo năm (%) | echarts_area | v71_quota_shares |
| 579 | 15B · Học phí theo nhóm ngành năm 2026 (triệu đồng/năm) | box_plot | v71_program_fees |
| 569 | 15 · Chỉ tiêu theo nhóm ngành năm 2026 | treemap_v2 | v7_education |
| 570 | 16 · Lương đăng tuyển và thu nhập thống kê (triệu đồng) | table | v7_regional |
| 583 | 17 Chỉ tiêu khảo sát và lao động qua đào tạo (2019–2025) | mixed_timeseries | v71_education_economy |
| 582 | 18A · Doanh nghiệp hoạt động và tin thu thập năm 2025 (cỡ điểm theo số doanh nghiệp đăng tin) | bubble_v2 | v71_enterprises_postings |
| 572 | 18 · Tỷ trọng tin tuyển dụng và chỉ tiêu đào tạo theo nhóm ngành (%) | echarts_timeseries_bar | v7_gap |
| 584 | 19 · Tỉ lệ kĩ năng cứng và kĩ năng mềm trong thị trường | pie | ds_job_skill_analysis_v4 |
| 574 | 20 · 10 kỹ năng được nhiều tin đề cập nhất | echarts_timeseries_bar | v71_skill_pairs |
| 585 | 21.3 - Nhu cầu kỹ năng theo lĩnh vực nghề nghiệp (%) | heatmap_v2 | ds_job_skill_by_industry_v4 |
| 575 | 21 - Top 10 kỹ năng cứng theo số tin | echarts_timeseries_bar | v71_skill_pairs |
| 581 | 22 - Top 10 kỹ năng mềm theo số tin | echarts_timeseries_bar | v71_skill_pairs |
| 6 | Lực lượng lao động và lao động có việc làm | echarts_timeseries_line | ds_economy_labour_employment |

## Phạm vi và kết quả xác minh

| Hình | Biến, cách tính và kết quả | Điểm cần lưu ý |
|---|---|---|
| 4.5 | 01–04. Toàn kỳ 17.508 job_id, 4.117 company_id, 9.498 tin có lương, approx_percentile(salary_midpoint_vnd/10⁶, 0.5) ≈ 16,93177 triệu đồng, 21 trường. | Tin không phải số người được tuyển. Có thể trùng đơn vị giữa các nguồn. |
| 4.6 | Đường theo năm 2015–2025, triệu người. Cộng 63 địa phương với ngành và nghề ALL. Lực lượng / việc làm năm 2019 là 55,77 / 54,66, năm 2021 là 50,56 / 49,07 và năm 2025 là 53,56 / 52,47. 06 dùng tỷ trọng quốc gia VN theo ngành, nông nghiệp 43,60 → 25,76%, chế biến 15,90 → 23,85%. | Không cộng hai đường. Không suy ra luồng di chuyển cá nhân từ thay đổi tỷ trọng. |
| 4.7 | 07–08. Trục địa phương và tỷ lệ %, 2025. Lạng Sơn 4,05%, ba nơi tiếp theo 3,97%. Qua đào tạo Hà Nội 54,89%, Đà Nẵng 52,36%, Quảng Ninh 44,02%. | Hai danh sách chọn top 10 riêng, không so sánh theo thứ tự dòng. |
| 4.8 | 09. Hộp theo 6 vùng, nghìn đồng/tháng. Tính trung vị trên 63 giá trị tỉnh. Đông Nam Bộ 9.742,02, Đồng bằng sông Hồng 9.425,70, Trung du và miền núi phía Bắc 6.465,07. Kiểm tra ngoại lệ bằng hàng rào 1,5 lần khoảng tứ phân vị với nội suy tuyến tính. | Hà Nội 12.133,15, Đà Nẵng 9.828,88 và Quảng Trị 6.085,16 nằm ngoài hàng rào vùng. Không phải phân phối thu nhập cá nhân hoặc bình quân gia quyền dân số. |
| 4.9 | 10–11. Số tin theo tỉnh và tỷ lệ theo trình độ. TP.HCM 5.996, Hà Nội 4.416, 1.792 chưa rõ địa phương. Đại học 9.104, cao đẳng 4.773, thiếu học vấn 1.603, không yêu cầu 314. | CareerViet 15.779 tin, ngày đăng 15/09–11/12/2026. Timviec365 1.729 tin, 30/04/2018–11/12/2026. Đây là ngày đăng, không phải lịch thu thập. |
| 4.10 | 12–13. Hộp lương theo trình độ, triệu đồng. Dùng trung vị chính xác từ đối soát L/L2 trong dashboard_analysis_verified.md, dòng 272. Đại học 20 trên 4.627 mẫu, cao đẳng 16,5 trên 2.776, THPT 12 trên 304, thạc sĩ 60 trên một mẫu. NH Quân Đội 1.863 tin, GD Đại Dương 388. | Không thay trung vị chính xác của nhóm bằng trung vị xấp xỉ ở KPI 03. Nhãn rút gọn là nhãn hiển thị. |
| 4.11 | 14–15. Chỉ tiêu 2019–2026 lần lượt 74.822, 76.744, 82.142, 83.543, 83.564, 91.470, 93.165, 101.808. Diện tích ô theo chỉ tiêu năm 2026. Ba nhóm đầu 34.067, 23.578 và 17.170. | Dùng quota_total_contribution. Xem jobs/gold/build_education_gold.py:243–246. Chỉ tiêu dùng chung chỉ đóng góp một lần. |
| 4.12 | 15A–15B. Tỷ trọng theo tổng mỗi năm. Kỹ thuật 27.563 → 34.067 nhưng 36,84% → 33,46%. Học phí triệu đồng/năm, chỉ YEAR và PARSED. 886 dòng, 885 mã. Trung vị CNTT 42,75 và kỹ thuật 34 theo đối chứng T/T2/T3, dashboard_analysis_verified.md:327. | Không quy đổi tùy ý mức thu theo tín chỉ. Không suy số người nhập học hoặc tốt nghiệp. |
| 4.13 và Bảng 4.2 | 16. Mẫu lương tối thiểu 10 theo địa phương năm 2025. Hà Nội 274, TP.HCM 158, Đà Nẵng 11, Bắc Ninh 13, Bình Dương 18. 17. Chọn Hồ Chí Minh, 9 trường, cột trái chỉ tiêu và đường phải tỷ lệ qua đào tạo 2019–2025. 2024 → 2025 là 36.396 → 36.098 và 37,46% → 39,39%. | Khác đối tượng và kỳ tích lũy. Biểu đồ 17 không đại diện toàn quốc. |
| 4.14 | 18. Hai thanh % theo nhóm năm 2025. 785 tin gán được đúng một nhóm từ 957 tin, 92.925 chỉ tiêu thuộc 8 nhóm chung. ENG 442 và 31.714, chênh +22,18 điểm phần trăm. SOC 82 và 15.493, chênh −6,23 điểm. | Trừ trên tỷ trọng chưa làm tròn. 240 chỉ tiêu sức khỏe ở ngoài tập chung. Không quy đổi thành số người thiếu. |
| 4.15 | 18A. 917 tin thuộc 43 địa phương. Hai trục logarit, kích thước theo số mã đăng tin, màu theo vùng. Hà Nội 164.783 doanh nghiệp hoạt động / 371 tin / 330 mã, TP.HCM 241.425 / 277 / 259. | 917, 785 và 474 là các tập khác điều kiện, không phải một phễu lọc. |
| 4.16 | 19–20. 98.777 cặp cứng, 38.032 cặp mềm trên 136.809 cặp. Thanh ngang đếm DISTINCT job_id theo tên. Giao tiếp 7.426, Excel 4.072, tiếng Anh 3.668. | 17.134 tin có liên kết trên 17.430 tin hiện diện. Không dùng tổng số cặp làm mẫu số tỷ lệ tin. |
| 4.17 | 21–22. Top 10 từng loại theo tin. Bán hàng 3.035, chăm sóc khách hàng 2.319, làm việc nhóm 2.808, đàm phán 2.742. | Truy vấn tên chuẩn không còn nhãn độc lập “Bán” trong dataset hiện hành. Không cộng lại số ở ảnh cũ. Ngoại ngữ thuộc kỹ năng cứng. |
| 4.18 và Bảng 4.3 | 21.3. Trục ngang 10 kỹ năng có nhiều tin trong mẫu có nghề. Trục dọc 8 lĩnh vực. Màu = 100 × số tin có kỹ năng trong lĩnh vực / số tin thuộc lĩnh vực. ECO 4.302/7.815 tin giao tiếp, ENG 348/1.808, SCI 2/3. | Không xếp hạng độ quan trọng qua màu mà bỏ qua quy mô. Không thấy chart lương theo kỹ năng hoặc xếp hạng kinh nghiệm trong Final. |

**Đầu ra của mô hình và phép tích hợp.** Đối chiếu `jobs/machine_learning/inputs.py:82–126`, `jobs/machine_learning/gap.py:34–36`, `data/ml_results/f8decafa095a417c94ed72ac31da190f/ml_training_gap.csv` và v7_gap. SQL lấy lần chạy gap hoàn thành gần nhất. Quy tắc ánh xạ tiêu đề của phép này khác bridge_job_occupation. Mục 3.4 và Bảng 3.36 đối chiếu với `data/ml_results/12338f86679848a8a9d58f4cf30a4707/ml_forecast_metrics.csv`. Kỳ +1, 16 cặp kiểm thử, MAE trung bình ba tháng 3,833, giữ tháng cuối 2,375 và Random Forest 2,827. Không dùng phiên bản thử nghiệm khác để công bố mô hình tốt hơn. Không có trang dự báo trên Streamlit.

## Streamlit đã kiểm tra

- `docker-compose.yml:264–276`, `streamlit_app/app.py:56–85`. Ứng dụng đang chạy tại http://127.0.0.1:8501. Đọc qua Trino, bộ nhớ đệm 300 giây. Nút Làm mới dữ liệu xóa bộ nhớ đệm và tải lại ứng dụng, không chạy DAG. Không thao tác nút này khi kiểm tra.
- Trang chủ, dòng 99–158. Truy vấn 17.430 tin và 4.117 mã công ty với seen_in_silver=true. 3.723 mã trong dim_skill hiện hành khác 3.722 mã có liên kết. Nối fact_job_posting, bridge_job_occupation và dim_occupation, giữ PROPOSED, còn 10.046 tin với 211 nghề. Theo ECO, ENG, SOC, IT, EDU, AGR, ART, SCI lần lượt 7.815, 1.808, 230, 146, 23, 11, 10, 3 tin. Chuyên viên khách hàng cá nhân có 951 tin từ 11 mã so với nhân viên kinh doanh 833 tin từ 489 mã.
- Tra cứu, dòng 77–88 và 159–182. Hai bộ chọn lĩnh vực và nghề. Thẻ Kỹ năng nối fact_job_skill với dim_skill hiện hành. Mỗi tỷ lệ lấy mẫu số là tất cả tin của nghề. Thẻ Việc làm dùng job_title, company_name, posted_date, source_url theo ngày giảm dần. Đã mở cả hai thẻ.
- So sánh, dòng 183–205. Hai nghề khác nhau. Số tin, mã nhà tuyển dụng, số tên kỹ năng cứng và mềm. Với từng tên kỹ năng, lấy tỷ lệ cao hơn giữa hai nghề, sau đó giữ tối đa 10 tên đứng đầu cho mỗi loại. AI Engineer có 7 tin, 5 mã, 33 và 3 kỹ năng. Account Manager có 13 tin, 12 mã, 47 và 25 kỹ năng theo ảnh nguồn 24. Python 7/7, Kubernetes 4/7. Giao tiếp 1/7 và 6/13. Kế toán tổng hợp 619 tin, 485 mã, 409 và 77 tên. Nhân viên kinh doanh 833 tin, 489 mã, 456 và 82 tên. Excel 358/619 và 162/833. Giao tiếp 114/619 và 492/833.
- Nguồn trực tiếp của ứng dụng là bảng Gold. Không tìm thấy chức năng chấm CV, dự báo, tính điểm tiềm năng, bộ lọc năm hay so sánh lương trên ba trang. NER là bước xử lý phía trước. Điểm F1 theo nhãn yếu trong mục 3.2 không đo độ chính xác đề xuất nghề.

## Ảnh và hướng dẫn chụp lại

Đã xem trực tiếp 26 ảnh ở `word/media/image1.png` đến `image26.png` trong `dashboard.docx` có SHA-256 `185614e82b5fa20053889b1bb78a8616960d5479db13c67360aca305bc0ffcb6`. Chỉ lấy phần nội dung cần đọc, không kéo giãn. Hình 4.5–4.18 dùng ảnh nguồn lần lượt 1, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 13, 12. Ảnh 1 tách hai phần. Ảnh 3 là phần hiển thị trọn nhãn vùng của biểu đồ 09, đối chiếu ảnh 2 và truy vấn 63 giá trị hiện tại. Chỉ lấy vùng biểu đồ trùng nội dung, không lấy tiêu đề phiên bản cũ.

Hình 4.19, 4.21, 4.22 dùng ảnh nguồn 16, 20 và 26. Các ảnh 14–15, 17–19, 21–25 được dùng đối chiếu, không chèn lặp các màn hình tương tự. Hình 4.20 và 4.23–4.25 là ảnh chụp trực tiếp từ ứng dụng đang chạy, không mô phỏng giao diện.

**Không còn vị trí bắt buộc bổ sung ảnh.** Khi dữ liệu cập nhật, có thể chụp lại theo các bước sau.

1. Superset → dashboard Final id 32. Để trống bộ lọc tin, chọn Hồ Chí Minh cho biểu đồ 17. Mở lần lượt năm thẻ. Chờ chạy xong, thu gọn bộ lọc, chụp đủ trục, nhãn vùng của 09, cột số mẫu của 16 và thang màu 21.3. Nếu cần tăng độ nét, ưu tiên chụp riêng biểu đồ 09 ở chế độ toàn màn hình. Không để lộ thanh địa chỉ hoặc thông tin người dùng.
2. Streamlit → Trang chủ. Chụp tám thẻ lĩnh vực và phần cơ cấu cùng top 10 nghề. Tra cứu nghề nghiệp → Công nghệ thông tin → AI Engineer → Kỹ năng. So sánh nghề nghiệp → chọn AI Engineer và Account Manager thuộc Kinh tế - Quản trị, cuộn đến Kỹ năng mềm.
3. Tra cứu nghề nghiệp → Kinh tế - Quản trị → Kế Toán Tổng Hợp. Chụp số liệu đầu trang và kỹ năng chuyên môn rồi chuyển sang Việc làm để chụp các cột tin. Trang So sánh → Kế Toán Tổng Hợp và Nhân Viên Kinh Doanh, chụp bảng bốn tiêu chí và thanh ghép. Chờ trạng thái đang chạy biến mất.

## Trước khi nộp

- Đã mở và render trong Microsoft Word, xem lại 14 trang, 21 hình có chú thích và 2 bảng. Đếm trang của tệp độc lập, không phải số trang cố định khi ghép. Cập nhật danh mục hình, bảng, mục lục và phân trang trong bản tổng sau khi thay mục cũ. Chú thích là văn bản theo mẫu Word của nhóm.
- Nếu nguồn thay đổi, kiểm tra lại thời gian đăng, tổng mẫu, tên chart và lần chạy gap. Không nối số liệu của hai lần truy vấn khác nhau. Giữ nguyên phạm vi 63 địa phương lịch sử, không diễn giải thành địa giới hiện tại.
- Nhãn nghề là đề xuất. Tin có đề cập kỹ năng chưa chứng minh đó là yêu cầu bắt buộc. Khi thảo luận chênh lệch đào tạo cần thêm dữ liệu tốt nghiệp, luồng dịch chuyển và số người thực tuyển nếu muốn kết luận về thiếu hụt.
