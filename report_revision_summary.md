# Rà soát bản cập nhật mục 4.2

Bản đầy đủ nằm trong **Bao_Cao_Do_An_Cap_Nhat_Dashboard.docx**. Bản văn để chỉnh sửa nằm trong **dashboard_report_content.md**, gồm nguyên tiêu đề, nội dung và chú thích theo thứ tự trong Word. Các số P dưới đây tính theo thứ tự đoạn trong XML của bản gốc, kể cả đoạn trong bảng.

## Phạm vi và căn cứ

- Giữ nguyên tiêu đề P2769 và toàn bộ đoạn mở đầu P2770 về tầng Gold, Superset và Trino. Giữ ý phân tích ba miền, vai trò của bối cảnh kinh tế và việc chuẩn hóa kỹ năng. Các đoạn còn lại từ P2771 tới P2811 được biên tập lại, gồm cả bỏ các dòng rỗng cuối phần. Giữ ngắt trang trong P2812 trước phần kết luận.
- Thay mô tả bốn nhóm cũ bằng bốn KPI và 21 biểu đồ, bảng trên năm thẻ với 13 tập dữ liệu ảo. Phân tích phạm vi bộ lọc, phân bố lương và học phí, cơ cấu ngành, số tin theo doanh nghiệp và kỹ năng. Thay năm hình cũ bằng các hình bên dưới. Không đưa nội dung cũ về dự báo, khoảng dự báo, phân cụm, lương theo kỹ năng hay khoảng cách kỹ năng vào mô tả giao diện hiện hành.
- Phần liên miền phân biệt so sánh thu nhập với lương, so sánh theo năm trên một địa bàn, đối chiếu cơ cấu ngành và xem xét độ bao phủ của nguồn tin. Cùng 957 tin năm 2025 nhưng các điều kiện khác nhau cho 917, 785 và 474 quan sát. Đây là ba tập con theo mục đích riêng, không phải ba bước lọc nối tiếp.
- Đã đọc hai DOCX, cấu hình ZIP và hai bản rà soát dưới đây. Dùng lại kết quả Trino lưu trong dashboard_analysis_verified.md, không chạy lại truy vấn. Đối chiếu KPI với K, S, U, L, kinh tế với E–I, tuyển dụng với J–M, đào tạo với N–P và T, liên miền với A–D, B4, C2–C4, V, W, X, kỹ năng với R–R6. Căn cứ thời điểm thu thập là phần đối chứng Silver H1–H2. Phần NER giới hạn ở các bước đã truy vết trong ner.py, clean_jobs.py và build_jobs_gold.py.

## Hình đã chèn

Thứ tự ảnh nguồn tính theo quan hệ nhúng trong dashboard.docx. Dùng 13 ảnh gốc cho 14 hình. Ảnh 9 chia thành hai khung. Bỏ ảnh 12 vì lặp hàng KPI và chỉ hiện một phần biểu đồ. Cắt bằng khung hiển thị Word, giữ dữ liệu PNG gốc và tỷ lệ. Vùng ngoài khung vẫn có thể khôi phục trong Word, cần lưu ý nếu công bố bản DOCX. Bản in và PDF chỉ cần hiển thị vùng đã chọn.

|Chú thích trong báo cáo|Ảnh nguồn|Số theo yêu cầu|Số trong ZIP|
|---|---:|---|---|
|Hình 4.5. Các chỉ số tổng quan và năm thẻ phân tích trên Dashboard.|1|01–04|01–04|
|Hình 4.6. Quy mô lực lượng lao động, việc làm và cơ cấu lao động theo ngành.|2|05–06|05–06|
|Hình 4.7. Tỷ lệ thất nghiệp và tỷ lệ lao động qua đào tạo theo địa phương năm 2025.|3|07–08|07–08|
|Hình 4.8. Phân bố thu nhập bình quân tháng của các địa phương theo vùng năm 2025.|4|09|09|
|Hình 4.9. Phân bố tin tuyển dụng theo địa phương và trình độ học vấn.|5|10–11|10–11|
|Hình 4.10. Phân bố lương đăng tuyển theo trình độ và các doanh nghiệp có nhiều tin.|6|12–13|12–13|
|Hình 4.11. Chỉ tiêu tuyển sinh giai đoạn 2019–2026 và phân bố theo nhóm ngành năm 2026.|7|14–15|14–15|
|Hình 4.12. Cơ cấu chỉ tiêu giai đoạn 2019–2026 và học phí theo nhóm ngành năm 2026.|8|15A, 15B|16, 17|
|Hình 4.13. Lương đăng tuyển và thu nhập thống kê theo địa phương năm 2025.|9|16|18|
|Hình 4.14. Chỉ tiêu tuyển sinh khảo sát và tỷ lệ lao động qua đào tạo giai đoạn 2019–2025.|9|17|18A|
|Hình 4.15. Tỷ trọng tin tuyển dụng và chỉ tiêu tuyển sinh của tám nhóm ngành năm 2025.|10|18|19|
|Hình 4.16. Doanh nghiệp đang hoạt động và số tin thu thập theo địa phương năm 2025.|11|23|20|
|Hình 4.17. Cơ cấu liên kết tin và kỹ năng cùng 15 kỹ năng được nhiều tin đề cập nhất.|13|19–20|21–22|
|Hình 4.18. Các kỹ năng cứng và kỹ năng mềm được đề cập nhiều nhất theo số tin.|14|21–22|23–24|

**Không thiếu hình nội dung, không có vị trí chờ màu đỏ.** Có một ảnh cần thay nếu nhóm đã đổi số trên hệ thống. Tại Hình 4.14, sau câu dẫn về hai trục tung và trước đoạn “Nhóm tổng hợp phần chỉ tiêu đóng góp trong bảng fact_admission”, chụp biểu đồ mang số 17 với địa phương Hồ Chí Minh đang chọn, đủ các năm 2019–2025, chú giải, trục chỉ tiêu và trục tỷ lệ. ZIP và ảnh nguồn đều ghi 18A. ZIP dùng 17 cho học phí. Ảnh chỉ hiện dấu bộ lọc, vì vậy ví dụ Hồ Chí Minh dựa vào truy vấn B4 và cấu hình mặc định. Giữ nguyên số trên ảnh, dùng tên nội dung và số hình trong lời văn.

**Tùy chọn khi chuẩn bị in.** Dòng cuối bảng bên trái Hình 4.18 bị khuất một phần ngay trên ảnh 14. Nếu cần đọc đủ cả mười dòng, thay tại chính chú thích này bằng ảnh mở rộng bảng kỹ năng cứng cùng biểu đồ kỹ năng mềm. Các dòng dùng trong lời phân tích đã có đối chứng SQL. Chữ trong các ảnh ghép nhỏ khi in, nên kiểm tra ở kích thước in thực tế.

## Giới hạn cần nhóm xem xét

- Đối chiếu tệp tuyển sinh năm 2025 với phiên bản Git 6474ae5 của data/sample/admission_2025.csv cho 65 trong 936 dòng trùng nhau. Chưa rõ chiều sao chép, cần so với thông báo của các trường trước khi xác nhận nguồn gốc. SQL không truy vấn trực tiếp bảng mẫu. Chưa có căn cứ kết luận 65 dòng là giả hoặc mọi dòng đều đã xác thực. Năm 2025, 240 chỉ tiêu chênh giữa tổng và tám nhóm chung thuộc sức khỏe. Chỉ tiêu dùng chung 150 trên 12 dòng thuộc năm 2026.
- Tổng tỷ trọng ngành kinh tế 2025 trong kho là 99,59%. Chưa đối chiếu hết công bố gốc, không tự phân bổ phần thiếu. Giữ địa giới của dữ liệu nguồn. Không suy ra kỳ trả lương, số pháp nhân duy nhất xuyên nguồn hay độ bao phủ toàn thị trường. Số liệu năm 2025 dựa trên năm đăng, riêng mẫu tin này được thu thập cuối năm 2026.
- Bảng ml_training_gap là kết quả tính cơ cấu đã ánh xạ. Không phải dự báo lao động. Trong 138.518 liên kết kỹ năng có 334 liên kết lịch sử. Không quy toàn bộ cho một lần chạy NER. Các nhãn gần nghĩa và cách phân loại ngoại ngữ cần được kiểm tra nếu phân tích sâu hơn.
- Ngoài phạm vi sửa, mục 4.1 có chú thích Hình 4.1–4.4 nhưng không tìm thấy ảnh nhúng tương ứng tại các đoạn đó. Nhóm nên kiểm tra riêng. Không tự bổ sung hoặc đổi số các hình này.

## Kiểm tra tài liệu

- Microsoft Word mở được cả hai tệp ở chế độ chỉ đọc. Sau phân trang trên máy kiểm tra, bản gốc 160 trang, bản cập nhật 168 trang. Mục 4.2 ở trang vật lý 144–157, phần kết luận bắt đầu trang 158. Số trang có thể thay đổi theo máy, máy in và khi cập nhật trường.
- Đã xem bản kết xuất trang từ Word của vùng chỉnh sửa tới đầu phần kết luận. Không thấy trang trắng bất thường, tràn lề, méo ảnh hoặc chú thích sang trang khác. Hình đặt trong dòng, rộng khoảng 15,72 cm, giữ cùng chú thích. Dùng kiểu đoạn và thụt dòng của bản gốc, căn giữa hình và chú thích. Chú thích đánh số tĩnh như bản gốc, từ 4.5 đến 4.18, đủ câu dẫn và không còn Hình 4.x trong mục.
- Kiểm tra CRC gói DOCX, phân tích XML và quan hệ ảnh thành công. So khớp nguyên văn XML trước và sau vùng thay, 127 tiêu đề có chữ và hai đoạn Heading rỗng giữ nguyên kiểu, nội dung, thứ tự. Giữ đủ 65 bảng. Số đối tượng hình trong phần thân từ 50 lên 59, giữ nguyên 45 hình ngoài mục. Các tệp kiểu, đầu trang, chân trang, thiết lập, nội dung mục lục và các ngắt trang, ngắt phần gốc được bảo toàn.
- Khi mở bản sao trong Word, cập nhật trường bằng Ctrl+A rồi F9, chọn cập nhật toàn bộ mục lục nếu được hỏi. Kiểm tra lại danh mục hình, bảng và số trang trước khi xuất PDF. Chú thích tĩnh có thể không tự vào danh mục hình, cần đối chiếu thủ công với danh sách trên. Chưa ghi lại các trường tự động để giữ nguyên phần ngoài mục 4.2.

## SHA-256 trước và sau

Cả năm tệp có cùng giá trị trước và sau xử lý.

|Tệp đầu vào|SHA-256|
|---|---|
|NHÓM 3_TLCN_KTDL_XÂY DỰNG DATA LAKEHOUSE PHÂN TÍCH NGUỒN NHÂN LỰC VÀ THỊ TRƯỜNG LAO ĐỘNG TẠI VIỆT NAM.docx|`3d9b7729df8efe0ee464cc122b7f271830ae7fcbd996b65d2f1cd54c64613843`|
|dashboard.docx|`6598036021bb12404d1559d106292758502e1adb828e8e19560ec4a155d862ad`|
|Labor_Market_Dashboard_V7.1.zip|`98c84fb37e68d00866423788c3c4ee7c6ecb028eec98a113d5f3e9e725258305`|
|report_structure_review.md|`d417a46c1db7010ebb5336ae56050e3077b9d5a0418895ba4848109adbf37ec7`|
|dashboard_analysis_verified.md|`1d1b9498b978c883a7be5176d314cd177dc9347b3aa523b9e51e7bc25648f977`|
