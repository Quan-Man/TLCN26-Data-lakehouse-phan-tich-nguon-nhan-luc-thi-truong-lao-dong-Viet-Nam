# Kiểm chứng Dashboard phục vụ mục 4.2

Ngày đối chiếu 22/12/2026. Đây là hồ sơ kiểm chứng riêng, không phải nội dung thay cho bản Word. Giữ nguyên **4.2. XÂY DỰNG HỆ THỐNG TRỰC QUAN HÓA PHÂN TÍCH NGUỒN NHÂN LỰC VÀ THỊ TRƯỜNG LAO ĐỘNG.** ở P2769, trang 126 theo mục lục đã lưu. P là vị trí w:p đếm từ 1 kể cả ô bảng và đoạn trống. Không có tiêu đề con trong P2770–2812. Tên các bảng tra cứu dưới đây chỉ dùng trong hồ sơ này.

**Kết luận sử dụng.** Bốn KPI khớp số trên ảnh sau làm tròn. ZIP có một Dashboard, bốn KPI ngoài thanh tab, năm tab, 25 chart và 13 Virtual Dataset. Ảnh rời ghi V7.1 nhưng một số mã biểu đồ khác ZIP. Năm ảnh trong bản thảo mô tả một cấu hình khác. Không dùng tên phiên bản làm bằng chứng ba tài liệu đồng nhất. Ưu tiên ghép theo tiêu đề, dữ liệu, đơn vị và trục.

**Điểm quan trọng nhất để viết tiếp.** Cùng năm 2025 có 957 tin toàn nguồn, 917 tin nối được với địa phương kinh tế, 785 tin ánh xạ được nhóm ngành và 474 mẫu lương đủ điều kiện ở năm địa phương. Đây là các tập chọn theo tiêu chí khác nhau, không phải một chuỗi loại dần. Tương tự, 93.165 chỉ tiêu toàn mẫu và 92.925 chỉ tiêu đối sánh ngành khác nhau đúng 240 chỉ tiêu Sức khỏe. Truy vấn C2–C4 không ủng hộ việc giải thích phần chênh 2025 bằng chỉ tiêu dùng chung.

## Tài liệu và cách đọc bằng chứng

- `NHÓM 3_TLCN_KTDL_XÂY DỰNG DATA LAKEHOUSE PHÂN TÍCH NGUỒN NHÂN LỰC VÀ THỊ TRƯỜNG LAO ĐỘNG TẠI VIỆT NAM.docx` — bản thảo, toàn bộ mục 4.2, năm hình và nội dung liên quan.
- `dashboard.docx` — 14 ảnh theo quan hệ nhúng, không theo thứ tự tên PNG.
- `Labor_Market_Dashboard_V7.1.zip` — YAML kết nối, dataset, chart, bộ lọc, CSS và bố cục.
- `report_structure_review.md` — mốc 127 tiêu đề và nhận định cần đối chiếu.
- Đọc thêm mã và hồ sơ có đường dẫn tại phần truy vết. Dữ liệu SQL được kiểm tra bằng SELECT trên Trino, không dùng mật khẩu hay địa chỉ máy chủ trong tài liệu. Tệp nguồn được kiểm CRC và SHA-256 theo loại tệp.
- **Ảnh** là quan sát trực tiếp, k là nghìn, không phục hồi số chính xác từ độ dài cột. **SQL** là kết quả tại thời điểm kiểm tra, ở phạm vi mặc định của ZIP. **Nhận xét** là phép so sánh từ số đã có. Dùng dấu chấm tách hàng nghìn, dấu phẩy thập phân trong lời văn. CSV và mã SQL giữ quy ước của hệ thống.
- Trích xuất trong bộ nhớ bằng word/document.xml → a:blip r:embed → word/_rels/document.xml.rels → word/media. Đã xem đủ 14 ảnh. Không chỉnh sửa ảnh, không lưu ảnh rời. Ảnh có phần thanh trình duyệt hoặc thông tin phiên, cần kiểm tra trước khi công bố. Không chép các thông tin đó vào hồ sơ.
- Thanh lọc thu gọn nên không xác nhận được giá trị lọc từ các ảnh. Huy hiệu trên ảnh 9 chỉ cho biết có lọc. Cấu hình mặc định của ZIP được mô tả riêng dưới đây. Chưa xác nhận hai ảnh có cùng trạng thái chỉ vì số KPI trùng.

## Sổ ảnh theo thứ tự xuất hiện trong dashboard.docx

Cột mã ghi số trên ảnh, dấu → chỉ số trong ZIP khi khác nhau. Xem phiếu đúng mã ZIP bên dưới để tra tên đầy đủ, trục, chú giải, thời gian và đơn vị. Khi ảnh chỉ có một phần chart, các trường còn lại đến từ YAML, không phải số đọc được từ ảnh. Chú thích đề xuất chưa đánh số. Tên image trong cột vị trí cuối là ảnh **cũ của bản thảo chính**.

|Ảnh / PNG|Tab|Chart nhìn thấy|Đọc trực tiếp, phần bị cắt|Chú thích đề xuất|Vị trí hiện hữu và ảnh cũ|Độ rõ và cách dùng|
|---|---|---|---|---|---|---|
|1 · image3.png|Kinh tế và Lao động|01–04, phần trên 05–06|Bốn thẻ 17.508 tin, 4.117 doanh nghiệp, 16,93 triệu đồng, 21 trường. Thấy đầu hai miền theo năm, chưa đủ để đọc chuỗi.|Các chỉ số về mẫu tin tuyển dụng và trường khảo sát|P2779–2781, thay image33|Rõ KPI. Dùng một trong hai ảnh 1 và 12, không gán năm 2026 cho toàn bộ.|
|2 · image7.png|Kinh tế và Lao động|05–06, phần trên 07–08|Hai đường gần nhau cùng giảm năm 2021 rồi phục hồi. Miền dưới của cơ cấu thu hẹp. Chú giải ngành có nhiều trang.|Lực lượng lao động, việc làm và cơ cấu ngành giai đoạn 2015–2025|P2783–2785, thay phần xu hướng của image44|Rõ xu hướng, nhãn ngành chưa đủ. Ưu tiên cho 05–06.|
|3 · image6.png|Kinh tế và Lao động|07–08, phần trên 09|Mười cột thất nghiệp khá sát nhau. Hai điểm Hà Nội và Đà Nẵng trên 50%. Nhãn vùng ở dưới bị cắt.|Tỷ lệ thất nghiệp và lao động qua đào tạo tại các địa phương đứng đầu năm 2025|P2783–2786, cùng vị trí image44|Tốt cho 07–08. Không lấy thứ tự trục làm thứ hạng.|
|4 · image12.png|Kinh tế và Lao động|Cuối 07–08, 09|Sáu hộp thu nhập có trung tâm và độ trải khác nhau, có điểm rời. Trục đứng rút gọn k.|Phân bố thu nhập bình quân của tỉnh, thành trong từng vùng năm 2025|P2783–2786, cùng vị trí image44|Đủ nhãn vùng. Dùng khi bàn về phân bố, không đọc tứ phân vị bằng mắt.|
|5 · image4.png|Tuyển dụng|10–11, tên 12–13|Hồ Chí Minh khoảng 6k, Hà Nội 4,42k. Đại học 52,00%, cao đẳng 27,26%, thiếu thông tin 9,16%, trung cấp 7,23%.|Địa phương và trình độ học vấn trong mẫu tin tuyển dụng|P2786–2788, không có ảnh cũ tương đương|Rõ hai biểu đồ chính, chú giải tròn phân trang. Dùng làm căn cứ phía tuyển dụng.|
|6 · image2.png|Tuyển dụng|Cuối 10–11, 12–13|Các điểm lương cao đến khoảng 200 triệu. NH Quân Đội 1.863, GD Đại Dương 388, VPBank 313 tin.|Phân bố lương theo trình độ và doanh nghiệp có nhiều tin đăng|P2786–2788, không tương ứng trực tiếp ảnh cũ|Trục dưới thưa, cần SQL cho nhóm nhỏ. Chỉ dùng phần phân tích mới so với ảnh 5.|
|7 · image10.png|Đào tạo|14–15, tên 15A–15B|Đường tăng qua 2019–2026. Treemap 2026 ghi khoảng 34,1k kỹ thuật, 23,6k kinh doanh, 17,2k xã hội.|Chỉ tiêu tuyển sinh qua các năm và cơ cấu nhóm ngành năm 2026|P2787–2788, bổ trợ trước image43|Rõ xu hướng, ô nhỏ thiếu tên. Cần đối chiếu tổng với 14.|
|8 · image13.png|Đào tạo|Cuối 14–15, 15A→16, 15B→17|Miền 100% và hộp học phí 2026. Có điểm đến 100 triệu/năm, một số nhãn rút gọn.|Chuyển dịch cơ cấu chỉ tiêu và phân bố học phí theo nhóm ngành|P2787–2788, không thay trực tiếp biểu đồ đối sánh|Khá rõ, chú giải nhiều trang. Giữ nếu phân tích cơ cấu hoặc cỡ mẫu.|
|9 · image9.png|Phân tích tích hợp|16→18, 18A, tên 18→19|Bảng năm dòng, Hà Nội 274 mẫu, 17,67 và 12,13 triệu. Cột xanh và đường hồng 2019–2025. Huy hiệu lọc 1 trên 18A.|Đối chiếu lương với thu nhập năm 2025 và xu hướng chỉ tiêu với lao động qua đào tạo 2019–2025|P2789–2792, thay một phần image43 và nội dung lương của image44|Ưu tiên. Không đọc được tên địa phương được chọn. Header năm 2025 không bao trùm trục 18A.|
|10 · image14.png|Phân tích tích hợp|18→19, đầu 23→20|Cặp thanh xanh lam tuyển dụng, xanh mint đào tạo. Kỹ thuật và công nghệ có thanh tin dài hơn rõ nhất.|Tỷ trọng tin đã phân nhóm và chỉ tiêu trực tiếp theo nhóm ngành năm 2025|P2789–2792, thay đối sánh ngành của image43|Ưu tiên. Tỷ lệ chính xác lấy từ C, không ước lượng theo chiều dài.|
|11 · image11.png|Phân tích tích hợp|Cuối 18→19, 23→20|Hai điểm lớn tách khỏi nhóm tập trung phía trái. Hai thang log, chú giải vùng ở rìa ảnh trước.|Doanh nghiệp hoạt động và tin thu thập theo địa phương năm 2025|P2789–2792, thay phần địa phương của image43|Ưu tiên cùng ảnh 10. Không có tooltip xác định tỉnh, cần D.|
|12 · image8.png|Nhu cầu kỹ năng|01–04, đầu 19→21, 20→22|Bốn KPI lặp lại đúng số ảnh 1 khi đổi tab. Thấy phần đầu donut và xếp hạng.|Các KPI dùng chung khi chuyển sang phân tích kỹ năng|P2779 hoặc P2795, trùng image33 về chức năng|Dự phòng. Không dùng đồng thời với ảnh 1 chỉ để lặp KPI.|
|13 · image1.png|Nhu cầu kỹ năng|19→21, 20→22, đầu 21→23 và 22→24|Donut khoảng 99,9k cứng và 38,7k mềm. Giao tiếp 5.362, Excel 3.814. Chú giải còn có ngoại ngữ.|Cơ cấu liên kết tin–kỹ năng và 15 kỹ năng phổ biến trong mẫu|P2795–2798, thay image47 về nhu cầu kỹ năng|Rõ cặp trên. Không chứng minh khoảng cách với chương trình học.|
|14 · image5.png|Nhu cầu kỹ năng|Cuối 19→21, 20→22, 21→23, 22→24|Bảng kỹ năng cứng, điểm tím kỹ năng mềm. Giao tiếp 5.362, đàm phán 2.633. Có thanh cuộn trong bảng.|Mười kỹ năng cứng và mười kỹ năng mềm theo số tin đề cập|P2795–2798, bổ trợ image47|Dùng cho so sánh trong từng loại. Dòng cuối bảng sát mép, xác nhận lại qua R4.|

**Cách giảm trùng.** Dùng ảnh 1 cho KPI, 2 cho xu hướng, 3–4 cho khác biệt địa phương nếu cần đọc hộp. Dùng 5 và 7 làm nền cho đối sánh. Chỉ dùng thêm 6 và 8 khi bàn riêng về lương và học phí. Ưu tiên 9–11 vì mỗi hình cung cấp một phần mới của phân tích tích hợp. 13 cho cơ cấu và danh sách chung, 14 khi cần tách hai loại. 12 dự phòng. Không có ảnh mới tương ứng image41.png. Không suy ảnh bị lỗi tải chỉ vì cuộn màn hình.

## Đối chiếu phạm vi báo cáo chính

|Đoạn hiện tại|Trạng thái|Giữ, kiểm tra hoặc điều chỉnh khi viết tiếp|
|---|---|---|
|P2770–2775|Giữ có điều kiện|Gold, Trino, Superset và ba miền vẫn phù hợp. Phân biệt trường dữ liệu có trong hệ thống với chỉ tiêu thực sự đưa lên chart. Không thấy biểu đồ tăng trưởng kinh tế hoặc kỹ năng chương trình học trong gói.|
|P2776|Cập nhật|Mô tả bốn nhóm đến dự báo khác với năm tab. Dùng bố cục kiểm chứng ở trên. Đừng nhầm ba miền nguồn với năm tab hiển thị.|
|P2777–2781, image33|Thay căn cứ ảnh, bổ sung số|Ảnh cũ có sáu KPI, gồm 10.717 tin gắn năm 2026, chỉ tiêu 101.808 và chỉ báo kinh tế 2025. Bốn KPI hiện tại tính trên các phạm vi khác. Giữ ý nghĩa tổng quan, kiểm tra đơn vị và mẫu theo 01–04.|
|P2782–2786, image44|Phân tích sâu|Ảnh cũ trộn cơ cấu, lương, thu nhập và xu hướng. 05–09 hiện dùng kinh tế và chiều chung, đối chiếu lương nằm ở 18. Phân biệt tổng người với tỷ lệ, số theo tỉnh với số cấp VN.|
|P2787–2792, image43|Giữ câu hỏi, cập nhật minh chứng|Đối chiếu hình 9–11 với 18, 18A, 19, 20. Phân biệt ghép địa phương với ánh xạ ngành và mẫu số từng miền. 10–17 là bằng chứng phía tuyển dụng và đào tạo. Không có vị trí riêng mang tên các tab này trong dàn ý.|
|P2793–2798, image47|Không đủ căn cứ cho một phần nội dung|Giữ vai trò trích xuất, chuẩn hóa và đếm tin. Chưa có chart so chương trình học với tin, ma trận khoảng cách hoặc lương theo kỹ năng. Xem R5 và X5 trước khi dùng từ yêu cầu hay thiếu kỹ năng.|
|P2799–2803, image41|Lệch phiên bản|Ảnh và lời cũ nói về dự báo, cận và nhóm địa phương. V7.1 không có các biểu đồ này. Không gán đồ thị cũ cho thí nghiệm hiện hành. Chỉ đánh dấu cần xác minh, chưa xóa nội dung.|
|P2804–2812|Không có tiêu đề có chữ|Không coi các đoạn trống là chỗ dành sẵn cho tiểu mục mới.|

Tránh lặp mục tiêu và phạm vi ở phần mở đầu P291, 319, 329, lý thuyết Lakehouse và NLP ở Chương 1, DFD và kiến trúc ở 2.2–2.3, bảng công cụ P664–679 và mô hình 2.5. Chương 3 đã có pipeline, xử lý gia tăng, NER và thực nghiệm. 4.1.2 P2766 đã giải thích vai trò Superset. Mục 4.2 cần bằng chứng và nhận xét thay vì lặp hướng dẫn triển khai. Kiểm tra nhất quán với P2816, 2821, 2828, 2833–2839 khi biên tập. Đặc biệt P1998 ghi 11.461 bản ghi ở một đợt tiếp nhận, chưa đủ cơ sở so như chuỗi tăng trưởng với KPI 17.508.

## Cấu hình và phạm vi bộ lọc

Database `Trino`, trình điều khiển `trino`. UUID kết nối trong ZIP `ee187832-ef15-48ed-89e0-faf43496fc69`. Dashboard `Phân tích nguồn nhân lực và thị trường lao động Việt Nam | V7.1`, UUID `5fd1e1ea-9dd8-401e-8c1e-5bd91a0f2df5`. Các dataset cùng database. Bảng tra bên dưới lấy từ metadata.native_filter_configuration và position, không suy từ ảnh.

|Bộ lọc|Cột|Giá trị ban đầu|Chart thực sự trong phạm vi|
|---|---|---|---|
|Nguồn tuyển dụng|source_name|Không đặt|01, 02, 03, 10, 11, 12, 13|
|Địa phương tuyển dụng|province|Không đặt|01, 02, 03, 10, 11, 12, 13|
|Năm đăng tuyển|job_year|Không đặt|01, 02, 03, 10, 11, 12, 13|
|Địa phương khảo sát · 18A|province|Hồ Chí Minh|18A|

Bộ lọc tin không đổi KPI trường. Năm đăng tin không lọc toàn bộ tab kinh tế, kỹ năng hay phần liên miền. Không mặc định một ảnh đã áp dụng bộ lọc của ảnh khác. Năm chụp màn hình và thời điểm thu thập chính xác của từng nguồn không thể xác định chỉ bằng ngày đăng.


## Truy vết nguồn và rủi ro dữ liệu thử

**Phạm vi xác nhận.** Đã đọc SQL của cả 13 dataset, không thấy FROM/JOIN tới examples, CSV trực tiếp, schema demo/test hay bảng seed. Không có VALUES hoặc UNION ALL sinh số minh họa. Mã năm, CASE phân loại, tên rút gọn, ngưỡng và đơn vị là quy tắc, không phải số KPI gán sẵn. Điều này không chứng nhận mọi bản ghi trong Delta. Phần nào dựa vào kiểm tra cũ được ghi rõ để tránh coi đó là truy vấn mới trên Bronze.

|Luồng và phạm vi chart|Bằng chứng|Phân loại và giới hạn|
|---|---|---|
|Jobs · 01–03, 10–13, một phần 18–24|Tệp thu thập data/jobs/*raw*.json và Parquet Bronze → jobs/bronze/load_job_posting.py, sync_job_tracker.py, jobs/common/job_parquet.py → jobs/silver/clean_jobs.py → jobs/gold/build_jobs_gold.py → delta.jobs. Có bốn tệp JSON và snapshot data/silver/jobs/snapshots/20261217T185252_ff3b2f2da249. Báo cáo truy vết trước ở reports/dashboard_data_source_verification.md dòng 67–75 đối chiếu nguồn, ID, URL, 17.430 tin hiện hành và 78 tin lịch sử. SELECT K, S, Z, J3 xác nhận 17.508 ID, không phát hiện mẫu tên thử đã quét.|Tin thu thập, làm sạch và khử trùng. Thống kê là dẫn xuất. Mã công ty phụ thuộc nguồn và tên chuẩn hóa (clean_jobs.py dòng 284). Bản ghi không đồng nghĩa vị trí trống duy nhất. Đã kiểm tra lại trực tiếp hai bản Silver với Gold ở H1–H2. Chưa tái đối chiếu từng object MinIO lần này.|
|Education · 04, 14–17, 18A, 19|data/education/admission_2019.csv … admission_2026.csv → jobs/bronze/load_admissions.py → jobs/silver/clean_admissions.py → jobs/gold/build_education_gold.py. Tự đếm lại 774, 816, 859, 893, 829, 893, 936, 1.081 dòng nguồn, khớp N từng năm. Đối chiếu lịch sử ở reports/dashboard_data_source_verification.md dòng 79–83.|Có chứng cứ nhập và chuẩn hóa 7.081 dòng. So lại theo đa tập nguyên dòng CSV bỏ header với Git 6474ae5:data/sample/admission_2025.csv cho 65 dòng trùng trong 936. Chưa biết chiều sao chép. Không kết luận giả hay đã xác thực với từng trường. Ảnh hưởng các phân tích có năm 2025 kể cả 18A, 19.|
|Economic · 05–09, 18, 18A, 20|18 CSV ở data/economy → jobs/bronze/load_economic_labour.py → jobs/silver/clean_economic.py → jobs/gold/build_economy_gold.py. Hồ sơ trên dòng 87–89 từng đối chiếu 805 ID Bronze, 8.976 ID Silver và 3.696 giá trị ở sáu chuỗi. SELECT E, F, G, I, E2, E3 và D kiểm số trong kho, gồm cả doanh nghiệp hoạt động.|Dữ liệu thống kê qua chuẩn hóa. Chưa đối chiếu độc lập từng công bố gốc, đặc biệt không mở rộng kết quả của sáu chuỗi cũ cho mọi chỉ báo. Giữ địa giới lịch sử khi so 63 tỉnh, thành.|
|Shared và ML|jobs/silver/build_shared_reference.py, delta.shared.dim_date và dim_location thống nhất khóa. jobs/machine_learning/inputs.py và gap.py đọc Gold, ánh xạ tiêu đề rồi xuất ml_training_gap. Đã đọc data/ml_results/f8decafa095a417c94ed72ac31da190f/ml_training_gap.csv, tám dòng và hai tổng trùng C4.|19 là kết quả tính cơ cấu từ tin đã ánh xạ và chỉ tiêu, không phải dự báo. Tính đầy đủ nguồn giáo dục còn giới hạn. NER tạo bằng chứng từ văn bản cho Silver, Gold lưu cả liên kết lịch sử.|
|Dữ liệu thử nghiệm|Đã đọc phiên bản Git 09c71f8:jobs/demo_pipeline.py. Đường dẫn thử demo/job_postings và demo/job_counts tách khỏi bảng ZIP. Đối chiếu thêm hồ sơ lịch sử dòng 59–63. J3 quét mã và tiêu đề, Z kiểm lại theo năm.|Có tiền sử thử nghiệm. Không thấy chart trỏ trực tiếp tập demo hoặc bản ghi khớp bộ dấu hiệu đã kiểm. Không loại trừ dữ liệu thử không mang nhãn hoặc phiên bản cũ đã mất. Không chứng nhận toàn bộ dữ liệu là thật.|

**Khác biệt giữa các nguồn tuyển dụng.** S cho biết ngày đăng có giá trị của Timviec365 từ 30/04/2018 đến 11/12/2026, CareerViet từ 15/09 đến 11/12/2026. Đây là biên ngày đăng, không phải ngày crawler hoạt động liên tục. CareerViet có 15.097 tin ghi năm 2026 và 682 thiếu ngày. Timviec365 có 957 tin năm 2025 và 721 tin năm 2026. Tổng năm 2026 là 15.818 so với 957 năm 2025, trong khi riêng nguồn chung giảm 236. Chưa thể suy thị trường tăng hoặc giảm. Phải kiểm tra lịch thu thập, trùng tin và độ phủ ngày trước khi so thời gian. Lương có số ở 1.136/1.729 tin Timviec365 so với 8.362/15.779 tin CareerViet. jobs/gold/build_jobs_gold.py dòng 231–239 xử lý điểm giữa hai cận. Chưa có bằng chứng kỳ trả đồng nhất.

## Đối chứng bổ sung từ tệp nguồn và lần truy vấn lặp

**Mốc thời gian cần phân biệt khi nhận xét 01, 10, 18, 19 và 20.** Các mốc 2018–2026 trong truy vấn S là ngày đăng. Để kiểm tra lúc thu thập, đọc trực tiếp cột crawled_at của job_postings.parquet trong hai bản Silver ở bảng sau. Ưu tiên bản ngày 17/12, chỉ lấy tin có job_id chưa hiện diện từ bản 30/11. Ngày dưới đây lấy theo ngày ghi trong cột, chưa quy đổi múi giờ. Các mốc này là ngày thu thập của tin còn trong mẫu, không đại diện đầy đủ lịch hoạt động của crawler.

|Tệp trong data/silver/jobs/snapshots/|Tin đóng góp|Liên kết đóng góp|
|---|---:|---:|
|20261217T185252_ff3b2f2da249/|17.430|138.184|
|20261130T093350_f0a2609cc9bd/ · chỉ phần lịch sử bổ sung|78|334|
|Đối chiếu Gold H1, H2|17.508|138.518|

|Nguồn theo source_name|14/10/2026|02/11/2026|11/12/2026|Tổng theo ngày thu thập|
|---|---:|---:|---:|---:|
|CareerViet|142|4.913|10.724|15.779|
|Timviec365|0|21|1.708|1.729|

Trong **957 tin có ngày đăng năm 2025**, một tin được thu thập ngày 02/11/2026 và 956 tin ngày 11/12/2026. Do đó hai nhóm số liệu cùng mang nhãn năm 2025 nhưng khác cách hình thành. Một phía là thống kê kinh tế theo năm, phía còn lại là các tin đăng năm 2025 mà nhóm thu hồi được trong hai đợt cuối 2026. Không có căn cứ khẳng định đã quan sát liên tục thị trường trong năm 2025. Đây cũng là giới hạn của mẫu đầu vào cho đối sánh ngành và dự báo. Trường ingested_at trong state/winners.jsonl mô tả thời điểm tiếp nhận và không được dùng thay ngày đăng hoặc ngày thu thập.

**Cách kiểm tra nguồn.** Dùng pyarrow đọc cột job_id, source_url, source_name, posted_date, crawled_at, salary_currency và salary_midpoint_vnd. Với job_skills.parquet, chỉ lấy các cặp của tin thuộc phần đóng góp của từng bản. Sắp xếp chuỗi theo thứ tự tăng, nối hai trường bằng dấu | và nối các dòng bằng dấu ~, mã hóa UTF-8, tính SHA-256. Kết quả tại máy khớp hoàn toàn H1 cho cặp mã tin–URL và H2 cho cặp mã tin–mã kỹ năng. Phép kiểm chỉ bao phủ các cột trên trong dấu đối chiếu, không khẳng định mọi trường đã được đối sánh. Không xuất URL từng tin vào tài liệu.

**Chứng cứ xử lý kỹ năng.** manifest.json của bản ngày 17/12 ghi completed, ner-sbert-dynamic-v3, structural-span-v1, ngưỡng NER 0,75 và SBERT 0,85. Đây là tham số xử lý. Không phải Precision hoặc độ chính xác. jobs/gold/build_jobs_gold.py dòng 40–75 có nhánh seeded_from_legacy nhận danh mục dim_skill cũ nếu chưa có bảng đích. Sự tồn tại của nhánh khởi tạo không chứng minh đã sinh tin giả. Chưa xác định từng lần kích hoạt của nhánh từ mã nguồn. Các cặp lịch sử vẫn cần phân biệt với phần trích xuất hiện hành.

**Đơn vị lương và sáu trường hợp biên.** Trong Silver hợp nhất, cả 9.498 tin có điểm giữa đều có salary_currency là VND, gồm 8.362 CareerViet và 1.136 Timviec365. jobs/silver/clean_jobs.py dòng 200–248 xử lý tiền tệ, hệ số và hai cận. Nếu nguồn chỉ cho biết thang nghìn hoặc triệu, mã có thể suy ra VND. Không thể suy ra kỳ trả chỉ qua tiền tệ. Kiểm tra thăm dò với hai ngưỡng dưới 1 triệu hoặc từ 150 triệu đồng, chỉ để truy vết, không dùng làm điều kiện loại mẫu. Sáu URL khớp raw_payload.job_url trong state/winners.jsonl của bản 17/12. Ba giá trị thấp có chuỗi lương 20.000 VNĐ, 25.000 VNĐ và 120.000 VNĐ. Ba giá trị cao là 150 triệu, 200 triệu và khoảng 80–250 triệu có điểm giữa 165 triệu. Điều này xác nhận cách chuyển giá trị từ chuỗi nguồn, không chứng nhận các mức trên có cùng kỳ trả hoặc chính xác về kinh tế. Không tự nhân 1.000 hoặc loại ngoại lệ khi nhận xét Chart 12.

**Kiểm tra tổng cơ cấu Chart 06.** Đối chiếu trực tiếp data/economy/16_co_cau_lao_dong.csv với F theo cột industry và share_2015 đến share_2025. Sau khi bỏ khoảng trắng đầu cuối và thống nhất “hòa/hoà” ở tên ngành điện, toàn bộ 231 cặp ngành–năm khớp. H3 xác nhận 21 dòng quốc gia năm 2025. Tổng 99,59% đã tồn tại ở CSV trước khi nạp. Việc cộng ở đây chỉ nhằm kiểm tra tính khép kín của các thành phần cùng cơ cấu. Chưa xác định nguyên nhân ở tài liệu công bố. Không tự chuẩn hóa về 100%.

**Độ lặp lại của SQL.** Chạy lại 52 truy vấn đã lưu và so đa tập dòng, bỏ qua thứ tự và thông báo của trình dòng lệnh. 49 bộ kết quả giống hoàn toàn. Ba bộ khác nhau ở phần xấp xỉ hoặc biểu diễn số thực, được ghi lại bên dưới. Không có thay đổi số mẫu. Phần CSV của L, T và P2 ở phụ lục là kết quả lần đầu để tiện đối chiếu.

|Truy vấn|Lần đầu|Lần lặp|Cách dùng|
|---|---|---|---|
|L · thiếu thông tin học vấn|13,68305|13,50658|Dùng trung vị chính xác L2 là 13,50 triệu.|
|T · Kinh doanh và quản lý|35,304|35,28333|Dùng T3 là 35,80 triệu/năm.|
|T · Kỹ thuật và công nghệ|34,463|34,10065|Dùng T3 là 34,00 triệu/năm.|
|P2 · 2020, 2023, 2026|1,0|0,9999999999999999|Sai số số thực dưới 10⁻¹², giữ đủ chín nhóm.|

Các mã H1–H3 là ba SELECT bổ sung. Có tổng cộng 55 truy vấn kiểm chứng khác nhau trong hồ sơ.

## Đọc sâu các phép tích hợp

**Chart 18, Economic – Jobs.** Lương được gom theo location_key sau khi giới hạn năm đăng 2025 và loại NULL, giữ nhóm ít nhất 10 dòng. V xác nhận 957 dòng riêng biệt. Phía kinh tế dùng date_key → dim_date năm 2025, indicator_key → average_monthly_income. E3 cho 63 dòng, 63 khóa. MAX chỉ lấy giá trị trong một ô, chia 1.000 để đổi nghìn thành triệu. Hai phía nối trong theo location_key, vì cả hai đã lọc cùng năm, sau đó lấy tỉnh từ dim_location. A2 có nhóm không xác định với 22 mức lương, không xuất hiện ở A. Trong 588 mức lương, 114 không vào bảng cuối. Chỉ báo thu nhập tháng bao quát quần thể khác với tin công bố lương. Vai trò của phép ghép là kiểm tra mức đại diện và thứ hạng dưới cùng địa giới, không tạo thước đo chênh lương.

**Chart 18A, Economic – Education.** fact_admission gom admission_year và location_key, đếm trường, cộng đóng góp. fact_economic_statistics gom năm từ dim_date và cùng khóa, chỉ nhận một giá trị trained_labour_rate khác NULL. Ghép năm và địa phương rồi tra dim_location, loại VN. W và B3 cho 21 trường, 9 địa phương mỗi năm, một tập mã trường ổn định cho từng nơi trong bảy năm. Bảy nơi chỉ có một trường, Hà Nội năm trường, Hồ Chí Minh chín trường. Cách đọc theo thời gian giữ phạm vi trường tốt hơn so quy mô chéo tỉnh. Hai metric có điều kiện một khóa địa phương trong từng năm, không bình quân tỉnh. Mặc định Hồ Chí Minh được kiểm ở B4, không khẳng định đây là giá trị lọc khi chụp. Không dùng năm 2026 chỉ có ở giáo dục.

**Chart 19, Education – Jobs.** Đây là phép ghép theo mã nhóm ngành và kỳ so sánh ở khâu chuẩn bị, không JOIN hai fact trên Dashboard. jobs/machine_learning/inputs.py dòng 10–23, 77–149 kiểm khóa, quy tắc tiêu đề chỉ nhận một nhóm, tạo bảng nhóm × tháng. Phía trường lấy mã nhóm từ dim_major, loại chỉ tiêu dùng chung khỏi direct_quota và giới hạn mã ánh xạ. gap.py dòng 17–36 tổng hợp theo năm và nhóm rồi chia cho tổng riêng. Không có chiều tỉnh trong phép tính này. SQL của ZIP chọn run gap completed mới nhất theo created_at và run_id. X và X6 xác nhận 12 tháng 2025, mapping candidate-local-groups-2025-title-review-v3, nguồn Timviec365, cờ xác minh độ phủ thu thập là false.

- 785/957 tin được gán nhóm (82,03%), 172 tin còn lại không thuộc mẫu số nhu cầu. Hai tỷ trọng riêng đều có tổng xấp xỉ 1. Chênh lệch dùng 100 × (demand_share − training_share).
- **Đính chính theo truy vấn đang chạy.** C2 cho năm 2025 có 0 dòng mang quota_group_id. C3 và C có cùng tám giá trị chỉ tiêu ở tám nhóm chung. Sức khỏe 240 chỉ xuất hiện tại C3. Vì vậy 93.165 − 240 = 92.925. Quy tắc loại chỉ tiêu chung có trong mã, nhưng không tạo ra chênh lệch này. Nhận định khác ở tài liệu kiểm chứng cũ cần được đánh dấu khi sử dụng.
- Đối chứng 2026 mới có 12 dòng liên quan một nhóm chỉ tiêu chung, đúng một dòng đóng góp dương. jobs/gold/build_education_gold.py dòng 243–246 giữ quota khi riêng, chỉ ghi group_quota tại dòng đại diện và 0 cho dòng chung khác. 101.658 + 150 = 101.808. Chỉ tiêu chưa rõ vẫn NULL.

**Chart 20, Economic – Jobs.** Tin và công ty được đếm DISTINCT riêng theo year(posted_date), location_key. Phía kinh tế chỉ lấy enterprise_count năm 2025, kiểm tra một giá trị hợp lệ mỗi khóa. Nối theo yr và location_key, dim_location bổ sung mã, tên và vùng, loại VN và địa phương không có tin. A2 xác định 40 tin thiếu địa phương, phù hợp 957 − 917. Không biến phần thiếu thành 0. Mã công ty tuyển dụng và doanh nghiệp thống kê không được ghép từng pháp nhân. Bảng 18 chỉ đủ lương tại năm nơi nhưng 20 vẫn khảo sát được 43 nơi vì không cần điều kiện có lương.

**Giá trị tái sử dụng.** Cùng fact_job_posting, phép đo 01 cần khóa tin, 18 cần lương và địa phương, 19 cần tiêu đề ánh xạ được, 20 cần mã địa phương. Dùng chung khóa và lưu riêng quy tắc áp dụng làm rõ vì sao số quan sát khác nhau. fact_admission cũng phục vụ cả chỉ tiêu tổng, phân bố học phí và so cơ cấu ngành với mẫu số khác nhau. Việc kiểm được 240 chỉ tiêu chênh lệch là ví dụ truy vết từ kết quả liên miền trở lại dữ liệu gốc.


## Phiếu đối chiếu từng biểu đồ

Thứ tự theo ZIP. Hàng đếm trong từng tab sau khi bỏ tiêu đề. Ảnh gồm cả phần bị cắt. Mã SQL tra ở phụ lục. Đọc bộ lọc lưu trong chart cùng điều kiện trong SQL dataset và bộ lọc động. Với hộp, dùng trung vị chính xác từ các vị trí giữa sau khi loại NULL (I2, L2, T3), tránh dùng phân vị xấp xỉ của mẫu nhỏ ở I, L, T. Chưa kiểm thử thuật toán râu hộp trên giao diện. KPI 03 và bảng 18 dùng phân vị xấp xỉ của cấu hình.

### 01 · Tổng số tin tuyển dụng

**Có bao nhiêu tin riêng biệt trong kho?** KPI phía trên tab, vị trí 1 từ trái. Ảnh 1, 12.

- **ZIP** · `charts/tab_chart_01.yaml` · UUID `4baa7a6f-5139-4421-af6d-e53013798457` · `big_number_total`.
- **Nguồn** · `v7_jobs` ← delta.jobs.fact_job_posting, delta.shared.dim_location, delta.jobs.dim_company. Một tin. LEFT JOIN qua location_key và company_key. CASE cho học vấn và lương giữa khoảng chia một triệu.
- **Tính** · `COUNT(DISTINCT job_id)`. Chiều `toàn mẫu`. Lọc không đặt thêm. Giới hạn 100 dòng.
- **Hiển thị** · Thẻ số tin, không có trục. Toàn bộ mẫu, kể cả thiếu ngày.
- **SQL K, S, Z, J3** · 17.508 dòng và 17.508 mã tin. CareerViet chiếm 15.779 (90,12%), Timviec365 1.729. Khớp ảnh 1 và 12.
- **Diễn giải** · Đơn vị đếm là tin. Một tin có thể tuyển nhiều người, một vị trí có thể đăng lại. Tỷ trọng nguồn cao khiến đặc điểm mẫu phụ thuộc CareerViet.

### 02 · Doanh nghiệp tuyển dụng

**Có bao nhiêu mã doanh nghiệp đăng tin?** KPI phía trên tab, vị trí 2 từ trái. Ảnh 1, 12.

- **ZIP** · `charts/tab_chart_02.yaml` · UUID `a4610ddd-ef92-4c4e-838c-4ab311c5654f` · `big_number_total`.
- **Nguồn** · `v7_jobs` ← delta.jobs.fact_job_posting, delta.shared.dim_location, delta.jobs.dim_company. Một tin. LEFT JOIN qua location_key và company_key. CASE cho học vấn và lương giữa khoảng chia một triệu.
- **Tính** · `COUNT(DISTINCT company_id)`. Chiều `toàn mẫu`. Lọc không đặt thêm. Giới hạn 100 dòng.
- **Hiển thị** · Thẻ số mã công ty, cùng mẫu 01.
- **SQL K, J2** · 4.117 mã, trong khi chỉ có 4.104 tên và 4.104 nhãn hiển thị. KPI khớp ảnh.
- **Diễn giải** · Mã được tạo từ nguồn và tên chuẩn hóa. Chênh 13 giữa hai cách đếm cho thấy không nên lấy số nhãn thay KPI, cũng chưa thể xác định số pháp nhân duy nhất xuyên nguồn.

### 03 · Lương trung vị (triệu đồng)

**Điểm giữa mức lương đăng tuyển điển hình là bao nhiêu?** KPI phía trên tab, vị trí 3 từ trái. Ảnh 1, 12.

- **ZIP** · `charts/tab_chart_03.yaml` · UUID `63e72675-e742-4db7-97de-922417d21d6a` · `big_number_total`.
- **Nguồn** · `v7_jobs` ← delta.jobs.fact_job_posting, delta.shared.dim_location, delta.jobs.dim_company. Một tin. LEFT JOIN qua location_key và company_key. CASE cho học vấn và lương giữa khoảng chia một triệu.
- **Tính** · `approx_percentile(salary_million,0.5)`. Chiều `toàn mẫu`. Lọc không đặt thêm. Giới hạn 100 dòng.
- **Hiển thị** · Thẻ triệu đồng. Toàn bộ tin có điểm giữa hợp lệ.
- **SQL K, L, S, J3** · 9.498/17.508 tin có số, tương đương 54,25%. Trung vị xấp xỉ 16,93177 triệu, làm tròn 16,93 khớp ảnh. CareerViet 17,04 và Timviec365 15,55 triệu.
- **Diễn giải** · 8.010 tin còn lại không đóng góp vào trung vị. Chênh lệch nguồn có thể phản ánh cơ cấu tin và khả năng công bố lương. Chưa đủ căn cứ gắn đơn vị tháng hay coi đây là thu nhập thực nhận.

### 04 · Trường khảo sát

**Bao nhiêu trường có dữ liệu khảo sát?** KPI phía trên tab, vị trí 4 từ trái. Ảnh 1, 12.

- **ZIP** · `charts/tab_chart_04.yaml` · UUID `cdef33c8-43b8-49c8-af6b-e366b457b295` · `big_number_total`.
- **Nguồn** · `v71_survey_schools` ← delta.education.fact_admission, delta.education.dim_university. Một khóa trường hợp lệ từ fact có tuyển sinh JOIN dim_university theo university_key, loại Unknown.
- **Tính** · `COUNT(DISTINCT university_key)`. Chiều `toàn mẫu`. Lọc không đặt thêm. Giới hạn 100 dòng.
- **Hiển thị** · Thẻ số trường qua mọi năm tuyển sinh có dữ liệu. Loại mã, tên không xác định theo SQL.
- **SQL U, N, B3** · 21 khóa trường hợp lệ khớp ảnh. Từng năm 2019–2026 có 21 tên trường. Giai đoạn chung với kinh tế có 9 địa phương.
- **Diễn giải** · Cho biết độ rộng mẫu. Một trường có nhiều chương trình vẫn chỉ tính một lần. Không đại diện toàn bộ đại học Việt Nam.

### 05 · Lực lượng lao động và việc làm (nghìn người)

**Quy mô lực lượng và việc làm biến động thế nào?** Kinh tế và Lao động, hàng 1, vị trí 1 từ trái. Ảnh 1–2.

- **ZIP** · `charts/tab_chart_05.yaml` · UUID `d38ac17d-14f7-4829-be28-486140b2530f` · `echarts_area`.
- **Nguồn** · `v7_economic` ← delta.economic.fact_economic_statistics, delta.shared.dim_date, delta.shared.dim_location, delta.economic.dim_economic_indicator, delta.economic.dim_industry. Một quan sát chỉ báo × kỳ × địa phương × ngành theo nguồn. JOIN date_key, location_key, indicator_key, LEFT JOIN industry_key.
- **Tính** · `SUM(val)`. Chiều `year_label, indicator_name`. Lọc indicator_code IN employment,labour_force và location_code != VN. Giới hạn 100 dòng.
- **Hiển thị** · X năm 2015–2025. Y nghìn người. Hai đường có nền mờ, không cộng chồng, chú giải theo chỉ báo.
- **SQL E, E2** · Mỗi chỉ báo có 63 địa phương/năm sau loại VN. Từ 2019 đến 2021 lực lượng giảm 55.767,40 xuống 50.560,60 nghìn, người có việc làm từ 54.659,14 xuống 49.071,99. Năm 2025 tương ứng 53.559,66 và 52.474,99.
- **Diễn giải** · Cả hai hồi phục từ đáy 2021 nhưng vẫn thấp hơn 2019. Đây là tổng địa phương theo dữ liệu kho. Việc làm nằm trong lực lượng, không cộng hai đường hoặc gán nguyên nhân cho biến động.

### 06 · Cơ cấu lao động theo ngành (%)

**Ngành nào tăng hoặc giảm tỷ trọng lao động?** Kinh tế và Lao động, hàng 1, vị trí 2 từ trái. Ảnh 1–2.

- **ZIP** · `charts/tab_chart_06.yaml` · UUID `2b74ea8a-64a1-4a1c-aedf-a09e5193a119` · `echarts_timeseries_line`.
- **Nguồn** · `v7_economic` ← delta.economic.fact_economic_statistics, delta.shared.dim_date, delta.shared.dim_location, delta.economic.dim_economic_indicator, delta.economic.dim_industry. Một quan sát chỉ báo × kỳ × địa phương × ngành theo nguồn. JOIN date_key, location_key, indicator_key, LEFT JOIN industry_key.
- **Tính** · `MAX(val)`. Chiều `year_label, industry_name`. Lọc indicator_code == employment_share_by_industry và industry_code NOT IN ALL,UNKNOWN,NOT_APPLICABLE và location_code == VN. Giới hạn 1000 dòng.
- **Hiển thị** · X năm 2015–2025, Y % công bố ở VN. Miền chồng, màu theo ngành, chú giải phân trang.
- **SQL F, F2** · Nông, lâm, thủy sản từ 43,60% xuống 25,76%, giảm 17,84 điểm phần trăm. Chế biến, chế tạo tăng 15,90% lên 23,85%. Bán buôn, bán lẻ và sửa chữa tăng 12,70% lên 15,08%.
- **Diễn giải** · Khoảng cách hai ngành đầu thu hẹp từ 27,70 còn 1,91 điểm. Có 21 ngành/năm. Tổng 2025 là 99,59%, cần kiểm tra bảng công bố, không tự bù 0,41 điểm. Không lấy trung bình tỷ lệ tỉnh.

### 07 · Tỷ lệ thất nghiệp (%)

**Các địa phương nào có tỷ lệ thất nghiệp cao trong dữ liệu 2025?** Kinh tế và Lao động, hàng 2, vị trí 1 từ trái. Ảnh 2–4.

- **ZIP** · `charts/tab_chart_07.yaml` · UUID `bef2a201-7cfb-4e26-9abf-f04b3cf4bf84` · `echarts_timeseries_bar`.
- **Nguồn** · `v7_economic` ← delta.economic.fact_economic_statistics, delta.shared.dim_date, delta.shared.dim_location, delta.economic.dim_economic_indicator, delta.economic.dim_industry. Một quan sát chỉ báo × kỳ × địa phương × ngành theo nguồn. JOIN date_key, location_key, indicator_key, LEFT JOIN industry_key.
- **Tính** · `MAX(val)`. Chiều `province`. Lọc year_label == 2025 và indicator_code == unemployment_rate. Giới hạn 10 dòng.
- **Hiển thị** · X địa phương, Y %, cột hồng. Mười giá trị lớn nhất theo chỉ báo.
- **SQL G, E2** · Lạng Sơn 4,05%. Cần Thơ, Hà Tĩnh và Tiền Giang cùng 3,97%. Kiên Giang 3,49% ở cuối nhóm.
- **Diễn giải** · Khoảng cách đầu và cuối chỉ 0,56 điểm phần trăm. Chênh hạng không biểu thị chênh số người thất nghiệp. Ảnh sắp nhãn khác thứ hạng SQL.

### 08 · Lao động qua đào tạo (%)

**Nhóm địa phương đứng đầu về tỷ lệ lao động qua đào tạo cách nhau bao xa?** Kinh tế và Lao động, hàng 2, vị trí 2 từ trái. Ảnh 2–4.

- **ZIP** · `charts/tab_chart_08.yaml` · UUID `367effe2-a6c0-4778-b5b9-dde3c5727294` · `echarts_timeseries_scatter`.
- **Nguồn** · `v7_economic` ← delta.economic.fact_economic_statistics, delta.shared.dim_date, delta.shared.dim_location, delta.economic.dim_economic_indicator, delta.economic.dim_industry. Một quan sát chỉ báo × kỳ × địa phương × ngành theo nguồn. JOIN date_key, location_key, indicator_key, LEFT JOIN industry_key.
- **Tính** · `MAX(val)`. Chiều `province`. Lọc year_label == 2025 và indicator_code == trained_labour_rate. Giới hạn 10 dòng.
- **Hiển thị** · X %, Y địa phương. Điểm xanh mint, năm 2025.
- **SQL G, E2** · Hà Nội 54,89%, Đà Nẵng 52,36%, Quảng Ninh 44,02%. Khoảng cách thứ hai đến thứ ba là 8,34 điểm. Phú Thọ 35,60% đứng thứ mười.
- **Diễn giải** · Khoảng cách trong nhóm là 19,29 điểm. Chỉ báo mô tả lao động địa phương. Không thể dùng để xếp hạng hiệu quả của các trường.

### 09 · Phân bố thu nhập bình quân của các địa phương theo vùng năm 2025 (nghìn đồng/tháng)

**Mức thu nhập của các tỉnh phân tán ra sao trong từng vùng?** Kinh tế và Lao động, hàng 3, vị trí 1 từ trái. Ảnh 3–4.

- **ZIP** · `charts/tab_chart_09.yaml` · UUID `43ec5eac-c034-419f-a6e6-51f4bcc0986f` · `box_plot`.
- **Nguồn** · `v71_income_regions` ← delta.economic.fact_economic_statistics, delta.shared.dim_date, delta.shared.dim_location, delta.economic.dim_economic_indicator. Một địa phương năm 2025. JOIN date_key, location_key, indicator_key, loại VN.
- **Tính** · `MAX(val)`. Chiều `economic_region, location_code`. Lọc không đặt thêm. Giới hạn 50000 dòng.
- **Hiển thị** · X sáu vùng, Y nghìn đồng/tháng. Hộp Tukey của các giá trị theo mã tỉnh năm 2025.
- **SQL I, I2, E3** · 63 địa phương. Trung vị chính xác Đông Nam Bộ 9.742,02 (6 tỉnh, thành), Đồng bằng sông Hồng 9.425,70 (11), Trung du và miền núi phía Bắc 6.465,07 (14). Vùng cuối trải từ 3.144,87 đến 8.064,96.
- **Diễn giải** · Chênh trung vị Đông Nam Bộ và vùng cuối khoảng 3.277 nghìn đồng/tháng. Mỗi địa phương là một quan sát, không trọng số dân số. Không gọi trung vị là thu nhập bình quân chính thức của vùng. Min và max không nhất thiết là râu hộp.

### 10 · 10 địa phương có nhiều tin nhất

**Mẫu tin tập trung ở đâu?** Tuyển dụng, hàng 1, vị trí 1 từ trái. Ảnh 5–6.

- **ZIP** · `charts/tab_chart_10.yaml` · UUID `b577e197-e76c-497b-86b8-853e17e205aa` · `echarts_timeseries_bar`.
- **Nguồn** · `v7_jobs` ← delta.jobs.fact_job_posting, delta.shared.dim_location, delta.jobs.dim_company. Một tin. LEFT JOIN qua location_key và company_key. CASE cho học vấn và lương giữa khoảng chia một triệu.
- **Tính** · `COUNT(DISTINCT job_id)`. Chiều `province`. Lọc province IS NOT NULL  và province != Không xác định. Giới hạn 10 dòng.
- **Hiển thị** · X số tin, Y địa phương, thanh ngang xanh. Toàn kỳ, loại địa phương thiếu hoặc không xác định, lấy 10.
- **SQL J, J2, K** · Hồ Chí Minh 5.996, Hà Nội 4.416, Bình Dương 664, Đồng Nai 657. Có 1.792 tin không xác định địa phương.
- **Diễn giải** · Hai địa phương đầu chiếm 59,47% toàn bộ tin và 66,25% số có địa phương. Khác biệt mẫu số quan trọng hơn nhãn 6k trên hình. Địa phương chính không bao quát mọi nơi làm việc.

### 11 · Trình độ học vấn trong tin tuyển dụng

**Tin đăng nêu trình độ nào?** Tuyển dụng, hàng 1, vị trí 2 từ trái. Ảnh 5–6.

- **ZIP** · `charts/tab_chart_11.yaml` · UUID `22585277-3f0b-40c5-9ca7-f54ca0a9f38a` · `pie`.
- **Nguồn** · `v7_jobs` ← delta.jobs.fact_job_posting, delta.shared.dim_location, delta.jobs.dim_company. Một tin. LEFT JOIN qua location_key và company_key. CASE cho học vấn và lương giữa khoảng chia một triệu.
- **Tính** · `COUNT(DISTINCT job_id)`. Chiều `education`. Lọc không đặt thêm. Giới hạn 100 dòng.
- **Hiển thị** · Donut, màu theo trình độ, nhãn tỷ lệ trên tổng tin, không có trục. Toàn kỳ.
- **SQL L, K** · Đại học 9.104 (52,00%), cao đẳng 4.773 (27,26%). Thiếu thông tin 1.603 (9,16%) khác với không yêu cầu 314 (1,79%).
- **Diễn giải** · Hai trình độ đầu gộp 13.877 tin. Gộp nhóm thiếu với không yêu cầu sẽ làm sai tỷ trọng tuyển không yêu cầu bằng cấp.

### 12 · Lương theo trình độ (triệu đồng)

**Phân bố điểm giữa lương khác nhau thế nào giữa các trình độ?** Tuyển dụng, hàng 2, vị trí 1 từ trái. Ảnh 5–6.

- **ZIP** · `charts/tab_chart_12.yaml` · UUID `4f362e5d-8729-40bf-9ead-c319549c115c` · `box_plot`.
- **Nguồn** · `v7_jobs` ← delta.jobs.fact_job_posting, delta.shared.dim_location, delta.jobs.dim_company. Một tin. LEFT JOIN qua location_key và company_key. CASE cho học vấn và lương giữa khoảng chia một triệu.
- **Tính** · `AVG(salary_million)`. Chiều `education, job_id`. Lọc không đặt thêm. Giới hạn 50000 dòng.
- **Hiển thị** · X trình độ, Y triệu đồng, hộp theo nhóm. AVG trong từng job_id trước khi tính phân bố. Toàn kỳ.
- **SQL L, L2** · Trung vị chính xác đại học 20 triệu (4.627 mẫu), cao đẳng 16,5 (2.776), THPT 12 (304). Cao đẳng có điểm 200 triệu. Thạc sĩ chỉ một quan sát 60 triệu.
- **Diễn giải** · Đại học cao hơn cao đẳng 3,5 triệu trong phần có lương. Không suy ra lợi tức học vấn. Kiểm tra riêng các điểm rất thấp như 0,02 triệu và rất cao, không loại ngoại lệ tùy ý.

### 13 · 10 doanh nghiệp có nhiều tin nhất

**Nhãn doanh nghiệp nào có nhiều tin nhất?** Tuyển dụng, hàng 2, vị trí 2 từ trái. Ảnh 5–6.

- **ZIP** · `charts/tab_chart_13.yaml` · UUID `61d944b8-23ba-4fd5-9747-98d2a37e0be9` · `echarts_timeseries_bar`.
- **Nguồn** · `v71_company_labels` ← delta.jobs.fact_job_posting, delta.shared.dim_location, delta.jobs.dim_company. Một tin. LEFT JOIN qua location_key, company_key. Dùng dense_rank phân biệt các tên sau khi rút gọn.
- **Tính** · `COUNT(DISTINCT job_id)`. Chiều `company_display`. Lọc không đặt thêm. Giới hạn 10 dòng.
- **Hiển thị** · X số tin, Y tên rút gọn, thanh ngang, toàn kỳ.
- **SQL M, J2** · NH Quân Đội 1.863, GD Đại Dương 388, VPBank 313. Nhãn đầu chiếm 10,64% toàn mẫu và khoảng 4,8 lần nhãn kế tiếp.
- **Diễn giải** · Số tin tập trung ở vài nhãn có thể chi phối cơ cấu nghề. Bảo mật có 92 tin, không đủ để coi là một pháp nhân. SQL xử lý trùng nhãn rút gọn nhưng không chứng minh danh tính doanh nghiệp.

### 14 · Chỉ tiêu tuyển sinh theo năm

**Quy mô kế hoạch tuyển sinh thay đổi thế nào?** Đào tạo, hàng 1, vị trí 1 từ trái. Ảnh 7–8.

- **ZIP** · `charts/tab_chart_14.yaml` · UUID `21a84608-4c73-454e-877a-fd2adfd2ac1f` · `echarts_timeseries_line`.
- **Nguồn** · `v7_education` ← delta.education.fact_admission, delta.education.dim_major, delta.education.dim_university. Một bản ghi tuyển sinh. LEFT JOIN major_key và university_key. quota là bí danh của quota_total_contribution.
- **Tính** · `SUM(quota)`. Chiều `year_label`. Lọc không đặt thêm. Giới hạn 100 dòng.
- **Hiển thị** · X năm 2019–2026, Y tổng chỉ tiêu, đường màu vàng.
- **SQL N, Y, C2** · 74.822 lên 101.808, tăng 26.986 (36,07%). Năm 2022–2023 chỉ tăng 21. Năm 2025–2026 tăng 8.643 (9,28%).
- **Diễn giải** · 21 tên trường mỗi năm. Năm 2026 có 1.077/1.081 dòng có đóng góp. Không quy bốn NULL thành 0. Chỉ tiêu là kế hoạch, không phải nhập học, tốt nghiệp hay cung lao động.

### 15 · Chỉ tiêu theo nhóm ngành năm 2026

**Những nhóm nào chiếm phần lớn chỉ tiêu năm 2026?** Đào tạo, hàng 1, vị trí 2 từ trái. Ảnh 7–8.

- **ZIP** · `charts/tab_chart_15.yaml` · UUID `1c3f6986-a369-42da-899d-fe5993ee500b` · `treemap_v2`.
- **Nguồn** · `v7_education` ← delta.education.fact_admission, delta.education.dim_major, delta.education.dim_university. Một bản ghi tuyển sinh. LEFT JOIN major_key và university_key. quota là bí danh của quota_total_contribution.
- **Tính** · `SUM(quota)`. Chiều `major_group`. Lọc year_label == 2026. Giới hạn 100 dòng.
- **Hiển thị** · Treemap, diện tích là số chỉ tiêu, màu theo nhóm ngành, không có hai trục.
- **SQL O, N, C2** · Kỹ thuật và công nghệ 34.067, kinh doanh và quản lý 23.578, khoa học xã hội 17.170. Ba nhóm có 74.815/101.808 chỉ tiêu, khoảng 73,49%. Sức khỏe 245.
- **Diễn giải** · Tập trường nghiêng về các nhóm lớn. Gán chỉ tiêu dùng chung cho dòng đại diện tránh cộng lặp tổng nhưng cần xem nhóm của dòng đại diện khi diễn giải cơ cấu.

### 16 · Cơ cấu chỉ tiêu tuyển sinh theo năm (%)

**Tỷ trọng từng ngành dịch chuyển ra sao dù tổng chỉ tiêu tăng?** Đào tạo, hàng 2, vị trí 1 từ trái. Ảnh 7–8.

- **ZIP** · `charts/chart_16.yaml` · UUID `95f7b8e1-6d6d-4e66-a9c1-1c82c7eb539c` · `echarts_area`.
- **Nguồn** · `v71_quota_shares` ← delta.education.fact_admission, delta.education.dim_major. Năm × nhóm ngành. LEFT JOIN major_key rồi GROUP BY và chia cho tổng cửa sổ cùng năm.
- **Tính** · `SUM(quota_share)`. Chiều `year_label, major_group`. Lọc không đặt thêm. Giới hạn 50000 dòng.
- **Hiển thị** · X năm 2019–2026, Y tỷ trọng trong năm. Miền chồng 100%, màu theo chín nhóm.
- **SQL P, P2, N** · Kỹ thuật và công nghệ giảm từ 36,838% xuống 33,462%. Khoa học giáo dục tăng từ 4,027% lên 6,405%. Máy tính và CNTT từ 11,089% còn 10,727%.
- **Diễn giải** · Tổng chín phần mỗi năm bằng 1. Tỷ trọng kỹ thuật giảm 3,376 điểm dù quy mô ước từ tỷ trọng 2019 khoảng 27,6 nghìn tăng lên 34.067. Không suy giảm số chỗ từ giảm tỷ trọng.

### 17 · Học phí theo nhóm ngành năm 2026 (triệu đồng/năm)

**Học phí năm của chương trình phân bố thế nào?** Đào tạo, hàng 2, vị trí 2 từ trái. Ảnh 7–8.

- **ZIP** · `charts/chart_17.yaml` · UUID `107f1cc0-a581-4c55-bd72-44866983ab59` · `box_plot`.
- **Nguồn** · `v71_program_fees` ← delta.education.fact_admission, delta.education.dim_major. Dòng phí trước khi gom theo chương trình. LEFT JOIN major_key, lọc YEAR và PARSED, loại giá trị và mã chương trình NULL. Chia một triệu.
- **Tính** · `AVG(tuition_million)`. Chiều `major_group, program_key`. Lọc year_label == 2026. Giới hạn 50000 dòng.
- **Hiển thị** · X nhóm ngành, Y triệu đồng/năm. Hộp theo mức trung điểm học phí của từng chương trình năm 2026.
- **SQL T, T2, T3** · 886 dòng YEAR/PARSED, 885 mã. Trung vị chính xác Máy tính và CNTT 42,75 (93), kỹ thuật 34 (329), khoa học giáo dục 26,85 (45). Toàn mẫu hợp lệ 18,836–100.
- **Diễn giải** · Chênh 15,90 triệu giữa CNTT và khoa học giáo dục. Sức khỏe chỉ một mẫu, nghệ thuật bốn. Không trộn 163 tín chỉ, 28 theo tháng, 2 toàn khóa, 2 miễn thiếu đơn vị năm. Không kết luận chi phí thực trả hay khả năng chi trả.

### 18 · Lương đăng tuyển và thu nhập thống kê (triệu đồng)

**Ở nơi có đủ mẫu, mức lương đăng tuyển trung vị và thu nhập thống kê cùng năm có thứ hạng giống nhau không?** Phân tích tích hợp, hàng 1, vị trí 1 từ trái. Ảnh 9.

- **ZIP** · `charts/chart_18.yaml` · UUID `414a67d7-b312-486c-9c4e-8587934b1639` · `table`.
- **Nguồn** · `v7_regional` ← delta.jobs.fact_job_posting, delta.economic.fact_economic_statistics, delta.economic.dim_economic_indicator, delta.shared.dim_date, delta.shared.dim_location. Địa phương đủ mẫu lương năm 2025. INNER JOIN theo location_key sau tổng hợp, tra chỉ báo, ngày và địa phương.
- **Tính** · `Cột gốc province, salary_samples, advertised, income`. Chiều `province`. Lọc không đặt thêm. Giới hạn 100 dòng.
- **Hiển thị** · Bảng 2025, mỗi dòng một địa phương. Cột số mẫu, lương giữa khoảng trung vị xấp xỉ (triệu đồng), thu nhập bình quân tháng (triệu đồng/tháng).
- **SQL A, A2, E3, V** · 957 tin, 588 có lương. Năm địa phương đủ điều kiện còn 474 mẫu. Hà Nội 274 mẫu, 17,67 và 12,13. Hồ Chí Minh 158 mẫu, 15 và 10,68. Bắc Ninh và Bình Dương cùng mức đăng 15 nhưng thu nhập 9,59 và 10,24. Đà Nẵng 11 mẫu, 10 và 9,83.
- **Diễn giải** · Ba địa phương cùng mức đăng có thu nhập thống kê khác nhau. Hà Nội và Hồ Chí Minh chiếm 432/474 (91,14%). Không trừ hai cột để suy chênh thu nhập, do kỳ lương đăng chưa đồng nhất và hai quần thể khác nhau.

### 18A · Chỉ tiêu khảo sát và lao động qua đào tạo (2019–2025)

**Ở cùng địa phương, chỉ tiêu của mẫu trường và tỷ lệ lao động qua đào tạo có luôn cùng chiều?** Phân tích tích hợp, hàng 1, vị trí 2 từ trái. Ảnh 9.

- **ZIP** · `charts/chart_18A.yaml` · UUID `25d2c68a-c76e-4d97-9e6e-18ea30530e6f` · `mixed_timeseries`.
- **Nguồn** · `v71_education_economy` ← delta.education.fact_admission, delta.economic.fact_economic_statistics, delta.shared.dim_date, delta.economic.dim_economic_indicator, delta.shared.dim_location. Năm × địa phương. Ghép trong theo năm và location_key sau tổng hợp, tra chỉ báo, ngày và địa phương.
- **Tính** · `CASE WHEN COUNT(DISTINCT location_key) = 1 THEN MAX(places) END · CASE WHEN COUNT(DISTINCT location_key) = 1 THEN MAX(trained_pct) END`. Chiều `year_label`. Lọc không đặt thêm. Giới hạn 100 dòng.
- **Hiển thị** · X năm 2019–2025. Cột xanh trục trái là chỉ tiêu, đường hồng trục phải là % lao động qua đào tạo. Chọn một tỉnh, thành.
- **SQL B, B2, B3, B4, W** · 63 cặp địa phương–năm duy nhất. Hồ Chí Minh có 9 trường. Năm 2020–2021, chỉ tiêu tăng 29.879 lên 32.899 nhưng tỷ lệ giảm 38,71% xuống 35,55%. Năm 2024–2025, chỉ tiêu giảm từ 36.396 xuống 36.098, tỷ lệ tăng 37,46% lên 39,39%.
- **Diễn giải** · Xu hướng có thể ngược chiều ngay trong cùng mẫu trường. Tỷ lệ phản ánh lao động nhiều lứa tuổi. Nơi học không xác định nơi làm việc và hai chuỗi có độ trễ khác nhau. Không so độ cao hai trục, không gán cơ chế nhân quả.

### 19 · Tỷ trọng tin tuyển dụng và chỉ tiêu đào tạo theo nhóm ngành (%)

**Cơ cấu tin đã ánh xạ và cơ cấu chỉ tiêu trực tiếp khác nhau ở ngành nào?** Phân tích tích hợp, hàng 2, vị trí 1 từ trái. Ảnh 9–11.

- **ZIP** · `charts/chart_19.yaml` · UUID `3e749019-d45c-4f24-a571-9604a2f96685` · `echarts_timeseries_bar`.
- **Nguồn** · `v7_gap` ← delta.ml.ml_training_gap, delta.ml.ml_runs. Một nhóm ngành của run gap mới nhất đã hoàn thành. Đầu vào gồm delta.jobs.fact_job_posting, delta.education.fact_admission và delta.education.dim_major. Ghép trước khi xuất ML theo mã nhóm và kỳ.
- **Tính** · `MAX(demand_share) · MAX(training_share)`. Chiều `group_name`. Lọc không đặt thêm. Giới hạn 100 dòng.
- **Hiển thị** · X tỷ trọng %, Y tám nhóm ngành năm 2025. Thanh ghép xanh lam cho tuyển dụng, xanh mint cho đào tạo. Hai tỷ lệ gốc ở thang 0–1.
- **SQL C, C2, C3, C4, X, X6** · Kỹ thuật và công nghệ 442/785 = 56,31% so với 31.714/92.925 = 34,13%, lệch +22,18 điểm. Khoa học xã hội 82 tin, 10,45% so với 16,67%, lệch −6,23 điểm. Khoa học tự nhiên có 0 tin ánh xạ và 4.108 chỉ tiêu.
- **Diễn giải** · Mẫu tin tập trung ở kỹ thuật hơn mẫu chỉ tiêu. 0 tin chỉ là không có bản ghi khớp quy tắc. Không quy phần trăm thành số người thiếu hoặc thừa. Mẫu số khác Chart 14 được giải thích ở phần đối soát.

### 20 · Doanh nghiệp hoạt động và tin thu thập năm 2025 (cỡ điểm theo số doanh nghiệp đăng tin)

**Địa phương có nhiều doanh nghiệp hoạt động hơn có luôn có nhiều tin ghi nhận hơn?** Phân tích tích hợp, hàng 3, vị trí 1 từ trái. Ảnh 10–11.

- **ZIP** · `charts/chart_20.yaml` · UUID `a9aaa400-bcae-409f-acd3-c6d318b281b7` · `bubble_v2`.
- **Nguồn** · `v71_enterprises_postings` ← delta.jobs.fact_job_posting, delta.economic.fact_economic_statistics, delta.shared.dim_date, delta.economic.dim_economic_indicator, delta.shared.dim_location. Năm × địa phương. JOIN theo năm và location_key sau tổng hợp, tra địa phương, ngày và chỉ báo.
- **Tính** · `MAX(firms) · MAX(postings) · MAX(advertisers)`. Chiều `province, economic_region`. Lọc không đặt thêm. Giới hạn 100 dòng.
- **Hiển thị** · Năm 2025. X doanh nghiệp hoạt động, Y tin, cả hai trục logarit. Cỡ điểm là số mã doanh nghiệp đăng tin, màu là vùng. Mỗi điểm một địa phương.
- **SQL D, D2, V, A2** · 43 địa phương có 917 tin. Hà Nội có 164.783 doanh nghiệp hoạt động, 371 tin từ 330 mã công ty. Hồ Chí Minh có 241.425 doanh nghiệp, 277 tin từ 259 mã. Bình Dương 42.674, 41 và 35.
- **Diễn giải** · Thứ hạng đảo chiều giữa hai thành phố. Hai nơi chiếm 648/917 (70,67%), 24/43 địa phương dưới 5 tin. Không dùng tỷ số hai loại doanh nghiệp làm tỷ lệ tham gia tuyển dụng. Không gán không tin cho địa phương vắng mặt.

### 21 · Cơ cấu liên kết tin và kỹ năng

**Cơ cấu liên kết kỹ năng thuộc loại nào?** Nhu cầu kỹ năng, hàng 1, vị trí 1 từ trái. Ảnh 12–14.

- **ZIP** · `charts/chart_21.yaml` · UUID `45c8f3ea-0d1d-48cd-af1a-8a7933de156d` · `pie`.
- **Nguồn** · `v71_skill_pairs` ← delta.jobs.fact_job_skill, delta.jobs.dim_skill. Một cặp tin × kỹ năng sau kiểm R6. DISTINCT job_id, skill_id, skill_key rồi LEFT JOIN qua skill_key và skill_id. UPPER/TRIM cho loại, xử lý tên trùng theo loại.
- **Tính** · `COUNT(*)`. Chiều `skill_type`. Lọc không đặt thêm. Giới hạn 100 dòng.
- **Hiển thị** · Donut theo skill_type, giá trị là liên kết, toàn mẫu tin có kỹ năng. Xanh mint cứng, tím mềm, vàng ngoại ngữ.
- **SQL R, R2, R6** · 99.854 liên kết cứng (72,09%), 38.662 mềm (27,91%), 2 ngoại ngữ. Tổng 138.518 cặp. Có 17.012 tin đề cập kỹ năng cứng và 13.091 tin đề cập kỹ năng mềm.
- **Diễn giải** · Một tin có thể thuộc cả hai loại. Hai tỷ lệ làm tròn che phần ngoại ngữ rất nhỏ. Không dùng tỷ trọng liên kết làm tỷ lệ tin hay tần suất lặp từ.

### 22 · 15 kỹ năng được nhiều tin đề cập nhất

**Kỹ năng nào xuất hiện trong nhiều tin nhất?** Nhu cầu kỹ năng, hàng 1, vị trí 2 từ trái. Ảnh 12–14.

- **ZIP** · `charts/chart_22.yaml` · UUID `00d77537-c611-48fa-b2f2-df8fcd0439b6` · `echarts_timeseries_bar`.
- **Nguồn** · `v71_skill_pairs` ← delta.jobs.fact_job_skill, delta.jobs.dim_skill. Một cặp tin × kỹ năng sau kiểm R6. DISTINCT job_id, skill_id, skill_key rồi LEFT JOIN qua skill_key và skill_id. UPPER/TRIM cho loại, xử lý tên trùng theo loại.
- **Tính** · `COUNT(DISTINCT job_id)`. Chiều `skill_name`. Lọc không đặt thêm. Giới hạn 15 dòng.
- **Hiển thị** · X số tin riêng biệt, Y tên kỹ năng. Thanh ngang top 15 toàn mẫu, không tách loại.
- **SQL R3, K, R2** · Giao tiếp 5.362, Excel 3.814, bán hàng 3.035, tiếng Anh 2.846, đàm phán 2.633. Giao tiếp hơn Excel 1.548 tin và có mặt trong 30,63% tổng tin.
- **Diễn giải** · Mỗi tin được tính một lần cho từng nhãn. Không cộng các hàng để ra tổng số tin. Thứ tự nhãn hiển thị không nhất thiết giảm dần.

### 23 · 10 kỹ năng cứng theo số tin

**Kỹ năng cứng nào có độ phủ lớn nhất?** Nhu cầu kỹ năng, hàng 2, vị trí 1 từ trái. Ảnh 13–14.

- **ZIP** · `charts/chart_23.yaml` · UUID `90009008-3295-4da4-bbd1-53640b52dd9a` · `table`.
- **Nguồn** · `v71_skill_pairs` ← delta.jobs.fact_job_skill, delta.jobs.dim_skill. Một cặp tin × kỹ năng sau kiểm R6. DISTINCT job_id, skill_id, skill_key rồi LEFT JOIN qua skill_key và skill_id. UPPER/TRIM cho loại, xử lý tên trùng theo loại.
- **Tính** · `COUNT(DISTINCT job_id)`. Chiều `skill_name`. Lọc skill_type == Kỹ năng cứng. Giới hạn 10 dòng.
- **Hiển thị** · Bảng xếp hạng 10 nhãn cứng, cột kỹ năng và số tin, toàn kỳ.
- **SQL R4, R** · Excel 3.814, bán hàng 3.035, tiếng Anh 2.846. Bán đứng riêng với 2.292. Cuối nhóm là phân tích báo cáo tài chính 1.328.
- **Diễn giải** · Excel hơn bán hàng 779 tin. Hai nhãn bán và bán hàng có thể giao nhau. Không gộp bằng phép cộng. Tiếng Anh thuộc loại cứng theo dữ liệu đang lưu, khác nhãn English trong nhóm ngoại ngữ.

### 24 · 10 kỹ năng mềm theo số tin

**Các kỹ năng mềm phổ biến có mức đề cập gần nhau không?** Nhu cầu kỹ năng, hàng 2, vị trí 2 từ trái. Ảnh 13–14.

- **ZIP** · `charts/chart_24.yaml` · UUID `8d1bad2e-b6da-4510-9ae5-179954e2f1a1` · `echarts_timeseries_scatter`.
- **Nguồn** · `v71_skill_pairs` ← delta.jobs.fact_job_skill, delta.jobs.dim_skill. Một cặp tin × kỹ năng sau kiểm R6. DISTINCT job_id, skill_id, skill_key rồi LEFT JOIN qua skill_key và skill_id. UPPER/TRIM cho loại, xử lý tên trùng theo loại.
- **Tính** · `COUNT(DISTINCT job_id)`. Chiều `skill_name`. Lọc skill_type == Kỹ năng mềm. Giới hạn 10 dòng.
- **Hiển thị** · X số tin, Y nhãn mềm, điểm tím top 10 toàn kỳ.
- **SQL R4, R** · Giao tiếp 5.362 so với đàm phán 2.633, hơn hai lần. Làm việc nhóm 2.385, làm việc độc lập 1.981. Chịu được áp lực 1.457 và chịu áp lực công việc 1.452.
- **Diễn giải** · Khoảng cách hai nhãn cuối ví dụ chỉ 5 tin. Cần kiểm tra trùng nghĩa và tập job_id trước khi kết luận về thứ hạng. Không gọi các đề cập là điều kiện tuyển bắt buộc.


## Kỹ năng và thực nghiệm ML cần tách khỏi mô tả giao diện

**Chuỗi xử lý văn bản.** jobs/nlp/ner.py dòng 21–38 và 87–125 kiểm nhãn BIO cứng/mềm, dùng tokenizer của checkpoint, tách đoạn, ghép vị trí và phân loại token. jobs/silver/clean_jobs.py dòng 345–506, 1130–1150 và 1308–1382 cho thấy luồng NER có cache, kiểm tra cấu trúc và ngưỡng, chuẩn hóa tên gần nhau bằng SBERT trong cùng loại. Nhãn có sẵn ở nguồn cũng qua bước nhận diện trong luồng này. Cache tái sử dụng kết quả, không phải phép đo chất lượng. NER nhận diện đoạn và loại, còn việc chuẩn hóa, chọn đại diện, khử trùng và ghép chiều là các bước xử lý tiếp theo. jobs/gold/build_jobs_gold.py dòng 472–490 và 580–596 kiểm khóa và giữ bằng chứng lịch sử. Hồ sơ truy vết trước ghi 138.184 cặp hiện hành và 334 cặp lịch sử. Không quy toàn bộ cho một lần chạy NER.

- R2 và R6 cho 138.518 dòng, 138.518 cặp khác nhau, không có liên kết mồ côi theo khóa được kiểm. Có 3.717 mã kỹ năng khác nhau, 17.204 tin có ít nhất một kỹ năng, 304 tin không có liên kết. 17.204/17.508 = 98,26% là độ phủ của phép khai thác. 138.518/17.508 ≈ 7,91 liên kết/tin tính cả tin không có liên kết. Không dùng các tỷ lệ này thay độ chính xác nhận diện.
- Cặp đã khử trùng không đếm số lần lặp từ trong cùng văn bản. Chưa xác định tổng số lần nhắc thô. R5 kiểm schema không có is_required. jobs/machine_learning/inputs.py dòng 54–59 dùng NULL khi thiếu cột. Không có căn cứ đếm tin bắt buộc kỹ năng. Tên gần nghĩa còn tách nhãn, một mã không nhất thiết là một năng lực tách biệt về ngữ nghĩa.
- X5 cho cả 1.242 dòng ml_skill_gap trong run gap mang unknown_no_curriculum_data. gap.py dòng 56–113 phân biệt bằng chứng chương trình và tên ngành thay thế. Không thể kết luận một kỹ năng vắng trong chương trình chỉ vì chưa có dữ liệu. Không có chart lương theo kỹ năng trong gói.

|Đối tượng|Có trong giao diện ZIP?|Đối chứng thực nghiệm và giới hạn|
|---|---|---|
|Cơ cấu theo nhóm ngành|Có, 19|Dữ liệu dẫn xuất ml_training_gap. Không phải kết quả dự báo hoặc bằng chứng kỹ năng bị thiếu.|
|Dự báo|Không|X, X2, X3 và jobs/machine_learning/forecast.py dòng 68–155. Gốc 12/2025 có 35 tin đã phân nhóm, 8 nhóm, dự báo 43 mỗi tháng 01–03/2026 theo moving_average_3. Không cộng ba lần số gốc. MAE kiểm thử 3,83 / 5,44 / 5,63 so với giữ nguyên 2,38 / 4,19 / 5,94. Tách lựa chọn theo validation khỏi hai gốc kiểm thử. Cần xác định đúng lần chạy khi đối chiếu P2744–2745. Không coi dự báo lịch sử là tương lai hiện tại. Chưa xác minh cận trên và dưới trong ảnh cũ.|
|Phân cụm|Không|X4 có 8 dòng, 4 có cluster_id, 2 cụm có nhãn trong lần potential được chọn. jobs/machine_learning/potential.py dòng 61–90 phân cụm nhóm ngành, khác cụm địa phương P2803. Chưa chứng minh trùng mẫu sáu nhóm ở P2737.|
|Khoảng cách kỹ năng, lương theo kỹ năng|Không|P2793–2798, X5, R5. Đủ dữ liệu để mô tả tin có đề cập, không đủ để so trực tiếp chương trình học hoặc định giá kỹ năng.|

Trước khi viết tiếp, chốt bộ ảnh dùng làm minh chứng, xác nhận năm và lọc tại lúc chụp, kiểm tra nguồn chỉ tiêu năm 2025 và tổng tỷ trọng ngành 2025, tách kết quả chạy thử ở Chương 3 khỏi những gì xuất hiện trên Dashboard. Chưa có bằng chứng độc lập về kỳ trả lương, độ phủ tin theo thời gian, chứng từ công bố cho tất cả CSV hoặc nguyên nhân biến động. Không thay đổi dàn ý và không tự cấp số Hình 4.x.

## Danh mục Virtual Dataset và SQL nguyên bản

Nguồn lấy từ trường sql trong datasets/Trino của ZIP. Các UUID dưới đây là dataset_uuid nối tới chart. Không hiển thị thông tin đăng nhập.

### v71_company_labels

`datasets/Trino/v71_company_labels.yaml` · `23bf11d3-d78b-4144-af81-92f7494da6c7` · chart 13.

```sql
WITH jobs AS (
SELECT j.job_id,j.company_id,j.source_name,j.posted_date,CAST(year(j.posted_date) AS varchar) AS job_year,coalesce(l.province_name,'Không xác định') province,coalesce(c.company_name,'Không xác định') company,CASE j.education_level WHEN 'UNIVERSITY' THEN 'Đại học' WHEN 'COLLEGE' THEN 'Cao đẳng' WHEN 'INTERMEDIATE' THEN 'Trung cấp' WHEN 'HIGH_SCHOOL' THEN 'THPT' WHEN 'NOT_REQUIRED' THEN 'Không yêu cầu' WHEN 'CERTIFICATE' THEN 'Chứng chỉ' WHEN 'POSTGRADUATE' THEN 'Sau đại học' WHEN 'MASTER' THEN 'Thạc sĩ' ELSE 'Không có thông tin' END education,CAST(j.salary_midpoint_vnd AS double)/1000000 salary_million,CASE WHEN j.salary_midpoint_vnd IS NULL THEN NULL WHEN j.salary_midpoint_vnd < 5000000 THEN '01. Dưới 5' WHEN j.salary_midpoint_vnd < 10000000 THEN '02. 5–10' WHEN j.salary_midpoint_vnd < 20000000 THEN '03. 10–20' WHEN j.salary_midpoint_vnd < 30000000 THEN '04. 20–30' WHEN j.salary_midpoint_vnd < 50000000 THEN '05. 30–50' ELSE '06. Từ 50' END salary_band FROM delta.jobs.fact_job_posting j LEFT JOIN delta.shared.dim_location l ON j.location_key=l.location_key LEFT JOIN delta.jobs.dim_company c ON j.company_key=c.company_key
), simplified AS (
 SELECT jobs.*,
 CASE lower(trim(company))
 WHEN 'ngân hàng tmcp quân đội' THEN 'NH Quân Đội'
 WHEN 'công ty cp giáo dục đại dương' THEN 'GD Đại Dương'
 WHEN 'ngân hàng tmcp việt nam thịnh vượng - vpbank' THEN 'VPBank'
 WHEN 'ngân hàng tmcp lộc phát việt nam (lpbank)' THEN 'LPBank'
 WHEN 'ngân hàng tmcp phát triển tp.hcm (hdbank)' THEN 'HDBank'
 WHEN 'ngân hàng tmcp quốc tế việt nam' THEN 'NH Quốc Tế VN'
 WHEN 'ngân hàng thương mại cổ phần sài gòn tài lộc (sacombank)' THEN 'Sacombank'
 WHEN 'ngân hàng tmcp đại chúng việt nam - pvcombank' THEN 'PVcomBank'
 WHEN 'headhunter hrchannels group' THEN 'HRchannels'
 ELSE regexp_replace(trim(company),'(?i)^(công ty|cty|công ty trách nhiệm hữu hạn)\s+((tnhh|cổ phần|cp|tnhh mtv)\s+)?','')
 END AS short_name
 FROM jobs
), candidates AS (
 SELECT *, replace(CASE WHEN length(short_name)>18 THEN concat(substr(short_name,1,17),'…')
 WHEN short_name='' THEN substr(company,1,18) ELSE short_name END,'#','＃') AS base_label
 FROM simplified
), labels AS (
 SELECT *, dense_rank() OVER (PARTITION BY base_label ORDER BY company) AS idx,
 min(company) OVER (PARTITION BY base_label) <> max(company) OVER (PARTITION BY base_label) AS repeated_label
 FROM candidates
)
SELECT job_id, company_id, source_name, posted_date, job_year, province, company, education, salary_million, salary_band,
 CASE WHEN repeated_label THEN concat(base_label,' #',cast(idx AS varchar)) ELSE base_label END AS company_display
FROM labels
```

### v71_skill_pairs

`datasets/Trino/v71_skill_pairs.yaml` · `47a95981-e131-457c-b911-fa0857178828` · chart 21, 22, 23, 24.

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

### v71_survey_schools

`datasets/Trino/v71_survey_schools.yaml` · `491f112a-7ab1-40a1-b62f-813d72630097` · chart 04.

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

### v7_economic

`datasets/Trino/v7_economic.yaml` · `be616100-b1f6-4a87-a9bc-6826037decf1` · chart 05, 06, 07, 08.

```sql
SELECT CAST(d.year_number AS varchar) year_label,l.location_code,l.province_name AS province,i.indicator_code,i.indicator_name,ind.industry_code,ind.industry_name,CAST(f.indicator_value AS double) AS val FROM delta.economic.fact_economic_statistics f JOIN delta.shared.dim_date d ON f.date_key=d.date_key JOIN delta.shared.dim_location l ON f.location_key=l.location_key JOIN delta.economic.dim_economic_indicator i ON f.indicator_key=i.indicator_key LEFT JOIN delta.economic.dim_industry ind ON f.industry_key=ind.industry_key
```

### v7_education

`datasets/Trino/v7_education.yaml` · `3130511a-f8dc-4007-bd80-fcc751906833` · chart 14, 15.

```sql
SELECT a.admission_year,CAST(a.admission_year AS varchar) AS year_label,m.field_group_name AS major_group,u.university_name AS university,a.quota_total_contribution AS quota,a.tuition_avg/1000000 AS tuition_million,a.tuition_unit FROM delta.education.fact_admission a LEFT JOIN delta.education.dim_major m ON a.major_key=m.major_key LEFT JOIN delta.education.dim_university u ON a.university_key=u.university_key
```

### v7_gap

`datasets/Trino/v7_gap.yaml` · `801327a6-d10e-4b71-9685-6e5873fae3cb` · chart 19.

```sql
SELECT group_name, group_code, demand_share, training_share, gap_pp, posting_count, quota FROM delta.ml.ml_training_gap WHERE run_id=(SELECT run_id FROM delta.ml.ml_runs WHERE model_selection='gap' AND status='completed' ORDER BY created_at DESC,run_id DESC LIMIT 1)
```

### v7_jobs

`datasets/Trino/v7_jobs.yaml` · `80dd84c4-9fd6-46eb-b0d4-df4e0e91eedf` · chart 01, 02, 03, 10, 11, 12.

```sql
SELECT j.job_id,j.company_id,j.source_name,j.posted_date,CAST(year(j.posted_date) AS varchar) AS job_year,coalesce(l.province_name,'Không xác định') province,coalesce(c.company_name,'Không xác định') company,CASE j.education_level WHEN 'UNIVERSITY' THEN 'Đại học' WHEN 'COLLEGE' THEN 'Cao đẳng' WHEN 'INTERMEDIATE' THEN 'Trung cấp' WHEN 'HIGH_SCHOOL' THEN 'THPT' WHEN 'NOT_REQUIRED' THEN 'Không yêu cầu' WHEN 'CERTIFICATE' THEN 'Chứng chỉ' WHEN 'POSTGRADUATE' THEN 'Sau đại học' WHEN 'MASTER' THEN 'Thạc sĩ' ELSE 'Không có thông tin' END education,CAST(j.salary_midpoint_vnd AS double)/1000000 salary_million,CASE WHEN j.salary_midpoint_vnd IS NULL THEN NULL WHEN j.salary_midpoint_vnd < 5000000 THEN '01. Dưới 5' WHEN j.salary_midpoint_vnd < 10000000 THEN '02. 5–10' WHEN j.salary_midpoint_vnd < 20000000 THEN '03. 10–20' WHEN j.salary_midpoint_vnd < 30000000 THEN '04. 20–30' WHEN j.salary_midpoint_vnd < 50000000 THEN '05. 30–50' ELSE '06. Từ 50' END salary_band FROM delta.jobs.fact_job_posting j LEFT JOIN delta.shared.dim_location l ON j.location_key=l.location_key LEFT JOIN delta.jobs.dim_company c ON j.company_key=c.company_key
```

### v7_regional

`datasets/Trino/v7_regional.yaml` · `ffeaf8ed-b5e9-4803-86f8-6f575f2b34cc` · chart 18.

```sql
WITH j AS (SELECT location_key,COUNT(*) AS salary_samples,approx_percentile(CAST(salary_midpoint_vnd AS double),0.5)/1000000 AS advertised FROM delta.jobs.fact_job_posting WHERE year(posted_date)=2025 AND salary_midpoint_vnd IS NOT NULL GROUP BY 1 HAVING COUNT(*)>=10), e AS (SELECT f.location_key,MAX(CAST(f.indicator_value AS double))/1000 AS income FROM delta.economic.fact_economic_statistics f JOIN delta.economic.dim_economic_indicator i ON f.indicator_key=i.indicator_key JOIN delta.shared.dim_date d ON f.date_key=d.date_key WHERE i.indicator_code='average_monthly_income' AND d.year_number=2025 GROUP BY 1) SELECT l.province_name province,j.salary_samples,round(j.advertised,2) AS advertised,round(e.income,2) AS income FROM j JOIN e ON j.location_key=e.location_key JOIN delta.shared.dim_location l ON j.location_key=l.location_key
```

### v71_quota_shares

`datasets/Trino/v71_quota_shares.yaml` · `bd87b19f-a503-45ad-ab1a-836ca6dd0c86` · chart 16.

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

`datasets/Trino/v71_program_fees.yaml` · `4c0b0e99-a7b7-4819-b016-20d14d84edb5` · chart 17.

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

### v71_income_regions

`datasets/Trino/v71_income_regions.yaml` · `4730f8be-6002-49f4-9023-8bbba5ca4672` · chart 09.

```sql
SELECT d.year_number AS yr,l.location_code,l.province_name AS province,l.economic_region,CAST(f.indicator_value AS double) AS val
FROM delta.economic.fact_economic_statistics f
JOIN delta.shared.dim_date d ON d.date_key=f.date_key
JOIN delta.shared.dim_location l ON l.location_key=f.location_key
JOIN delta.economic.dim_economic_indicator i ON i.indicator_key=f.indicator_key
WHERE d.year_number=2025 AND i.indicator_code='average_monthly_income' AND l.location_code<>'VN'
```

### v71_enterprises_postings

`datasets/Trino/v71_enterprises_postings.yaml` · `577c8af9-f6d4-4b92-8e0c-5b0c237c8b9e` · chart 20.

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

### v71_education_economy

`datasets/Trino/v71_education_economy.yaml` · `e5ee2a67-2bf5-45bc-90b4-e23c39e792c5` · chart 18A.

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

## Truy vấn đối chứng và kết quả Trino

55 phép SELECT khác nhau đã chạy thành công, không tính lần thử phải điều chỉnh cách truyền Unicode và kiểm tra schema. Dưới đây là SQL sau khi thay đúng truy vấn dataset, bỏ lớp SELECT ngoài chỉ đánh dấu mã kiểm tra và biểu diễn chuỗi Unicode dưới dạng chữ đọc được. CSV bỏ cột mã kiểm tra. Thứ tự dòng Trino có thể khác thứ tự trục. Các cột _colN theo thứ tự biểu thức SELECT, ô trống có thể là NULL. Khi có nhiều phép đo trong cùng truy vấn, đọc tên cột hoặc biểu thức tương ứng. Mã F trả chi tiết 21 ngành qua 11 năm. R5 là đối chiếu danh sách cột sau khi truy vấn is_required không tìm được trường.

### K

```sql
select count(*) rows_n,count(distinct job_id) jobs,count(distinct company_id) firms,count(salary_million) salaries,approx_percentile(salary_million,0.5) median, min(posted_date) first_day,max(posted_date) last_day,count_if(posted_date is null) no_date from (
SELECT j.job_id,j.company_id,j.source_name,j.posted_date,CAST(year(j.posted_date) AS varchar) AS job_year,coalesce(l.province_name,'Không xác định') province,coalesce(c.company_name,'Không xác định') company,CASE j.education_level WHEN 'UNIVERSITY' THEN 'Đại học' WHEN 'COLLEGE' THEN 'Cao đẳng' WHEN 'INTERMEDIATE' THEN 'Trung cấp' WHEN 'HIGH_SCHOOL' THEN 'THPT' WHEN 'NOT_REQUIRED' THEN 'Không yêu cầu' WHEN 'CERTIFICATE' THEN 'Chứng chỉ' WHEN 'POSTGRADUATE' THEN 'Sau đại học' WHEN 'MASTER' THEN 'Thạc sĩ' ELSE 'Không có thông tin' END education,CAST(j.salary_midpoint_vnd AS double)/1000000 salary_million,CASE WHEN j.salary_midpoint_vnd IS NULL THEN NULL WHEN j.salary_midpoint_vnd < 5000000 THEN '01. Dưới 5' WHEN j.salary_midpoint_vnd < 10000000 THEN '02. 5–10' WHEN j.salary_midpoint_vnd < 20000000 THEN '03. 10–20' WHEN j.salary_midpoint_vnd < 30000000 THEN '04. 20–30' WHEN j.salary_midpoint_vnd < 50000000 THEN '05. 30–50' ELSE '06. Từ 50' END salary_band FROM delta.jobs.fact_job_posting j LEFT JOIN delta.shared.dim_location l ON j.location_key=l.location_key LEFT JOIN delta.jobs.dim_company c ON j.company_key=c.company_key
) 
```

```csv
"rows_n","jobs","firms","salaries","median","first_day","last_day","no_date"
"17508","17508","4117","9498","16.93176772666328","2018-04-30","2026-12-11","682"
```

### S

```sql
select source_name,min(posted_date),max(posted_date),count(*),count_if(posted_date is null),count(salary_million),approx_percentile(salary_million,0.5),count_if(job_year='2025'),count_if(job_year='2026') from (
SELECT j.job_id,j.company_id,j.source_name,j.posted_date,CAST(year(j.posted_date) AS varchar) AS job_year,coalesce(l.province_name,'Không xác định') province,coalesce(c.company_name,'Không xác định') company,CASE j.education_level WHEN 'UNIVERSITY' THEN 'Đại học' WHEN 'COLLEGE' THEN 'Cao đẳng' WHEN 'INTERMEDIATE' THEN 'Trung cấp' WHEN 'HIGH_SCHOOL' THEN 'THPT' WHEN 'NOT_REQUIRED' THEN 'Không yêu cầu' WHEN 'CERTIFICATE' THEN 'Chứng chỉ' WHEN 'POSTGRADUATE' THEN 'Sau đại học' WHEN 'MASTER' THEN 'Thạc sĩ' ELSE 'Không có thông tin' END education,CAST(j.salary_midpoint_vnd AS double)/1000000 salary_million,CASE WHEN j.salary_midpoint_vnd IS NULL THEN NULL WHEN j.salary_midpoint_vnd < 5000000 THEN '01. Dưới 5' WHEN j.salary_midpoint_vnd < 10000000 THEN '02. 5–10' WHEN j.salary_midpoint_vnd < 20000000 THEN '03. 10–20' WHEN j.salary_midpoint_vnd < 30000000 THEN '04. 20–30' WHEN j.salary_midpoint_vnd < 50000000 THEN '05. 30–50' ELSE '06. Từ 50' END salary_band FROM delta.jobs.fact_job_posting j LEFT JOIN delta.shared.dim_location l ON j.location_key=l.location_key LEFT JOIN delta.jobs.dim_company c ON j.company_key=c.company_key
) group by 1 
```

```csv
"source_name","_col2","_col3","_col4","_col5","_col6","_col7","_col8","_col9"
"timviec365","2018-04-30","2026-12-11","1729","0","1136","15.545833819582214","957","721"
"careerviet","2026-09-15","2026-12-11","15779","682","8362","17.036213037529503","0","15097"
```

### U

```sql
select count(distinct university_key) from (
SELECT DISTINCT a.university_key
FROM delta.education.fact_admission a
JOIN delta.education.dim_university u
  ON u.university_key = a.university_key
WHERE lower(trim(u.university_key)) NOT IN ('', 'unknown', '0', '-1')
  AND lower(trim(u.university_id)) NOT IN ('', 'unknown', 'uni_unknown', 'university_unknown')
  AND lower(trim(u.university_name)) NOT IN ('', 'unknown', 'không xác định')
  AND lower(trim(coalesce(u.university_code, ''))) <> 'unknown'
) 
```

```csv
"_col1"
"21"
```

### E

```sql
select year_label,indicator_code,count(*),count(distinct province),round(sum(val),2) total from (
SELECT CAST(d.year_number AS varchar) year_label,l.location_code,l.province_name AS province,i.indicator_code,i.indicator_name,ind.industry_code,ind.industry_name,CAST(f.indicator_value AS double) AS val FROM delta.economic.fact_economic_statistics f JOIN delta.shared.dim_date d ON f.date_key=d.date_key JOIN delta.shared.dim_location l ON f.location_key=l.location_key JOIN delta.economic.dim_economic_indicator i ON f.indicator_key=i.indicator_key LEFT JOIN delta.economic.dim_industry ind ON f.industry_key=ind.industry_key
) where indicator_code in ('employment','labour_force') and location_code<>'VN' group by 1,2 order by 1,2 
```

```csv
"year_label","indicator_code","_col3","_col4","total"
"2023","labour_force","63","63","52375.87"
"2015","employment","63","63","53138.6"
"2021","employment","63","63","49071.99"
"2022","employment","63","63","50604.84"
"2023","employment","63","63","51287.0"
"2020","employment","63","63","53609.41"
"2018","employment","63","63","54282.27"
"2022","labour_force","63","63","51704.9"
"2024","labour_force","63","63","52942.28"
"2018","labour_force","63","63","55388.0"
"2020","labour_force","63","63","54842.96"
"2015","labour_force","63","63","54266.0"
"2016","labour_force","63","63","54482.8"
"2025","labour_force","63","63","53559.66"
"2017","labour_force","63","63","54819.6"
"2021","labour_force","63","63","50560.6"
"2019","labour_force","63","63","55767.4"
"2017","employment","63","63","53708.8"
"2025","employment","63","63","52474.99"
"2016","employment","63","63","53348.7"
"2019","employment","63","63","54659.14"
"2024","employment","63","63","51860.29"
```

### F

```sql
select year_label,industry_name,max(val) pct from (
SELECT CAST(d.year_number AS varchar) year_label,l.location_code,l.province_name AS province,i.indicator_code,i.indicator_name,ind.industry_code,ind.industry_name,CAST(f.indicator_value AS double) AS val FROM delta.economic.fact_economic_statistics f JOIN delta.shared.dim_date d ON f.date_key=d.date_key JOIN delta.shared.dim_location l ON f.location_key=l.location_key JOIN delta.economic.dim_economic_indicator i ON f.indicator_key=i.indicator_key LEFT JOIN delta.economic.dim_industry ind ON f.industry_key=ind.industry_key
) where indicator_code='employment_share_by_industry' and location_code='VN' and industry_code not in ('ALL','UNKNOWN','NOT_APPLICABLE') group by 1,2 order by 1,2 
```

```csv
"year_label","industry_name","pct"
"2019","Công nghiệp chế biến, chế tạo","20.7"
"2025","Công nghiệp chế biến, chế tạo","23.85"
"2017","Y tế và hoạt động trợ giúp xã hội","1.0"
"2019","Y tế và hoạt động trợ giúp xã hội","1.1"
"2020","Y tế và hoạt động trợ giúp xã hội","1.13"
"2023","Y tế và hoạt động trợ giúp xã hội","1.22"
"2024","Y tế và hoạt động trợ giúp xã hội","1.24"
"2018","Hoạt động làm thuê các công việc trong các hộ gia đình, sản xuất sản phẩm vật chất và dịch vụ tự tiêu dùng của hộ gia đình","0.4"
"2021","Hoạt động làm thuê các công việc trong các hộ gia đình, sản xuất sản phẩm vật chất và dịch vụ tự tiêu dùng của hộ gia đình","0.36"
"2023","Hoạt động làm thuê các công việc trong các hộ gia đình, sản xuất sản phẩm vật chất và dịch vụ tự tiêu dùng của hộ gia đình","0.41"
"2024","Hoạt động làm thuê các công việc trong các hộ gia đình, sản xuất sản phẩm vật chất và dịch vụ tự tiêu dùng của hộ gia đình","0.44"
"2016","Hoạt động dịch vụ khác","1.6"
"2023","Hoạt động dịch vụ khác","2.28"
"2024","Hoạt động dịch vụ khác","2.34"
"2017","Bán buôn và bán lẻ; sửa chữa ô tô, mô tô, xe máy và xe có động cơ khác","12.8"
"2019","Bán buôn và bán lẻ; sửa chữa ô tô, mô tô, xe máy và xe có động cơ khác","13.3"
"2024","Hoạt động kinh doanh bất động sản","0.66"
"2025","Hoạt động kinh doanh bất động sản","0.66"
"2016","Hoạt động hành chính và dịch vụ hỗ trợ","0.5"
"2017","Hoạt động hành chính và dịch vụ hỗ trợ","0.6"
"2018","Hoạt động hành chính và dịch vụ hỗ trợ","0.6"
"2019","Hoạt động hành chính và dịch vụ hỗ trợ","0.7"
"2021","Hoạt động hành chính và dịch vụ hỗ trợ","0.67"
"2019","Hoạt động của Đảng Cộng sản, tổ chức chính trị - xã hội; quản lý Nhà nước, an ninh quốc phòng; đảm bảo xã hội bắt buộc","2.7"
"2017","Hoạt động của các tổ chức và cơ quan quốc tế","0.01"
"2020","Nghệ thuật, vui chơi và giải trí","0.49"
"2022","Nghệ thuật, vui chơi và giải trí","0.56"
"2025","Nghệ thuật, vui chơi và giải trí","0.57"
"2020","Hoạt động tài chính, ngân hàng và bảo hiểm","0.85"
"2015","Dịch vụ lưu trú và ăn uống","4.6"
"2016","Dịch vụ lưu trú và ăn uống","4.6"
"2018","Dịch vụ lưu trú và ăn uống","5.0"
"2019","Dịch vụ lưu trú và ăn uống","5.0"
"2020","Dịch vụ lưu trú và ăn uống","5.11"
"2023","Dịch vụ lưu trú và ăn uống","5.71"
"2017","Cung cấp nước; hoạt động quản lý và xử lý rác thải, nước thải","0.3"
"2018","Cung cấp nước; hoạt động quản lý và xử lý rác thải, nước thải","0.3"
"2020","Cung cấp nước; hoạt động quản lý và xử lý rác thải, nước thải","0.31"
"2025","Cung cấp nước; hoạt động quản lý và xử lý rác thải, nước thải","0.32"
"2015","Thông tin và truyền thông","0.7"
"2017","Thông tin và truyền thông","0.6"
"2023","Nông nghiệp, lâm nghiệp và thủy sản","26.94"
"2021","Hoạt động chuyên môn, khoa học và công nghệ","0.64"
"2023","Hoạt động chuyên môn, khoa học và công nghệ","0.8"
"2015","Vận tải, kho bãi","3.1"
"2017","Vận tải, kho bãi","3.2"
"2023","Vận tải, kho bãi","3.94"
"2020","Xây dựng","8.76"
"2019","Khai khoáng","0.4"
"2022","Khai khoáng","0.39"
"2024","Khai khoáng","0.35"
"2024","Giáo dục và đào tạo","3.89"
"2018","Sản xuất và phân phối điện, khí đốt, nước nóng, hơi nước và điều hoà không khí","0.3"
"2024","Sản xuất và phân phối điện, khí đốt, nước nóng, hơi nước và điều hoà không khí","0.31"
"2018","Công nghiệp chế biến, chế tạo","18.4"
"2024","Công nghiệp chế biến, chế tạo","23.57"
"2016","Y tế và hoạt động trợ giúp xã hội","1.1"
"2022","Y tế và hoạt động trợ giúp xã hội","1.18"
"2025","Y tế và hoạt động trợ giúp xã hội","1.26"
"2015","Hoạt động làm thuê các công việc trong các hộ gia đình, sản xuất sản phẩm vật chất và dịch vụ tự tiêu dùng của hộ gia đình","0.4"
"2022","Hoạt động làm thuê các công việc trong các hộ gia đình, sản xuất sản phẩm vật chất và dịch vụ tự tiêu dùng của hộ gia đình","0.39"
"2025","Hoạt động làm thuê các công việc trong các hộ gia đình, sản xuất sản phẩm vật chất và dịch vụ tự tiêu dùng của hộ gia đình","0.43"
"2019","Hoạt động dịch vụ khác","1.8"
"2021","Hoạt động dịch vụ khác","2.05"
"2025","Hoạt động dịch vụ khác","2.4"
"2015","Bán buôn và bán lẻ; sửa chữa ô tô, mô tô, xe máy và xe có động cơ khác","12.7"
"2016","Bán buôn và bán lẻ; sửa chữa ô tô, mô tô, xe máy và xe có động cơ khác","12.7"
"2020","Bán buôn và bán lẻ; sửa chữa ô tô, mô tô, xe máy và xe có động cơ khác","13.6"
"2021","Bán buôn và bán lẻ; sửa chữa ô tô, mô tô, xe máy và xe có động cơ khác","14.68"
"2022","Bán buôn và bán lẻ; sửa chữa ô tô, mô tô, xe máy và xe có động cơ khác","15.6"
"2019","Hoạt động kinh doanh bất động sản","0.6"
"2020","Hoạt động hành chính và dịch vụ hỗ trợ","0.67"
"2020","Hoạt động của Đảng Cộng sản, tổ chức chính trị - xã hội; quản lý Nhà nước, an ninh quốc phòng; đảm bảo xã hội bắt buộc","2.7"
"2021","Hoạt động của Đảng Cộng sản, tổ chức chính trị - xã hội; quản lý Nhà nước, an ninh quốc phòng; đảm bảo xã hội bắt buộc","2.8"
"2025","Hoạt động của Đảng Cộng sản, tổ chức chính trị - xã hội; quản lý Nhà nước, an ninh quốc phòng; đảm bảo xã hội bắt buộc","2.6"
"2015","Hoạt động của các tổ chức và cơ quan quốc tế","0.01"
"2018","Hoạt động của các tổ chức và cơ quan quốc tế","0.01"
"2021","Hoạt động của các tổ chức và cơ quan quốc tế","0.01"
"2023","Hoạt động của các tổ chức và cơ quan quốc tế","0.01"
"2024","Nghệ thuật, vui chơi và giải trí","0.57"
"2015","Hoạt động tài chính, ngân hàng và bảo hiểm","0.7"
"2021","Dịch vụ lưu trú và ăn uống","5.08"
"2019","Cung cấp nước; hoạt động quản lý và xử lý rác thải, nước thải","0.3"
"2022","Cung cấp nước; hoạt động quản lý và xử lý rác thải, nước thải","0.36"
"2023","Cung cấp nước; hoạt động quản lý và xử lý rác thải, nước thải","0.3"
"2024","Cung cấp nước; hoạt động quản lý và xử lý rác thải, nước thải","0.32"
"2018","Thông tin và truyền thông","0.6"
"2015","Nông nghiệp, lâm nghiệp và thủy sản","43.6"
"2016","Nông nghiệp, lâm nghiệp và thủy sản","41.6"
"2017","Nông nghiệp, lâm nghiệp và thủy sản","40.0"
"2018","Nông nghiệp, lâm nghiệp và thủy sản","37.6"
"2019","Nông nghiệp, lâm nghiệp và thủy sản","34.5"
"2020","Nông nghiệp, lâm nghiệp và thủy sản","33.06"
"2025","Nông nghiệp, lâm nghiệp và thủy sản","25.76"
"2017","Hoạt động chuyên môn, khoa học và công nghệ","0.5"
"2016","Vận tải, kho bãi","3.0"
"2021","Vận tải, kho bãi","3.78"
"2016","Xây dựng","7.2"
"2018","Xây dựng","7.9"
"2022","Xây dựng","9.17"
"2023","Xây dựng","9.25"
"2025","Xây dựng","8.56"
"2017","Khai khoáng","0.4"
"2018","Khai khoáng","0.4"
"2015","Giáo dục và đào tạo","3.5"
"2018","Giáo dục và đào tạo","3.8"
"2021","Sản xuất và phân phối điện, khí đốt, nước nóng, hơi nước và điều hoà không khí","0.31"
"2023","Sản xuất và phân phối điện, khí đốt, nước nóng, hơi nước và điều hoà không khí","0.28"
"2025","Sản xuất và phân phối điện, khí đốt, nước nóng, hơi nước và điều hoà không khí","0.31"
"2017","Công nghiệp chế biến, chế tạo","17.8"
"2021","Công nghiệp chế biến, chế tạo","22.84"
"2022","Công nghiệp chế biến, chế tạo","23.25"
"2021","Y tế và hoạt động trợ giúp xã hội","1.22"
"2017","Hoạt động dịch vụ khác","1.6"
"2018","Hoạt động dịch vụ khác","1.7"
"2018","Bán buôn và bán lẻ; sửa chữa ô tô, mô tô, xe máy và xe có động cơ khác","13.4"
"2023","Bán buôn và bán lẻ; sửa chữa ô tô, mô tô, xe máy và xe có động cơ khác","15.14"
"2024","Bán buôn và bán lẻ; sửa chữa ô tô, mô tô, xe máy và xe có động cơ khác","15.08"
"2025","Bán buôn và bán lẻ; sửa chữa ô tô, mô tô, xe máy và xe có động cơ khác","15.08"
"2015","Hoạt động kinh doanh bất động sản","0.3"
"2016","Hoạt động kinh doanh bất động sản","0.4"
"2020","Hoạt động kinh doanh bất động sản","0.6"
"2021","Hoạt động kinh doanh bất động sản","0.63"
"2022","Hoạt động kinh doanh bất động sản","0.72"
"2015","Hoạt động hành chính và dịch vụ hỗ trợ","0.6"
"2022","Hoạt động hành chính và dịch vụ hỗ trợ","0.72"
"2023","Hoạt động hành chính và dịch vụ hỗ trợ","0.81"
"2024","Hoạt động hành chính và dịch vụ hỗ trợ","0.8"
"2025","Hoạt động hành chính và dịch vụ hỗ trợ","0.81"
"2015","Hoạt động của Đảng Cộng sản, tổ chức chính trị - xã hội; quản lý Nhà nước, an ninh quốc phòng; đảm bảo xã hội bắt buộc","3.2"
"2022","Hoạt động của Đảng Cộng sản, tổ chức chính trị - xã hội; quản lý Nhà nước, an ninh quốc phòng; đảm bảo xã hội bắt buộc","2.54"
"2024","Hoạt động của Đảng Cộng sản, tổ chức chính trị - xã hội; quản lý Nhà nước, an ninh quốc phòng; đảm bảo xã hội bắt buộc","2.63"
"2016","Hoạt động của các tổ chức và cơ quan quốc tế","0.0"
"2019","Hoạt động của các tổ chức và cơ quan quốc tế","0.01"
"2022","Hoạt động của các tổ chức và cơ quan quốc tế","0.01"
"2024","Hoạt động của các tổ chức và cơ quan quốc tế","0.01"
"2016","Nghệ thuật, vui chơi và giải trí","0.5"
"2021","Nghệ thuật, vui chơi và giải trí","0.55"
"2017","Hoạt động tài chính, ngân hàng và bảo hiểm","0.7"
"2018","Hoạt động tài chính, ngân hàng và bảo hiểm","0.8"
"2019","Hoạt động tài chính, ngân hàng và bảo hiểm","0.9"
"2022","Hoạt động tài chính, ngân hàng và bảo hiểm","0.97"
"2017","Dịch vụ lưu trú và ăn uống","4.6"
"2024","Dịch vụ lưu trú và ăn uống","6.02"
"2025","Dịch vụ lưu trú và ăn uống","6.15"
"2021","Cung cấp nước; hoạt động quản lý và xử lý rác thải, nước thải","0.34"
"2022","Thông tin và truyền thông","0.62"
"2023","Thông tin và truyền thông","0.66"
"2024","Thông tin và truyền thông","0.65"
"2025","Thông tin và truyền thông","0.66"
"2021","Nông nghiệp, lâm nghiệp và thủy sản","29.06"
"2022","Nông nghiệp, lâm nghiệp và thủy sản","27.54"
"2024","Nông nghiệp, lâm nghiệp và thủy sản","26.36"
"2015","Hoạt động chuyên môn, khoa học và công nghệ","0.5"
"2018","Hoạt động chuyên môn, khoa học và công nghệ","0.5"
"2022","Hoạt động chuyên môn, khoa học và công nghệ","0.71"
"2024","Hoạt động chuyên môn, khoa học và công nghệ","0.8"
"2025","Hoạt động chuyên môn, khoa học và công nghệ","0.82"
"2015","Xây dựng","6.2"
"2017","Xây dựng","7.5"
"2019","Xây dựng","8.4"
"2021","Xây dựng","9.26"
"2021","Khai khoáng","0.36"
"2020","Giáo dục và đào tạo","3.74"
"2021","Giáo dục và đào tạo","3.79"
"2015","Sản xuất và phân phối điện, khí đốt, nước nóng, hơi nước và điều hoà không khí","0.3"
"2016","Sản xuất và phân phối điện, khí đốt, nước nóng, hơi nước và điều hoà không khí","0.3"
"2019","Sản xuất và phân phối điện, khí đốt, nước nóng, hơi nước và điều hoà không khí","0.4"
"2020","Sản xuất và phân phối điện, khí đốt, nước nóng, hơi nước và điều hoà không khí","0.32"
"2015","Công nghiệp chế biến, chế tạo","15.9"
"2016","Công nghiệp chế biến, chế tạo","17.0"
"2020","Công nghiệp chế biến, chế tạo","21.08"
"2023","Công nghiệp chế biến, chế tạo","23.31"
"2015","Y tế và hoạt động trợ giúp xã hội","1.0"
"2018","Y tế và hoạt động trợ giúp xã hội","1.1"
"2016","Hoạt động làm thuê các công việc trong các hộ gia đình, sản xuất sản phẩm vật chất và dịch vụ tự tiêu dùng của hộ gia đình","0.4"
"2017","Hoạt động làm thuê các công việc trong các hộ gia đình, sản xuất sản phẩm vật chất và dịch vụ tự tiêu dùng của hộ gia đình","0.4"
"2019","Hoạt động làm thuê các công việc trong các hộ gia đình, sản xuất sản phẩm vật chất và dịch vụ tự tiêu dùng của hộ gia đình","0.4"
"2020","Hoạt động làm thuê các công việc trong các hộ gia đình, sản xuất sản phẩm vật chất và dịch vụ tự tiêu dùng của hộ gia đình","0.4"
"2015","Hoạt động dịch vụ khác","1.6"
"2020","Hoạt động dịch vụ khác","1.9"
"2022","Hoạt động dịch vụ khác","2.18"
"2017","Hoạt động kinh doanh bất động sản","0.4"
"2018","Hoạt động kinh doanh bất động sản","0.5"
"2023","Hoạt động kinh doanh bất động sản","0.7"
"2016","Hoạt động của Đảng Cộng sản, tổ chức chính trị - xã hội; quản lý Nhà nước, an ninh quốc phòng; đảm bảo xã hội bắt buộc","3.2"
"2017","Hoạt động của Đảng Cộng sản, tổ chức chính trị - xã hội; quản lý Nhà nước, an ninh quốc phòng; đảm bảo xã hội bắt buộc","3.2"
"2018","Hoạt động của Đảng Cộng sản, tổ chức chính trị - xã hội; quản lý Nhà nước, an ninh quốc phòng; đảm bảo xã hội bắt buộc","3.0"
"2023","Hoạt động của Đảng Cộng sản, tổ chức chính trị - xã hội; quản lý Nhà nước, an ninh quốc phòng; đảm bảo xã hội bắt buộc","2.51"
"2020","Hoạt động của các tổ chức và cơ quan quốc tế","0.01"
"2025","Hoạt động của các tổ chức và cơ quan quốc tế","0.01"
"2015","Nghệ thuật, vui chơi và giải trí","0.5"
"2017","Nghệ thuật, vui chơi và giải trí","0.5"
"2018","Nghệ thuật, vui chơi và giải trí","0.5"
"2019","Nghệ thuật, vui chơi và giải trí","0.5"
"2023","Nghệ thuật, vui chơi và giải trí","0.57"
"2016","Hoạt động tài chính, ngân hàng và bảo hiểm","0.7"
"2021","Hoạt động tài chính, ngân hàng và bảo hiểm","0.99"
"2023","Hoạt động tài chính, ngân hàng và bảo hiểm","0.96"
"2024","Hoạt động tài chính, ngân hàng và bảo hiểm","0.96"
"2025","Hoạt động tài chính, ngân hàng và bảo hiểm","0.97"
"2022","Dịch vụ lưu trú và ăn uống","5.31"
"2015","Cung cấp nước; hoạt động quản lý và xử lý rác thải, nước thải","0.2"
"2016","Cung cấp nước; hoạt động quản lý và xử lý rác thải, nước thải","0.3"
"2016","Thông tin và truyền thông","0.6"
"2019","Thông tin và truyền thông","0.6"
"2020","Thông tin và truyền thông","0.63"
"2021","Thông tin và truyền thông","0.58"
"2016","Hoạt động chuyên môn, khoa học và công nghệ","0.4"
"2019","Hoạt động chuyên môn, khoa học và công nghệ","0.6"
"2020","Hoạt động chuyên môn, khoa học và công nghệ","0.65"
"2018","Vận tải, kho bãi","3.2"
"2019","Vận tải, kho bãi","3.5"
"2020","Vận tải, kho bãi","3.67"
"2022","Vận tải, kho bãi","3.77"
"2024","Vận tải, kho bãi","4.06"
"2025","Vận tải, kho bãi","4.12"
"2024","Xây dựng","8.94"
"2015","Khai khoáng","0.4"
"2016","Khai khoáng","0.4"
"2020","Khai khoáng","0.32"
"2023","Khai khoáng","0.33"
"2025","Khai khoáng","0.34"
"2016","Giáo dục và đào tạo","3.5"
"2017","Giáo dục và đào tạo","3.6"
"2019","Giáo dục và đào tạo","3.6"
"2022","Giáo dục và đào tạo","3.74"
"2023","Giáo dục và đào tạo","3.85"
"2025","Giáo dục và đào tạo","3.91"
"2017","Sản xuất và phân phối điện, khí đốt, nước nóng, hơi nước và điều hoà không khí","0.3"
"2022","Sản xuất và phân phối điện, khí đốt, nước nóng, hơi nước và điều hoà không khí","0.28"
```

### G

```sql
select * from (select *,rank() over(partition by indicator_code order by pct desc) rnk from (select indicator_code,province,max(val) pct from (
SELECT CAST(d.year_number AS varchar) year_label,l.location_code,l.province_name AS province,i.indicator_code,i.indicator_name,ind.industry_code,ind.industry_name,CAST(f.indicator_value AS double) AS val FROM delta.economic.fact_economic_statistics f JOIN delta.shared.dim_date d ON f.date_key=d.date_key JOIN delta.shared.dim_location l ON f.location_key=l.location_key JOIN delta.economic.dim_economic_indicator i ON f.indicator_key=i.indicator_key LEFT JOIN delta.economic.dim_industry ind ON f.industry_key=ind.industry_key
) where year_label='2025' and indicator_code in ('unemployment_rate','trained_labour_rate') group by 1,2)) where rnk<=10 order by 1,4 
```

```csv
"indicator_code","province","pct","rnk"
"unemployment_rate","Lạng Sơn","4.05","1"
"unemployment_rate","Cần Thơ","3.97","2"
"unemployment_rate","Hà Tĩnh","3.97","2"
"unemployment_rate","Tiền Giang","3.97","2"
"unemployment_rate","Thừa Thiên Huế","3.93","5"
"unemployment_rate","Yên Bái","3.77","6"
"unemployment_rate","Sóc Trăng","3.75","7"
"unemployment_rate","Ninh Thuận","3.64","8"
"unemployment_rate","Phú Yên","3.59","9"
"unemployment_rate","Kiên Giang","3.49","10"
"trained_labour_rate","Hà Nội","54.89","1"
"trained_labour_rate","Đà Nẵng","52.36","2"
"trained_labour_rate","Quảng Ninh","44.02","3"
"trained_labour_rate","Ninh Bình","42.2","4"
"trained_labour_rate","Hải Phòng","40.1","5"
"trained_labour_rate","Hồ Chí Minh","39.39","6"
"trained_labour_rate","Thái Nguyên","38.2","7"
"trained_labour_rate","Bắc Ninh","38.17","8"
"trained_labour_rate","Vĩnh Phúc","37.39","9"
"trained_labour_rate","Phú Thọ","35.6","10"
```

### I

```sql
select economic_region,count(*),min(v),approx_percentile(v,0.25),approx_percentile(v,0.50),approx_percentile(v,0.75),max(v) from (select economic_region,location_code,max(val) v from (
SELECT d.year_number AS yr,l.location_code,l.province_name AS province,l.economic_region,CAST(f.indicator_value AS double) AS val
FROM delta.economic.fact_economic_statistics f
JOIN delta.shared.dim_date d ON d.date_key=f.date_key
JOIN delta.shared.dim_location l ON l.location_key=f.location_key
JOIN delta.economic.dim_economic_indicator i ON i.indicator_key=f.indicator_key
WHERE d.year_number=2025 AND i.indicator_code='average_monthly_income' AND l.location_code<>'VN'
) group by 1,2) group by 1 
```

```csv
"economic_region","_col2","_col3","_col4","_col5","_col6","_col7"
"Đồng bằng sông Hồng","11","8105.55","8682.24","9425.7","9806.94","12133.15"
"Đồng bằng sông Cửu Long","13","6300.0","6767.21","7093.18","7966.91","8599.19"
"Đông Nam Bộ","6","7883.39","7921.36","10137.99","10242.79","10680.68"
"Bắc Trung Bộ và duyên hải miền Trung","14","6085.16","7004.41","7112.9","7503.82","9828.88"
"Trung du và miền núi phía Bắc","14","3144.87","4747.64","6497.12","6704.15","8064.96"
"Tây Nguyên","5","5195.73","5911.33","6572.99","7283.45","7429.37"
```

### J

```sql
select province,count(distinct job_id) n from (
SELECT j.job_id,j.company_id,j.source_name,j.posted_date,CAST(year(j.posted_date) AS varchar) AS job_year,coalesce(l.province_name,'Không xác định') province,coalesce(c.company_name,'Không xác định') company,CASE j.education_level WHEN 'UNIVERSITY' THEN 'Đại học' WHEN 'COLLEGE' THEN 'Cao đẳng' WHEN 'INTERMEDIATE' THEN 'Trung cấp' WHEN 'HIGH_SCHOOL' THEN 'THPT' WHEN 'NOT_REQUIRED' THEN 'Không yêu cầu' WHEN 'CERTIFICATE' THEN 'Chứng chỉ' WHEN 'POSTGRADUATE' THEN 'Sau đại học' WHEN 'MASTER' THEN 'Thạc sĩ' ELSE 'Không có thông tin' END education,CAST(j.salary_midpoint_vnd AS double)/1000000 salary_million,CASE WHEN j.salary_midpoint_vnd IS NULL THEN NULL WHEN j.salary_midpoint_vnd < 5000000 THEN '01. Dưới 5' WHEN j.salary_midpoint_vnd < 10000000 THEN '02. 5–10' WHEN j.salary_midpoint_vnd < 20000000 THEN '03. 10–20' WHEN j.salary_midpoint_vnd < 30000000 THEN '04. 20–30' WHEN j.salary_midpoint_vnd < 50000000 THEN '05. 30–50' ELSE '06. Từ 50' END salary_band FROM delta.jobs.fact_job_posting j LEFT JOIN delta.shared.dim_location l ON j.location_key=l.location_key LEFT JOIN delta.jobs.dim_company c ON j.company_key=c.company_key
) where province is not null and province<>'Không xác định' group by 1 order by 2 desc limit 10 
```

```csv
"province","n"
"Hồ Chí Minh","5996"
"Hà Nội","4416"
"Bình Dương","664"
"Đồng Nai","657"
"Long An","309"
"Hải Phòng","297"
"Đà Nẵng","287"
"Hưng Yên","221"
"Bà Rịa - Vũng Tàu","210"
"Bắc Ninh","195"
```

### L

```sql
select education,count(distinct job_id) n,count(v) known,min(v),approx_percentile(v,0.5),max(v) from (select education,job_id,avg(salary_million) v from (
SELECT j.job_id,j.company_id,j.source_name,j.posted_date,CAST(year(j.posted_date) AS varchar) AS job_year,coalesce(l.province_name,'Không xác định') province,coalesce(c.company_name,'Không xác định') company,CASE j.education_level WHEN 'UNIVERSITY' THEN 'Đại học' WHEN 'COLLEGE' THEN 'Cao đẳng' WHEN 'INTERMEDIATE' THEN 'Trung cấp' WHEN 'HIGH_SCHOOL' THEN 'THPT' WHEN 'NOT_REQUIRED' THEN 'Không yêu cầu' WHEN 'CERTIFICATE' THEN 'Chứng chỉ' WHEN 'POSTGRADUATE' THEN 'Sau đại học' WHEN 'MASTER' THEN 'Thạc sĩ' ELSE 'Không có thông tin' END education,CAST(j.salary_midpoint_vnd AS double)/1000000 salary_million,CASE WHEN j.salary_midpoint_vnd IS NULL THEN NULL WHEN j.salary_midpoint_vnd < 5000000 THEN '01. Dưới 5' WHEN j.salary_midpoint_vnd < 10000000 THEN '02. 5–10' WHEN j.salary_midpoint_vnd < 20000000 THEN '03. 10–20' WHEN j.salary_midpoint_vnd < 30000000 THEN '04. 20–30' WHEN j.salary_midpoint_vnd < 50000000 THEN '05. 30–50' ELSE '06. Từ 50' END salary_band FROM delta.jobs.fact_job_posting j LEFT JOIN delta.shared.dim_location l ON j.location_key=l.location_key LEFT JOIN delta.jobs.dim_company c ON j.company_key=c.company_key
) group by 1,2) group by 1 order by 2 desc 
```

```csv
"education","n","known","_col4","_col5","_col6"
"Không có thông tin","1603","771","1.5","13.683046757164403","60.0"
"Không yêu cầu","314","202","1.0","15.0","100.0"
"Sau đại học","9","5","12.5","13.5","35.0"
"Cao đẳng","4773","2776","1.75","16.233487960858735","200.0"
"THPT","422","304","3.0","12.0","32.5"
"Trung cấp","1266","803","2.0","13.816198224852071","165.0"
"Đại học","9104","4627","0.02","20.660647090067535","130.0"
"Chứng chỉ","16","9","0.12","15.0","30.0"
"Thạc sĩ","1","1","60.0","60.0","60.0"
```

### M

```sql
select company_display,count(distinct job_id) n,count(distinct company_id) ids from (
WITH jobs AS (
SELECT j.job_id,j.company_id,j.source_name,j.posted_date,CAST(year(j.posted_date) AS varchar) AS job_year,coalesce(l.province_name,'Không xác định') province,coalesce(c.company_name,'Không xác định') company,CASE j.education_level WHEN 'UNIVERSITY' THEN 'Đại học' WHEN 'COLLEGE' THEN 'Cao đẳng' WHEN 'INTERMEDIATE' THEN 'Trung cấp' WHEN 'HIGH_SCHOOL' THEN 'THPT' WHEN 'NOT_REQUIRED' THEN 'Không yêu cầu' WHEN 'CERTIFICATE' THEN 'Chứng chỉ' WHEN 'POSTGRADUATE' THEN 'Sau đại học' WHEN 'MASTER' THEN 'Thạc sĩ' ELSE 'Không có thông tin' END education,CAST(j.salary_midpoint_vnd AS double)/1000000 salary_million,CASE WHEN j.salary_midpoint_vnd IS NULL THEN NULL WHEN j.salary_midpoint_vnd < 5000000 THEN '01. Dưới 5' WHEN j.salary_midpoint_vnd < 10000000 THEN '02. 5–10' WHEN j.salary_midpoint_vnd < 20000000 THEN '03. 10–20' WHEN j.salary_midpoint_vnd < 30000000 THEN '04. 20–30' WHEN j.salary_midpoint_vnd < 50000000 THEN '05. 30–50' ELSE '06. Từ 50' END salary_band FROM delta.jobs.fact_job_posting j LEFT JOIN delta.shared.dim_location l ON j.location_key=l.location_key LEFT JOIN delta.jobs.dim_company c ON j.company_key=c.company_key
), simplified AS (
 SELECT jobs.*,
 CASE lower(trim(company))
 WHEN 'ngân hàng tmcp quân đội' THEN 'NH Quân Đội'
 WHEN 'công ty cp giáo dục đại dương' THEN 'GD Đại Dương'
 WHEN 'ngân hàng tmcp việt nam thịnh vượng - vpbank' THEN 'VPBank'
 WHEN 'ngân hàng tmcp lộc phát việt nam (lpbank)' THEN 'LPBank'
 WHEN 'ngân hàng tmcp phát triển tp.hcm (hdbank)' THEN 'HDBank'
 WHEN 'ngân hàng tmcp quốc tế việt nam' THEN 'NH Quốc Tế VN'
 WHEN 'ngân hàng thương mại cổ phần sài gòn tài lộc (sacombank)' THEN 'Sacombank'
 WHEN 'ngân hàng tmcp đại chúng việt nam - pvcombank' THEN 'PVcomBank'
 WHEN 'headhunter hrchannels group' THEN 'HRchannels'
 ELSE regexp_replace(trim(company),'(?i)^(công ty|cty|công ty trách nhiệm hữu hạn)\s+((tnhh|cổ phần|cp|tnhh mtv)\s+)?','')
 END AS short_name
 FROM jobs
), candidates AS (
 SELECT *, replace(CASE WHEN length(short_name)>18 THEN concat(substr(short_name,1,17),'…')
 WHEN short_name='' THEN substr(company,1,18) ELSE short_name END,'#','＃') AS base_label
 FROM simplified
), labels AS (
 SELECT *, dense_rank() OVER (PARTITION BY base_label ORDER BY company) AS idx,
 min(company) OVER (PARTITION BY base_label) <> max(company) OVER (PARTITION BY base_label) AS repeated_label
 FROM candidates
)
SELECT job_id, company_id, source_name, posted_date, job_year, province, company, education, salary_million, salary_band,
 CASE WHEN repeated_label THEN concat(base_label,' #',cast(idx AS varchar)) ELSE base_label END AS company_display
FROM labels
) group by 1 order by 2 desc limit 10 
```

```csv
"company_display","n","ids"
"NH Quân Đội","1863","1"
"GD Đại Dương","388","1"
"VPBank","313","1"
"LPBank","213","1"
"HDBank","176","1"
"NH Quốc Tế VN","107","1"
"Sacombank","104","1"
"Bảo mật","92","1"
"PVcomBank","87","1"
"HRchannels","85","1"
```

### N

```sql
select year_label,sum(quota) places,count(*),count(quota),count(distinct university) from (
SELECT a.admission_year,CAST(a.admission_year AS varchar) AS year_label,m.field_group_name AS major_group,u.university_name AS university,a.quota_total_contribution AS quota,a.tuition_avg/1000000 AS tuition_million,a.tuition_unit FROM delta.education.fact_admission a LEFT JOIN delta.education.dim_major m ON a.major_key=m.major_key LEFT JOIN delta.education.dim_university u ON a.university_key=u.university_key
) group by 1 order by 1 
```

```csv
"year_label","places","_col3","_col4","_col5"
"2026","101808","1081","1077","21"
"2019","74822","774","774","21"
"2025","93165","936","936","21"
"2022","83543","893","893","21"
"2024","91470","893","893","21"
"2023","83564","829","829","21"
"2020","76744","816","816","21"
"2021","82142","859","859","21"
```

### O

```sql
select major_group,sum(quota) places from (
SELECT a.admission_year,CAST(a.admission_year AS varchar) AS year_label,m.field_group_name AS major_group,u.university_name AS university,a.quota_total_contribution AS quota,a.tuition_avg/1000000 AS tuition_million,a.tuition_unit FROM delta.education.fact_admission a LEFT JOIN delta.education.dim_major m ON a.major_key=m.major_key LEFT JOIN delta.education.dim_university u ON a.university_key=u.university_key
) where year_label='2026' group by 1 order by 2 desc 
```

```csv
"major_group","places"
"Khoa học tự nhiên","4799"
"Máy tính và công nghệ thông tin","10921"
"Khoa học xã hội","17170"
"Kinh doanh và quản lý","23578"
"Kỹ thuật và công nghệ","34067"
"Khoa học giáo dục","6521"
"Nông lâm thủy sản và môi trường","4162"
"Nghệ thuật","345"
"Sức khỏe","245"
```

### P

```sql
select major_group,round(100*max(if(year_label='2019',quota_share)),3) y19,round(100*max(if(year_label='2025',quota_share)),3) y25,round(100*max(if(year_label='2026',quota_share)),3) y26 from (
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
) group by 1 order by 4 desc 
```

```csv
"major_group","y19","y25","y26"
"Kinh doanh và quản lý","22.408","23.436","23.159"
"Khoa học xã hội","16.492","16.63","16.865"
"Khoa học tự nhiên","3.544","4.409","4.714"
"Máy tính và công nghệ thông tin","11.089","11.06","10.727"
"Khoa học giáo dục","4.027","5.565","6.405"
"Kỹ thuật và công nghệ","36.838","34.041","33.462"
"Nông lâm thủy sản và môi trường","5.187","4.237","4.088"
"Nghệ thuật","0.2","0.365","0.339"
"Sức khỏe","0.214","0.258","0.241"
```

### P2

```sql
select year_label,count(*),sum(quota_share) from (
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
) group by 1 
```

```csv
"year_label","_col2","_col3"
"2019","9","1.0"
"2026","9","1.0"
"2020","9","1.0"
"2021","9","1.0"
"2022","9","1.0"
"2023","9","1.0"
"2024","9","1.0"
"2025","9","1.0"
```

### T

```sql
select major_group,count(*),min(v),approx_percentile(v,0.5),max(v) from (select program_key,major_group,avg(tuition_million) v from (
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
) where year_label='2026' group by 1,2) group by 1 
```

```csv
"major_group","_col2","_col3","_col4","_col5"
"Kinh doanh & QL","215","19.21","35.304","100.0"
"Khoa học giáo dục","45","18.836","26.85","35.8"
"Khoa học tự nhiên","43","21.924","38.6","80.0"
"Máy tính & CNTT","93","23.562","42.6875","100.0"
"Nông lâm, TS & MT","34","21.708","32.6","88.0"
"Kỹ thuật & CN","329","22.176","34.463","90.0"
"Nghệ thuật","4","25.65","40.0","40.0"
"Sức khỏe","1","32.75","32.75","32.75"
"Khoa học xã hội","121","19.1","29.5","90.0"
```

### A

```sql
select * from (
WITH j AS (SELECT location_key,COUNT(*) AS salary_samples,approx_percentile(CAST(salary_midpoint_vnd AS double),0.5)/1000000 AS advertised FROM delta.jobs.fact_job_posting WHERE year(posted_date)=2025 AND salary_midpoint_vnd IS NOT NULL GROUP BY 1 HAVING COUNT(*)>=10), e AS (SELECT f.location_key,MAX(CAST(f.indicator_value AS double))/1000 AS income FROM delta.economic.fact_economic_statistics f JOIN delta.economic.dim_economic_indicator i ON f.indicator_key=i.indicator_key JOIN delta.shared.dim_date d ON f.date_key=d.date_key WHERE i.indicator_code='average_monthly_income' AND d.year_number=2025 GROUP BY 1) SELECT l.province_name province,j.salary_samples,round(j.advertised,2) AS advertised,round(e.income,2) AS income FROM j JOIN e ON j.location_key=e.location_key JOIN delta.shared.dim_location l ON j.location_key=l.location_key
) 
```

```csv
"province","salary_samples","advertised","income"
"Hà Nội","274","17.67","12.13"
"Bình Dương","18","15.0","10.24"
"Hồ Chí Minh","158","15.0","10.68"
"Đà Nẵng","11","10.0","9.83"
"Bắc Ninh","13","15.0","9.59"
```

### B

```sql
select province,schools,year_label,places,trained_pct from (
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
) where province in ('Hồ Chí Minh','Hà Nội') or year_label in ('2019','2025') order by 1,3 
```

```csv
"province","schools","year_label","places","trained_pct"
"Bình Định","1","2025","5026","26.25"
"Hà Nội","5","2020","16010","48.5"
"Hà Nội","5","2022","18645","50.3"
"Hà Nội","5","2024","20553","53.9"
"Hà Nội","5","2025","22305","54.89"
"Đà Nẵng","1","2025","3635","52.36"
"Vĩnh Long","1","2025","2540","17.2"
"Nghệ An","1","2019","4605","20.7"
"Hồ Chí Minh","9","2020","29879","38.71"
"Hồ Chí Minh","9","2022","34441","35.62"
"Bình Định","1","2019","4813","19.2"
"Hà Nội","5","2019","15740","48.1"
"Cần Thơ","1","2019","9500","16.4"
"Hồ Chí Minh","9","2019","28654","37.1"
"Bình Dương","1","2025","6111","24.62"
"Hà Nội","5","2021","16430","50.27"
"An Giang","1","2019","2420","14.6"
"An Giang","1","2025","2790","16.47"
"Đà Nẵng","1","2019","2890","44.6"
"Cần Thơ","1","2025","10460","25.67"
"Hồ Chí Minh","9","2021","32899","35.55"
"Hà Nội","5","2023","20171","50.77"
"Vĩnh Long","1","2019","2100","15.3"
"Nghệ An","1","2025","4200","27.87"
"Hồ Chí Minh","9","2023","33158","36.01"
"Hồ Chí Minh","9","2024","36396","37.46"
"Hồ Chí Minh","9","2025","36098","39.39"
"Bình Dương","1","2019","4100","21.9"
```

### C

```sql
select * from (
SELECT group_name, group_code, demand_share, training_share, gap_pp, posting_count, quota FROM delta.ml.ml_training_gap WHERE run_id=(SELECT run_id FROM delta.ml.ml_runs WHERE model_selection='gap' AND status='completed' ORDER BY created_at DESC,run_id DESC LIMIT 1)
) order by demand_share desc 
```

```csv
"group_name","group_code","demand_share","training_share","gap_pp","posting_count","quota"
"Nông lâm thủy sản và môi trường","AGR","0.0025477707006369425","0.04247511433952112","-3.992734363888418","2.0","3947.0"
"Nghệ thuật","ART","0.0025477707006369425","0.0036588646758138285","-0.1111093975176886","2.0","340.0"
"Kinh doanh và quản lý","ECO","0.2229299363057325","0.2349636803874092","-1.2033744081676705","175.0","21834.0"
"Khoa học giáo dục","EDU","0.005095541401273885","0.05579768630616088","-5.070214490488699","4.0","5185.0"
"Kỹ thuật và công nghệ","ENG","0.5630573248407643","0.34128598331988164","22.177134152088268","442.0","31714.0"
"Máy tính và công nghệ thông tin","IT","0.09936305732484076","0.11088512241054614","-1.152206508570537","78.0","10304.0"
"Khoa học tự nhiên","SCI","0.0","0.0442076943771859","-4.42076943771859","0.0","4108.0"
"Khoa học xã hội","SOC","0.10445859872611464","0.1667258541834813","-6.226725545736664","82.0","15493.0"
```

### D

```sql
select * from (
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
) order by postings desc 
```

```csv
"location_code","province","economic_region","yr","firms","postings","advertisers"
"74","Bình Dương (2025)","Đông Nam Bộ","2025","42674.0","41","35"
"68","Lâm Đồng (2025)","Tây Nguyên","2025","7430.0","1","1"
"64","Gia Lai (2025)","Tây Nguyên","2025","5079.0","1","1"
"42","Hà Tĩnh (2025)","Bắc Trung Bộ và duyên hải miền Trung","2025","5460.0","3","2"
"30","Hải Dương (2025)","Đồng bằng sông Hồng","2025","10565.0","5","5"
"56","Khánh Hòa (2025)","Bắc Trung Bộ và duyên hải miền Trung","2025","11405.0","11","9"
"37","Ninh Bình (2025)","Đồng bằng sông Hồng","2025","5469.0","3","2"
"38","Thanh Hóa (2025)","Bắc Trung Bộ và duyên hải miền Trung","2025","16358.0","1","1"
"79","Hồ Chí Minh (2025)","Đông Nam Bộ","2025","241425.0","277","259"
"82","Tiền Giang (2025)","Đồng bằng sông Cửu Long","2025","5951.0","2","2"
"94","Sóc Trăng (2025)","Đồng bằng sông Cửu Long","2025","3390.0","2","1"
"35","Hà Nam (2025)","Đồng bằng sông Hồng","2025","5642.0","10","9"
"46","Thừa Thiên Huế (2025)","Bắc Trung Bộ và duyên hải miền Trung","2025","5238.0","1","1"
"40","Nghệ An (2025)","Bắc Trung Bộ và duyên hải miền Trung","2025","13351.0","7","7"
"91","Kiên Giang (2025)","Đồng bằng sông Cửu Long","2025","9442.0","1","1"
"24","Bắc Giang (2025)","Trung du và miền núi phía Bắc","2025","9122.0","7","5"
"36","Nam Định (2025)","Đồng bằng sông Hồng","2025","7829.0","7","7"
"08","Tuyên Quang (2025)","Trung du và miền núi phía Bắc","2025","1760.0","1","1"
"80","Long An (2025)","Đồng bằng sông Cửu Long","2025","13301.0","13","13"
"33","Hưng Yên (2025)","Đồng bằng sông Hồng","2025","9653.0","9","9"
"70","Bình Phước (2025)","Đông Nam Bộ","2025","5934.0","3","3"
"27","Bắc Ninh (2025)","Đồng bằng sông Hồng","2025","16114.0","21","16"
"01","Hà Nội (2025)","Đồng bằng sông Hồng","2025","164783.0","371","330"
"48","Đà Nẵng (2025)","Bắc Trung Bộ và duyên hải miền Trung","2025","22425.0","24","21"
"72","Tây Ninh (2025)","Đông Nam Bộ","2025","5030.0","3","3"
"34","Thái Bình (2025)","Đồng bằng sông Hồng","2025","7997.0","4","4"
"52","Bình Định (2025)","Bắc Trung Bộ và duyên hải miền Trung","2025","8288.0","3","3"
"77","Bà Rịa - Vũng Tàu (2025)","Đông Nam Bộ","2025","12660.0","13","13"
"67","Đắk Nông (2025)","Tây Nguyên","2025","2488.0","1","1"
"22","Quảng Ninh (2025)","Đồng bằng sông Hồng","2025","9601.0","10","10"
"20","Lạng Sơn (2025)","Trung du và miền núi phía Bắc","2025","2652.0","1","1"
"31","Hải Phòng (2025)","Đồng bằng sông Hồng","2025","20465.0","16","14"
"60","Bình Thuận (2025)","Bắc Trung Bộ và duyên hải miền Trung","2025","5478.0","3","3"
"66","Đắk Lắk (2025)","Tây Nguyên","2025","8254.0","2","2"
"44","Quảng Bình (2025)","Bắc Trung Bộ và duyên hải miền Trung","2025","4857.0","1","1"
"92","Cần Thơ (2025)","Đồng bằng sông Cửu Long","2025","11592.0","6","6"
"89","An Giang (2025)","Đồng bằng sông Cửu Long","2025","5200.0","1","1"
"49","Quảng Nam (2025)","Bắc Trung Bộ và duyên hải miền Trung","2025","8121.0","3","3"
"25","Phú Thọ (2025)","Trung du và miền núi phía Bắc","2025","6560.0","3","3"
"75","Đồng Nai (2025)","Đông Nam Bộ","2025","28648.0","15","15"
"45","Quảng Trị (2025)","Bắc Trung Bộ và duyên hải miền Trung","2025","3044.0","1","1"
"26","Vĩnh Phúc (2025)","Đồng bằng sông Hồng","2025","9744.0","4","3"
"19","Thái Nguyên (2025)","Trung du và miền núi phía Bắc","2025","6007.0","5","5"
```

### R

```sql
select skill_type,count(*),count(distinct (job_id,skill_id)),count(distinct job_id),count(distinct skill_id) from (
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
) group by 1 
```

```csv
"skill_type","_col2","_col3","_col4","_col5"
"Ngoại ngữ","2","2","2","1"
"Kỹ năng cứng","99854","99854","17012","3407"
"Kỹ năng mềm","38662","38662","13091","309"
```

### R2

```sql
select count(*),count(distinct (job_id,skill_id)),count(distinct job_id),count(distinct skill_id) from (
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
) 
```

```csv
"_col1","_col2","_col3","_col4"
"138518","138518","17204","3717"
```

### R3

```sql
select skill_name,count(distinct job_id) n from (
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
) group by 1 order by 2 desc limit 15 
```

```csv
"skill_name","n"
"giao tiếp","5362"
"excel","3814"
"bán hàng","3035"
"tiếng anh","2846"
"đàm phán","2633"
"làm việc nhóm","2385"
"chăm sóc khách hàng","2319"
"bán","2292"
"làm việc độc lập","1981"
"giải quyết vấn đề","1850"
"tin học văn phòng","1818"
"phân công","1583"
"xây dựng mối quan hệ","1467"
"chịu được áp lực","1457"
"lập báo cáo","1455"
```

### R4

```sql
select * from (select *,row_number() over(partition by skill_type order by n desc) rn from (select skill_type,skill_name,count(distinct job_id) n from (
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
) where skill_type in ('Kỹ năng cứng','Kỹ năng mềm') group by 1,2)) where rn<=10 order by 1,4 
```

```csv
"skill_type","skill_name","n","rn"
"Kỹ năng cứng","excel","3814","1"
"Kỹ năng cứng","bán hàng","3035","2"
"Kỹ năng cứng","tiếng anh","2846","3"
"Kỹ năng cứng","chăm sóc khách hàng","2319","4"
"Kỹ năng cứng","bán","2292","5"
"Kỹ năng cứng","tin học văn phòng","1818","6"
"Kỹ năng cứng","lập báo cáo","1455","7"
"Kỹ năng cứng","phân tích dữ liệu","1440","8"
"Kỹ năng cứng","tuyển dụng","1365","9"
"Kỹ năng cứng","phân tích báo cáo tài chính","1328","10"
"Kỹ năng mềm","giao tiếp","5362","1"
"Kỹ năng mềm","đàm phán","2633","2"
"Kỹ năng mềm","làm việc nhóm","2385","3"
"Kỹ năng mềm","làm việc độc lập","1981","4"
"Kỹ năng mềm","giải quyết vấn đề","1850","5"
"Kỹ năng mềm","phân công","1583","6"
"Kỹ năng mềm","xây dựng mối quan hệ","1467","7"
"Kỹ năng mềm","chịu được áp lực","1457","8"
"Kỹ năng mềm","chịu áp lực công việc","1452","9"
"Kỹ năng mềm","thuyết phục","1334","10"
```

### X

```sql
select model_selection,status,run_id,first_month,last_month,mapping_version from (select *,row_number() over(partition by model_selection order by created_at desc,run_id desc) rn from delta.ml.ml_runs where status='completed') where rn=1 
```

```csv
"model_selection","status","run_id","first_month","last_month","mapping_version"
"gap","completed","f8decafa095a417c94ed72ac31da190f","2025-01","2025-12","candidate-local-groups-2025-title-review-v3"
"potential","completed","7f97b7c1350f40c287b35d72f0ac5e92","2025-01","2025-12","candidate-local-groups-2025-title-review-v3"
"forecast","completed","bda67041274e41fcb9e2475ae058e516","2025-01","2025-12","candidate-local-groups-2025-title-review-v3"
```

### Y

```sql
select count(*),count(distinct admission_fact_key),sum(quota),sum(quota_total_contribution),count(distinct university_key),count_if(quota_total_contribution is null) from delta.education.fact_admission where admission_year=2026 
```

```csv
"_col1","_col2","_col3","_col4","_col5","_col6"
"1081","1081","101658","101808","21","4"
```

### Z

```sql
select year(posted_date) yr,count(*),count(salary_midpoint_vnd),count_if(regexp_like(lower(concat(job_id,' ',coalesce(job_title,''))),'demo00[1-4]|invalid sample|test data|synthetic|mock job|fake job')) suspected from delta.jobs.fact_job_posting group by 1 order by 1 
```

```csv
"yr","_col2","_col3","suspected"
"2022","8","4","0"
"2021","2","2","0"
"2024","33","11","0"
"2023","6","5","0"
"2018","1","0","0"
"2025","957","588","0"
"2026","15818","8539","0"
"","682","348","0"
"2019","1","1","0"
```

### F2

```sql
select year_label,count(*) branches,round(sum(pct),2) total_pct from (select year_label,industry_name,max(val) pct from (
SELECT CAST(d.year_number AS varchar) year_label,l.location_code,l.province_name AS province,i.indicator_code,i.indicator_name,ind.industry_code,ind.industry_name,CAST(f.indicator_value AS double) AS val FROM delta.economic.fact_economic_statistics f JOIN delta.shared.dim_date d ON f.date_key=d.date_key JOIN delta.shared.dim_location l ON f.location_key=l.location_key JOIN delta.economic.dim_economic_indicator i ON f.indicator_key=i.indicator_key LEFT JOIN delta.economic.dim_industry ind ON f.industry_key=ind.industry_key
) where indicator_code='employment_share_by_industry' and location_code='VN' and industry_code not in ('ALL','UNKNOWN','NOT_APPLICABLE') group by 1,2 order by 1,2) group by 1 
```

```csv
"year_label","branches","total_pct"
"2015","21","100.01"
"2019","21","100.01"
"2017","21","100.01"
"2023","21","99.98"
"2020","21","100.0"
"2022","21","100.01"
"2024","21","100.0"
"2025","21","99.59"
"2021","21","100.0"
"2018","21","100.01"
"2016","21","100.0"
```

### B2

```sql
select count(*),count(distinct (year_label,location_key)),count(distinct province),min(year_label),max(year_label),min(schools),max(schools) from (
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
) 
```

```csv
"_col1","_col2","_col3","_col4","_col5","_col6","_col7"
"63","63","9","2019","2025","1","9"
```

### B3

```sql
select province,count(distinct roster),count(*) from (select l.province_name province,a.admission_year,array_sort(array_agg(distinct a.university_key)) roster from delta.education.fact_admission a join delta.shared.dim_location l on a.location_key=l.location_key where a.admission_year between 2019 and 2025 group by 1,2) group by 1 
```

```csv
"province","_col2","_col3"
"Nghệ An","1","7"
"Vĩnh Long","1","7"
"Cần Thơ","1","7"
"Hồ Chí Minh","1","7"
"Bình Định","1","7"
"Bình Dương","1","7"
"Đà Nẵng","1","7"
"An Giang","1","7"
"Hà Nội","1","7"
```

### D2

```sql
select count(*),count(distinct location_code),sum(postings),count_if(postings<5),min(firms),max(firms) from (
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
) 
```

```csv
"_col1","_col2","_col3","_col4","_col5","_col6"
"43","43","917","24","1760.0","241425.0"
```

### C2

```sql
select admission_year,count_if(quota_group_id is not null),sum(if(quota_group_id is null,quota,0)) direct,sum(if(quota_group_id is not null,quota_total_contribution,0)) shared_quota,count_if(quota_group_id is not null and quota_total_contribution>0),count(distinct quota_group_id) from delta.education.fact_admission where admission_year>=2025 group by 1 
```

```csv
"admission_year","_col2","direct","shared_quota","_col5","_col6"
"2025","0","93165","0","0","0"
"2026","12","101658","150","1","1"
```

### X2

```sql
select horizon,selected_model,selected_validation_mae,selected_test_mae,selected_test_rmse,naive_mae,rf_mae from delta.ml.ml_forecast_metrics where run_id=(SELECT run_id FROM delta.ml.ml_runs WHERE model_selection='forecast' AND status='completed' ORDER BY created_at DESC,run_id DESC LIMIT 1) 
```

```csv
"horizon","selected_model","selected_validation_mae","selected_test_mae","selected_test_rmse","naive_mae","rf_mae"
"1","moving_average_3","2.8645833333333335","3.833333333333333","6.636389580688182","2.375","2.827076636904761"
"2","moving_average_3","3.1333333333333333","5.4375","10.09984873374074","4.1875",""
"3","moving_average_3","3.0416666666666665","5.625","10.780641085864152","5.9375",""
```

### X3

```sql
select origin_month,forecast_month,count(*),sum(last_month_postings),sum(forecast_postings) from delta.ml.ml_labor_demand_forecast where run_id=(SELECT run_id FROM delta.ml.ml_runs WHERE model_selection='forecast' AND status='completed' ORDER BY created_at DESC,run_id DESC LIMIT 1) group by 1,2 
```

```csv
"origin_month","forecast_month","_col3","_col4","_col5"
"2025-12","2026-01","8","35.0","43.0"
"2025-12","2026-02","8","35.0","43.0"
"2025-12","2026-03","8","35.0","43.0"
```

### X4

```sql
select count(*),count(cluster_id),count(distinct cluster_id) from delta.ml.ml_career_potential where run_id='7f97b7c1350f40c287b35d72f0ac5e92' 
```

```csv
"_col1","_col2","_col3"
"8","4","2"
```

### X5

```sql
select curriculum_evidence,count(*) from delta.ml.ml_skill_gap where run_id='f8decafa095a417c94ed72ac31da190f' group by 1 
```

```csv
"curriculum_evidence","_col2"
"unknown_no_curriculum_data","1242"
```

### R5

```sql
select column_name,data_type from delta.information_schema.columns where table_schema='jobs' and table_name='fact_job_skill' 
```

```csv
"column_name","data_type"
"job_fact_key","varchar"
"skill_key","varchar"
"date_key","integer"
"location_key","varchar"
"job_id","varchar"
"skill_id","varchar"
"reference_date","date"
"skill_source_as_of","date"
"loaded_at","timestamp(3) with time zone"
```

### C3

```sql
select major_group,sum(quota) n from (
SELECT a.admission_year,CAST(a.admission_year AS varchar) AS year_label,m.field_group_name AS major_group,u.university_name AS university,a.quota_total_contribution AS quota,a.tuition_avg/1000000 AS tuition_million,a.tuition_unit FROM delta.education.fact_admission a LEFT JOIN delta.education.dim_major m ON a.major_key=m.major_key LEFT JOIN delta.education.dim_university u ON a.university_key=u.university_key
) where year_label='2025' group by 1 
```

```csv
"major_group","n"
"Kinh doanh và quản lý","21834"
"Khoa học xã hội","15493"
"Kỹ thuật và công nghệ","31714"
"Khoa học giáo dục","5185"
"Máy tính và công nghệ thông tin","10304"
"Khoa học tự nhiên","4108"
"Nông lâm thủy sản và môi trường","3947"
"Nghệ thuật","340"
"Sức khỏe","240"
```

### C4

```sql
select count(*),sum(posting_count),sum(quota),sum(demand_share),sum(training_share),count(distinct group_code) from (
SELECT group_name, group_code, demand_share, training_share, gap_pp, posting_count, quota FROM delta.ml.ml_training_gap WHERE run_id=(SELECT run_id FROM delta.ml.ml_runs WHERE model_selection='gap' AND status='completed' ORDER BY created_at DESC,run_id DESC LIMIT 1)
) 
```

```csv
"_col1","_col2","_col3","_col4","_col5","_col6"
"8","785.0","92925.0","1.0","0.9999999999999999","8"
```

### X6

```sql
select count(*),sum(total_jobs),sum(mapped_jobs),min(sources),max(sources),max(crawl_coverage_verified) from delta.ml.ml_mapping_coverage where run_id='f8decafa095a417c94ed72ac31da190f' 
```

```csv
"_col1","_col2","_col3","_col4","_col5","_col6"
"12","957.0","785.0","timviec365","timviec365","false"
```

### E2

```sql
select indicator_code,indicator_name,unit from delta.economic.dim_economic_indicator where indicator_code in ('enterprise_count','average_monthly_income','unemployment_rate','trained_labour_rate','labour_force','employment','employment_share_by_industry') 
```

```csv
"indicator_code","indicator_name","unit"
"unemployment_rate","Tỷ lệ thất nghiệp","%"
"employment_share_by_industry","Tỷ trọng lao động theo ngành","%"
"average_monthly_income","Thu nhập bình quân","Nghìn đồng/tháng"
"trained_labour_rate","Tỷ lệ lao động qua đào tạo","%"
"labour_force","Lực lượng lao động","Nghìn người"
"employment","Lao động có việc làm","Nghìn người"
"enterprise_count","Doanh nghiệp hoạt động","Doanh nghiệp"
```

### A2

```sql
select coalesce(l.province_name,'missing') place,count(*) jobs,count(j.salary_midpoint_vnd) known from delta.jobs.fact_job_posting j left join delta.shared.dim_location l on j.location_key=l.location_key where year(j.posted_date)=2025 group by 1 having count(j.salary_midpoint_vnd)>=10 or min(l.location_code) is null or min(l.location_code)='' 
```

```csv
"place","jobs","known"
"Đà Nẵng","24","11"
"Bình Dương","41","18"
"Hồ Chí Minh","277","158"
"Không xác định","40","22"
"Bắc Ninh","21","13"
"Hà Nội","371","274"
```

### T2

```sql
select tuition_unit,tuition_status,count(*),count(tuition_avg),count(distinct program_key) from delta.education.fact_admission where admission_year=2026 group by 1,2 
```

```csv
"tuition_unit","tuition_status","_col3","_col4","_col5"
"CREDIT","PARSED","163","163","163"
"MONTH","PARSED","28","28","28"
"COURSE","PARSED","2","2","2"
"YEAR","PARSED","886","886","885"
"","FREE","2","2","2"
```

### J2

```sql
select count_if(province='Không xác định'),count(distinct company),count(distinct company_display) from (
WITH jobs AS (
SELECT j.job_id,j.company_id,j.source_name,j.posted_date,CAST(year(j.posted_date) AS varchar) AS job_year,coalesce(l.province_name,'Không xác định') province,coalesce(c.company_name,'Không xác định') company,CASE j.education_level WHEN 'UNIVERSITY' THEN 'Đại học' WHEN 'COLLEGE' THEN 'Cao đẳng' WHEN 'INTERMEDIATE' THEN 'Trung cấp' WHEN 'HIGH_SCHOOL' THEN 'THPT' WHEN 'NOT_REQUIRED' THEN 'Không yêu cầu' WHEN 'CERTIFICATE' THEN 'Chứng chỉ' WHEN 'POSTGRADUATE' THEN 'Sau đại học' WHEN 'MASTER' THEN 'Thạc sĩ' ELSE 'Không có thông tin' END education,CAST(j.salary_midpoint_vnd AS double)/1000000 salary_million,CASE WHEN j.salary_midpoint_vnd IS NULL THEN NULL WHEN j.salary_midpoint_vnd < 5000000 THEN '01. Dưới 5' WHEN j.salary_midpoint_vnd < 10000000 THEN '02. 5–10' WHEN j.salary_midpoint_vnd < 20000000 THEN '03. 10–20' WHEN j.salary_midpoint_vnd < 30000000 THEN '04. 20–30' WHEN j.salary_midpoint_vnd < 50000000 THEN '05. 30–50' ELSE '06. Từ 50' END salary_band FROM delta.jobs.fact_job_posting j LEFT JOIN delta.shared.dim_location l ON j.location_key=l.location_key LEFT JOIN delta.jobs.dim_company c ON j.company_key=c.company_key
), simplified AS (
 SELECT jobs.*,
 CASE lower(trim(company))
 WHEN 'ngân hàng tmcp quân đội' THEN 'NH Quân Đội'
 WHEN 'công ty cp giáo dục đại dương' THEN 'GD Đại Dương'
 WHEN 'ngân hàng tmcp việt nam thịnh vượng - vpbank' THEN 'VPBank'
 WHEN 'ngân hàng tmcp lộc phát việt nam (lpbank)' THEN 'LPBank'
 WHEN 'ngân hàng tmcp phát triển tp.hcm (hdbank)' THEN 'HDBank'
 WHEN 'ngân hàng tmcp quốc tế việt nam' THEN 'NH Quốc Tế VN'
 WHEN 'ngân hàng thương mại cổ phần sài gòn tài lộc (sacombank)' THEN 'Sacombank'
 WHEN 'ngân hàng tmcp đại chúng việt nam - pvcombank' THEN 'PVcomBank'
 WHEN 'headhunter hrchannels group' THEN 'HRchannels'
 ELSE regexp_replace(trim(company),'(?i)^(công ty|cty|công ty trách nhiệm hữu hạn)\s+((tnhh|cổ phần|cp|tnhh mtv)\s+)?','')
 END AS short_name
 FROM jobs
), candidates AS (
 SELECT *, replace(CASE WHEN length(short_name)>18 THEN concat(substr(short_name,1,17),'…')
 WHEN short_name='' THEN substr(company,1,18) ELSE short_name END,'#','＃') AS base_label
 FROM simplified
), labels AS (
 SELECT *, dense_rank() OVER (PARTITION BY base_label ORDER BY company) AS idx,
 min(company) OVER (PARTITION BY base_label) <> max(company) OVER (PARTITION BY base_label) AS repeated_label
 FROM candidates
)
SELECT job_id, company_id, source_name, posted_date, job_year, province, company, education, salary_million, salary_band,
 CASE WHEN repeated_label THEN concat(base_label,' #',cast(idx AS varchar)) ELSE base_label END AS company_display
FROM labels
) 
```

```csv
"_col1","_col2","_col3"
"1792","4104","4104"
```

### B4

```sql
select year_label,CASE WHEN COUNT(DISTINCT location_key) = 1 THEN MAX(places) END,CASE WHEN COUNT(DISTINCT location_key) = 1 THEN MAX(trained_pct) END from (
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
) where province='Hồ Chí Minh' group by 1 
```

```csv
"year_label","_col2","_col3"
"2019","28654","37.1"
"2023","33158","36.01"
"2025","36098","39.39"
"2022","34441","35.62"
"2021","32899","35.55"
"2020","29879","38.71"
"2024","36396","37.46"
```

### R6

```sql
select count(*),count(distinct (f.job_id,f.skill_id)),count_if(j.job_id is null),count_if(s.skill_key is null) from delta.jobs.fact_job_skill f left join delta.jobs.fact_job_posting j on j.job_id=f.job_id left join delta.jobs.dim_skill s on s.skill_key=f.skill_key and s.skill_id=f.skill_id 
```

```csv
"_col1","_col2","_col3","_col4"
"138518","138518","0","0"
```

### I2

```sql
select economic_region,n,(a[(n+1)/2]+a[(n+2)/2])/2 exact_median from (select economic_region,array_agg(v order by v) a,count(*) n from (select economic_region,location_code,max(val) v from (
SELECT d.year_number AS yr,l.location_code,l.province_name AS province,l.economic_region,CAST(f.indicator_value AS double) AS val
FROM delta.economic.fact_economic_statistics f
JOIN delta.shared.dim_date d ON d.date_key=f.date_key
JOIN delta.shared.dim_location l ON l.location_key=f.location_key
JOIN delta.economic.dim_economic_indicator i ON i.indicator_key=f.indicator_key
WHERE d.year_number=2025 AND i.indicator_code='average_monthly_income' AND l.location_code<>'VN'
) group by 1,2) where v is not null group by 1) 
```

```csv
"economic_region","n","exact_median"
"Trung du và miền núi phía Bắc","14","6465.07"
"Bắc Trung Bộ và duyên hải miền Trung","14","7102.895"
"Đông Nam Bộ","6","9742.015"
"Đồng bằng sông Cửu Long","13","7093.18"
"Tây Nguyên","5","6572.99"
"Đồng bằng sông Hồng","11","9425.7"
```

### L2

```sql
select education,n,(a[(n+1)/2]+a[(n+2)/2])/2 exact_median from (select education,array_agg(v order by v) a,count(*) n from (select education,job_id,avg(salary_million) v from (
SELECT j.job_id,j.company_id,j.source_name,j.posted_date,CAST(year(j.posted_date) AS varchar) AS job_year,coalesce(l.province_name,'Không xác định') province,coalesce(c.company_name,'Không xác định') company,CASE j.education_level WHEN 'UNIVERSITY' THEN 'Đại học' WHEN 'COLLEGE' THEN 'Cao đẳng' WHEN 'INTERMEDIATE' THEN 'Trung cấp' WHEN 'HIGH_SCHOOL' THEN 'THPT' WHEN 'NOT_REQUIRED' THEN 'Không yêu cầu' WHEN 'CERTIFICATE' THEN 'Chứng chỉ' WHEN 'POSTGRADUATE' THEN 'Sau đại học' WHEN 'MASTER' THEN 'Thạc sĩ' ELSE 'Không có thông tin' END education,CAST(j.salary_midpoint_vnd AS double)/1000000 salary_million,CASE WHEN j.salary_midpoint_vnd IS NULL THEN NULL WHEN j.salary_midpoint_vnd < 5000000 THEN '01. Dưới 5' WHEN j.salary_midpoint_vnd < 10000000 THEN '02. 5–10' WHEN j.salary_midpoint_vnd < 20000000 THEN '03. 10–20' WHEN j.salary_midpoint_vnd < 30000000 THEN '04. 20–30' WHEN j.salary_midpoint_vnd < 50000000 THEN '05. 30–50' ELSE '06. Từ 50' END salary_band FROM delta.jobs.fact_job_posting j LEFT JOIN delta.shared.dim_location l ON j.location_key=l.location_key LEFT JOIN delta.jobs.dim_company c ON j.company_key=c.company_key
) group by 1,2) where v is not null group by 1) 
```

```csv
"education","n","exact_median"
"Không có thông tin","771","13.5"
"Không yêu cầu","202","15.0"
"Sau đại học","5","13.5"
"Đại học","4627","20.0"
"Chứng chỉ","9","15.0"
"Thạc sĩ","1","60.0"
"Cao đẳng","2776","16.5"
"Trung cấp","803","13.5"
"THPT","304","12.0"
```

### T3

```sql
select major_group,n,(a[(n+1)/2]+a[(n+2)/2])/2 exact_median from (select major_group,array_agg(v order by v) a,count(*) n from (select major_group,program_key,avg(tuition_million) v from (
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
) where year_label='2026' group by 1,2) where v is not null group by 1) 
```

```csv
"major_group","n","exact_median"
"Khoa học xã hội","121","29.5"
"Nông lâm, TS & MT","34","32.05"
"Máy tính & CNTT","93","42.75"
"Khoa học tự nhiên","43","38.6"
"Kinh doanh & QL","215","35.8"
"Khoa học giáo dục","45","26.85"
"Kỹ thuật & CN","329","34.0"
"Nghệ thuật","4","32.825"
"Sức khỏe","1","32.75"
```

### J3

```sql
select count(*),count(distinct job_id),count_if(regexp_like(lower(coalesce(job_id,'')||' '||coalesce(job_title,'')),'demo00[1-4]|example[.]com|localhost|invalid sample|synthetic|dummy data|mock job|fake job|test data')) suspect,count_if(salary_midpoint_vnd<=0) nonpositive from delta.jobs.fact_job_posting 
```

```csv
"_col1","_col2","suspect","nonpositive"
"17508","17508","0","0"
```

### E3

```sql
select count(*),count(distinct location_key),count(distinct (location_key,indicator_key,date_key)) from delta.economic.fact_economic_statistics f join delta.economic.dim_economic_indicator i using(indicator_key) join delta.shared.dim_date d using(date_key) where year_number=2025 and indicator_code='average_monthly_income' 
```

```csv
"_col1","_col2","_col3"
"63","63","63"
```

### W

```sql
select year_label,count(distinct location_key),sum(places),sum(schools),count(trained_pct) from (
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
) group by 1 
```

```csv
"year_label","_col2","_col3","_col4","_col5"
"2023","9","83564","21","9"
"2021","9","82142","21","9"
"2025","9","93165","21","9"
"2022","9","83543","21","9"
"2024","9","91470","21","9"
"2020","9","76744","21","9"
"2019","9","74822","21","9"
```

### V

```sql
select count(*),count(distinct job_id),count(distinct job_id) filter(where salary_midpoint_vnd is not null) from delta.jobs.fact_job_posting where year(posted_date)=2025 
```

```csv
"_col1","_col2","_col3"
"957","957","588"
```


### H1

```sql
select count(*) n,to_hex(sha256(to_utf8(array_join(array_agg(job_id||'|'||source_url order by job_id||'|'||source_url),'~')))) fingerprint from delta.jobs.fact_job_posting
```

```csv
"n","fingerprint"
"17508","7E60E5A4CFE5E3D4B82AD790FE0B2C80A2667955C3451DD137D21BAD96B23A0C"
```

### H2

```sql
select count(*) n,to_hex(sha256(to_utf8(array_join(array_agg(job_id||'|'||skill_id order by job_id||'|'||skill_id),'~')))) fingerprint from delta.jobs.fact_job_skill
```

```csv
"n","fingerprint"
"138518","E50116966140B4883FECC56E1FC3043DDF57163C6323414CAAFE3476EFFC1A0C"
```

### H3

```sql
select location_code,year_label,count(*) n from (
SELECT CAST(d.year_number AS varchar) year_label,l.location_code,l.province_name AS province,i.indicator_code,i.indicator_name,ind.industry_code,ind.industry_name,CAST(f.indicator_value AS double) AS val FROM delta.economic.fact_economic_statistics f JOIN delta.shared.dim_date d ON f.date_key=d.date_key JOIN delta.shared.dim_location l ON f.location_key=l.location_key JOIN delta.economic.dim_economic_indicator i ON f.indicator_key=i.indicator_key LEFT JOIN delta.economic.dim_industry ind ON f.industry_key=ind.industry_key
) where location_code='VN' and indicator_code='employment_share_by_industry' and year_label='2025' group by 1,2
```

```csv
"location_code","year_label","n"
"VN","2025","21"
```

## Toàn vẹn đầu vào

SHA-256 trước và sau khi tạo tệp được đối chiếu theo byte. Hai DOCX và ZIP kiểm tra CRC, Markdown đọc UTF-8. Không sửa đầu vào hoặc tạo thư mục.

|Tệp|SHA-256 trước và sau (trùng nhau)|
|---|---|
|NHÓM 3_TLCN_KTDL_XÂY DỰNG DATA LAKEHOUSE PHÂN TÍCH NGUỒN NHÂN LỰC VÀ THỊ TRƯỜNG LAO ĐỘNG TẠI VIỆT NAM.docx|`3d9b7729df8efe0ee464cc122b7f271830ae7fcbd996b65d2f1cd54c64613843`|
|dashboard.docx|`6598036021bb12404d1559d106292758502e1adb828e8e19560ec4a155d862ad`|
|Labor_Market_Dashboard_V7.1.zip|`98c84fb37e68d00866423788c3c4ee7c6ecb028eec98a113d5f3e9e725258305`|
|report_structure_review.md|`d417a46c1db7010ebb5336ae56050e3077b9d5a0418895ba4848109adbf37ec7`|
