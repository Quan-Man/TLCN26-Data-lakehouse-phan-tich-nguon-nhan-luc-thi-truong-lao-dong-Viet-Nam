# Ngôn ngữ thiết kế V4

## Mẫu đã tham khảo trước khi dựng

Khảo sát các trang công khai, nội dung phiên trình bày, bản chép lời và ví dụ trực quan truy cập được. Không tải bộ slide gốc hay sao chép tài sản. Các lựa chọn về cỡ chữ, lưới và chuyển cảnh dưới đây là quyết định cho V4, không phải thông số của tác giả mẫu.

| Tham khảo | Điều chọn lọc và ứng dụng |
|---|---|
| [Apple Events](https://www.apple.com/apple-events/) | Một đối tượng chính và vùng thở rộng. Bìa dành nửa phải cho hình ba lớp lưu trữ, tên đề tài căn trái. |
| [Apple WWDC24 · Train your machine learning and AI models on Apple GPUs](https://developer.apple.com/videos/play/wwdc2024/10160/) | Nhịp giải thích kỹ thuật đi từ luồng xử lý đến ví dụ rồi phép đo. Cặp slide 09–10 tách trích xuất và đánh giá. |
| [Databricks · Medallion Architecture](https://www.databricks.com/glossary/medallion-architecture) | Phân cấp theo trạng thái dữ liệu. Lát cắt có chiều sâu biểu thị các tầng, sơ đồ phẳng biểu thị chiều truy vấn. Thành phần thực tế lấy từ dự án. |
| [Linear · How we redesigned the Linear UI](https://linear.app/now/how-we-redesigned-the-linear-ui) | Giảm chi tiết phụ, phân biệt tiêu đề và chú giải bằng độ đậm. Không đặt từng chỉ số trong khung. |
| [Vercel · Geist](https://vercel.com/geist/introduction) | Lưới nhất quán cho nhãn, đường kẻ, khoảng cách. Dùng nét mảnh để nhóm bảng và đường nối đậm hơn để biểu thị quan hệ. |
| [Stripe · Annual letter 2024](https://stripe.com/annual-updates/2024) | Đặt con số lớn cạnh diễn giải ngắn. Bố cục lệch trục cho phép đọc kết quả trước khi xem chi tiết. |
| [Datawrapper · Charts](https://www.datawrapper.de/charts) | Chọn dạng biểu đồ theo câu hỏi. Thanh ngang chung gốc cho so sánh, nhãn gần số và đơn vị nằm trên cùng vùng đọc. |

## Hệ thống trình chiếu

- Khung 16:9, hệ tọa độ thiết kế 1.280 × 720. Lề ngang 64, vùng sử dụng 1.152, chia 12 cột theo bước 96. Chừa khoảng thoáng quanh kết quả, chú thích nguồn ở đáy.
- Segoe UI và Segoe UI Bold có sẵn trên máy render, hỗ trợ dấu tiếng Việt. Tiêu đề khoảng 29–33 pt, nội dung chính 17–23 pt, số chính 40–72 pt. Nhãn nhỏ chỉ dùng cho nguồn và chú thích phụ.
- Nền mực #091C30 cho phần mở, chuyển chương và kết. Nền giấy #F7F9FC cho bảng, biểu đồ và ảnh thật. Chữ #10283F. Xanh lam #1559CE cho tin đăng, xanh lục #00765D cho đào tạo, cyan #63E2EF và bạc hà #71E4B8 trên nền tối. Nhãn luôn đi kèm màu.
- Dùng hình chiếu ba lớp có thể sửa trong PowerPoint để thể hiện quan hệ tầng. Không tô khối 3D lên số liệu. Chuyển bằng đổi nền và lặp lại cùng một đơn vị dữ liệu qua các trang, không cần hiệu ứng động. Bảng số và đường nối ưu tiên độ rõ trên máy chiếu.
- Hình thật giữ tỉ lệ. Chỉ dùng phần có thể đọc từ cuối phòng. Nội dung dài, tên tệp, câu hỏi phản biện và đối soát phiên bản nằm ngoài vùng chiếu.
