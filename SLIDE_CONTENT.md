

# Xây dựng Data Lakehouse phân tích nguồn nhân lực và thị trường lao động tại Việt Nam

Kịch bản bảo vệ · 25 slide chính · thời lượng đề xuất 15 phút, chưa tính hỏi đáp. Câu hỏi xuyên suốt là liệu cơ cấu tin đăng có giống cơ cấu chỉ tiêu tuyển sinh hay không. Dùng slide 02 để đặt câu hỏi và slide 21 để trả lời.

## Quy ước dựng PowerPoint

- Khung 16:9, lưới 12 cột, lề 5%. Be Vietnam Pro hoặc Inter. Tiêu đề 32–36 pt, nội dung 22–24 pt, số nổi bật 48–64 pt, nguồn 13–15 pt. Bìa và kết dùng nền #0F172A, phần phân tích dùng #F8FAFC và chữ #0F172A.
- #2563EB cho tin đăng, #06B6D4 cho thống kê, #10B981 cho đào tạo. Đặt nhãn trực tiếp, dùng chữ đậm màu tối trên nền sáng. Luôn ghi đơn vị và kỳ ngay cạnh số. Không dùng màu làm dấu hiệu phân biệt duy nhất.
- Chỉ đưa tiêu đề, nội dung hiển thị, hình và nguồn rút gọn lên màn chiếu. Đưa lời thoại và câu chuyển vào Speaker Notes. Thông điệp và bố cục là chỉ dẫn biên tập. Các dòng phân cách đánh dấu ranh giới slide. Danh mục ảnh cuối tệp dành cho người dựng.
- **BC** là [báo cáo hoàn thiện](Bao_Cao_Do_An_Hoan_Thien.docx). Dùng số liệu tại thời điểm đối soát trong BC, đối chiếu [phân tích đã kiểm tra](dashboard_analysis_verified.md), [nội dung ngắn mục 4.2](dashboard_report_content.md) và [giới hạn dữ liệu](reports/dashboard_data_limitations.md). Không tìm thấy bản báo cáo ngắn độc lập có tên rõ ràng. Bản cập nhật Dashboard là bản trước khi hoàn thiện. Sơ đồ tham khảo thêm ở [thiết kế ba tầng](../thiết-kế-3-tầng.drawio), ưu tiên mô hình đã nghiệm thu trong BC.
- **V7.2** là [gói cấu hình Superset](Labor_Market_Dashboard_V7.2.zip), thư mục dashboard_export_v7_2. Số NN lấy từ slice_name trong charts/v72_NN.yaml. Gói chứa 32 cấu hình gồm cả KPI. Tên hình 4.x chỉ là mốc tra BC. Ảnh trong dashboard.docx thuộc V7.1. Không dùng bố cục năm thẻ hay số biểu đồ cũ để mô tả V7.2.
- Gói ZIP xác nhận cấu hình, không chứa kết quả chạy mới. Các hình phân tích dựng từ số BC phải ghi “Trích số liệu nghiệm thu” và ghi rõ nếu chỉ chọn vài nhóm. Khi dùng ảnh giao diện, đối chiếu bộ lọc, kỳ, lần chạy và giá trị trước khi ghép với lời thoại. Nếu khác, giữ biểu đồ số liệu BC và bỏ ảnh khác kỳ.

## Slide 01 — Xây dựng Data Lakehouse phân tích nguồn nhân lực và thị trường lao động tại Việt Nam

- **Thông điệp** • Nhóm xây dựng nền tảng để đối chiếu dữ liệu đào tạo với tín hiệu tuyển dụng.
- **Hiển thị** • Trần Thảo Tiến · 23133076 | Nguyễn Thị Ngọc Trinh · 23133079 | Quan Gia Mẫn · 23133042. GVHD ThS. Trần Trọng Bình. Khoa Công nghệ Thông tin · Trường Đại học Công nghệ Kỹ thuật TP. Hồ Chí Minh.
- **Bố cục** • Nền tối, tên đề tài chiếm 8 cột, tên nhóm thành ba dòng ở chân trang.
- **Hình** • Ba đường mảnh từ Tuyển sinh, Tin đăng, Thống kê hội tụ tại Gold. Sơ đồ khái niệm.
- **Nguồn** • BC, trang bìa và phần mở đầu. Giữ tên đề tài, lược dòng phân loại “Tiểu luận chuyên ngành” trên bìa gốc.
- **Lời thoại** • Kính thưa Hội đồng, nhóm em xin trình bày cách đưa dữ liệu tuyển sinh, tin tuyển dụng và thống kê lao động về cùng một hệ thống. Để minh họa giá trị của hệ thống, nhóm sẽ theo một câu hỏi từ dữ liệu gốc đến kết quả cuối cùng.
- **Chuyển tiếp** • Nếu một ngành xuất hiện nhiều trong tin đăng, ngành đó có chiếm tỷ trọng tương ứng trong kế hoạch tuyển sinh không?

---

## Slide 02 — Một tin tuyển dụng có thể đại diện cho bao nhiêu việc làm?

- **Thông điệp** • Tin đăng và chỉ tiêu tuyển sinh đo hai hiện tượng khác nhau.
- **Hiển thị** • Một tin có thể tuyển nhiều người hoặc được đăng lại. Một chỉ tiêu là một phần kế hoạch tuyển sinh. Câu hỏi có thể đo được → Tỷ trọng từng ngành ở hai nguồn khác nhau bao nhiêu?
- **Bố cục** • Hai cột cân xứng phía trên, câu hỏi ở dải dưới.
- **Hình** • Cắt phần trường dữ liệu của một tin và một dòng tuyển sinh, khoanh đơn vị ghi nhận. Ẩn thông tin liên hệ.
- **Nguồn** • BC, Hình 3.4, 3.7 và diễn giải sau Hình 4.15.
- **Lời thoại** • Nếu lấy số chỉ tiêu trừ số tin, ta đang trừ hai đại lượng khác đơn vị. Một tin có thể tuyển cả đội, còn chỉ tiêu chưa cho biết bao nhiêu người sẽ tốt nghiệp. Nhóm chọn so sánh tỷ trọng theo ngành trong từng nguồn và cùng một năm.
- **Chuyển tiếp** • Để thực hiện phép so sánh đó, chúng em cần biết mỗi nguồn quan sát được điều gì.

---

## Slide 03 — Ba nguồn dữ liệu chạy theo ba mốc thời gian

- **Thông điệp** • Phải tách thời điểm thu thập khỏi thời kỳ mà dữ liệu mô tả.
- **Hiển thị** • Cục Thống kê · PX-Web | 2015–2025 | 48 chỉ tiêu. Tuyển sinh | 2019–2026 | 21 trường. CareerViet và Timviec365 | thu thập năm 2026 | 17.508 mã tin tại Gold.
- **Bố cục** • Trục năm chung, hai dải lịch sử và một điểm thu thập. Đánh dấu năm đăng 2025 riêng.
- **Hình** • Timeline tự dựng, nét đứt từ điểm thu thập về năm đăng. Không tô một dải thu thập liên tục cho Jobs.
- **Nguồn** • BC, Bảng 3.1, 3.9, 3.13, 4.1, phần sau Hình 4.16 và Kết quả đạt được.
- **Lời thoại** • Dữ liệu thống kê cho ta bối cảnh dài hạn. Các trường cung cấp kế hoạch theo năm. Với việc làm, ngày đăng và ngày thu thập là hai trường khác nhau. Vì vậy, một tin lấy về năm 2026 vẫn có thể thuộc mẫu phân tích năm 2025.
- **Chuyển tiếp** • Nhóm cần giữ được thông tin gốc ấy cả sau khi dữ liệu đã qua nhiều bước xử lý.

---

## Slide 04 — Medallion giữ đường đi từ dữ liệu gốc đến chỉ số

- **Thông điệp** • Ba tầng tách việc tiếp nhận, chuẩn hóa và phục vụ phân tích.
- **Hiển thị** • Bronze · giữ nguồn và lô → Silver · chuẩn hóa và hợp nhất → Gold · tổ chức theo câu hỏi phân tích.
- **Bố cục** • Ba khối ngang, mỗi khối một động từ và một ví dụ ngay dưới.
- **Hình** • Theo dấu cùng một thuộc tính qua ba tầng, từ chuỗi lương gốc đến cận lương và trung điểm, rồi đến chỉ số trung vị qua Trino.
- **Nguồn** • BC, Hình 1.4, 2.3, mục 3.3.1 và 4.2. V7.2, v7_jobs.yaml và biểu đồ 03.
- **Lời thoại** • Khi thấy một mức lương trung vị, người phân tích cần biết tin nào đủ điều kiện. Bronze giữ đầu vào để đối chiếu. Silver tách cận lương và đánh dấu trường hợp chưa xác định. Gold lưu thông tin từng tin để truy vấn tính trung vị theo nhóm đã chọn.
- **Chuyển tiếp** • Vậy thành phần nào thực hiện từng bước và thành phần nào chỉ quản lý dữ liệu?

---

## Slide 05 — Trino đọc dữ liệu, Hive Metastore chỉ đường đến bảng

- **Thông điệp** • Luồng ghi, luồng truy vấn và quản lý siêu dữ liệu có vai trò riêng.
- **Hiển thị** • Python và Spark → MinIO · Parquet / Delta Lake. Superset → Trino → bảng Delta. Trino → Hive Metastore → PostgreSQL. Airflow điều phối tác vụ.
- **Bố cục** • Dải Airflow ở trên, luồng ghi ở giữa, luồng đọc dưới cùng. Đặt nhánh metadata lệch phải.
- **Hình** • Dựng lại Hình 2.1 bằng khối vector. Nét liền cho đọc/ghi, nét đứt cho tra cứu metadata. Nếu có ảnh A, đặt ảnh ở cạnh phải thay cho danh sách dịch vụ phụ.
- **Nguồn** • BC, Hình 2.1, mục 4.1.1–4.1.2 và docker-compose.yml.
- **Lời thoại** • Nhóm triển khai bằng Docker Compose. Python xử lý tin và văn bản, Spark tham gia biến đổi dữ liệu bảng. Khi người dùng mở biểu đồ, Trino tra cứu thông tin bảng qua Hive Metastore rồi đọc dữ liệu trên MinIO. Tại thời điểm kiểm tra, báo cáo ghi nhận bảy dịch vụ đang chạy.
- **Chuyển tiếp** • Ta bắt đầu ở đầu ghi, nơi tệp tuyển dụng mới có thể chứa tin từng xuất hiện.

---

## Slide 06 — Tệp mới chưa chắc chứa toàn tin mới

- **Thông điệp** • Theo dõi tệp và nhận diện tin trùng là hai bước riêng.
- **Hiển thị** • Jobs · Parquet → File Tracker → hợp nhất với snapshot trước. Tuyển sinh và thống kê · CSV → bảng Delta. Giữ dấu vết tệp nguồn.
- **Bố cục** • Luồng Jobs chiếm hai phần ba slide, nhánh CSV nằm dưới. Chỉ rõ đường quay lại từ snapshot cũ.
- **Hình** • Rút gọn Hình 2.4. Ảnh B nếu có, chỉ cắt cây thư mục. Không dùng cấu hình JSON cũ làm bằng chứng chạy hiện tại.
- **Nguồn** • BC, Hình 2.4, Bảng 3.8, mục 3.3.3, 4.1.2.
- **Lời thoại** • File Tracker giúp tìm các tệp chưa xử lý. Một tệp mới vẫn có thể chứa tin đã thu thập lần trước, nên nhánh Jobs còn phải đối chiếu với trạng thái cũ. Tính gia tăng ở bước phát hiện tệp không bảo đảm mọi phép biến đổi chỉ đọc dòng mới.
- **Chuyển tiếp** • Sự khác biệt giữa tệp, quan sát và tin duy nhất hiện rõ khi đối soát số dòng.

---

## Slide 07 — Vì sao Gold có nhiều hơn Silver 78 tin?

- **Thông điệp** • Gold giữ thêm lịch sử ngoài snapshot Silver hiện hành.
- **Hiển thị** • 19.596 quan sát tích lũy − 2.166 bản ghi trùng = 17.430 tin Silver. Thêm 78 tin lịch sử → 17.508 tin Gold.
- **Bố cục** • Phép tính chạy ngang. Tách phần lịch sử bằng một nhánh đi vào Gold, không vẽ thành phễu giảm liên tục.
- **Hình** • Sơ đồ đối soát ghi snapshot 17/12/2026 và mốc đối chiếu 30/11/2026. Phóng to nhãn +78.
- **Nguồn** • BC, Bảng 3.9, mục 3.3.1.2 và 3.3.2. Bảng đối chiếu 4.1.
- **Lời thoại** • Mã tin dựa trên nguồn và mã gốc hoặc URL. Khi thiếu mã tuyển dụng, nhóm còn xét chức danh, nội dung, điều kiện và thời gian. Sau hợp nhất còn 17.430 tin. Đối chiếu lần trước cho thấy Gold giữ thêm 78 tin qua cơ chế MERGE. Đây là lý do Dashboard dùng 17.508.
- **Chuyển tiếp** • Ở nhánh thống kê, số dòng cũng tăng, nhưng nguyên nhân nằm ở cách tổ chức bảng.

---

## Slide 08 — 805 dòng thống kê chứa 8.976 quan sát

- **Thông điệp** • Tách năm và chỉ tiêu giúp mỗi giá trị có đơn vị và cách tổng hợp rõ ràng.
- **Hiển thị** • 18 bảng đầu vào → 805 dòng → 8.976 quan sát · 48 chỉ tiêu. Số lượng có thể cộng theo phạm vi phù hợp. Tỷ lệ và bình quân không cộng trực tiếp.
- **Bố cục** • Bảng rộng bên trái, bảng dài bên phải. Đánh dấu một ô và dòng tương ứng bằng cùng màu.
- **Hình** • Cắt Hình 3.13–3.14 theo ví dụ Hà Nội. Nếu chữ quá nhỏ, chép đúng trường và giá trị từ hình sang bảng trình chiếu. Ảnh C dành cho phần giải thích vận hành.
- **Nguồn** • BC, Bảng 3.13, mục 3.3.1.3 và Bảng 4.1.
- **Lời thoại** • Trong bảng gốc, một dòng có thể trải qua nhiều năm hoặc chứa nhiều đại lượng. Spark chuyển các giá trị thành từng quan sát, gắn mã chỉ tiêu và đơn vị. Khi xem tỷ trọng theo ngành, nhóm dùng tỷ trọng công bố ở đúng phạm vi địa lý để tránh cộng các tỷ lệ địa phương.
- **Chuyển tiếp** • Với tuyển sinh, điều cần kiểm tra lại là một chỉ tiêu có được ghi trên nhiều dòng hay không.

---

## Slide 09 — Mười hai dòng cùng chia sẻ 150 chỉ tiêu

- **Thông điệp** • Chọn một dòng đại diện giúp tránh cộng lặp chỉ tiêu chung.
- **Hiển thị** • Năm 2026 · 101.658 chỉ tiêu riêng + 150 dùng chung = 101.808 xác định được. Còn 4 dòng thiếu phần đóng góp.
- **Bố cục** • Một ngoặc gom 12 dòng vào một nhãn 150. Đặt phép cộng bên phải, ghi rõ phạm vi 21 trường.
- **Hình** • Sơ đồ quy tắc quota_total_contribution. Phân biệt dòng đã tính chung với dòng chưa có thông tin bằng ký hiệu và chú giải.
- **Nguồn** • BC, Bảng 4.1 và đoạn sau Hình 4.11. V7.2, v7_education.yaml và v72_19.yaml.
- **Lời thoại** • Năm 2026 có một nhóm gồm 12 dòng dùng chung 150 chỉ tiêu. Chỉ dòng đại diện đóng góp phần này vào tổng. Bốn dòng còn thiếu thông tin được giữ ở trạng thái chưa xác định. Tổng trên slide vì vậy là phần nhóm tính được từ hồ sơ khảo sát.
- **Chuyển tiếp** • Với tin tuyển dụng, một phần dữ liệu còn chưa có cột riêng. Đó là kỹ năng nằm trong văn bản.

---

## Slide 10 — Từ một cụm từ trong tin đến một mã kỹ năng

- **Thông điệp** • NER tìm đoạn văn bản và loại kỹ năng, bước chuẩn hóa tạo tên dùng chung.
- **Hiển thị** • Văn bản → XLM-RoBERTa Large · BIO → đoạn kỹ năng và loại → chuẩn hóa trong cùng loại → cặp tin–kỹ năng.
- **Bố cục** • Dòng trên là luồng xử lý. Dòng dưới đặt hai cụm từ được gạch chân, nhãn nằm sát cụm từ.
- **Hình** • “Python” → HARD_SKILL và “làm việc nhóm” → SOFT_SKILL. Ghi “Ví dụ minh họa nhãn theo Bảng 3.32”. Không dựng ảnh suy luận hoặc điểm tin cậy.
- **Nguồn** • BC, Bảng 3.19, 3.26–3.27, 3.32–3.33 và jobs/silver/clean_jobs.py.
- **Lời thoại** • Nhãn B đánh dấu điểm bắt đầu, I đánh dấu phần tiếp theo và O dành cho phần ngoài thực thể. Với văn bản dài, nhóm dùng cửa sổ 512 token, chồng 64 token và ánh xạ về vị trí ký tự. Sau nhận diện, nhóm so sánh vector tên bằng độ tương đồng cosin trong cùng loại rồi loại cặp trùng.
- **Chuyển tiếp** • Khi mô hình tìm được một cụm từ, điều kiện nào khiến nhóm chấm kết quả đó là đúng?

---

## Slide 11 — NER đạt F1 68,56% khi phải đúng cả biên và loại

- **Thông điệp** • Nhận diện dư kỹ năng chuyên môn là nguồn sai số cần ưu tiên.
- **Hiển thị** • 500 văn bản huấn luyện · 84 văn bản xác thực · 825 thực thể chuẩn. Precision 59,71% | Recall 80,48% | F1 68,56%. 376/448 dự đoán dương giả thuộc nhóm chuyên môn.
- **Bố cục** • F1 lớn ở trái, hai thanh F1 theo loại ở phải. Đặt kích thước tập xác thực ngay dưới F1.
- **Hình** • Thanh ngang cùng gốc 0–100% cho chuyên môn 64,66% và kỹ năng mềm 79,53%. Ghi rõ đối sánh chính xác.
- **Nguồn** • BC, Bảng 3.23, 3.29–3.30. Toàn tập xác thực có TP 664, FP 448, FN 161.
- **Lời thoại** • Chỉ cần thiếu một phần của cụm từ hoặc gán sai loại, dự đoán đã không đạt tiêu chí đối sánh. Mô hình tìm đúng 664 trong 825 thực thể chuẩn nhưng cũng tạo 448 dự đoán dư. Nhóm sẽ ưu tiên rà lại ranh giới thuật ngữ chuyên môn. Đây là điểm xác thực, chưa có điểm kiểm thử độc lập được công bố.
- **Chuyển tiếp** • Sau khi nhận diện, nhóm cần lưu kết quả sao cho một tin có nhiều kỹ năng vẫn chỉ được đếm một lần khi thống kê tin.

---

## Slide 12 — Gold giữ riêng từng tin và từng cặp tin–kỹ năng

- **Thông điệp** • Fact Constellation cho phép dùng chung chiều mà vẫn giữ mức chi tiết của từng bảng.
- **Hiển thị** • 10 bảng chiều · 4 bảng sự kiện · 1 bảng nối địa điểm. Chiều dùng chung → dim_date và dim_location.
- **Bố cục** • Hai chiều chung đặt giữa. Bốn bảng sự kiện xung quanh, mỗi bảng kèm một dòng mô tả đơn vị ghi nhận.
- **Hình** • fact_job_posting · một tin → fact_job_skill · một cặp tin–kỹ năng → dim_skill. fact_admission · một bản ghi tuyển sinh → dim_major. fact_economic_statistics · một quan sát → dim_economic_indicator. Vẽ nhánh phụ từ tin qua bridge_job_location tới địa điểm. Lược các chiều riêng còn lại.
- **Nguồn** • BC, Hình 2.5–2.8, mục 3.3.2 và Kết quả đạt được, mục thứ sáu. Đối chiếu configs/tables.yml.
- **Lời thoại** • Nếu nối thẳng bảng tin với bảng kỹ năng rồi đếm dòng, tin có nhiều kỹ năng sẽ được tính nhiều lần. Vì vậy, nhóm giữ riêng sự kiện tin và liên kết kỹ năng. Khi đối chiếu lương với thống kê, nhóm tổng hợp riêng từng nguồn rồi ghép theo địa phương trong cùng năm.
- **Chuyển tiếp** • Thiết kế khóa chỉ có ý nghĩa khi nhóm kiểm tra được các quan hệ đó sau mỗi bước ghi.

---

## Slide 13 — Khóa khớp vẫn có thể thiếu địa phương

- **Thông điệp** • Kiểm tra tính duy nhất, tham chiếu và độ đầy đủ trả lời ba câu hỏi khác nhau.
- **Hiển thị** • 17.508 dòng tin = 17.508 khóa phân biệt. 0 liên kết kỹ năng thiếu tham chiếu được kiểm tra. 1.792 tin thiếu địa phương chính · 682 tin thiếu ngày đăng.
- **Bố cục** • Ba hàng “Có lặp?” · “Có ghép được?” · “Có dùng được?”. Nhấn hàng cuối bằng nền xanh nhạt.
- **Hình** • Bảng kiểm rút gọn từ Bảng 4.1. Ghi chú “Khóa chưa xác định vẫn có thể khớp một dòng chiều”.
- **Nguồn** • BC, Bảng 4.1, các dòng Tính duy nhất, Tham chiếu và Độ đầy đủ.
- **Lời thoại** • Cả 138.518 cặp tin và kỹ năng đều tìm thấy khóa tin, kỹ năng, ngày và địa phương tương ứng. Một khóa vẫn có thể trỏ tới dòng chưa xác định. Vì thế, khi phân tích địa lý, nhóm kiểm tra thêm giá trị nghiệp vụ và công bố số tin bị loại.
- **Chuyển tiếp** • Các bước kiểm tra này được đặt ở đâu trong quy trình vận hành?

---

## Slide 14 — Airflow kiểm soát thứ tự xử lý và điểm xác nhận

- **Thông điệp** • Phân biệt tác vụ Airflow với các bước xử lý bên trong tác vụ.
- **Hiển thị** • 03_gold_analytics → build_fact_job_posting. Bên trong tác vụ · doanh nghiệp và tin → kỹ năng → địa điểm → kiểm tra → xác nhận snapshot.
- **Bố cục** • Nửa trên là đồ thị DAG. Phóng to một nút thành chuỗi bước ở nửa dưới. Gắn nhãn “Các bước trong cùng tác vụ”.
- **Hình** • Ưu tiên ảnh D. Nếu chưa có, dùng sơ đồ phụ thuộc theo Hình 3.16, ghi rõ là sơ đồ thiết kế.
- **Nguồn** • BC, Hình 3.16, mục 3.3.2 và 4.1.2. dags/03_gold_analytics.py, jobs/gold/run_jobs_gold_checked.py.
- **Lời thoại** • Mỗi bước của nhánh Jobs kiểm tra con trỏ snapshot để tránh đọc lẫn phiên bản. Chương trình chỉ xác nhận khi chuỗi xử lý hoàn tất. Airflow theo dõi trạng thái ở cấp tác vụ. Bằng chứng hiện có xác nhận các DAG riêng, còn việc chạy tự động xuyên suốt cần kiểm chứng thêm.
- **Chuyển tiếp** • Từ dữ liệu đã kiểm tra, người dùng thấy những chỉ số nào khi mở Dashboard?

---

## Slide 15 — Bốn KPI cho biết phạm vi dữ liệu trước khi phân tích

- **Thông điệp** • Mỗi KPI có một đối tượng đếm hoặc một tập quan sát riêng.
- **Hiển thị** • 17.508 mã tin | 4.117 mã doanh nghiệp | ≈16,93 triệu đồng | 21 trường. Trung vị chỉ tính trên 9.498 tin có trung điểm lương, tương đương 54,25%.
- **Bố cục** • Bốn ô cùng hàng, chú thích mẫu lương nằm ngay dưới ô thứ ba. Ghi “Toàn kỳ khảo sát”.
- **Hình** • Ảnh E hoặc bốn ô số thiết kế lại. V7.2 dùng **01 · Tổng tin tuyển dụng**, **02 · Doanh nghiệp tuyển dụng**, **03 · Mức lương trung vị (triệu VNĐ)** và **04 – Số trường khảo sát**.
- **Nguồn** • BC, Hình 4.5 và hai đoạn tiếp theo. V7.2, v72_01–04.yaml, v7_jobs.yaml, v72_survey_universities.yaml.
- **Lời thoại** • Superset truy vấn Gold qua Trino. Mã doanh nghiệp được tạo theo nguồn và tên chuẩn hóa nên một doanh nghiệp có thể có nhiều mã. Với lương, nhóm lấy trung vị xấp xỉ của các trung điểm hợp lệ. Kỳ trả chưa đồng nhất nên chúng em chỉ ghi triệu đồng.
- **Chuyển tiếp** • Trước khi đọc mẫu tuyển dụng trực tuyến, hãy nhìn vào cơ cấu lao động cả nước.

---

## Slide 16 — Khoảng cách tỷ trọng giữa hai ngành thu hẹp còn 1,91 điểm phần trăm

- **Thông điệp** • Tỷ trọng lao động nông, lâm nghiệp và thủy sản giảm trong khi chế biến, chế tạo tăng.
- **Hiển thị** • 2015 → 2025. Nông, lâm nghiệp và thủy sản 43,60% → 25,76%. Công nghiệp chế biến, chế tạo 15,90% → 23,85%. Khoảng cách 27,70 → 1,91 điểm phần trăm.
- **Bố cục** • Hai mốc năm ở hai đầu. Dùng ngoặc chỉ khoảng cách, đặt hai nhãn cuối lệch nhau để tránh chồng.
- **Hình** • Trích **06 · Cơ cấu lao động theo ngành (%)** thành biểu đồ dốc hai mốc, hai ngành. Ghi “Phạm vi cả nước · chỉ hiển thị hai ngành”. Không suy diễn diễn biến các năm giữa.
- **Nguồn** • BC, Hình 4.6 và đoạn cơ cấu. V7.2, v72_06.yaml, v7_economic.yaml, location_code = VN, employment_share_by_industry.
- **Lời thoại** • Năm 2015, hai ngành cách nhau gần 28 điểm phần trăm. Đến 2025, khoảng cách còn dưới hai điểm. Đây là tỷ trọng người đang làm việc theo ngành trên phạm vi cả nước. Dữ liệu tin đăng có phạm vi hẹp hơn, nên nhóm kiểm tra phân bố của mẫu trước khi đối chiếu.
- **Chuyển tiếp** • Mức độ tập trung của tin đăng thay đổi ra sao khi ta chỉ xét các tin có địa phương?

---

## Slide 17 — Cùng 10.412 tin, vì sao có hai tỷ trọng?

- **Thông điệp** • Loại tin thiếu địa phương làm thay đổi mẫu số, dù số tin ở hai thành phố giữ nguyên.
- **Hiển thị** • TP.HCM 5.996 · Hà Nội 4.416. Trong 17.508 tin → 59,47%. Trong 15.716 tin có địa phương → 66,25%.
- **Bố cục** • Hai thanh tỷ lệ có cùng thang 0–100%, ghi phân số ngay trên thanh và chú thích 1.792 tin thiếu địa phương.
- **Hình** • Trích hai dòng đầu của **14 · Top 10 địa phương tuyển dụng**. Hai tỷ lệ là phép tính bổ sung trên toàn mẫu và mẫu có địa phương, không lấy tổng Top 10 làm mẫu số.
- **Nguồn** • BC, Hình 4.9 và Bảng 4.1. V7.2, v72_14.yaml, v7_jobs.yaml. Tử số = 5.996 + 4.416. Mẫu thứ hai = 17.508 − 1.792.
- **Lời thoại** • Nếu hỏi hai thành phố chiếm bao nhiêu trong toàn kho, câu trả lời là 59,47%. Nếu hỏi trong số tin xác định được địa phương, kết quả là 66,25%. Hai tỷ trọng cùng đúng với hai câu hỏi khác nhau. Mẫu thu thập tập trung mạnh ở hai đô thị.
- **Chuyển tiếp** • Với kỹ năng, chúng ta còn phải thay đổi cả đơn vị đếm.

---

## Slide 18 — Kỹ năng chuyên môn chiếm đa số lượt, giao tiếp dẫn đầu theo số tin

- **Thông điệp** • Loại kỹ năng có nhiều liên kết nhất và kỹ năng xuất hiện trong nhiều tin nhất là hai kết quả khác nhau.
- **Hiển thị** • 99.854/138.518 liên kết thuộc nhóm chuyên môn · 72,09%. Giao tiếp 5.362 tin | Excel 3.814 tin | Bán hàng 3.035 tin.
- **Bố cục** • Trái là một tỷ lệ theo liên kết. Phải là ba thanh theo số tin, bắt đầu từ 0. Không dùng chung trục.
- **Hình** • V7.2 **26 · Cơ cấu lượt ghi nhận kỹ năng** và trích ba mục của **28 · Top 10 kỹ năng theo số tin đề cập**. Ghi đơn vị riêng cho hai phần.
- **Nguồn** • BC, Hình 4.17–4.18. V7.2, v7_skills.yaml, v72_26.yaml dùng COUNT(*), v72_28.yaml dùng COUNT(DISTINCT job_id) theo skill_name.
- **Lời thoại** • Một tin có thể đề cập cả giao tiếp và Excel. Khi xét từng tên kỹ năng, nhóm đếm mã tin phân biệt. Có 17.204 tin có ít nhất một liên kết, tương ứng độ phủ 98,26%. F1 ở slide 11 mới là thước đo chất lượng nhận diện. Một lần đề cập cũng chưa chứng minh kỹ năng là bắt buộc.
- **Chuyển tiếp** • Bây giờ hãy chuyển sang phía đào tạo, nơi ta đã xử lý các chỉ tiêu dùng chung.

---

## Slide 19 — Chỉ tiêu kỹ thuật tăng nhưng tỷ trọng lại giảm

- **Thông điệp** • Chỉ tiêu kỹ thuật và công nghệ tăng chậm hơn tổng chỉ tiêu tại các trường khảo sát.
- **Hiển thị** • 2019 → 2026 · 21 trường. Tổng chỉ tiêu 74.822 → 101.808 (+36,07%). Kỹ thuật và công nghệ ≈27,6 nghìn → 34.067. Tỷ trọng 36,84% → 33,46%.
- **Bố cục** • Hai cột năm, mỗi cột có tổng chỉ tiêu và tỷ trọng ngành bên dưới. Nhấn phần thay đổi tỷ trọng.
- **Hình** • Hai thanh 100% cho hai năm, tô phần kỹ thuật và công nghệ. Trích **19 · Xu hướng chỉ tiêu tuyển sinh** và **21 · Chỉ tiêu theo nhóm ngành qua các năm**. Tính tỷ trọng trên tổng từng năm, không đặt trục đôi.
- **Nguồn** • BC, Hình 4.11–4.12. V7.2, v7_education.yaml và v72_19, v72_21 dùng SUM(quota). Tỷ trọng theo BC, số năm 2019 được làm tròn.
- **Lời thoại** • Số chỉ tiêu kỹ thuật và công nghệ tăng lên hơn 34 nghìn. Trong cùng thời gian, quy mô tuyển sinh của toàn mẫu tăng hơn 36%. Vì mẫu số tăng nhanh hơn, phần của ngành này trong tổng chỉ tiêu giảm. Đây là lý do cần xem cả số tuyệt đối và tỷ trọng.
- **Chuyển tiếp** • Để đối chiếu với tuyển dụng, nhóm quay về năm 2025 và xác định phần dữ liệu chung.

---

## Slide 20 — Từ 957 tin năm 2025, chỉ 785 tin có nhóm ngành đối chiếu

- **Thông điệp** • Phép so sánh cần hai mẫu số riêng trong tám nhóm ngành chung.
- **Hiển thị** • Tin đăng 785/957 · 82,03%. Tuyển sinh 92.925/93.165 chỉ tiêu · loại 240 chỉ tiêu sức khỏe ngoài phạm vi. Ghép theo năm và mã nhóm ngành.
- **Bố cục** • Hai luồng song song, mỗi luồng có tổng ban đầu và số được giữ lại. Hội tụ tại “8 nhóm · 2025”.
- **Hình** • Tiêu đề tin → quy tắc gán tối đa một nhóm. dim_major → nhóm ngành đào tạo. Tính tỷ trọng riêng rồi đối chiếu qua ml_training_gap.
- **Nguồn** • BC, mục 3.3.1.2 và phần sau Hình 4.15. V7.2, v7_gap.yaml chọn run_id của lần gap hoàn thành gần nhất.
- **Lời thoại** • Nhóm dùng quy tắc trên tiêu đề để quy tin về nhóm đào tạo. Đây là bước riêng với NER kỹ năng. Tám nhóm chung có 92.925 chỉ tiêu. Với mỗi nhóm, chúng em chia số tin cho 785 và số chỉ tiêu cho 92.925. Một phần hồ sơ tuyển sinh 2025 vẫn cần kiểm tra lại thông báo gốc.
- **Chuyển tiếp** • Khi hai mẫu số đã rõ, câu hỏi đầu bài có một câu trả lời định lượng.

---

## Slide 21 — Kỹ thuật và công nghệ chênh 22,18 điểm phần trăm giữa hai nguồn

- **Thông điệp** • Hai cơ cấu khác nhau rõ rệt trong phạm vi dữ liệu đối chiếu năm 2025.
- **Hiển thị** • Kỹ thuật và công nghệ · 442/785 tin = 56,31% | 31.714/92.925 chỉ tiêu = 34,13%. Chênh lệch +22,18 điểm phần trăm. Khoa học xã hội · 10,45% tin | 16,67% chỉ tiêu.
- **Bố cục** • Hai cặp thanh ngang chung gốc 0, giới hạn 60%. Đặt ngoặc chỉ độ chênh ở cặp đầu. Chú thích “Trích 2/8 nhóm · 2025”.
- **Hình** • Trích **23 · Tỷ trọng tuyển dụng và đào tạo**. Dùng kết quả **24 · Chênh lệch cơ cấu (điểm phần trăm)** làm nhãn, không thêm biểu đồ thứ hai. Có thể thay bằng ảnh F nếu khớp dữ liệu.
- **Nguồn** • BC, Hình 4.15 và ba đoạn phân tích. V7.2, v7_gap.yaml, v72_23–24.yaml. Chênh lệch = tỷ trọng tin trừ tỷ trọng chỉ tiêu, tính theo điểm phần trăm.
- **Lời thoại** • Trong tám nhóm chung, hơn một nửa số tin được phân vào kỹ thuật và công nghệ, trong khi nhóm này chiếm khoảng một phần ba chỉ tiêu. Khoa học xã hội có chiều chênh lệch ngược lại. Con số 22,18 đo sự khác nhau về cơ cấu. Từ đây chưa thể suy ra thiếu bao nhiêu kỹ sư.
- **Chuyển tiếp** • Cùng nguyên tắc đó, việc đưa hai đại lượng tiền tệ về triệu đồng có đủ để lấy hiệu hay không?

---

## Slide 22 — Cùng mức lương đăng tuyển 15 triệu, thu nhập địa phương vẫn khác nhau

- **Thông điệp** • Lương trung vị của mẫu tin và thu nhập bình quân tháng của địa phương đo hai nhóm đối tượng khác nhau.
- **Hiển thị** • Năm 2025 · 957 tin → 588 có lương → 474 tin tại 5 địa phương đủ điều kiện. Trích 3 địa phương có cùng trung vị 15 triệu đồng. Thu nhập bình quân tháng lần lượt là TP.HCM 10,68 · Bình Dương 10,24 · Bắc Ninh 9,59 triệu đồng.
- **Bố cục** • Dải trên nêu điều kiện chọn mẫu. Bảng ba hàng bên dưới, cột lương có nền nhạt, cột thu nhập có đơn vị “triệu đồng/tháng”.
- **Hình** • Trích **25 · Đối chiếu lương đăng tuyển và thu nhập 2025**. Ba cột gồm địa phương, trung vị đăng tuyển (triệu đồng), thu nhập bình quân (triệu đồng/tháng). Không vẽ cột hiệu.
- **Nguồn** • BC, Hình 4.13. V7.2, v7_regional.yaml, v72_25.yaml. Điều kiện tối thiểu 10 trung điểm lương hợp lệ mỗi địa phương, ghép theo location_key với thống kê 2025.
- **Lời thoại** • Nhóm tổng hợp hai nguồn riêng trước khi ghép. Ba địa phương cùng có trung vị đăng tuyển 15 triệu, trong khi thu nhập bình quân tháng khác nhau. Vì kỳ trả trên tin chưa đồng nhất và đối tượng khảo sát khác nhau, chúng em không diễn giải hiệu hai cột thành chênh lệch giữa lương hứa trả và lương thực nhận.
- **Chuyển tiếp** • Ba phép phân tích vừa rồi cho thấy vì sao việc giữ lại điều kiện chọn mẫu là một đóng góp quan trọng của hệ thống.

---

## Slide 23 — Ba câu hỏi cùng xuất phát từ 957 tin đăng

- **Thông điệp** • Giá trị của Lakehouse nằm ở khả năng tái sử dụng dữ liệu và giải thích từng kết quả.
- **Hiển thị** • 957 tin có năm đăng 2025 → 917 xác định địa phương | 785 gán được nhóm ngành | 474 đủ điều kiện đối chiếu lương theo địa phương.
- **Bố cục** • Một nút nguồn bên trái tỏa thành ba nhánh độc lập. Dưới mỗi số ghi điều kiện tương ứng.
- **Hình** • Sơ đồ phân nhánh, không xếp các số thành phễu. Ghi “Các tập có thể giao nhau”. Nhánh địa phương loại 40 tin thiếu thông tin.
- **Nguồn** • BC, Hình 4.13, 4.15, 4.16 và đoạn tổng kết mục 4.2. Bảng 4.1 về khả năng tái sử dụng.
- **Lời thoại** • Nếu Hội đồng hỏi vì sao kết quả dùng 474 tin trong khi có 957 tin đăng năm 2025, chúng em có thể chỉ ra từng điều kiện. Cùng một bảng tin giúp trả lời ba câu hỏi. Tương tự, bảng liên kết kỹ năng giúp tính lại số tin theo kỹ năng mà không cần chạy lại NER cho từng biểu đồ.
- **Chuyển tiếp** • Khả năng truy vết ấy cũng cho thấy giới hạn nào ảnh hưởng nhiều nhất đến kết luận.

---

## Slide 24 — Toàn bộ 957 tin năm 2025 đến từ một nguồn

- **Thông điệp** • Độ phủ theo nguồn và thời gian giới hạn khả năng khái quát và dự báo.
- **Hiển thị** • 957/957 tin năm 2025 thuộc Timviec365. Thu thập trong hai đợt tháng 11 và 12/2026. 24/43 địa phương có dưới 5 tin trong mẫu xác định địa phương.
- **Bố cục** • Số 957/957 lớn ở trái. Bên phải là trục thời gian tách năm đăng với hai đợt thu thập.
- **Hình** • Hai điểm thu thập nối về kỳ đăng 2025. Không biểu diễn chuỗi này như theo dõi liên tục. Không dùng hình dự báo làm kết quả quan sát.
- **Nguồn** • BC, đoạn sau Hình 4.16, Bảng 3.36 và phần Hạn chế. Đối chiếu reports/dashboard_forecast_review.md.
- **Lời thoại** • Dù toàn kho có hai nền tảng, mẫu năm 2025 chỉ đến từ Timviec365. Điều này cũng hạn chế thực nghiệm dự báo. Ở kỳ một tháng, trung bình ba tháng được chọn trên tập xác thực nhưng MAE kiểm thử là 3,833, cao hơn 2,375 của cách giữ tháng cuối. Vì thế nhóm xem đây là kết quả thực nghiệm trên mẫu lịch sử.
- **Chuyển tiếp** • Để lần đối chiếu tiếp theo đáng tin hơn, nhóm ưu tiên ba việc có thể kiểm chứng.

---

## Slide 25 — Chênh lệch 22,18 điểm phần trăm có ổn định qua các năm?

- **Thông điệp** • Hệ thống đã cho phép đo và truy vết chênh lệch cơ cấu, còn độ ổn định cần được kiểm định thêm.
- **Hiển thị** • Mở rộng nguồn và kỳ thu thập → đo lại cơ cấu. Gán nhãn độc lập → kiểm thử NER. Đồng bộ mã DAG → kiểm chứng chạy toàn chuỗi. Cảm ơn Hội đồng.
- **Bố cục** • Nền tối, ba hàng ngắn theo thứ tự ưu tiên. Giữ một dòng kết “Từ chênh lệch quan sát được đến kết luận có thể kiểm tra”.
- **Hình** • Thu nhỏ sơ đồ ba nguồn ở bìa. Gắn nhãn “Đề xuất” cho cả ba việc, tránh dấu kiểm hoàn thành.
- **Nguồn** • BC, mục 4.1.2, Kết luận, Hạn chế và Hướng phát triển. Mốc 22,18 điểm phần trăm lấy từ Hình 4.15. Thứ tự ưu tiên là đề xuất cho buổi bảo vệ.
- **Lời thoại** • Nhóm đã xây dựng được đường đi từ dữ liệu đa nguồn đến phép đối chiếu theo ngành. Việc đầu tiên là thu thập đều hơn và đối soát hồ sơ trường để xem chênh lệch còn giữ được hay không. Song song, nhóm đề xuất kiểm thử NER trên nguồn mới và sửa mã DAG đích trước khi nghiệm thu lịch chạy tự động. Chúng em xin cảm ơn Hội đồng.
- **Chuyển tiếp** • Chúng em xin lắng nghe câu hỏi của Hội đồng và sẵn sàng trình bày lại cách tính từ dữ liệu gốc.

## Danh mục ảnh cần chụp nếu sử dụng bằng chứng giao diện

BC mục 4.1 còn để trống Hình 4.1–4.4. A–D là bốn ảnh cần bổ sung để minh chứng vận hành. E–F dùng khi muốn trình chiếu giao diện V7.2 thật. Các tên dưới đây là tên tệp đề xuất. Không có ảnh thì giữ sơ đồ giải thích hoặc bảng số liệu có nguồn, không mô phỏng ảnh màn hình.

| Ảnh và tên tệp | Slide | Nơi chụp và phần phải giữ |
|---|---:|---|
| A · 05_docker_compose.png | 05 | Docker Desktop → Containers → mở dự án Compose. Giữ tên dịch vụ và trạng thái thực tế, đối chiếu mốc bảy dịch vụ của BC. |
| B · 06_minio_layers.png | 06 | MinIO Console → Object Browser → vùng lưu trữ dự án. Lấy các đường dẫn Bronze, Silver, Gold. Nếu nằm ở các vị trí khác nhau, chụp riêng và ghi nhãn từng ảnh. |
| C · 08_spark_log.png | 08 | Airflow → 02_silver_transformation → lần chạy nhánh kinh tế → tác vụ Spark → Logs. Giữ tên ứng dụng, thời điểm và dòng hoàn tất. Dùng khi giải thích bước chuyển bảng, không che ví dụ trước/sau. |
| D · 14_airflow_gold.png | 14 | Airflow → 03_gold_analytics → Graph → chọn một lần chạy thực. Giữ tên DAG, thời điểm, trạng thái và nút build_fact_job_posting cùng các quan hệ phụ thuộc. |
| E · 15_superset_kpi.png | 15 | Superset → Dashboard V7.2 → Tổng quan. Xóa lọc tạm, đối chiếu số liệu toàn kỳ, chỉ lấy dải 01–04. |
| F · 21_superset_gap.png | 21 | Superset → Dashboard V7.2 → Tương thích đào tạo và tuyển dụng → 23. Kiểm tra kỳ 2025, lần gap đã hoàn thành và giá trị với 24. Giữ chú giải cùng tên nhóm. Nếu ảnh có đủ tám nhóm, thay chú thích trích hai nhóm bằng phạm vi thực tế. |

Chụp ở độ phân giải gốc. Che tài khoản, khóa truy cập, chuỗi kết nối, địa chỉ nội bộ và thông tin cá nhân. Nếu trạng thái chạy hiện tại khác BC, ghi ngày chụp và mô tả đúng trạng thái. Không dùng ảnh chụp một DAG riêng để chứng minh lịch toàn hệ thống.
