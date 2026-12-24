# Tổng kết chỉnh sửa phần Mở đầu

## Phạm vi và bố cục

Bản đối chiếu là `Bao_Cao_Hoan_Thien (1).docx`. Tệp Word mới chỉ chứa phần Mở đầu cùng danh mục nguồn dùng riêng cho phần này. Không thay đổi báo cáo gốc, chương 4, ảnh, mã nguồn hoặc dữ liệu.

Giữ năm đề mục đánh số của bản gốc, các tiểu mục 3.1–3.5, 4.1–4.2 và thứ tự phương pháp trước phạm vi. Bản gốc không có mục đánh số riêng về ý nghĩa hoặc bố cục. Giá trị phương pháp và ứng dụng được trình bày cuối mục 5. “Bố cục báo cáo” là đoạn dẫn không đánh số, dùng đúng tên bốn chương.

| Mục | Nội dung đã viết lại |
|---|---|
| 1. Tính cấp thiết của đề tài | Mở bằng biến động việc làm ở hai khu vực kinh tế. Liên hệ với đào tạo kỹ năng, khả năng khai thác tin đăng và khó khăn khi đối chiếu với chỉ tiêu. Giải thích ngắn gọn lựa chọn Lakehouse và hai cách khai thác. |
| 2. Mục tiêu đề tài | Giữ năm mục tiêu cụ thể theo thứ tự được đối chiếu trong kết luận. Bổ sung Streamlit vào mục tiêu khai thác dữ liệu. |
| 3. Phương pháp nghiên cứu | Tách xử lý bảng bằng Spark khỏi các bước Python và xử lý văn bản. Giải thích cách xác định đơn vị quan sát, kiểm tra khóa, tính tỷ trọng và đánh giá từng thực nghiệm. |
| 4. Đối tượng và phạm vi nghiên cứu | Tách thời gian thống kê, tuyển sinh, thu thập và đăng tin. Nêu phạm vi địa lý, mẫu 21 trường, hai cổng việc làm, bộ lọc nghề và giới hạn suy rộng. |
| 5. Kết quả dự kiến đạt được | Nhóm các đầu ra thành kho dữ liệu, giao diện và kết quả mô hình. Phân biệt kết quả đã có với việc mở rộng mẫu và kiểm tra nhãn về sau. |

## Đối chiếu với hệ thống

- Đối chiếu các chương 1–4, phần kết luận, Bảng 3.26, 3.35, 3.36 và 4.1. Chương 3 trình bày nhận diện kỹ năng, dự báo số tin và phân cụm. Chương 4 trình bày triển khai, đối chiếu chất lượng và Dashboard. Các nguồn học thuật hỗ trợ phương pháp, còn số liệu triển khai lấy từ báo cáo của nhóm.
- `docker-compose.yml`, `dags/02_silver_transformation.py`, `dags/03_gold_analytics.py` và `jobs/silver/` cho thấy có các quy trình thành phần, xử lý theo lô và nhiều công cụ. Không quy toàn bộ công việc xử lý cho Spark.
- `streamlit_app/app.py` và ảnh trong `dashboard.docx` xác nhận ba trang Trang chủ, Tra cứu nghề nghiệp và So sánh nghề nghiệp. Ứng dụng dùng Trino để đọc các bảng Gold trong `delta.jobs`. Truy vấn theo nghề nối `fact_job_posting`, `bridge_job_occupation` và `dim_occupation`, lọc `seen_in_silver=true` và `occupation_status='PROPOSED'`. Thống kê kỹ năng dùng `fact_job_skill` và `dim_skill`, đếm mã tin phân biệt.
- Streamlit khai thác kết quả trích xuất kỹ năng đã lưu. Mã ứng dụng không cho thấy chức năng gọi mô hình dự báo, hiển thị phân cụm, tư vấn cá nhân hoặc gợi ý việc làm. Dashboard Superset cung cấp phân tích tổng hợp từ cùng kho. Hai giao diện có thể khác số tin vì điều kiện lọc khác nhau.
- Đối chiếu `reports/dashboard_forecast_review.md` và kết quả lần chạy `bda67041274e41fcb9e2475ae058e516`. Dự báo được đánh giá hồi cứu. K-means dùng bốn nhóm đủ điều kiện trong năm 2025. Kết quả nhận diện kỹ năng dựa trên tập xác thực có nhãn tự động.

## Điểm nhóm cần kiểm tra khi ghép bản cuối

1. Toàn văn báo cáo chính hiện chưa có phần mô tả Streamlit. Phần Mở đầu đã ghi nhận ứng dụng theo mã và ảnh. Đoạn giới thiệu chương 4 chỉ nêu nội dung đang có trong chương. Nếu nhóm bổ sung minh chứng Streamlit về sau, hãy cập nhật cả đoạn này và mục tiêu thứ năm trong phần kết luận.
2. Báo cáo mô tả Dashboard tại thời điểm nghiệm thu. Gói Superset V7.2 có thêm cấu hình biểu đồ. Phần Mở đầu tránh cố định số biểu đồ và không khẳng định giao diện nghiệm thu đã tích hợp dự báo hoặc phân cụm.
3. Các mã DAG đích trong `dags/00_master_pipeline.py` chưa khớp bộ DAG thành phần. Kết luận cũng chưa xác nhận sử dụng MLflow để theo dõi thí nghiệm. Bản mới bỏ cam kết vận hành tự động toàn chuỗi và quản lý mô hình bằng MLflow.
4. Khi cập nhật dữ liệu, cần kiểm tra lại ngày đăng, phạm vi trường, phiên bản liên kết kỹ năng và điều kiện lọc tin. Không đồng nhất chỉ tiêu với số tốt nghiệp hay tin đăng với số chỗ làm. Lần biên tập này dựa trên hiện vật và kết quả đã lưu, không chạy lại mô hình hay dịch vụ.

## Nguồn và cách tích hợp

- Dùng lại [1], [2], [57], [59]. Bổ sung [60] của Cục Thống kê, [61] của World Bank và [62] của nhóm Bennett trong loạt bài nghiên cứu ILO. Đường dẫn và vị trí dẫn nguồn nằm trong `Mo_Dau_Tai_Lieu_Tham_Khao.md`. Không có nguồn chưa xác minh.
- Tạo bản sao của báo cáo chính. Bật dấu định dạng ¶ trong Word. Thay nội dung từ “PHẦN MỞ ĐẦU” đến hết mục 5 cũ, giữ nguyên ngắt phần, ngắt trang và tiêu đề “PHẦN NỘI DUNG” của bản chính. Chỉ sao chép đến hết đoạn giới thiệu chương 4 của tệp mới, chọn Keep Source Formatting. Không sao chép trang tài liệu tham khảo vào giữa báo cáo.
- Danh mục gốc kết thúc ở [59]. Chép riêng ba mục [60]–[62] vào cuối danh mục chính. Không thêm lại bốn mục đã có. Nếu nhóm đã dùng các số mới này ở bản khác, cấp ba mã còn trống và đồng thời thay các mã tương ứng trong mục 1.
- Bản mới giữ mã của danh mục chính nên số xuất hiện trong phần Mở đầu không tăng liên tục. Nếu khoa bắt buộc đánh số theo lần xuất hiện đầu tiên kiểu IEEE, cần lập bảng đổi mã cho toàn báo cáo và danh mục trong cùng một lần sau khi ghép. Không đánh lại số riêng phần Mở đầu.
- Cập nhật mục lục, kiểm tra lại ngắt trang và số trang đầu chương 1. Các số dẫn nguồn là văn bản thường như trong bản chính, cần kiểm tra thủ công khi đổi mã.

## Kiểm tra tệp

Dùng lại kiểu đề mục, thuộc tính đoạn, phông Times New Roman cỡ 13, thụt dòng, danh sách và cấu hình trang từ bản gốc. Word phân trang thành 7 trang nội dung và 1 trang tài liệu tham khảo riêng trên máy kiểm tra. Số trang có thể thay đổi khi ghép vào báo cáo.
