# Hệ thống thiết kế · V5 Final

## Bố cục và thứ tự

Bộ 25 trang 16:9 có sáu phần. Mục lục và lý thuyết đi trước sơ đồ hệ thống. Phần kiểm chứng nằm giữa thiết kế và kết quả. Cuối bài là thao tác kiểm tra trực tiếp một KPI. Đây là cách tổ chức học thuật rút ra từ Presentation.pptx, bản mẫu 24 trang tích hợp phát hiện đạo văn với Moodle. Presentation1.pptx trình bày thực nghiệm phân đoạn ảnh, không dùng làm nguồn chuyên môn. Các bản V3 và V4 giúp đối chiếu phần kỹ thuật và mức độ chi tiết. Bản V5 có trình tự và lời thoại riêng.

- Khung soạn 1.280 × 720, lề trái phải 64, bước lưới 96. Nội dung từ hàng 155 tới 635. Chân trang có nguồn, mã chương và số trang nằm phía trên. Bìa và lời cảm ơn dùng hình chiếu khối phân tầng, nhóm người và cột dữ liệu được vẽ bằng vector. Hình là minh họa khái niệm thị trường lao động, không mang giá trị định lượng.
- Nền tối dùng cho bìa, Medallion, kiến trúc, chuỗi NER, Dashboard và demo. Nền sáng giúp so số liệu và nhãn trục. Các phần nối bằng câu chuyển, không phụ thuộc hoạt ảnh.
- Dùng Segoe UI và Segoe UI Bold có sẵn trên máy Windows, hỗ trợ tiếng Việt. Tiêu đề khoảng 30–33 pt, tiêu đề bìa 58 pt, số lớn 40–65 pt, nội dung phần lớn 16–22 pt, nguồn 12,75 pt. Hộp chữ tự giảm cỡ theo chiều rộng khi dựng. Cần render lại sau khi thay chữ.
- Navy #071426, xanh đậm #10243D, xanh dương #3478F6, cyan #22D3EE, teal #14B8A6, nền sáng #F5F7FA, trắng #FFFFFF và xám #64748B. Đường phân tách và chú thích nền tối dùng sắc nhạt hơn. Bronze, Silver và Gold trên slide 06 có màu riêng.
- Các khối kiến trúc là hình PowerPoint gốc. Trên slide 09, mũi tên chính theo chiều dữ liệu được phục vụ, chiều yêu cầu SQL ghi ở dưới. Trên slide 14, đường nối chỉ quan hệ khóa. Bảng số dùng các hộp chữ riêng. Slide 17, 20, 21 và 22 có biểu đồ kèm dữ liệu Excel nhúng. Biểu đồ dốc, thanh cơ cấu và so sánh dự báo dựng bằng hình chỉnh sửa được. Các ảnh chụp giữ tỉ lệ.
- Xếp hạng ngang giảm dần từ trên xuống. Đường xu hướng chỉ tiêu có trục giá trị rút gọn, ghi hai mốc tuyệt đối và tỷ lệ tăng. Biểu đồ dốc chỉ nối hai năm đã nêu. Biểu đồ dự báo phân biệt tháng gốc và tháng ước tính. Đơn vị số trên biểu đồ tự động có thể thay đổi dấu phân cách theo thiết lập vùng của PowerPoint.

## Tham khảo thị giác

Đã tham khảo [Apple Events](https://www.apple.com/apple-events/) về một hình chủ đạo, [Apple WWDC24](https://developer.apple.com/videos/play/wwdc2024/10160/) về nhịp giải thích mô hình, [Databricks Medallion](https://www.databricks.com/glossary/medallion-architecture) về cách chia tầng, [Linear](https://linear.app/now/how-we-redesigned-the-linear-ui) về phân cấp, [Vercel Geist](https://vercel.com/geist/introduction) về lưới và [Datawrapper](https://www.datawrapper.de/charts) về lựa chọn biểu đồ. Các tài liệu này đã được khảo sát khi phát triển các phiên bản trước. Không nhập hình ảnh hay nội dung chuyên môn của các mẫu vào slide.

## Tái tạo

Xem source/README.md. Các slide được xuất bằng PowerPoint trên Windows. Trước khi thuyết trình, dùng Slide_Contact_Sheet.png kiểm tra nhịp bài và mở PDF để tham chiếu nếu máy chiếu thay font.
