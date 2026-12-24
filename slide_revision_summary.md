# Tổng kết chỉnh sửa slide bảo vệ

Bản mới gồm 23 trang, 6 phần và ghi chú thuyết trình cho từng trang. Bản đối chiếu là `presentation/V5_Final/Data_Lakehouse_Bao_Ve_V5_Final_25Slides_Hieu_Dinh.pptx`. Dùng báo cáo đầy đủ `Bao_Cao_Hoan_Thien (1).docx` ngày 23/12/2026, ảnh trong `dashboard.docx`, cấu hình và dữ liệu cục bộ. Giữ nguyên tài liệu gốc.

## Cách tổ chức

- `Presentation.pptx` mở bằng tính cấp thiết và mục tiêu, dùng sơ đồ để giới thiệu hệ thống rồi dành nhiều trang cho các bước tích hợp có ảnh minh họa. Bản mới tách phần giải thích kiến trúc khỏi phần minh chứng triển khai.
- `Presentation1.pptx` đi từ bài toán qua phương pháp, môi trường, dữ liệu, tiền xử lý rồi mới đánh giá. Bản mới giữ thứ tự đó, chọn một kết quả chính cho mỗi phép so sánh và để chi tiết kỹ thuật trong ghi chú. Không lấy nội dung chuyên môn từ hai bài mẫu.

| Trang mới | Trang V5 | Thay đổi |
|---|---|---|
| 01–02 | 01–02 | Đặt logo FIT HCMUTE lấy từ bìa báo cáo trên dải trắng, giữ nguyên màu và tỷ lệ. Cân đối tên đề tài, giảng viên và nhóm. Cập nhật ba cụm từ và mục lục. |
| 03–04 | 03, 04, 10 | Gộp bài toán với mục tiêu, đưa ba nguồn lên đầu. Phân biệt năm thu thập và ngày đăng. |
| — | 05 | Xóa trang lý do lựa chọn Data Lakehouse và phần so sánh ba kiến trúc. |
| 05–06 | 06, 07, 09 | Giải thích Bronze, Silver, Gold cho cả ba nguồn. Gắn công nghệ với nhiệm vụ và tách hai nhánh khai thác qua Trino. |
| 07–09 | 08, 12–14 | Chuyển lương thành ví dụ tại Silver. Gộp nhận diện và chuẩn hóa kỹ năng. Minh họa quan hệ giữa tin và kỹ năng bằng các khóa thực tế. |
| 10–13 | 11, 15 | Tách ảnh triển khai Docker Compose, MinIO, Airflow và nhật ký Spark. Sơ đồ Gold chia thành hai hàng liên tiếp để dễ đọc. |
| 14–15 | 16–17, 23 | Đưa SQL vào phần kiểm tra dữ liệu. Giữ kết quả NER theo tiêu chí khớp chính xác vị trí và loại trên tập xác thực. |
| 16–18 | 18–21 | Bỏ trang bốn KPI. Dùng ảnh Superset V7.2 về việc làm, chọn ba địa phương và ba kỹ năng đứng đầu. |
| 19–20 | 22 | Tách so sánh tỷ trọng ngành năm 2025 khỏi kiểm thử dự báo trước một tháng. Nêu rõ giới hạn của từng kết quả. |
| 21 | 23 | Minh họa tra cứu AI Engineer, so sánh với Account Manager. Ghi chú có trình tự demo từ Superset sang Streamlit. |
| 22–23 | 24–25 | Tóm tắt kết quả, giới hạn, hướng phát triển và kết thúc với phần hỏi đáp. |

## Thiết kế và số liệu

Giữ nền xanh đậm xen kẽ nền sáng, chữ Segoe UI, màu xanh lam và ngọc, cùng minh họa nhiều lớp của V5. Sơ đồ và các thanh so sánh được tạo bằng hình khối và chữ chỉnh sửa được trong PowerPoint. Ảnh thật được cắt bằng thuộc tính Crop của PowerPoint để có thể mở rộng lại. Ghi chú trình bày lưu trong Notes.

Bỏ cụm KPI tổng tin, doanh nghiệp, trung vị lương và số trường trên Dashboard. Lược bỏ bảng lương từng địa phương, số bản ghi qua từng bước loại trùng, thống kê liên kết theo loại kỹ năng, số liệu từng epoch, tốc độ tăng chỉ tiêu và các kỳ dự báo dài hơn. Giữ số liệu cần để giải thích kết quả. MAE dùng đúng số chữ số của Bảng 3.36, đối chiếu với `data/ml_results/bda67041274e41fcb9e2475ae058e516/ml_forecast_metrics.csv`.

## Điểm cần nhóm kiểm tra trước buổi bảo vệ

1. **Logo**. Bìa báo cáo chỉ có biểu trưng FIT HCMUTE. Trang 01 dùng chính ảnh này. Nếu quy định yêu cầu thêm huy hiệu riêng cấp trường, cần xác nhận bản nhận diện được duyệt.
2. **Ảnh thực thi**. Trang 10 phản ánh thời điểm chụp Hình 4.1. Streamlit có trong Compose hiện tại nhưng chưa xuất hiện trong ảnh này. Trang 12 chỉ xác nhận lần chạy DAG Gold. Các mã đích trong `dags/00_master_pipeline.py` chưa khớp bộ DAG hiện có. Cần kiểm thử lại trước khi khẳng định tự động hóa toàn chuỗi.
3. **Trino**. Trang 14 còn một khung cam. Cổng cục bộ 8085 từ chối kết nối khi kiểm tra. Số Gold dựa vào Bảng 4.1 và tài liệu đối soát V5. Silver có 17.430 tin hiện hành, Gold có thêm 78 tin lịch sử. Kiểm tra cùng phiên bản và điều kiện lọc khi demo.
4. **Địa phương**. Ảnh Hình 4.9 ghi Hà Nội 4.428, Bình Dương 654. Phần thuyết minh và biểu đồ V5 thống nhất 4.416 và 664. Trang 17 dùng hai giá trị sau. Kiểm tra biểu đồ 14 của V7.2 trước khi trình chiếu trực tiếp.
5. **Kỹ năng**. Ảnh và lời báo cáo cũ ghi 5.362 tin giao tiếp. Đếm cặp mã tin và tên kỹ năng phân biệt trong `data/silver/jobs/snapshots/20261222T172141_446e4967a144_gold_ee3fb5c2/job_skills.parquet` cho kết quả giao tiếp 7.426, Excel 4.072, tiếng Anh 3.668, khớp V5. Trang 18 dùng bản này. Cần đồng bộ phiên bản khi đối chiếu với báo cáo.
6. **Demo**. Mẫu AI Engineer trong ảnh 19–20 của dashboard.docx có 7 tin. Kết quả có thể thay đổi khi nạp lại dữ liệu. Phân tích thị trường trên Superset và tra cứu nghề trên Streamlit dùng các điều kiện lọc riêng.

## Kiểm tra trình chiếu

Đã xuất 23 trang bằng Microsoft PowerPoint ở 1600 × 900, xem các ảnh, chỉnh vùng cắt DAG, nhật ký Spark và ảnh Streamlit. Kiểm tra số trang, ghi chú, giới hạn khung và vùng chữ. Chưa chạy lại các dịch vụ hay huấn luyện lại mô hình.
