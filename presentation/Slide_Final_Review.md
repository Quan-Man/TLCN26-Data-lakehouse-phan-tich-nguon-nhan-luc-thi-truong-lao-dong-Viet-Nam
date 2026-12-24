# Rà soát cuối bộ slide bảo vệ Data Lakehouse

**Ngày kiểm tra 23/12/2026 · 23 slide · 6 phần**

**Kết luận sau khi đối chiếu lại mục 4.2:** Giữ nguyên số liệu và hình minh họa trên các slide 16–19. Ba số của slide 18 khớp trực tiếp với Hình 4.16 và biểu đồ 20. Cả bốn ghi chú diễn giả còn dẫn phiên bản cũ. Vấn đề nghiêm trọng duy nhất còn lại là tên trường trên bìa. Ba MAE trên slide 20 đúng.

## Phạm vi và căn cứ

- [PowerPoint 23 slide](../Data_Lakehouse_Bao_Ve_Final_Refined.pptx) là tệp duy nhất đúng tên trong dự án, nằm tại thư mục gốc. Không dùng bộ 25 slide trong `presentation/V5_Final`. Đã xuất đủ 23 trang bằng Microsoft PowerPoint ở 1.600 × 900 px vào thư mục tạm, xem từng trang và đọc riêng ghi chú diễn giả.
- [Báo cáo chính](./Bao_Cao_Hoan_Thien%20%281%29.docx) là căn cứ cho các phần ngoài mục 4.2 của chương 4.
- [Mục 4.2 mới nhất](../Bao_Cao_muc_4_2_Viet_Lai_Theo_Mau_KLTN.docx) là căn cứ cho kết quả phân tích và demo. Theo metadata Word ngày 23/12/2026, bản này được lưu lúc 18:31:46 giờ Việt Nam, sau bản `Bao_Cao_Muc_4_2_Ket_Qua_Phan_Tich.docx` lúc 18:24:52. Đã đọc lời bình, chú thích và ảnh nhúng của bản mới. Mục 4.2 chưa cập nhật trong báo cáo chính không dùng để chấm các slide này.
- [Bản xuất Superset cuối](../dashboard_export_20261223T145830.zip) có 26 biểu đồ. Đã đọc cấu hình biểu đồ, SQL dataset và đối chiếu metadata dashboard Final ID 32. Giá trị lấy từ Trino theo điều kiện tương ứng khi chưa áp thêm bộ lọc tương tác. ZIP chứa cấu hình, không đóng băng kết quả truy vấn. Các tên nội bộ như `v7_jobs` và `v71_skill_pairs` vẫn có trong chính bản xuất này.
- Đường dẫn mã nguồn và dữ liệu bên dưới tính từ thư mục gốc. Phần kiểm tra giao diện dựa trên bản render, mã Streamlit và dữ liệu truy vấn. Chưa thao tác demo trực tiếp trên trình duyệt hoặc thử máy chiếu tại phòng bảo vệ.

## Rà soát từng slide

Mức độ áp dụng cho vấn đề lớn nhất của từng trang, kể cả ghi chú. Riêng slide 16–19, các đề xuất về lời bình nhằm làm rõ phạm vi diễn giải. Không có số liệu nào cần thay.

| Số slide | Nội dung kiểm tra | Đối chiếu báo cáo | Vấn đề phát hiện | Đề xuất chỉnh sửa | Mức độ |
|---:|---|---|---|---|---|
| 01 | Bìa, nhận diện trường, tên đề tài và nhóm | Hai trang bìa. Đề tài, ThS. Trần Trọng Bình, Trần Thảo Tiến 23133076, Nguyễn Thị Ngọc Trinh 23133079, Quan Gia Mẫn 23133042 đều khớp. | Ảnh đầu trang ghi “Trường Đại học Sư phạm Kỹ thuật TP. Hồ Chí Minh”. Báo cáo ghi “Trường Đại học Công nghệ Kỹ thuật TP. Hồ Chí Minh”. Logo FIT rõ nhưng thiếu tên đầy đủ của khoa. Báo cáo ghi “Tiểu luận chuyên ngành”. | Xác nhận mẫu nhận diện được khoa duyệt. Thay riêng dải đầu trang cho thống nhất, ghi “Khoa Công nghệ Thông tin”. Không đổi tên đề tài hay thông tin nhóm. | Nghiêm trọng |
| 02 | Nội dung trình bày | Mở đầu, cấu trúc chương 1–4 và kết luận | Sáu phần khớp nhãn các trang sau. Bố cục hai cột rõ. | Giữ nguyên. | Đạt |
| 03 | Bài toán và mục tiêu | Mở đầu, mục tiêu nghiên cứu và mục 4.1–4.2 | “Kỹ năng doanh nghiệp đề cập” thiếu từ nối. “Chỉ tiêu tuyển sinh” ở vế đầu chuyển thành “cơ cấu tuyển sinh” ở vế sau, dễ hiểu là số nhập học. | “Phân tích biến động việc làm, các kỹ năng được đề cập trong tin tuyển dụng và cơ cấu chỉ tiêu tuyển sinh theo nhóm ngành.” | Cần chỉnh sửa |
| 04 | Nguồn và phạm vi | Mở đầu §4.2, chương 2 §2.1.1–2.1.3, §3.1 | Đúng kỳ 2015–2025, 2019–2026 và hai nguồn thu thập năm 2026. Ghi chú phân biệt năm đăng với năm thu thập. Trino có ngày đăng từ 04/2018 đến 12/2026. | Giữ nguyên. | Đạt |
| 05 | Cơ sở Medallion, MinIO và Delta | §1.3, §2.4.2–2.4.4, §4.1.2 | Vai trò ba tầng đúng. Ghi chú phân biệt Parquet của tin tuyển dụng với bảng Delta. Mũi tên và màu nền rõ. | Giữ nguyên. | Đạt |
| 06 | Kiến trúc tổng thể | §2.2–2.4, `docker-compose.yml`, `streamlit_app/app.py:69–85` | Sơ đồ rút gọn thể hiện đúng điều phối, lưu trữ, truy vấn và hai ứng dụng. Ghi chú giải thích Hive Metastore và PostgreSQL. | Giữ nguyên. | Đạt |
| 07 | Làm sạch ba miền | §3.4.1.1–3.4.1.3, `jobs/silver/clean_economic.py`, `clean_admissions.py`, `clean_jobs.py:200` | Nội dung đúng, kể cả lương thỏa thuận. Ghi chú dẫn §3.3 là phần chuẩn hóa nghề nghiệp. | Chỉ sửa nguồn ghi chú thành §3.4.1. | Nhỏ |
| 08 | NER, chuẩn hóa, chống đếm trùng | §3.2.2, §3.2.4–3.2.5, `jobs/nlp/train_ner.py:9`, `jobs/silver/clean_jobs.py:708,1383` | Tên mô hình thiếu “Large”. Ghi chú trỏ tới `normalize_skill.py` chủ yếu kiểm tra tệp ánh xạ. “So sánh các tên cùng loại” chưa nêu tiêu chí. | “XLM-RoBERTa Large nhận diện cụm từ chỉ kỹ năng.” “Sentence-BERT so sánh độ tương đồng ngữ nghĩa trong cùng loại kỹ năng.” Dẫn hàm `normalize_skills_sbert`. Giữ ví dụ Excel. | Cần chỉnh sửa |
| 09 | Fact, Dimension và khóa nối | §2.5.3, §3.4.2, `jobs/gold/build_fact_job_skill.py`, `streamlit_app/app.py:80–85` | Đúng mức chi tiết của ba bảng và hai khóa nối. Đếm mã tin phân biệt phù hợp sau phép nối một–nhiều. | Giữ nguyên. | Đạt |
| 10 | Các dịch vụ Docker Compose | Hình 4.1, §4.1.1–4.1.2, `docker-compose.yml` | Ảnh chụp bảy dịch vụ ở một lần kiểm tra. Ghi chú đã giải thích Streamlit là dịch vụ riêng, Spark chạy trong tác vụ. Không tuyên bố toàn chuỗi đang chạy tự động. | Giữ nguyên. | Đạt |
| 11 | Tổ chức Gold trên MinIO | Hình 4.2, §4.1.2 | Ảnh đúng bucket và các thư mục. Tên thư mục rất nhỏ khi thu về kích thước trình chiếu, phần giao diện trống chiếm nhiều chỗ. | Cắt bớt vùng trống bên phải, phóng phần tên bucket và năm thư mục trong khung hiện tại. | Nhỏ |
| 12 | Đồ thị Gold trên Airflow | Hình 4.4, `dags/03_gold_analytics.py:37–111` | Bảy tác vụ đúng thứ tự. Hai dải ảnh tách rời có thể khiến người xem hiểu là hai nhánh song song. | Đánh dấu tiếp nối từ `check_education_gold` đến `build_economy_gold` bằng mũi tên hoặc số thứ tự. | Nhỏ |
| 13 | Nhật ký nạp lịch tuyển sinh | Hình 4.3, `dags/01_bronze_ingestion.py:48–54`, `jobs/bronze/load_admissions.py:292–333` | Ảnh ghi đúng tác vụ, 168 dòng và trường dữ liệu. Nhật ký in lược đồ, chưa thể hiện kiểm định giá trị từng trường. | Đổi câu sau thành “Nhật ký hiển thị lược đồ gồm mã trường, năm tuyển sinh và thời điểm nạp.” Khi phóng ảnh, ưu tiên phần thông báo và lược đồ. | Cần chỉnh sửa |
| 14 | Số tin Silver và Gold, SQL Trino | Bảng 4.1, Kết quả đạt được, ý thứ tư. `jobs/gold/build_jobs_gold.py:347–361` | SQL gõ lại và ảnh đều trả tổng Gold 17.508. Chữ số chỉ xuất hiện rất nhỏ trong ảnh. Truy vấn hiện tại không tách hai nhóm. Ghi chú dẫn tài liệu V5. | Viết rõ “Gold lưu 17.508 mã tin, gồm 17.430 mã có trong Silver hiện tại và 78 mã lịch sử.” Phóng vùng kết quả, dẫn mã nguồn thay V5. Dùng truy vấn đối soát ở dưới khi cần. | Cần chỉnh sửa |
| 15 | Đánh giá NER | §3.2.2.6, §3.2.3.1 và Kết quả đạt được, ý thứ năm | Ba tỷ lệ và các thanh đúng. Ghi chú dẫn Bảng 3.26 nhưng bảng trong bản chính ghi “Bảng 3.x”. Số tổng hợp chưa tách nguyên nhân sai biên và sai loại. | Ghi “Đối sánh chính xác trên 84 văn bản xác thực”. Nhận xét “Mô hình tìm được 80,48% thực thể tham chiếu. Trong các dự đoán, 59,71% khớp cả vị trí và loại kỹ năng.” Dẫn §3.2.3.1. | Cần chỉnh sửa |
| 16 | Xu hướng lao động và việc làm | §4.2.1a, Hình 4.6 bên trái, `ds_economy_labour_employment` | Số liệu đúng. Ghi chú gán số 05 cho biểu đồ không đánh số. “Thị trường lao động phục hồi liên tục” rộng hơn hai chỉ tiêu đo được. | Bỏ số 05 và V7.2. Đề xuất “Lực lượng lao động và số người có việc làm cùng tăng trong giai đoạn 2022–2025. Số người có việc làm năm 2025 vẫn thấp hơn năm 2019.” | Cần chỉnh sửa |
| 17 | Ba địa phương có nhiều tin nhất | §4.2.1b, Hình 4.9 bên trái, biểu đồ 10, `v7_jobs` | Thứ hạng và số tin đúng. Ghi chú còn V7.2, số 14 và V5. Biểu đồ 14 hiện là chỉ tiêu tuyển sinh. | Giữ nguyên trang chiếu. Sửa nguồn ghi chú theo bảng dưới. | Nhỏ |
| 18 | Ba kỹ năng được đề cập nhiều nhất | §4.2.1e, Hình 4.16 bên phải, biểu đồ 20, `v71_skill_pairs`. Hình 4.17 bổ trợ theo loại kỹ năng. | Đúng cả ba số và thứ tự. Ghi chú còn V5, Silver, V7.2 số 28 và câu so với ảnh cũ. | Giữ nguyên 7.426, 4.072 và 3.668. Thay nguồn ghi chú bằng Hình 4.16 và biểu đồ 20. Khi nói, phân biệt tần suất đề cập với yêu cầu bắt buộc. | Nhỏ |
| 19 | Cơ cấu tuyển dụng và đào tạo năm 2025 | §4.2.1d, Hình 4.14, biểu đồ 18, `v7_gap` | Tỷ trọng đúng. Ghi chú còn Hình 4.15 và V7.2 số 23. Câu cuối “Cung cấp góc nhìn…” thiếu chủ ngữ và chưa giải thích giới hạn so sánh. | Sửa nguồn. Đề xuất “Hai tỷ trọng được tính trên tổng riêng của tám nhóm ngành chung. Chênh lệch này chưa cho biết mức thiếu hụt nhân lực.” | Cần chỉnh sửa |
| 20 | Dự báo trước một tháng | §3.5.1–3.5.2, §3.5.4, Bảng 3.36, `jobs/machine_learning/forecast.py:46–65,97–155` | Ba MAE đúng. Phân biệt đúng lựa chọn trên tập xác thực và kết quả kiểm thử. Tiêu đề “Thử nghiệm” đúng mức triển khai. | Giữ nguyên. | Đạt |
| 21 | Demo Streamlit | `streamlit_app/app.py:69–85,108,163–202`, đối chiếu Trino. §4.2.2b, Hình 4.21–4.22 và §4.2.2c của bản mới. | Ảnh đúng màn hình chọn AI Engineer. Python xuất hiện ở 7/7 tin. Giao diện có so sánh với Account Manager. Ảnh minh họa bước chọn nghề, kết quả nằm trong phần demo. | Giữ nguyên. | Đạt |
| 22 | Kết quả, hạn chế, hướng phát triển | Phần kết luận, Hạn chế và Hướng phát triển, `dags/00_master_pipeline.py`, `dags/05_machine_learning.py` | Đúng phạm vi. “Phạm vi và mức độ bao phủ của dữ liệu còn giới hạn” lặp nghĩa. “Phân tích chuyên sâu” chung chung. Viết hoa Dashboard giữa câu và dấu cuối câu chưa thống nhất. | “Độ phủ dữ liệu chưa đồng đều giữa các nguồn và các kỳ. Cần kiểm chứng độ chính xác của mô hình và khả năng vận hành tự động toàn chuỗi.” Hướng phát triển “Mở rộng nguồn thu thập, đánh giá NER bằng mẫu gán nhãn thủ công và kiểm tra quy trình tự động từ đầu đến cuối.” | Cần chỉnh sửa |
| 23 | Kết thúc | Bìa báo cáo, danh sách thành viên | Tên đúng, trang chiếu rõ. Ghi chú còn dòng “Nguồn đối chiếu •” bỏ trống. | Xóa riêng dòng trống trong ghi chú. | Nhỏ |

## Bằng chứng kỹ thuật và số liệu

### Slide 14 — Vì sao Gold nhiều hơn Silver?

[Snapshot Silver](../data/silver/jobs/latest.json) ghi 17.430 tin. Trong [build_jobs_gold.py](../jobs/gold/build_jobs_gold.py#L347), các mã từ Silver nhận cờ `TRUE`. Khi đã có bảng Gold cũ, phép `left_anti` theo `job_id` lấy các mã cũ không xuất hiện trong lần chụp Silver này. Chương trình gán `FALSE` rồi ghép lại bằng `unionByName`. “Hiện hành” ở đây chỉ việc có mặt trong snapshot, không xác định tin còn hạn tuyển. Chưa có căn cứ quy toàn bộ 78 mã cho một nguyên nhân như hết hạn hay trùng lặp.

SQL và ảnh SQL Lab trên slide cùng dùng `COUNT(DISTINCT job_id) AS total_job_postings` trên `delta.jobs.fact_job_posting`, không lọc. Ảnh hiển thị 17508. Có thể kiểm tra thêm bằng truy vấn sau, không cần thay khối SQL hiện tại nếu chỉ dùng nó để chứng minh tổng.

```sql
SELECT seen_in_silver, COUNT(*) AS row_count,
       COUNT(DISTINCT job_id) AS distinct_jobs
FROM delta.jobs.fact_job_posting
GROUP BY seen_in_silver;
```

| Cờ | Số dòng trên Trino | Mã phân biệt |
|---|---:|---:|
| TRUE | 17.430 | 17.430 |
| FALSE | 78 | 78 |

Tổng 17.508 khớp Bảng 4.1. Con số 2.166 trong kết luận báo cáo mô tả bước hợp nhất 19.596 quan sát xuống 17.430 tin Silver, khác phép giữ lịch sử tại Gold.

### Slide 8 và 15 — XLM-RoBERTa Large

- [Mã huấn luyện và đánh giá](../jobs/nlp/train_ner.py#L54) đối chiếu bộ ba `(start, end, label)` theo từng văn bản, cộng TP, FP, FN của hai loại kỹ năng rồi tính các tỷ lệ tổng thể. [Manifest](../data/nlp/models_ai_trial/round_000500/training_manifest.json) ghi mô hình gốc `FacebookAI/xlm-roberta-large`, 500 tài liệu huấn luyện, 84 văn bản xác thực và 825 thực thể tham chiếu.
- Trường `validation_exact_span` ghi 664 đúng, 448 dự đoán không khớp và 161 thực thể bị bỏ sót. Precision = 664 / 1.112 = **59,71%**, Recall = 664 / 825 = **80,48%**, F1 = 1.328 / 1.937 = **68,56%**. Đây là độ khớp với nhãn tham chiếu tạo tự động. Không diễn giải thành tỷ lệ chính xác trên mọi tin, hoặc kết quả kiểm thử độc lập bằng nhãn chuyên gia.
- [Mã suy luận](../jobs/nlp/ner.py), [xử lý Silver](../jobs/silver/clean_jobs.py#L1383) và [DAG 02](../dags/02_silver_transformation.py#L32) liên kết checkpoint với cache đã chuẩn hóa. SHA-256 trọng số `model.safetensors` khớp `source_ner_metadata.model_sha256` trong `data/kaggle/output/skill_normalized_cache.sqlite`. Kết quả sau chuẩn hóa đi vào Gold, Superset và Streamlit. Chưa tái huấn luyện NER từ bộ nhãn gốc.

### Slide 16–19 — Đối chiếu mục 4.2 mới với dashboard cuối

**Giữ nguyên số liệu cả bốn trang.** Hình 4.6 và 4.16 hiển thị trực tiếp các giá trị. Hình 4.9 làm tròn hai nhãn lớn, còn Hình 4.14 biểu diễn tỷ trọng bằng chiều dài thanh. Số chính xác ở hai trang này lấy từ dữ liệu đã đối soát trên Trino theo SQL của bản xuất cuối.

| Slide | Hình trong bản 4.2 mới | Biểu đồ trong `dashboard_export_20261223T145830` | Kết quả kiểm chứng |
|---|---|---|---|
| 16 | 4.6 · Quy mô và cơ cấu lao động giai đoạn 2015–2025, bên trái (`image2.png`) | Lực lượng lao động và lao động có việc làm | Cùng đơn vị triệu người. Lực lượng lao động / số người có việc làm năm 2019 là 55,77 / 54,66, năm 2021 là 50,56 / 49,07 và năm 2025 là 53,56 / 52,47. Cả hai cùng tăng qua từng năm từ 2022 đến 2025. SQL lọc địa phương `LOC_VN63_%`, ngành và nghề `ALL`. |
| 17 | 4.9 · Phân bố tin theo địa phương và cơ cấu yêu cầu về trình độ học vấn, bên trái (`image5.png`) | 10 · 10 địa phương có nhiều tin nhất | Ảnh ghi 6k, 4.42k và 664. Đếm mã tin phân biệt theo địa phương chính, toàn kỳ, loại “Không xác định” khi xếp hạng. TP.HCM 5.996, Hà Nội 4.416, Bình Dương 664. Hai thành phố chiếm 10.412 / 17.508 = 59,47% toàn mẫu, gồm tin thiếu địa phương trong mẫu số. |
| 18 | 4.16 · Cơ cấu liên kết tin và kỹ năng cùng các kỹ năng được nhiều tin đề cập, bên phải (`image12.png`) | 20 · 10 kỹ năng được nhiều tin đề cập nhất | Ảnh ghi 7,426 / 4,072 / 3,668 theo định dạng Superset. Giao tiếp 7.426, Excel 4.072, tiếng Anh 3.668 tin. Đếm `COUNT(DISTINCT job_id)` theo tên chuẩn trên Gold, chỉ tin có trong Silver và kỹ năng hiện hành, mã và tên hợp lệ, không giới hạn năm. |
| 19 | 4.14 · Cơ cấu tin tuyển dụng và chỉ tiêu đào tạo theo nhóm ngành năm 2025 (`image10.png`) | 18 · Tỷ trọng tin tuyển dụng và chỉ tiêu đào tạo theo nhóm ngành (%) | Nhóm kỹ thuật và công nghệ chiếm 442 / 785 tin = 56,31% và 31.714 / 92.925 chỉ tiêu = 34,13%. Dataset lấy lần chạy `gap` hoàn tất mới nhất. Hai thanh phù hợp với các tỷ trọng này. Hình 4.15 mới nói về doanh nghiệp và tin đăng theo địa phương. |

**Cách đọc hình kỹ năng.** Biểu đồ 19 ở nửa trái Hình 4.16 đếm liên kết, gồm 72,20% kỹ năng cứng và 27,80% kỹ năng mềm. Biểu đồ 20 bên phải đếm tin phân biệt. Lời bình trong §4.2.1e xác nhận giao tiếp đứng đầu dù kỹ năng chuyên môn chiếm đa số liên kết. Hình 4.17 (`image13.png`, biểu đồ 21 và 22) cũng cho đúng ba giá trị khi xếp hạng riêng từng loại. Hình 4.18 (`image14.png`, biểu đồ 21.3) là bản đồ nhiệt tỷ lệ theo lĩnh vực nghề nghiệp, không dùng làm nguồn cho slide 18. Không cần thay ảnh hoặc giải trình chênh lệch số liệu trên slide này.

### Ghi chú diễn giả đề xuất cho slide 16–19

Các dòng dưới đây dùng thay phần ghi chú cũ khi nhóm duyệt, chưa ghi vào PowerPoint. Tất cả cùng dùng bản xuất Superset `dashboard_export_20261223T145830` và số hình trong tệp 4.2 mới.

- **16.** Hai đường biểu diễn lực lượng lao động và số người có việc làm, đơn vị triệu người. Cả hai giảm mạnh năm 2021 và tăng trở lại từ 2022. Nguồn: Hình 4.6, biểu đồ “Lực lượng lao động và lao động có việc làm”.
- **17.** TP.HCM và Hà Nội chiếm 59,47% tổng số mã tin trong mẫu, kể cả các tin chưa xác định địa phương trong mẫu số. Nguồn: Hình 4.9, “10 · 10 địa phương có nhiều tin nhất”.
- **18.** Mỗi tin chỉ được tính một lần cho từng kỹ năng, dù kỹ năng đó được nhắc nhiều lần. Một tin có thể đề cập nhiều kỹ năng nên không cộng các thanh. Nguồn: Hình 4.16, “20 · 10 kỹ năng được nhiều tin đề cập nhất”.
- **19.** Trong 957 tin Timviec365 năm 2025, 785 tin được gán vào tám nhóm ngành chung. Nhóm đối chiếu cơ cấu này với 92.925 chỉ tiêu trực tiếp. Một tin có thể tuyển nhiều người và chỉ tiêu chưa phải số người tốt nghiệp. Nguồn: Hình 4.14, “18 · Tỷ trọng tin tuyển dụng và chỉ tiêu đào tạo theo nhóm ngành (%)”.

Không có dòng V7.2, Dashboard ML hoặc Outlook 2027 V2 trên mặt 23 slide. V7.2 nằm trong ghi chú 16–19. Các trang 17–19 là biểu đồ tóm tắt do nhóm trình bày lại, không phải ảnh nguyên trang của Superset.

### Slide 20 — Thực nghiệm và mức độ tích hợp

[Airflow DAG 05](../dags/05_machine_learning.py) trích xuất dữ liệu dùng chung rồi gọi [run.py](../jobs/machine_learning/run.py#L41) cho ba nhánh. Metadata Airflow ngày 19/12/2026 ghi thành công cả `extract_inputs`, `train_gap`, `train_forecast` và `train_potential`. DAG không đặt lịch riêng. Tác vụ đồng bộ Superset đang được chú thích bỏ qua. Các bảng đã có dữ liệu trong Trino.

- **Đầu vào.** [Bản trích xuất](../data/ml_inputs/20261219T061959/) gồm `jobs.csv`, `education.csv`, `skills.csv`, `economy.csv`. Bốn tệp tương ứng trùng SHA-256 với bản lưu ở cả hai lần chạy dự báo và phân cụm. [inputs.py](../jobs/machine_learning/inputs.py#L74) và [cấu hình lần chạy](../data/ml_results/bda67041274e41fcb9e2475ae058e516/config.json) tạo 96 ô từ tám nhóm và 12 tháng năm 2025. Có 785 trong 957 tin Timviec365 được gán nhóm. Ô không có tin khớp được điền 0. Chưa xác minh độ phủ thu thập giữa các tháng.
- **Huấn luyện.** [forecast.py](../jobs/machine_learning/forecast.py#L31) dự báo trực tiếp từng kỳ, chỉ huấn luyện với mục tiêu đã quan sát tại tháng gốc. Random Forest có 200 cây, tối thiểu hai mẫu ở nút lá, seed 42. Đặc trưng gồm nhóm ngành, số tin hiện tại, hai độ trễ, trung bình ba tháng, chu kỳ tháng và thông tin tuyển sinh trễ hai năm. Không có đặc trưng kinh tế hay kỹ năng trong lần chạy này.
- **Đánh giá +1 tháng.** Tháng gốc xác thực 06–09/2025, 32 quan sát. Tháng gốc kiểm thử 10–11/2025, mục tiêu 11–12/2025, 16 quan sát. Có 56 dòng huấn luyện ở mốc kiểm thử đầu tiên. [CSV đánh giá](../data/ml_results/bda67041274e41fcb9e2475ae058e516/ml_forecast_metrics.csv), dòng `horizon=1`, khớp Bảng 3.36, Trino và lần tính lại trong bộ nhớ bằng môi trường Airflow.

| Phương pháp | MAE xác thực | MAE kiểm thử | RMSE kiểm thử lưu trong CSV |
|---|---:|---:|---:|
| Giữ nguyên tháng gần nhất | 3,594 | 2,375 | Không có cột riêng |
| Random Forest | 2,880 | 2,827 | 5,469 |
| Trung bình ba tháng | 2,865 | 3,833 | 6,636 |

Đơn vị là tin trên mỗi cặp nhóm ngành–tháng. MAE kiểm thử thấp nhất thuộc phương pháp giữ nguyên tháng gần nhất. Trung bình ba tháng thắng trên tập xác thực và được dùng cho [24 dòng dự báo](../data/ml_results/bda67041274e41fcb9e2475ae058e516/ml_labor_demand_forecast.csv) của quý I/2026. Đây là đánh giá hồi cứu, thực hiện tháng 12/2026. RF chỉ có điểm ở kỳ +1 và không được chọn để xuất dự báo. Xem thêm [biên bản đối soát](../reports/dashboard_forecast_review.md).

**Phân cụm đã thực hiện.** §3.5.3–3.5.4, [potential.py](../jobs/machine_learning/potential.py#L43) và [ml_career_potential.csv](../data/ml_results/7f97b7c1350f40c287b35d72f0ac5e92/ml_career_potential.csv) xác nhận chuẩn hóa `log_postings`, `salary_vnd`, `log_quota` bằng StandardScaler rồi chạy K-Means. Bốn nhóm đủ điều kiện, mỗi cụm ít nhất hai thành viên. ECO và ENG thuộc cụm 0, IT và SOC thuộc cụm 1. Silhouette **0,596** khớp lần tính lại. Mẫu nhỏ, chỉ phản ánh độ tách nội bộ. Bộ slide không tuyên bố demo phân cụm và không cần thêm trang.

| Phạm vi | Trạng thái kiểm chứng |
|---|---|
| Đã tích hợp vào sản phẩm | Kỹ năng chuẩn hóa dùng trong Superset và Streamlit. Biểu đồ 18 dùng kết quả đối chiếu cơ cấu `gap`. |
| Thực nghiệm đã chạy | Dự báo, RF và K-Means có mã, dữ liệu đầu vào, chỉ số và kết quả trong Trino. Dashboard ML riêng từng truy vấn các bảng này. Outlook 2027 V2 là thực nghiệm dự báo theo năm về đào tạo và việc làm, không phải nguồn MAE slide 20. |
| Không có trong bản cuối | 26 biểu đồ Final không dùng `ml_labor_demand_forecast`, `ml_forecast_metrics` hoặc `ml_career_potential`. Việc loại dataset dự báo khỏi một bản giao diện trước được ghi trong [nhật ký rà soát](../reports/dashboard_audit/v71_five_tabs.md). Mã thực nghiệm vẫn tồn tại. |
| Chưa có bằng chứng vận hành | Chưa xác minh MLflow Tracking, dự báo định kỳ tự động hay mô hình tư vấn cá nhân. Không có nội dung này trên slide cần loại bỏ. |

### Slide 21 — Phạm vi demo

[Streamlit](../streamlit_app/app.py#L69) lọc tin hiện diện trong Silver, ánh xạ nghề có trạng thái `PROPOSED` và kỹ năng hiện hành. Truy vấn lại cùng điều kiện cho AI Engineer có 7 mã tin, cả 7 đề cập Python. Account Manager có 13 mã tin. Trang tra cứu có thẻ Kỹ năng và Việc làm. Trang so sánh cho phép chọn hai nghề. Mã ứng dụng không truy vấn `delta.ml`, không cung cấp dự báo, tư vấn hay gợi ý nghề cá nhân. Các con số có thể thay đổi nếu nạp dữ liệu mới.

## Tổng hợp trước buổi bảo vệ

### Bắt buộc xử lý

1. **Slide 1.** Thống nhất tên trường và nhận diện khoa với mẫu được duyệt. Đây là lỗi nằm trong ảnh, không thể phát hiện nếu chỉ đọc chữ trong hộp văn bản.
2. **Ghi chú slide 16–19.** Bỏ V7.2, V5 và các số biểu đồ đã thay thế. Dùng lần lượt Hình 4.6, 4.9, 4.16 và 4.14. Không còn vấn đề số liệu kỹ năng ở slide 18.
3. **Slide 14.** Làm rõ tổng Gold và giới hạn của truy vấn đang chiếu.

### Thành viên nhóm cần xác nhận

- Tên trường, logo, tên khoa và loại học phần theo mẫu của đợt bảo vệ. Bìa báo cáo ghi “Tiểu luận chuyên ngành”. Chưa có tài liệu phê duyệt riêng trong hai tệp để đổi thành “Đồ án tốt nghiệp”.
- Khi ghép báo cáo, giữ đúng số hình của bản 4.2 mới hoặc cập nhật lại tham chiếu nếu Word đánh số lại.
- Người demo xác nhận quyền mở Dashboard Final ID 32 trên tài khoản trình chiếu. Metadata đang ghi `published=false`. Kiểm tra bộ lọc mặc định và khả năng mở Streamlit trước buổi bảo vệ.

### Hình ảnh, câu chữ và mạch trình bày

Không có khung chờ ảnh, vùng tô sáng chờ thay hoặc ảnh minh họa bắt buộc bị thiếu. Cần **thay** dải nhận diện bìa sau khi xác nhận. Không cần thêm ảnh dashboard ML, Outlook hoặc ảnh phân cụm. Slide 21 có ảnh chọn nghề và dành phần kết quả cho demo trực tiếp.

Bản render không cho thấy chữ bị cắt, chồng lấn, méo ảnh rõ rệt hoặc lỗi tương phản nghiêm trọng. Chi tiết nhỏ tập trung ở ảnh MinIO, nhật ký, SQL và nhãn biểu đồ. Số trang 02–23 liên tục, bìa không đánh số. Sáu phần đúng thứ tự. Trang 5 cung cấp cơ sở lý thuyết trước sơ đồ hệ thống, trang 14–15 kiểm chứng kết quả, trang 16–19 trả lời các câu hỏi phân tích, trang 20 tách thực nghiệm khỏi demo. Không cần đổi thứ tự, thêm trang hoặc thiết kế lại.

**Đã đạt yêu cầu:** 02, 04, 05, 06, 09, 10, 20, 21.  
**Lỗi nhỏ:** 07, 11, 12, 17, 18, 23.  
**Cần chỉnh sửa:** 03, 08, 13, 14, 15, 16, 19, 22.  
**Nghiêm trọng:** 01.

**Mức sẵn sàng:** 8 slide đạt, 6 slide có lỗi nhỏ, 8 slide cần chỉnh sửa và 1 slide có vấn đề nghiêm trọng. Trước khi chốt, ưu tiên xác nhận tên trường trên bìa và sửa nguồn ghi chú. Phần phân tích 16–19 đã khớp số liệu với bản 4.2 mới và dashboard cuối.
