# Hình ảnh và giới hạn cần biết khi bảo vệ

## Đã có bằng chứng

- **Slide 11** dùng ảnh MinIO trong BC, Hình 3.2. Chỉ giữ cây thư mục Bronze. Không sử dụng tổng số tệp cũ làm số liệu hiện tại.
- **Slide 15** dùng đồ thị Airflow Silver và phần cuối nhật ký kiểm tra 8.976 quan sát, Hình 3.12 và 3.15. Ảnh log chứng minh tác vụ kiểm tra thống kê. Phần Gold được diễn giải từ mã, không gán ảnh Silver cho Gold.
- **Slide 18** dùng ảnh thật từ source/superset72.png. Gói Labor_Market_Dashboard_V7.2.zip được nhập vào Apache Superset 4.1.2 tạm, dùng cơ sở siêu dữ liệu riêng và kết nối Trino của dự án. Đã chụp màn hình không lọc, cắt riêng dải 01–04. Phiên tạm đã đóng. Đây không phải bằng chứng V7.2 đã được công bố trên Superset chính.
- Bìa lấy đủ họ tên, MSSV, trường, khoa và GVHD theo BC. BC gọi học phần là “Tiểu luận chuyên ngành”, nên bìa giữ tên đề tài và không gán loại học phần mới.

## Ảnh chưa có và cách bổ sung

| Vị trí | Nếu cần minh chứng trực quan bổ sung |
|---|---|
| 15 · cột phải, phần Docker | Chưa có ảnh Docker Desktop. Mở Containers → dự án vietnam-lakehouse. Chụp tên và trạng thái dịch vụ tại thời điểm demo. Dùng thay phần mô tả bên phải nếu muốn ưu tiên Docker. Con số 8 hiện dựa trên docker compose ps. |
| 15 · nửa trái, dưới ảnh DAG | Chưa có ảnh Spark UI độc lập. Nếu có một tác vụ đang chạy, chụp Spark UI → Jobs gồm tên ứng dụng và trạng thái, hoặc Airflow → 02_silver_transformation → check_economic_silver → Logs. Hiện đã có log thật của bước kiểm tra. |
| 23 · dải SQL | Không có ảnh giao diện Trino đã xác nhận. Đang hiển thị truy vấn chạy được và giá trị đối soát. Có thể thay bằng ảnh SQL Lab kết nối Trino, giữ câu SELECT, tên bảng và đúng một ô kết quả. |
| 17 · ví dụ lỗi NER | Chưa xác minh được một văn bản cụ thể có cả nhãn chuẩn và dự đoán sai được duyệt. Slide dùng tổng FP thật. Chỉ bổ sung ví dụ sau khi khớp ID văn bản và biên ký tự, đã ẩn thông tin liên hệ. |

## Chuẩn bị demo 55 giây

Mở trước bốn màn hình. MinIO → bronze/job_posting, Airflow → 02_silver_transformation → Graph của một lần có kết quả, Trino hoặc SQL Lab → câu truy vấn ở slide 23, Superset → KPI tổng tin không lọc. Không kích hoạt tác vụ ghi dữ liệu lúc bảo vệ. Kiểm tra tài khoản, thông tin cá nhân và chuỗi kết nối trước khi chiếu.

Lúc kiểm tra, danh sách Dashboard chính có V7 và V7.1. Không có UUID hay slug khớp V7.2. Nếu hệ thống chính vẫn như vậy, nói rõ phiên bản mở trực tiếp và dùng ảnh V7.2 đã chụp để đối chiếu, không gọi V7.1 là V7.2. Mã tái tạo slide dùng ảnh đã lưu, không nhập ZIP vào hệ thống. Thời lượng là kế hoạch trình bày, chưa đo trong buổi bảo vệ thực tế.

Không công bố độ chính xác trên tập kiểm thử NER độc lập, vận hành tự động xuyên suốt, năng lực chịu tải hay tính đại diện cho toàn quốc của tin trực tuyến. Giới hạn này được nêu để giữ kết luận trong phạm vi bằng chứng.
