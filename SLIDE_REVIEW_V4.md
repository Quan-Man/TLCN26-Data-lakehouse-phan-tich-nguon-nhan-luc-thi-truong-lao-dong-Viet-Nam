# Đánh giá bản V3 và nghiệm thu V4

## Những gì thay đổi sau khi xem 25 ảnh render V3

| V3 | Nhận xét khi trình chiếu | Quyết định cho V4 |
|---|---|---|
| 01–04 | Hình xếp lớp dễ nhận ra nhưng kiểu chữ nghiêng giống viết tay khi render trên máy này làm giảm độ rõ của chữ số. | Giữ ý tưởng lớp dữ liệu bằng vector chỉnh sửa được. Dùng Segoe UI đứng, tên tiếng Việt có dấu, lược nhãn lặp. |
| 05–10 | Nhiều trang cùng cấu trúc ba cột. Đọc tên công nghệ chưa thấy luồng truy vấn, chưa thấy tác động của chuẩn hóa. | Slide 04 phân luồng, 05 dùng ảnh MinIO, 06 giải thích phép trừ và cộng lịch sử, 07 chuyển bảng ngang sang dọc, 08 kiểm tra chỉ tiêu chung. |
| 11–14 | Có F1 và số bảng nhưng khó kiểm tra cách chấm, đơn vị bản ghi, khóa và vị trí kiểm tra. | Slide 09–13 thêm phân số, nhánh Fact–Bridge–Dimension, ảnh DAG Silver, báo cáo kiểm tra chất lượng và đối chiếu Gold. |
| 15–23 | Nhiều đoạn mô tả thị trường nối tiếp nhau làm giảm thời gian giải thích hệ thống. Một số biểu đồ dùng dữ liệu cũ. | Slide 14–17 tập trung vào điều kiện tạo KPI, kết quả NER và đối chiếu hai nguồn. Bỏ phần xếp hạng địa phương, thu nhập, biến động ngành và chỉ tiêu qua năm. |
| 24–25 | Mốc 11–12/2026 bị ngắt dòng ngay trong năm trên ảnh V3. Phần kết còn để ngỏ câu hỏi và chưa cho thấy đối chứng dự báo. | Slide 18 công bố kết quả kiểm thử kém mốc đơn giản. Slide 19 nêu ba giới hạn có hướng xử lý. Slide 20 kết luận bằng đóng góp đã chứng minh. |

## Những câu hội đồng có thể hỏi

1. **Vì sao hàng mới tăng mà số tin không tăng tương ứng?** Xem slide 05–06. Phân biệt tệp, quan sát, tin hợp nhất và lịch sử Gold. Không tuyên bố tất cả tác vụ đều chỉ đọc dữ liệu gia tăng.
2. **Vì sao F1 chỉ 68,56% mà độ phủ tới 98,26%?** F1 kiểm tra khớp nhãn trên văn bản xác thực. Độ phủ đếm tin có ít nhất một liên kết. Không dùng tỷ lệ thứ hai để bảo đảm chất lượng mô hình.
3. **Con số nào đã đổi so với báo cáo?** Dùng bảng chênh lệch trong SLIDE_SOURCE_MAP_V4.md. Nêu rõ số hiện tại từ Trino và số lịch sử trong BC. Không gán nguyên nhân khi chưa so từng phiên bản.
4. **Có thể kết luận thiếu người trong ngành kỹ thuật?** Không. Tám nhóm chung, một nguồn tin năm 2025, chỉ tiêu dự kiến và quy tắc ánh xạ tiêu đề đều giới hạn phép so sánh.
5. **Có thể chạy theo lịch toàn chuỗi?** Mã DAG tổng còn lệch với DAG thành phần. Ảnh Silver và báo cáo DQ không đủ để chứng minh lịch toàn chuỗi.

## Kiểm tra bản giao

- Đã render bằng Microsoft PowerPoint trên Windows, mở và kiểm tra trực quan 20 trang ở hai lượt. Lượt đầu nhãn biểu đồ 17 tối trên nền tối, chữ trên lớp Silver và Bronze quá sát lớp phía trên, ảnh MinIO nhỏ. Đã sửa các điểm này, ẩn trục thừa của hai biểu đồ và điều chỉnh tiêu đề trước khi xuất lại toàn bộ.
- Lượt cuối dùng PNG 1.920 × 1.080. Khi xem ảnh render không thấy tràn khung, chữ chồng nhau hoặc mất dấu tiếng Việt. Phần chữ phụ nhỏ trong hai ảnh hệ thống chỉ dùng để định vị, ghi chú bên cạnh diễn giải nội dung chính. Chưa thử trên máy chiếu của phòng bảo vệ.
- Văn bản, khối, đường nối và các ô số sửa được trực tiếp. Hai biểu đồ ở 15 và 17 là biểu đồ PowerPoint với dữ liệu nhúng. Bảng so sánh dựng từ hộp văn bản và đường kẻ. Hai ảnh giao diện ở 05 và 12 là ảnh raster. Không có ảnh Superset V7.2 được xác nhận đúng phiên bản, nên dùng kết quả truy vấn và biểu đồ dựng lại.
- Thời lượng dự kiến 910 giây với khoảng 1.920 tiếng tính theo khoảng trắng, kể cả nhịp dừng. Đây là phân bổ để tập nói, chưa đo bằng buổi diễn tập của nhóm. Khi cần rút 10 giây, lược bớt phần ví dụ ở 02 và 07.
- Không chạy lại huấn luyện NER, không chạy DAG ghi dữ liệu. Điểm NER theo BC và tính lại từ TP, FP, FN. MAE lấy từ kết quả kiểm thử đã lưu. Thiết kế được tham khảo qua trang công khai, không dùng tài sản ngoài dự án.
