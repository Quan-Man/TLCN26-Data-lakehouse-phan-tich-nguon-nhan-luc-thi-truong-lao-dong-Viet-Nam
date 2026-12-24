# Rà soát cấu trúc bản thảo tiểu luận chuyên ngành của Nhóm 3

**Bản thảo chính** — `NHÓM 3_TLCN_KTDL_XÂY DỰNG DATA LAKEHOUSE PHÂN TÍCH NGUỒN NHÂN LỰC VÀ THỊ TRƯỜNG LAO ĐỘNG TẠI VIỆT NAM.docx` (7,857,039 byte). Tên trên bìa là “XÂY DỰNG DATA LAKEHOUSE PHÂN TÍCH NGUỒN NHÂN LỰC VÀ THỊ TRƯỜNG LAO ĐỘNG TẠI VIỆT NAM”. Hai bìa và hai phiếu nhận xét đứng trước Lời cảm ơn. Các dòng chấm trên phiếu dành cho giảng viên.

**Kết luận phục vụ bước tiếp theo.** Phần trình bày Dashboard tập trung tại **4.2**, trang 126 theo mục lục đã lưu. Mục này đã có văn bản và năm ảnh. Chưa có tiểu mục bên dưới. Vướng mắc chính là mô tả, ảnh nhúng và cấu hình hiện hành thuộc các trạng thái khác nhau. Cần xác minh chúng trước khi diễn giải kết quả. Các bảng dưới đây là ghi chú rà soát, không phải tiêu đề hoặc nội dung để chèn vào Word.

**Căn cứ và cách tra cứu**

- Đọc `word/document.xml`, phần mục lục lưu sẵn, styles, thuộc tính trang, quan hệ ảnh, đầu và chân trang. Có 2,908 đoạn XML kể cả ô bảng, 65 đối tượng bảng và 50 ảnh nhúng, bao gồm logo, công thức và sơ đồ. Bảng XML có cả khung biểu mẫu, cây thư mục và ví dụ dữ liệu. Số này không tương đương số bảng được đánh chú thích.
- P là thứ tự đoạn w:p từ 1 trong word/document.xml, kể cả đoạn trống và đoạn trong ô. Trang dưới đây lấy từ trường mục lục lưu trong tệp, chưa phân trang lại bằng Word. Mã imageN chỉ tệp trong word/media của **đúng DOCX được nêu**.
- `dashboard.docx` là tư liệu riêng gồm 14 ảnh PNG trong 6 đoạn, không có văn bản thân bài. Đối chiếu với `Labor_Market_Dashboard_V7.1.zip` đọc trực tiếp trong repository, không suy ra thời điểm chụp hay trạng thái bộ lọc từ tên phiên bản. Không chạy SQL, pipeline hay import Superset trong lần rà soát này.

## Dàn ý nguyên bản và vị trí trong bản thảo

Giữ thứ tự, chữ hoa, cách viết và số hiệu của 127 tiêu đề có chữ. Cột cấp là Heading trong Word. Cột cuối đếm bảng và ảnh trong phạm vi tiêu đề, gồm cả mục con, không cộng dồn giữa các hàng. Hai đoạn có kiểu Heading nhưng không có chữ được ghi nhận riêng. Cột trang không dùng làm số thứ tự mục.

|Cấp|Tiêu đề nguyên văn|Trang mục lục|Vị trí|Bảng / ảnh|
|---:|---|---:|---|---:|
|1|LỜI CẢM ƠN|4|P120|1 / 0|
|1|MỤC LỤC|5|P140|0 / 0|
|1|DANH MỤC HÌNH ẢNH|5|P272|0 / 0|
|1|DANH MỤC BẢNG|6|P276|0 / 0|
|1|PHẦN MỞ ĐẦU|1|P277|0 / 0|
|2|1. TÍNH CẤP THIẾT CỦA ĐỀ TÀI|1|P278|0 / 0|
|2|2. MỤC TIÊU ĐỀ TÀI|2|P285|0 / 0|
|2|3. PHƯƠNG PHÁP NGHIÊN CỨU|3|P292|0 / 0|
|3|3.1. Phương pháp nghiên cứu lý thuyết|3|P293|0 / 0|
|3|3.2. Phương pháp thu thập và phân tích dữ liệu|3|P296|0 / 0|
|3|3.3. Phương pháp phân tích và thiết kế hệ thống|4|P299|0 / 0|
|3|3.4. Phương pháp thực nghiệm triển khai|4|P302|0 / 0|
|3|3.5. Phương pháp đánh giá|5|P307|0 / 0|
|2|4. ĐỐI TƯỢNG VÀ PHẠM VI NGHIÊN CỨU|5|P311|0 / 0|
|3|4.1. Đối tượng nghiên cứu|5|P312|0 / 0|
|3|4.2. Phạm vi nghiên cứu|6|P316|0 / 0|
|2|5. KẾT QUẢ DỰ KIẾN ĐẠT ĐƯỢC|6|P320|0 / 0|
|1|PHẦN NỘI DUNG|8|P334|0 / 0|
|1|CHƯƠNG 1: CƠ SỞ LÝ THUYẾT|8|P335|0 / 10|
|2|1.1. KIẾN TRÚC DỮ LIỆU|8|P336|0 / 2|
|3|1.1.1. Khái niệm kiến trúc dữ liệu|8|P337|0 / 0|
|3|1.1.2. Các mô hình kiến trúc dữ liệu|8|P340|0 / 2|
|4|1.1.2.1. Data Warehouse|8|P341|0 / 1|
|4|1.1.2.2. Data Lake|10|P352|0 / 1|
|2|1.2. KIẾN TRÚC HỆ THỐNG DATA LAKEHOUSE|11|P364|0 / 1|
|3|1.2.1. Tổng quan về Data Lakehouse|11|P365|0 / 1|
|3|1.2.2. Các thành phần của kiến trúc Data Lakehouse|14|P380|0 / 0|
|2|1.3. CÁCH TỔ CHỨC DỮ LIỆU TRONG LAKEHOUSE PLATFORM.|15|P398|0 / 1|
|3|1.3.1. Kiến trúc Medallion.|15|P399|0 / 1|
|3|1.3.2. Các tầng của kiến trúc Medallion.|16|P411|0 / 0|
|2|1.4.. CƠ SỞ LÝ THUYẾT VỀ XỬ LÝ NGÔN NGỮ TỰ NHIÊN|18|P438|0 / 6|
|3|1.4.1. Tổng quan về xử lý ngôn ngữ tự nhiên (NLP)|18|P439|0 / 1|
|3|1.4.2. Kiến trúc Transformer|19|P446|0 / 3|
|4|1.4.2.1. Tổng quan và bối cảnh ra đời|19|P447|0 / 0|
|4|1.4.2.2. Cấu trúc tổng thể của Transformer|20|P451|0 / 1|
|4|1.4.2.3. Cơ chế tự chú ý (Self-Attention)|21|P460|0 / 1|
|4|1.4.2.4. Cơ chế chú ý đa đầu (Multi-Head Attention)|22|P473|0 / 1|
|4|1.4.2.5. Mã hóa vị trí (Positional Encoding)|23|P480|0 / 0|
|4|1.4.2.6. Cơ chế xếp chồng các tầng (Stacked Layers)|24|P484|0 / 0|
|3|1.4.3. Nhận dạng thực thể có tên (NER)|24|P489|0 / 0|
|4|1.4.3.1. Định nghĩa và giới thiệu|24|P490|0 / 0|
|4|1.4.3.2. Các phương pháp tiếp cận bài toán NER|25|P497|0 / 0|
|4|1.4.3.3. Nguyên lý hoạt động|27|P504|0 / 0|
|3|1.4.4. Mô hình XLM-RoBERTa|28|P507|0 / 1|
|4|1.4.4.1. Giới thiệu mô hình XLM-RoBERTa|28|P508|0 / 0|
|4|1.4.4.2. Phương pháp tiền huấn luyện của XLM-RoBERTa|29|P515|0 / 0|
|4|1.4.4.3. Cơ chế Fine-tuning cho tác vụ NER|30|P521|0 / 1|
|3|1.4.5. Phương pháp học đa nhãn (Multi-label Learning)|31|P529|0 / 1|
|1|CHƯƠNG 2: XÂY DỰNG KIẾN TRÚC HỆ THỐNG|33|P560|30 / 8|
|2|2.1. GIỚI THIỆU NGUỒN DỮ LIỆU|33|P561|0 / 0|
|3|2.1.1. Dữ liệu tuyển sinh đại học|33|P563|0 / 0|
|3|2.1.2. Dữ liệu tuyển dụng|33|P573|0 / 0|
|3|2.1.3. Dữ liệu kinh tế - lao động|34|P583|0 / 0|
|2|2.2. KIẾN TRÚC HỆ THỐNG|34|P593|0 / 1|
|3|2.2.1. Kiến trúc tổng quan hệ thống|34|P594|0 / 1|
|3|2.2.2. Các tầng kiến trúc (Layered Architecture)|34|P596|0 / 0|
|4|2.2.2.1. Application Layer|35|P598|0 / 0|
|4|2.2.2.2. Intelligence Layer|35|P603|0 / 0|
|4|2.2.2.3. Data Layer|36|P611|0 / 0|
|2|2.3. LUỒNG DỊCH CHUYỂN DỮ LIỆU|38|P618|0 / 3|
|3|2.3.1. Sơ đồ luồng dữ liệu mức 0 (DFD Level 0)|38|P620|0 / 1|
|3|2.3.2. Sơ đồ luồng dữ liệu mức 1 (DFD Level 1)|39|P626|0 / 2|
|4|2.3.2.1. Luồng xử lý dữ liệu (Processing)|39|P627|0 / 1|
|4|2.3.2.2. Thiết kế cơ chế xử lý dữ liệu gia tăng|40|P633|0 / 1|
|2|2.4. VAI TRÒ CỦA CÁC THÀNH PHẦN TRONG HỆ THỐNG|42|P640|1 / 0|
|3|2.4.1. Apache Spark|42|P641|0 / 0|
|3|2.4.2. MinIO|42|P643|0 / 0|
|3|2.4.3. Apache Parquet|42|P645|0 / 0|
|3|2.4.4. Delta Lake|42|P648|0 / 0|
|3|2.4.5. Trino|43|P654|0 / 0|
|3|2.4.6. Apache Superset|43|P661|1 / 0|
|3|2.4.7. Apache Airflow|44|P683|0 / 0|
|3|2.4.8. Hive Metastore|44|P685|0 / 0|
|3|2.4.9. PostgreSQL|45|P695|0 / 0|
|3|2.4.10. MLflow|45|P702|0 / 0|
|3|2.4.11. Docker|46|P705|0 / 0|
|2|2.5. THIẾT KẾ MÔ HÌNH DỮ LIỆU Ở CÁC LỚP|46|P708|29 / 4|
|3|2.5.1. Cấu trúc lưu trữ lớp Bronze|46|P709|2 / 0|
|3|2.5.2. Cấu trúc dữ liệu lớp Silver|48|P759|13 / 0|
|4|2.5.2.1. Mô hình dữ liệu tuyển sinh đại học|48|P762|6 / 0|
|4|2.5.2.2. Mô hình dữ liệu tuyển dụng|51|P938|4 / 0|
|4|2.5.2.3. Mô hình dữ liệu kinh tế – lao động|54|P1093|3 / 0|
|3|2.5.3. Mô hình dữ liệu lớp Gold|57|P1256|14 / 4|
|4|2.3.3.1. Thiết kế các bảng Dimension|58|P1264|10 / 0|
|4|2.5.3.2. Thiết kế các bảng Fact|63|P1560|4 / 3|
|1|CHƯƠNG 3: XÂY DỰNG PIPELINE XỬ LÝ DỮ LIỆU VÀ ĐÁNH GIÁ MÔ HÌNH|70|P1822|32 / 25|
|2|3.1. TRIỂN KHAI THU THẬP VÀ LƯU TRỮ DỮ LIỆU Ở TẦNG BRONZE|70|P1823|13 / 10|
|3|3.1.1. Dữ liệu tuyển sinh đại học|72|P1859|2 / 2|
|3|3.1.2. Dữ liệu tuyển dụng|74|P1898|5 / 4|
|3|3.1.3. Dữ liệu kinh tế – lao động|78|P2002|4 / 2|
|2|3.2. HUẤN LUYỆN VÀ ĐÁNH GIÁ MÔ HÌNH TRÍCH XUẤT KỸ NĂNG|82|P2070|19 / 8|
|3|3.2.1. Quy trình chuẩn bị và gán nhãn lại tập dữ liệu|82|P2071|9 / 1|
|4|3.2.1.1. Lý do lựa pháp gán nhãn đa loại thực thể (Multi-type NER)|82|P2075|1 / 0|
|4|3.2.1.2. Quy tắc gán nhãn|83|P2090|5 / 0|
|4|3.2.1.3. Quy trình gán nhãn dữ liệu|86|P2184|3 / 1|
|3|3.2.2. Fine-tune mô hình XLM-Roberta Large|90|P2269|6 / 2|
|4|3.2.2.1. Thống kê tập dữ liệu|91|P2271|1 / 0|
|4|3.2.2.2. Chiến lược phân chia tập dữ liệu|92|P2303|2 / 0|
|4|3.2.2.3. Kiến trúc mô hình XLM-RoBERTa Large và thiết lập Tokenizer|93|P2337|2 / 0|
|4|3.2.2.4. Hàm mất mát|95|P2405|0 / 2|
|4|3.2.2.5. Siêu tham số huấn luyện|96|P2418|1 / 0|
|3|3.2.3. Kết quả thực nghiệm và đánh giá mô hình|99|P2478|1 / 4|
|4|3.2.3.1. Phương pháp và các chỉ số đánh giá|99|P2479|1 / 4|
|4|3.2.3.2. Kết quả thực nghiệm|101|P2517|0 / 0|
|3|3.2.4. Tích hợp mô hình vào pipeline xử lý dữ liệu tuyển dụng|102|P2531|3 / 1|
|2|3.3. TRIỂN KHAI TẦNG XỬ LÝ DỮ LIỆU|107|P2617|0 / 5|
|3|3.3.1. Triển khai làm sạch và chuẩn hóa dữ liệu tại lớp Silver bằng Apache Spark|107|P2618|0 / 4|
|4|3.3.1.1. Cơ chế xử lý dữ liệu tuyển sinh đại học|108|P2623|0 / 0|
|4|3.3.1.2. Cơ chế xử lý dữ liệu tuyển dụng|109|P2639|0 / 0|
|4|3.3.1.3. Cơ chế xử lý dữ liệu kinh tế - lao động|109|P2642|0 / 3|
|3|3.3.2. Triển khai tích hợp và mô hình hóa dữ liệu tại lớp Gold bằng Apache Spark|114|P2674|0 / 1|
|3|3.3.3. Triển khai cơ chế xử lý dữ liệu gia tăng|115|P2686|0 / 0|
|2|3.4. HUẤN LUYỆN VÀ ĐÁNH GIÁ MÔ HÌNH HỌC MÁY|117|P2712|0 / 2|
|3|3.4.1. Chuẩn bị dữ liệu và xây dựng đặc trưng|118|P2716|0 / 0|
|3|3.4.2. Huấn luyện mô hình dự báo nhu cầu tuyển dụng|119|P2722|0 / 1|
|3|3.4.3. Phân cụm nhóm ngành theo đặc điểm thị trường lao động|120|P2730|0 / 1|
|3|3.4.4. Đánh giá và phân tích kết quả mô hình|122|P2740|0 / 0|
|1|CHƯƠNG 4: TRIỂN KHAI HỆ THỐNG VÀ KẾT QUẢ PHÂN TÍCH|124|P2747|0 / 5|
|2|4.1. TRIỂN KHAI HỆ THỐNG DATA LAKEHOUSE|124|P2748|0 / 0|
|3|4.1.1. Môi trường phát triển và triển khai|124|P2749|0 / 0|
|3|4.1.2. Triển khai các thành phần trong hệ thống Data Lakehouse|124|P2754|0 / 0|
|2|4.2. XÂY DỰNG HỆ THỐNG TRỰC QUAN HÓA PHÂN TÍCH NGUỒN NHÂN LỰC VÀ THỊ TRƯỜNG LAO ĐỘNG.|126|P2769|0 / 5|
|1|PHẦN KẾT LUẬN|127|P2813|0 / 0|
|2|KẾT QUẢ ĐẠT ĐƯỢC|128|P2818|0 / 0|
|2|HẠN CHẾ|129|P2831|0 / 0|
|2|HƯỚNG PHÁT TRIỂN|131|P2842|0 / 0|
|1|TÀI LIỆU THAM KHẢO|132|P2848|0 / 0|

P1857 là Heading 4 chứa ảnh image49.png. P2812 là Heading 1 trống trước kết luận. Cả hai không có tên trong mục lục. P334 là nhãn chuyển phần. P594 có sơ đồ tại P595. Không suy ra mục bị thiếu chỉ vì không có đoạn văn giữa hai tiêu đề. Mục lục P262 không có dấu chấm cuối tiêu đề 4.2 trong thân bài P2769. Các tên còn lại khớp theo thứ tự. Mục lục chuyển từ phần đầu sang trang 1 ở PHẦN MỞ ĐẦU.

Các nhãn chữ cái sau đây nằm trong thân bài, không được nâng thành Heading. Giữ nguyên cả chỗ lặp hoặc nhảy chữ cái.

|Vị trí|Nhãn trong văn bản|
|---|---|
|P763|a. Bảng admissions|
|P821|b. Bảng admission_announcements|
|P844|c. Bảng universities|
|P863|c. Bảng majors|
|P885|d. Bảng programs|
|P916|e. Bảng quota_groups|
|P939|a. Bảng job_postings|
|P1036|b. Bảng companies|
|P1055|c. Bảng job_skills|
|P1080|d. Bảng job_locations|
|P1094|a. Bảng economic_statistics|
|P1146|b. Bảng enterprise_statistics|
|P1198|d. Bảng labour_statistics|
|P1267|a. Bảng dim_date|
|P1311|b. Bảng dim_location|
|P1337|c. Bảng dim_major|
|P1363|d. Bảng dim_program|
|P1398|e. Bảng dim_university|
|P1421|f. Bảng dim_skill|
|P1462|g. Bảng dim_occupation|
|P1479|h. Bảng dim_industry|
|P1496|i. Bảng dim_company|
|P1531|j. Bảng dim_economic_indicator|
|P1563|a. Bảng fact_admission|
|P1631|b. Bảng fact_job_posting|
|P1720|c. Bảng fact_job_skill|
|P1755|d. Bảng fact_economic_statistics|
|P1860|a. Thu thập dữ liệu|
|P1869|b. Triển khai tiếp nhận dữ liệu|
|P1887|c. Kết quả triển khai|
|P1899|a. Thu thập dữ liệu|
|P1952|b. Triển khai cấu hình tiếp nhận dữ liệu|
|P1976|c. Triển khai chương trình tiếp nhận dữ liệu|
|P1996|d. Kết quả triển khai|
|P2003|a. Thu thập dữ liệu|
|P2040|b. Triển khai chương trình tiếp nhận dữ liệu|
|P2062|c. Kết quả triển khai|

## Mức độ hoàn thành và mạch lập luận

“Đã có” chỉ phần có nội dung tương đối đầy đủ theo chức năng của mục. “Dở” dựa trên chỗ trống, số tạm, kết quả chưa trình bày hoặc minh chứng lệch phiên bản. “Cần đối chiếu” là vấn đề chưa đủ căn cứ kết luận từ bản thảo.

|Vị trí gốc|Đã có và quan hệ với phần sau|Dở hoặc cần kiểm chứng tại vị trí đó|
|---|---|---|
|Phần đầu, P1–276|Bìa, phiếu, lời cảm ơn, mục lục có số trang. Hai phiếu đã có thông tin nhóm.|P272–276 có tên hai danh mục nhưng chưa thấy danh sách hình, bảng. P61 và P96 ghi nhãn MSSV 2 cho sinh viên thứ ba. Không điền nhận xét thay giảng viên.|
|PHẦN MỞ ĐẦU, P277–333|Các mục 1–5 có nội dung. Nêu nhu cầu tích hợp dữ liệu phân tán, mục tiêu, phương pháp, đối tượng, phạm vi và kết quả mong đợi. P310 đặt yêu cầu đánh giá độ chính xác, nhất quán và ý nghĩa trực quan.|Đối chiếu mục tiêu thứ năm P291, thực nghiệm P303–306, phạm vi P319 và đầu ra P329 với phần đã triển khai. Bốn nhóm dự kiến có cả dự báo. Phân biệt kế hoạch với kết quả nghiệm thu.|
|CHƯƠNG 1, P335–559|1.1–1.3 trình bày Data Warehouse, Data Lake, Lakehouse và Medallion. 1.4 đi từ NLP, Transformer, NER đến XLM-RoBERTa và học đa nhãn. Đây là căn cứ cho Chương 2 và 3.2.|1.4.5 kết thúc sau BCE ở P534 rồi nhiều đoạn trống. Rà liên hệ giữa học đa nhãn và bài toán gán nhãn token BIO ở 3.2. Không mặc định BCE là hàm mất mát đã dùng. Kiểm tra ký hiệu công thức, nguồn sơ đồ và chú thích.|
|CHƯƠNG 2, P560–1821|2.1 mô tả ba nguồn. 2.2–2.3 có sơ đồ phân tầng, DFD 0/1, xử lý gia tăng. 2.4 nêu vai trò 11 công nghệ. 2.5 có cấu trúc lưu trữ Bronze, bảng thuộc tính Silver và mô hình Gold đa sự kiện, 10 Dimension, 4 Fact. P1267–1755 cho tên bảng cụ thể.|2.2.1 chỉ có hình tổng thể, diễn giải nằm ở 2.2.2. Đối chiếu phạm vi các lớp với triển khai. P600 còn mô tả nhóm dự báo. P664–679 đã có bảng thành phần Superset. Không cần lặp bảng ở 4.2.|
|3.1, P1823–2069|Đã trình bày thu thập, tiếp nhận và kết quả theo nguồn, gồm bảng cấu hình, ảnh website, mã và Airflow. P1889 ghi 7.249 bản ghi gồm cả ngày công bố, bảng P1998 ghi 11.461 tin, P2064–2068 ghi 18 CSV và 805 bản ghi kinh tế.|Gắn các con số với đợt chạy và loại bản ghi. Không so thẳng tổng Bronze với số tin riêng biệt ở Gold. Xác minh số hình, bảng và ảnh chụp đúng đợt chạy.|
|3.2, P2070–2616|Có quy tắc gán nhãn, kiểm duyệt, BIO, mô hình, tokenizer, hàm mất mát, siêu tham số, thước đo, trích xuất và chuẩn hóa. Bảng P2273 ghi 791 văn bản được duyệt, 500 dùng vòng đầu, 84 validation, 66 test.|3.2.3.2 P2518–2530 giải thích chọn checkpoint và Exact Span Matching nhưng chưa có bảng điểm thực nghiệm tương ứng. P2523 là dòng nội dung, không phải tiểu mục trong mục lục. Xác minh vòng huấn luyện, tập đánh giá, chỉ số từng loại và ví dụ sai. Không suy độ chính xác từ số tin có kỹ năng.|
|3.3, P2617–2711|Có DAG, làm sạch Silver, tích hợp Dimension, Fact và chiều dùng chung tại Gold, cơ chế xử lý gia tăng, File Tracker và snapshot. P2685 nối Gold với Trino và Superset.|3.3.1.2 chỉ có P2640–2641 giới thiệu đặc thù tin và NER. Chưa diễn giải tương xứng quy tắc xử lý trường dữ liệu, trùng tin, giá trị thiếu và kiểm tra đầu ra. Đối chiếu với 3.2.4 và 3.3.3 trước khi bổ sung. 3.3.2 cần kiểm chứng cơ chế ghi bảng thực tế từng miền.|
|3.4, P2712–2746|Có nguồn Gold, ánh xạ, đặc trưng, ba chân trời dự báo, so sánh phương pháp, K-means, MAE, RMSE và silhouette. P2737 ghi sáu nhóm ngành, P2744 báo kết quả theo kỳ.|P2743 nói đến cột MAE nhưng không thấy ảnh cột kèm. P2745 mô tả dùng chung tập cuối để chọn và đánh giá. Cần phân biệt mẫu tái lập với lần chạy triển khai, kiểm tra mã tách tập, run và điểm số. 3.4.3 phân cụm nhóm ngành trong khi 4.2 nói đến địa phương.|
|4.1, P2748–2768|4.1.1 có môi trường Docker Compose, Python, Spark, SQL. 4.1.2 đã mô tả MinIO, Delta, Airflow, Superset và vai trò File Tracker.|Có chú thích Hình 4.1–4.4 ở P2753, 2759, 2762, 2765 nhưng không thấy ảnh nhúng trong 4.1. Cần đối chiếu minh chứng Docker Compose, MinIO, Spark, Airflow. P2757 cần phân biệt snapshot Parquet tuyển dụng với cách xuất bản Gold mà Trino đọc.|
|4.2, P2769–2812|Đã có đoạn nối Gold – Trino – Superset, ba miền, Big Number, bốn nhóm phân tích được mô tả, năm ảnh và nhận xét mục đích.|Cả năm chú thích vẫn là Hình 4.x. Nội dung thiên về khả năng sử dụng, ít đối chiếu giá trị, phạm vi, đơn vị và ngoại lệ. Ảnh chưa đồng bộ với cấu hình ZIP. Xem bảng đối chiếu theo đoạn bên dưới.|
|PHẦN KẾT LUẬN, P2813–2847|Có tổng kết, chín kết quả, tám hạn chế và hướng phát triển. P2833–2841 đã nhận diện giới hạn mẫu, khác kỳ, chất lượng, kỹ năng và ML.|P2816 và P2828 liệt kê bốn nhóm theo miền, khác bốn nhóm ở P2776 và năm tab trong ZIP. P2821 nói về tin năm 2026, cần xác minh nguồn của đối chiếu 2025. Chỉ tổng kết những gì có minh chứng ở Chương 4.|
|TÀI LIỆU THAM KHẢO, P2848–2908|Đã có 55 mục đánh số [1]–[55], gồm tài liệu kỹ thuật và nguồn thu thập.|Chưa xác nhận độc lập xuất xứ từng hình, từng CSV hoặc sự tương ứng của mọi trích dẫn với danh sách.|

## Đối chiếu riêng phần Dashboard trong dàn ý hiện có

**Vị trí duy nhất trình bày trực tiếp các nhóm hình và nhận xét là 4.2.** Không có Heading 3 hay Heading 4 từ P2770 đến trước PHẦN KẾT LUẬN. Tên nhóm, tên tab và lời chú thích dưới đây chỉ định vị nội dung. Các vị trí P là mốc hiện hữu, không phải mục mới.

|Đoạn trong Word và ảnh nhúng của bản thảo chính|Nội dung đã viết hoặc nhìn thấy|Việc còn thiếu và bằng chứng cần đối chiếu|
|---|---|---|
|P2770–2776|Nối Gold với Superset qua Trino. Liệt kê E – Education, J – Jobs, K – Economy và lý do tích hợp. P2776 nêu một cụm tổng quan và bốn nhóm chính.|Xác định bản Dashboard được dùng để nghiệm thu. Tách miền nguồn với tab hiển thị và kết quả thực nghiệm. Kiểm tra phát biểu về kỹ năng chương trình đào tạo, tăng trưởng kinh tế, kỹ năng bắt buộc. Không suy ra mỗi trường dữ liệu đều có chart.|
|P2777–2781 · image33.png · chú thích P2780|Ảnh cũ có sáu số lớn, kết hợp trường, chỉ tiêu, tin năm 2026 với lực lượng lao động, thất nghiệp và thu nhập năm 2025. Văn bản giải thích mục đích Big Number.|Ảnh rời image3.png, image8.png có bốn KPI, đọc được 17.508 tin, 4.117 doanh nghiệp, 16,93 triệu đồng và 21 trường. Đây là số trên ảnh, chưa tái truy vấn. Đối chiếu mã tin, mã doanh nghiệp, cách tính trung vị từ khoảng lương, kỳ trả, điều kiện loại trường không xác định và trạng thái lọc. Tránh đưa số 10.717 tin trên ảnh cũ vào cùng một phạm vi.|
|P2782–2786 · image44.png · chú thích P2784|Ảnh có cơ cấu lao động, so sánh thu nhập với lương đăng tuyển và đường xu hướng. P2782 nói kết hợp kinh tế với tuyển dụng.|Tách nguồn của từng hình khi kiểm tra. ZIP 05–09 dựa vào kinh tế và chiều dùng chung. Đối chiếu lương nằm ở 18. Kiểm tra năm, đơn vị nghìn người, tỷ lệ %, địa giới, mười địa phương đứng đầu và phân bố thu nhập của từng tỉnh trong vùng. Không cộng chồng lực lượng với người có việc làm hoặc gọi trung vị hộp là bình quân vùng.|
|P2787–2792 · image43.png · chú thích P2790|Ảnh cũ gồm cột đối sánh, chênh lệch, cơ cấu theo thời gian, địa phương và bảng. Nội dung đã có mục tiêu nhận diện khác biệt theo ngành và địa bàn.|Cần làm rõ từng cặp miền, năm giao, khóa dùng chung, số mẫu, tử số và mẫu số. Kiểm tra trước và sau ghép, không ghép trực tiếp hai fact chi tiết. Phân biệt chênh lệch tỷ trọng với thiếu hụt nhân lực. Những nhận xét theo vùng chỉ dùng khi ảnh thể hiện đúng địa bàn.|
|P2793–2798 · image47.png · chú thích P2796|Có diễn giải XLM-RoBERTa Large, Sentence-BERT, khoảng cách kỹ năng, lương theo kỹ năng. Ảnh chứa cột, ma trận màu, điểm và xếp hạng.|Ảnh rời và ZIP thể hiện kỹ năng được đề cập trong tin. Cần kiểm tra loại kỹ năng, đơn vị cặp tin–kỹ năng và số tin duy nhất. Chưa có chart V7.1 chứng minh chênh lệch với chương trình học hoặc lương theo kỹ năng. Không suy ra tính bắt buộc từ một lần đề cập.|
|P2799–2803 · image41.png · chú thích P2801|Ảnh cũ có các chuỗi và phân cụm. Văn bản nêu lịch sử, dự báo, cận trên, cận dưới và cụm địa phương.|Không tìm thấy tab dự báo hay chart ML tương ứng trong ZIP. Chưa đủ căn cứ xác nhận các cận hoặc cụm địa phương thuộc lần chạy đang trình bày. Cần xác định phiên bản ảnh và đối chiếu 3.4.2–3.4.4. Không dùng ảnh cũ làm bằng chứng tính năng hiện hành. P2804–2812 không có tiêu đề có chữ.|

**Chỗ chưa có vị trí riêng.** Hai tab Tuyển dụng và Đào tạo trong tư liệu rời có thể cung cấp bằng chứng nền cho đối sánh tại P2787–2792. Dàn ý không có mục độc lập cho từng tab, từng bộ lọc hoặc cho bảng kiểm thử Dashboard. Bản rà soát chỉ ghi nhận khoảng trống này. Không tự đặt tên, số mục hoặc chuyển các đoạn dự báo sang chỗ khác.

## Tra cứu ảnh thực tế và cấu hình cần xác minh

Tệp ảnh dưới đây thuộc **dashboard.docx**. Ảnh chụp có thể trùng một phần do cuộn trang. Ghép theo nội dung, năm, trục và đơn vị. Không dùng số chart trên ảnh làm khóa. Chẳng hạn, “16” ở image9.png là bảng lương, trong ZIP “16” là cơ cấu chỉ tiêu theo năm. Chart 18A vẫn mang số 18A ở cả hai.

|Ảnh PNG|Nhãn trên ảnh → số trong ZIP|Nội dung phải đọc từ hình và kiểm tra lại|
|---|---|---|
|image3, image8|01–04 → 01–04|Bốn KPI ở trên năm tab. Xác nhận thời điểm, bộ lọc và phạm vi từng KPI.|
|image3, image7, image6, image12|05–09 → 05–09|Chiều biến động giữa đầu và cuối kỳ, khoảng cách hai chuỗi, cơ cấu ngành, thứ hạng thất nghiệp, đào tạo và độ phân tán theo vùng. Dùng tooltip hoặc SQL nếu trục không đủ rõ.|
|image4, image2|10–13 → 10–13|Địa phương, yêu cầu học vấn, phân bố lương theo trình độ, doanh nghiệp. Xác định nhóm thiếu thông tin, cỡ mẫu lương và tên rút gọn. Đếm theo tin, không diễn giải thành số vị trí tuyển.|
|image10, image13|14, 15, 15A, 15B → 14–17|Chỉ tiêu theo năm và cơ cấu theo nhóm. Kiểm tra quota_total_contribution, đủ nhóm mỗi năm, chỉ tiêu dùng chung. Với học phí năm 2026, chỉ so đơn vị YEAR, kiểm tra số chương trình riêng biệt, NULL và nhóm ít mẫu.|
|image9|16 → 18 và 18A → 18A|Bảng lương có cột cỡ mẫu, lương trung vị và thu nhập tháng. 18A có hai trục, hiển thị 2019–2025 dưới header 2025. Ảnh cho thấy có bộ lọc nhưng chưa đủ để nhận diện lựa chọn chỉ từ hình. Xác nhận tỉnh, danh sách trường ổn định, năm và các giai đoạn hai chuỗi khác chiều.|
|image14, image11|18 → 19 và 23 → 20|Theo ngành, so hai tỷ trọng trên cùng tập mã, nêu chênh lệch bằng điểm phần trăm. Theo địa phương, kiểm tra thang log, ý nghĩa màu vùng và cỡ điểm doanh nghiệp đăng tin. Không đồng nhất doanh nghiệp hoạt động với doanh nghiệp trong mẫu.|
|image8, image1, image5|19–22 → 21–24|Donut đếm liên kết, top kỹ năng đếm tin riêng biệt. So khoảng cách thứ hạng, kỹ năng cứng và mềm, nhóm ngoại ngữ và tên gần nghĩa. Không dùng độ phủ thay cho F1.|

**Danh sách đối chiếu kỹ thuật.** Các dòng sau lấy trực tiếp từ YAML trong ZIP. Đây là bảng tra nguồn cho các đoạn 4.2, không phải dàn ý. Đường dẫn dataset trong gói có dạng `datasets/Trino/<tên>.yaml`. Cần kiểm tra cả SQL bên trong dataset, nhất là khi chart chỉ dùng MAX hoặc đọc cột đã tổng hợp.

|Chart trong ZIP|Dataset|Metric hoặc cột được cấu hình|YAML chart|
|---|---|---|---|
|01 · Tổng số tin tuyển dụng|v7_jobs|`COUNT(DISTINCT job_id)`|`charts/tab_chart_01.yaml`|
|02 · Doanh nghiệp tuyển dụng|v7_jobs|`COUNT(DISTINCT company_id)`|`charts/tab_chart_02.yaml`|
|03 · Lương trung vị (triệu đồng)|v7_jobs|`approx_percentile(salary_million,0.5)`|`charts/tab_chart_03.yaml`|
|04 · Trường khảo sát|v71_survey_schools|`COUNT(DISTINCT university_key)`|`charts/tab_chart_04.yaml`|
|05 · Lực lượng lao động và việc làm (nghìn người)|v7_economic|`SUM(val)`|`charts/tab_chart_05.yaml`|
|06 · Cơ cấu lao động theo ngành (%)|v7_economic|`MAX(val)`|`charts/tab_chart_06.yaml`|
|07 · Tỷ lệ thất nghiệp (%)|v7_economic|`MAX(val)`|`charts/tab_chart_07.yaml`|
|08 · Lao động qua đào tạo (%)|v7_economic|`MAX(val)`|`charts/tab_chart_08.yaml`|
|09 · Phân bố thu nhập bình quân của các địa phương theo vùng năm 2025 (nghìn đồng/tháng)|v71_income_regions|`MAX(val)`|`charts/tab_chart_09.yaml`|
|10 · 10 địa phương có nhiều tin nhất|v7_jobs|`COUNT(DISTINCT job_id)`|`charts/tab_chart_10.yaml`|
|11 · Trình độ học vấn trong tin tuyển dụng|v7_jobs|`COUNT(DISTINCT job_id)`|`charts/tab_chart_11.yaml`|
|12 · Lương theo trình độ (triệu đồng)|v7_jobs|`AVG(salary_million)`|`charts/tab_chart_12.yaml`|
|13 · 10 doanh nghiệp có nhiều tin nhất|v71_company_labels|`COUNT(DISTINCT job_id)`|`charts/tab_chart_13.yaml`|
|14 · Chỉ tiêu tuyển sinh theo năm|v7_education|`SUM(quota)`|`charts/tab_chart_14.yaml`|
|15 · Chỉ tiêu theo nhóm ngành năm 2026|v7_education|`SUM(quota)`|`charts/tab_chart_15.yaml`|
|16 · Cơ cấu chỉ tiêu tuyển sinh theo năm (%)|v71_quota_shares|`SUM(quota_share)`|`charts/chart_16.yaml`|
|17 · Học phí theo nhóm ngành năm 2026 (triệu đồng/năm)|v71_program_fees|`AVG(tuition_million)`|`charts/chart_17.yaml`|
|18 · Lương đăng tuyển và thu nhập thống kê (triệu đồng)|v7_regional|`province, salary_samples, advertised, income`|`charts/chart_18.yaml`|
|18A · Chỉ tiêu khảo sát và lao động qua đào tạo (2019–2025)|v71_education_economy|`CASE WHEN COUNT(DISTINCT location_key) = 1 THEN MAX(places) END · CASE WHEN COUNT(DISTINCT location_key) = 1 THEN MAX(trained_pct) END`|`charts/chart_18A.yaml`|
|19 · Tỷ trọng tin tuyển dụng và chỉ tiêu đào tạo theo nhóm ngành (%)|v7_gap|`MAX(demand_share) · MAX(training_share)`|`charts/chart_19.yaml`|
|20 · Doanh nghiệp hoạt động và tin thu thập năm 2025 (cỡ điểm theo số doanh nghiệp đăng tin)|v71_enterprises_postings|`MAX(firms) · MAX(postings) · MAX(advertisers)`|`charts/chart_20.yaml`|
|21 · Cơ cấu liên kết tin và kỹ năng|v71_skill_pairs|`COUNT(*)`|`charts/chart_21.yaml`|
|22 · 15 kỹ năng được nhiều tin đề cập nhất|v71_skill_pairs|`COUNT(DISTINCT job_id)`|`charts/chart_22.yaml`|
|23 · 10 kỹ năng cứng theo số tin|v71_skill_pairs|`COUNT(DISTINCT job_id)`|`charts/chart_23.yaml`|
|24 · 10 kỹ năng mềm theo số tin|v71_skill_pairs|`COUNT(DISTINCT job_id)`|`charts/chart_24.yaml`|

## Văn phong, trình bày và định dạng đã quan sát

|Khía cạnh|Bằng chứng và quy tắc cần giữ khi làm tiếp|
|---|---|
|Giọng văn|Văn phong thuyết minh học thuật, chủ thể “nhóm”, “đề tài”, “hệ thống”. Đoạn mở nêu mục đích, tiếp theo là nguồn và cơ chế xử lý, sau đó mới đến minh chứng và nhận xét. Phần kết luận dùng “Thứ nhất”, “Thứ hai”… để tổng kết. Không biến các dòng in đậm thành mục mới.|
|Cách đọc kết quả|3.1 thường trình bày nguồn → tiếp nhận → kết quả. P2737–2739 giải thích ý nghĩa điểm và màu trước khi nhận xét. P2744 so sánh số trong cùng kỳ rồi nêu giới hạn. P2781–2803 phần lớn mới nói mục đích. Khi kiểm tra từng nhận xét cần ghi kỳ, mẫu, đơn vị, giá trị so sánh, nguồn và giới hạn. Không suy quan hệ nhân quả từ đường xu hướng.|
|Thuật ngữ|Giữ tên riêng Data Lakehouse, Medallion, Bronze, Silver, Gold, Trino, Apache Superset, XLM-RoBERTa, Sentence-BERT như ngữ cảnh. Báo cáo dùng lẫn tầng/lớp, dashboard/Dashboard, Economy/Economic. Phân biệt thuật ngữ nghiệp vụ với tên bảng và mã nguồn. Giữ nguyên cách viết của tiêu đề gốc. Tên viết tắt như NER, NLP, MAE, RMSE đã được diễn giải trước 4.2.|
|Trang|Bốn sectPr cùng khổ A4 dọc khoảng 21 × 29,7 cm. Lề trái 3 cm, phải 2 cm, trên 2 cm, dưới 2 cm. Khoảng cách đầu trang 1 cm, chân trang 1 hoặc 1,5 cm tùy phần. Có thiết lập bắt đầu lại số trang.|
|Thân bài|word/styles.xml, docDefaults quy định 26 nửa điểm = 13 pt, căn đều hai lề, dòng auto 360/240 = 1,5, thụt đầu dòng 567 twip ≈ 1 cm. P2770 và P2785 phù hợp mẫu này. Danh sách P2772–2774 có thụt trái 720 twip, treo 360 twip.|
|Phông chữ|127 khai báo Times New Roman trực tiếp trong document.xml nằm ở mục lục. Có Cambria Math cho công thức và một số ngoại lệ. Normal và docDefaults không khóa họ chữ của toàn văn. Không đủ cơ sở xác nhận mọi đoạn đều dùng Times New Roman. Cần xem định dạng hiệu lực trong Word, đặc biệt P2770 và P2780, không áp định dạng toàn văn theo mục lục.|
|Các cấp tiêu đề|Heading 1 mặc định đậm 14 pt, căn giữa. Tiêu đề Chương 4 P2747 ghi đè căn trái. Heading 2 và 3 đậm, Heading 4 nghiêng, cỡ kế thừa nếu không ghi đè. P2747, P2749 và P2642 có dòng 276/240 = 1,15, sau đoạn 160 twip = 8 pt. P2769 dùng Heading 2 không có ghi đè giãn dòng tương tự. Các số hiệu nằm trong chữ của tiêu đề.|
|Hình và bảng|Hình thường có tên phía dưới. P2729 in nghiêng căn giữa, P2780 bỏ thụt đầu dòng nhưng không đặt căn giữa hay nghiêng trực tiếp. Tên bảng có lúc phía trên, ví dụ P1901 in đậm, có lúc phía dưới như P2182. Bảng từ điển dữ liệu thường có Tên cột, Kiểu dữ liệu, Mô tả. Trích dẫn và danh sách tham khảo dùng số trong ngoặc vuông. Chưa thấy một mẫu chú thích thống nhất toàn tệp.|

**Dấu hiệu biên tập đang dở.** Giữ nguyên “1.4..”, “2.3.3.1.” nằm sau 2.5.3, “Lý do lựa pháp…” và nhãn chữ cái lặp ở bảng Silver. Chương 3 có hai Hình 3.7 (P1868, P1951), “Bảng 3..” tại P2135, tám “Bảng 3.x”, năm “Hình 3.x” và cách đánh số 3.4-1, 3.4-2. Chương 4 có năm “Hình 4.x”. Không tự gán số kế tiếp. Hình ở Chương 1–2 có nhiều sơ đồ và công thức chưa kèm chú thích đánh số riêng. Danh mục và tiêu đề vẫn giữ nguyên.

## Kiểm chứng và tránh lặp theo nơi đã trình bày

|Mục gốc đã có|Điều cần đối chiếu trước khi viết tiếp|Phần tránh lặp trong 4.2|
|---|---|---|
|Mở đầu 2, 3.4, 3.5, 4.2, 5|Đây là số mục trong PHẦN MỞ ĐẦU. Kiểm tra mục tiêu đã thể hiện bằng biểu đồ, phần nào mới là kỳ vọng. Đừng nhầm mục phạm vi với 4.2 thuộc Chương 4.|Không nhắc lại toàn bộ tính cấp thiết, đối tượng và phương pháp.|
|1.2, 1.3, 1.4 và 2.1–2.3|Đối chiếu phạm vi ba nguồn, tầng Application, Intelligence và Data với ảnh. Kiểm tra sơ đồ DFD và thời gian từng miền.|Không trình bày lại kiến trúc Medallion, lịch sử Transformer hoặc quy trình thu thập.|
|2.4.5, 2.4.6, 2.4.8 và 4.1.2|Đối chiếu Trino, Hive Metastore, kết nối Superset, SQL Lab, Dataset, Metric, Chart, Dashboard và bộ lọc. P680 nêu cả khả năng dataset vật lý. Gói hiện tại có 13 Virtual Dataset.|Không lặp bảng tính năng Superset hay hướng dẫn triển khai Docker. Phần kết quả cần làm rõ nguồn trực tiếp của phép đo.|
|2.5.2, 2.5.3, 3.1, 3.3|Kiểm tra jobs/silver/build_shared_reference.py, clean_admissions.py, clean_jobs.py và jobs/gold/build_education_gold.py, build_jobs_gold.py, build_economy_gold.py. Đối chiếu fact_admission, fact_job_posting, fact_job_skill, fact_economic_statistics với dim_date, dim_location và các khóa nhóm ngành. Chốt ngày chụp, ảnh hưởng NULL, đếm trùng và mẫu còn lại sau JOIN.|Không chép lại từ điển 13 bảng Silver hoặc 10 Dimension và 4 Fact. Không đồng nhất số bảng Silver với số dataset Superset.|
|3.2.3, 3.2.4 và 3.3.1.2|Đối chiếu jobs/silver/extract_job_info.py, normalize_skill.py với fact_job_skill, dim_skill. Tách nhận diện, hậu xử lý, chuẩn hóa, dữ liệu lịch sử. Đối chiếu một tin nhiều kỹ năng với một liên kết và với số tin riêng biệt.|Không lặp công thức Precision, Recall, F1, tokenizer hay chi tiết huấn luyện. Không gán tất cả liên kết Gold cho NER khi chưa xác minh.|
|3.4.1–3.4.4|Kiểm tra jobs/machine_learning/inputs.py, gap.py, forecast.py và nguồn delta.ml.ml_training_gap. Đối chiếu lần chạy, tiêu chí hoàn thành, ánh xạ và tập ngành của demand_share, training_share. Xác minh cách xử lý chỉ tiêu dùng chung khác với chart tổng chỉ tiêu. Đối chiếu ảnh dự báo cũ với ml_runs và ml_forecast_metrics.|Không trình bày lại thử nghiệm hoặc coi bảng tỷ trọng là dự báo. Không khẳng định khoảng tin cậy, phân cụm địa phương hoặc hiệu quả thuật toán dựa trên ảnh không cùng phiên bản.|
|PHẦN KẾT LUẬN, KẾT QUẢ ĐẠT ĐƯỢC, HẠN CHẾ, HƯỚNG PHÁT TRIỂN|Kiểm tra nhất quán số nhóm, thời gian khảo sát và dữ liệu dùng cho từng tuyên bố. P2839 đã phân biệt chỉ tiêu dự kiến, số tin và số lao động.|Giữ nhận xét chi tiết ở đúng đoạn có hình. Kết luận chỉ đối chiếu phát hiện tổng hợp, không kể lại từng chart.|

**Kiểm tra còn mở.** Cần xác nhận trạng thái lọc ở thời điểm chụp, số liệu trên Trino cùng đợt chạy, tính đại diện của mẫu và phiên bản hoàn chỉnh của ảnh. Với cấu hình ZIP, ba bộ lọc tuyển dụng chỉ áp dụng 01–03 và 10–13. Bộ lọc địa phương khảo sát dành riêng cho 18A. Không áp suy luận từ một tab cho các KPI hoặc biểu đồ ngoài phạm vi. Khi dùng ảnh, tránh đưa thanh địa chỉ, thông tin phiên hoặc tài khoản vào báo cáo. Chưa xác nhận bố cục cuối khi Word dàn trang, độ đọc được khi in hoặc phông chữ kế thừa trên máy nhóm.

Không chỉnh sửa DOCX, mục lục, Dashboard, mã nguồn hay dữ liệu. Các nhãn trong bản rà soát chỉ phục vụ định vị và kiểm chứng.
