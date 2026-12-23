# Đối chiếu chỉ tiêu tuyển sinh và việc làm năm 2027

Chạy sau khi Silver Jobs và các bảng Gold Education, Economic, Shared đã sẵn sàng. DAG độc lập với ba mô hình của 05_machine_learning. Không sửa DAG tổng và dashboard cũ.

## Dashboard V3

1. Chạy phiên bản này với `--publish` ít nhất một lần. Bảng mới `delta.ml.gold_industry_outlook` sẽ được tạo tự động. Không cần xóa các bảng cũ.
2. Trong Superset vào Dashboards → Import Dashboard, chọn `Superset_Outlook_2027_v3.zip` tại gốc repo, giữ nguyên file nén. Dashboard có UUID và slug riêng để giữ V2, dùng lại kết nối Trino của V2. Không cần ghi đè dashboard cũ.
3. Mở **Đào tạo và việc làm 2027 · 9 lĩnh vực và ngành kinh tế**. Dashboard lọc phiên bản V3 hoàn tất gần nhất. Nếu số liệu cũ còn trong cache, dùng Force refresh. Kiểm tra bằng truy vấn cuối trong sql/06_outlook_2027.sql.
4. Khi sửa dashboard, có thể tạo lại ZIP từ gốc repo bằng `python scripts/build_outlook_dashboard.py` với PyYAML.

Education là danh sách gốc của gold_field_watch. Có đủ chín dòng ngay cả khi một lĩnh vực không có bản ghi Jobs. Ô tin trống nghĩa là chưa có tin được gán trong mẫu. SCI và SOC chưa có liên hệ kinh tế được cấu hình. Chỉ nhóm có liên hệ hợp lệ mới có kịch bản. Các biểu đồ so sánh website giữ điều kiện có nhóm chung để tránh coi thiếu dữ liệu là 0.

Bảng gold_industry_outlook có một dòng cho mỗi ngành thỏa điều kiện của Economic, gồm các ngành ngoài cấu hình tham chiếu. Số ngành tự thay đổi theo độ phủ bốn chỉ tiêu 2015–2025. Mốc 2026 là số quan sát nếu đủ dữ liệu, nếu không là dự báo từ 2025. Mức thay đổi 2027 so với 2026 được tính riêng cho mô hình chính và kịch bản rf_full. Không nhân số người có việc làm với số kịch bản. Các ngành chưa có nhãn trong industries.csv sẽ tạm hiển thị mã.

## Chạy trong cụm Docker Compose

1. Chờ tác vụ register_trino của 03_gold_analytics thành công. Kiểm tra Silver tại s3a://silver/jobs, Trino và quyền tạo bảng, ghi Delta vào s3://gold/ml/.
2. Từ thư mục gốc repo, kiểm tra DAG và chạy thử với dữ liệu thật, chưa ghi Trino.

```bash
docker compose exec airflow-scheduler airflow dags list-import-errors
docker compose exec airflow-scheduler python -m jobs.machine_learning.outlook.run
```

3. Xem data/ml/outlook_2027/<run_id>/Doi_chieu_2027.html và các tệp coverage. Sau khi kiểm tra, kích hoạt **06_outlook_2027** trong Airflow hoặc chạy lệnh bên dưới một lần. Cả hai cách đều huấn luyện lại và ghi một phiên bản mới.

```bash
docker compose exec airflow-scheduler python -m jobs.machine_learning.outlook.run --publish
```

DAG chạy thủ công, không tự chạy sau DAG 03 và không yêu cầu 05. Ảnh Airflow hiện có Spark, Delta, Trino, PyArrow, pandas, NumPy, scikit-learn và joblib. Compose gắn jobs, dags, sql và data vào /opt/airflow. Máy cần đủ RAM cho sáu cột Silver và các bảng đầu vào ở pandas. Đọc dữ liệu theo từng nguồn tại lúc chạy, không có snapshot giao dịch xuyên nguồn. Tránh cập nhật nguồn giữa lần chạy.

## Dữ liệu và phạm vi

- Jobs dùng load_silver_table của jobs.gold.build_jobs_gold vì Gold fact_job_posting không giữ category_name. Dùng job_id chuẩn của Silver cho job_overrides.json. Đếm tin theo posted_date trong năm 2026, không đếm tháng còn hiệu lực. Loại ngày lỗi, thiếu crawled_at hoặc đăng sau ngày crawl. Tin mâu thuẫn không tự gán. Bản Silver đã xử lý trùng nên số liệu có thể khác bản crawl.
- Giáo dục và kinh tế dùng SQL hiện có trong jobs.machine_learning.inputs qua Trino. Dự báo chỉ tiêu trực tiếp theo 9 lĩnh vực với dữ liệu 2019–2026. Loại chỉ tiêu dùng chung và thiếu. Chọn phương pháp theo MAE 2023–2025, kiểm tra 2026. Yêu cầu đủ chuỗi từng lĩnh vực.
- Economic dùng bốn chỉ tiêu quốc gia theo ngành, 2015–2025. Khi tất cả ngành đủ lịch sử có đủ bốn chỉ tiêu 2026, dùng 2026 làm gốc. Nếu thiếu, dùng 2025 dự báo trực tiếp 2026 và 2027. Gốc 2025 khiến cả mẫu số và tử số tăng trưởng đều là dự báo.
- Cấu hình trong configs của module là các liên hệ đề xuất, tách riêng mapping của pipeline cũ. Kiểm tra tên và ID trong industries.csv nếu danh mục thay đổi. Các bảng có analysis_mode = exploratory_2027_v3 và mapping_version tính từ nội dung cấu hình. Tên ngành và mã trường không xác định ngành của doanh nghiệp.
- delta_pp bằng tăng trưởng chỉ tiêu trừ tăng trưởng việc làm, theo điểm phần trăm. FLIP khi có cả chênh lệch dương và âm. NO_REFERENCE khi thiếu liên hệ. INCOMPLETE khi thiếu dữ liệu một ngành. QUOTA_FASTER, EMPLOYMENT_FASTER, TOUCH_ZERO, EQUAL mô tả dấu của các kịch bản. gap_pp là chênh lệch tỷ trọng chỉ tiêu và tin trong mẫu 2026, không cộng với delta_pp. Không suy ra số người dư thiếu hoặc xác suất thất nghiệp từ các chỉ số này.

## Đầu ra và Superset

Mỗi lần chạy tạo thư mục mới. Tệp _SUCCESS đánh dấu hoàn thành chế độ chạy đã chọn. Dữ liệu nguồn trích xuất tạm thời được dọn khi kết thúc. Không đưa bộ dữ liệu đầu vào, mô hình đã fit hoặc kết quả cục bộ lên Git.

Năm bảng gold_field_watch, gold_sector_scenarios, gold_job_sources, gold_job_months, gold_industry_outlook có cả CSV và Parquet. Khi dùng --publish, module dùng publisher hiện có ghi thêm năm bảng này cùng outlook_education, outlook_employment, outlook_education_metrics và outlook_employment_metrics trong delta.ml. Bảng outlook_runs ghi dấu hoàn tất cuối cùng. Không trộn với ml_runs cũ. Nếu ghi lỗi giữa chừng, các dòng chưa có dấu hoàn tất sẽ bị truy vấn mẫu bỏ qua. Chạy lại tạo run_id khác.

Trong Superset SQL Lab chọn Trino, chạy từng truy vấn trong sql/06_outlook_2027.sql và lưu riêng thành dataset. Dùng biểu đồ cột nhóm theo field_code để so sánh MAX(change_magnitude) với MAX(test_abs_error_2026). Với kịch bản, lọc đúng một education_model và economic_model rồi dùng MAX(delta_pp) theo field_code và industry. Không cộng chỉ tiêu qua ngành hay mô hình. Với so sánh tháng, lọc một field_code và vẽ MAX(gap_pp) theo month và source. Không tự thay dashboard hiện tại.

## Kiểm thử ngoại tuyến

Từ gốc repo với Python 3.11 hoặc 3.12 và các thư viện ML trong docker/airflow/Dockerfile, không cần Spark hoặc Trino khi chạy ngoại tuyến.

```bash
python -m unittest jobs.machine_learning.outlook.test_outlook
python -m jobs.machine_learning.outlook.run --inputs data/ml_inputs/outlook
```

Thư mục đầu vào chứa jobs.parquet (source_name, job_id, job_title, category_name, posted_date, crawled_at), education.csv và economy.csv theo hai truy vấn tương ứng trong inputs.SQL. Có thể dùng jobs.parquet, education.csv từ Field_Mapping/data và economy.csv từ economic_auto_v2/data. Không kết hợp --inputs với --publish.
