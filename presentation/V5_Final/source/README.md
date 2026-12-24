# Tái tạo bản V5

Chạy từ thư mục gốc dự án trên Windows có PowerPoint và font Segoe UI. Giữ cấu trúc presentation/V5_Final/source và Bao_Cao_Do_An_Hoan_Thien.docx ở gốc dự án. Không cần Docker hoặc tài khoản Superset để dựng lại từ ảnh đã lưu.

## Thành phần

- build.py tạo các hình, chữ, sơ đồ, biểu đồ và ghi chú. Ảnh MinIO cùng DAG và log được đọc trực tiếp từ word/media của báo cáo. Nếu thay báo cáo, kiểm tra lại image15, image32, image35 và vùng cắt.
- slides.json chứa tiêu đề, thời lượng theo giây, nguồn ngắn và lời nói. Tổng thời lượng phải là 900 giây. Chỉnh số liệu hiển thị và hình trực tiếp trong các khối “Slide” của build.py, đồng bộ nội dung tương ứng trong JSON.
- superset72.png là ảnh chụp thật dùng cho slide 18. Script không tự đăng nhập, không chứa thông tin xác thực.
- render.ps1 mở bản V5 ở chế độ ẩn, xuất PDF và 25 ảnh Full HD, rồi gọi verify.py để tạo contact sheet, đối chiếu số trang, nội dung ghi chú và kích thước ảnh.
- Chạy lại sẽ cập nhật các tệp sinh tự động trong V5_Final. Sao lưu các chỉnh sửa tay của bản V5 trước khi chạy lại. Không ghi vào các phiên bản trước.

## Cách chạy trong PowerShell

```powershell
python -m venv "$env:TEMP\lakehouse-v5-build"
& "$env:TEMP\lakehouse-v5-build\Scripts\Activate.ps1"
python -m pip install -r .\presentation\V5_Final\source\requirements.txt
& .\presentation\V5_Final\source\render.ps1
```

Để chỉ dựng PPTX và Speaker_Notes.md, chạy python .\presentation\V5_Final\source\build.py. Muốn đổi thời lượng mục tiêu, cập nhật tổng giây trong build.py và tiêu đề kịch bản. Slide_Content_Sources.md, Design_System.md và Missing_Assets.md là ghi chú biên tập, cần cập nhật thủ công khi đổi dữ liệu.
