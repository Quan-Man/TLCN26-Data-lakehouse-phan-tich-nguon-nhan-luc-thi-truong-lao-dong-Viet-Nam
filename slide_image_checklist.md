# Ảnh thực tế cần bổ sung

Còn **một vị trí** được đánh dấu bằng viền cam.

| Trang | Tên slide | Ảnh cần chụp | Vị trí |
|---|---|---|---|
| 14 | Đối chiếu số tin giữa Silver và Gold | Câu SQL và bảng Results trên kết nối Trino trong Superset SQL Lab | Khung cam bên phải, tỷ lệ 3:2, rộng 15,29 cm và cao 10,19 cm |

## Cách chụp

1. Khi dịch vụ đang chạy, mở Superset tại `http://localhost:8088` theo cấu hình mặc định. Mở SQL Lab, chọn SQL Editor và kết nối Trino.
2. Chọn catalog `delta`, schema `jobs` nếu giao diện yêu cầu. Chạy truy vấn đọc sau.

```sql
SELECT count(DISTINCT job_id)
FROM delta.jobs.fact_job_posting
```

3. Để hiện cả câu lệnh và kết quả trong tab Results. Ẩn thanh bên và thông tin tài khoản, phóng to chữ trước khi chụp. Không thêm điều kiện `seen_in_silver` vì đang kiểm tra cả tin lịch sử.
4. Mốc tham chiếu trong Bảng 4.1 là 17.508 mã tin. Nếu kết quả khác, kiểm tra phiên bản Gold và thời điểm cập nhật. Giữ nguyên kết quả chụp, điều chỉnh lời trình bày theo bản đã xác nhận.
5. Trong PowerPoint chọn khung cam mang tên “Chèn ảnh kết quả Trino tại đây”. Xóa chữ trong khung, chọn Shape Format → Shape Fill → Picture và chọn ảnh tỷ lệ 3:2. Chọn Shape Outline → No Outline. Có thể chèn ảnh riêng với Crop → Fit nếu khác tỷ lệ.

## Minh chứng đã có

- Trang 01 dùng logo từ bìa báo cáo. Trang 06 và 09 dùng sơ đồ PowerPoint dựa trên cấu hình, mã tạo bảng và khóa nối trong ứng dụng.
- Trang 10–13 dùng Hình 4.1, 4.2, 4.4 và 4.3 của báo cáo.
- Trang 15 và 20 trình bày kết quả từ Bảng 3.26 và 3.36. Trang 16 dùng ảnh thật từ `presentation/V5_Final/source/superset72.png`.
- Trang 17–19 trình bày các so sánh chọn lọc bằng thanh ngang. Trang 21 dùng ảnh tra cứu nghề trong `dashboard.docx`.
