# Cấu trúc thư mục dự án Data Lakehouse

**TLCN26 · Nhóm 3**  
Xây dựng Data Lakehouse phân tích nguồn nhân lực và thị trường lao động tại Việt Nam

<a id="thu-muc"></a>

## 1. Thư mục gốc

Số tệp trong mỗi dòng bao gồm cả các thư mục con.

| Đường dẫn | Nội dung |
| --- | --- |
| [configs/](../configs/) | Nguồn dữ liệu, schema, danh mục bảng, ánh xạ và quy tắc chất lượng. |
| [dags/](../dags/) | Lịch chạy, thứ tự tác vụ và các lệnh mà Airflow thực thi. |
| [data/](../data/) | Dữ liệu tuyển dụng, tuyển sinh, kinh tế, trạng thái nạp và tài nguyên Kaggle. |
| [docker/](../docker/) | Dockerfile, cấu hình và script khởi tạo từng dịch vụ. |
| [docs/](./) | Hướng dẫn dự án, xử lý sự cố và kết quả kiểm tra. |
| [jobs/](../jobs/) | Thu thập, xử lý Bronze – Silver – Gold, kiểm tra chất lượng, NLP và dự báo. |
| [scripts/](../scripts/) | Tiện ích thiết lập, kiểm tra dịch vụ và hỗ trợ công bố kết quả. |
| [sql/](../sql/) | Câu lệnh tạo schema, bảng, view và truy vấn đối soát. |
| [streamlit_app/](../streamlit_app/) | Giao diện tra cứu nghề nghiệp, kỹ năng và tin tuyển dụng. |
| Tệp đặt trực tiếp ở thư mục gốc | Tài liệu tổng quan, cấu hình môi trường, quy tắc Git và hai gói dashboard. |

### Các tệp đặt trực tiếp ở thư mục gốc

| Tệp | Vai trò |
| --- | --- |
| [README.md](../README.md) | Giới thiệu đề tài và nhóm thực hiện. |
| [docker-compose.yml](../docker-compose.yml) | Khai báo dịch vụ, cổng, biến môi trường, thư mục gắn vào container và volume. |
| [.env.example](../.env.example) và `.env` | Mẫu cấu hình và giá trị trên máy chạy. Không chia sẻ mật khẩu hoặc khóa trong `.env`. |
| [.gitignore](../.gitignore), [.gitattributes](../.gitattributes), [.dockerignore](../.dockerignore) | Quy tắc bỏ qua tệp, thuộc tính Git và phạm vi tệp gửi cho Docker khi dựng image. |
| `Superset_Forecast.zip` và `dashboard_export_20261223T145830.zip` | Hai gói dashboard Superset. Kiểm tra lại kết nối và dataset sau khi nhập sang môi trường khác. |

<a id="airflow"></a>

## 2. Airflow điều phối những tệp nào?

| DAG | Tệp thực thi chính | Kết quả cần tìm |
| --- | --- | --- |
| [01_bronze_ingestion](../dags/01_bronze_ingestion.py) | `sync_job_tracker.py`, `load_admissions.py`, `load_economic_labour.py` | Danh sách tệp tuyển dụng trên MinIO, dữ liệu tuyển sinh và kinh tế ở Bronze. |
| [02_silver_transformation](../dags/02_silver_transformation.py) | `clean_jobs.py`, `clean_admissions.py`, `clean_economic.py` và các tác vụ kiểm tra trong `jobs/dq/` | Dữ liệu đã làm sạch, quan hệ tin – kỹ năng và kết quả kiểm tra từng nguồn. |
| [03_gold_analytics](../dags/03_gold_analytics.py) | `build_shared_dimensions.py`, `run_jobs_gold_checked.py`, `build_education_gold.py`, `build_economy_gold.py`, `register_trino.py` | Bảng chiều, bảng sự kiện và các bảng đã đăng ký trong Trino. |

**Trước khi bật lịch**, kiểm tra ba DAG con đã được bật và pool `jobs_etl_serial` đã tồn tại. Docker Compose đặt DAG mới ở trạng thái tạm dừng. Hai tác vụ tuyển dụng trong DAG 02 và 03 dùng chung pool này.

> [!IMPORTANT]
> Trong DAG 01, tác vụ tuyển dụng chỉ đồng bộ danh sách tệp đã có trên MinIO. Crawler chạy riêng. Tác vụ kinh tế có cờ `--allow-production-overwrite`, vì vậy cần kiểm tra dữ liệu nguồn và bản sao lưu trước khi nạp lại.

<a id="jobs"></a>

## 3. Mã xử lý trong jobs/

| Thư mục | Số tệp | Nên mở khi cần |
| --- | ---: | --- |
| [crawlers/](../jobs/crawlers/) | 2 | Xem cách lấy tin từ CareerViet và Timviec365. Hai crawler dùng `BronzeSink` trong [job_parquet.py](../jobs/common/job_parquet.py). |
| [bronze/](../jobs/bronze/) | 5 | Chọn cách nạp JSON, Parquet hoặc CSV và xem cách đồng bộ tệp tuyển dụng. |
| [silver/](../jobs/silver/) | 4 | Sửa bước làm sạch ba nguồn hoặc xử lý tuyển dụng tăng dần trong [incremental_jobs.py](../jobs/silver/incremental_jobs.py). |
| [gold/](../jobs/gold/) | 13 | Tìm mã xây dựng bảng phân tích và đăng ký bảng với Trino. Để theo dõi luồng tuyển dụng, bắt đầu từ [run_jobs_gold_checked.py](../jobs/gold/run_jobs_gold_checked.py). |
| [dq/](../jobs/dq/) | 9 | Kiểm tra dữ liệu Silver và Gold, gồm cả liên kết tin – kỹ năng và tin – nghề. |
| [common/](../jobs/common/) | 22 | Xem cách kết nối MinIO, tạo phiên Spark, ghi Delta, chuẩn hóa văn bản và quản lý phiên bản dữ liệu. |
| [nlp/](../jobs/nlp/) | 10 | Chuẩn bị dữ liệu, gán nhãn, kiểm duyệt, huấn luyện và nhận dạng kỹ năng. |
| [machine_learning/](../jobs/machine_learning/) | 13 | Đối chiếu danh mục, dự báo theo lĩnh vực đào tạo và ngành kinh tế, tổng hợp kịch bản. |
| [trino/](../jobs/trino/) | 2 | Xem tiện ích đăng ký và đối soát bảng. Tác vụ cuối của DAG 03 gọi [jobs/gold/register_trino.py](../jobs/gold/register_trino.py). |

### 3.1. Theo dấu một tin tuyển dụng

Ví dụ, một tin yêu cầu cả Python và SQL. Muốn biết vì sao ứng dụng hiển thị hai kỹ năng cho tin này, có thể lần theo các bước dưới đây.

1. **Ghi dữ liệu thô.** [job_parquet.py](../jobs/common/job_parquet.py) ghi từng phần Parquet theo nguồn. [sync_job_tracker.py](../jobs/bronze/sync_job_tracker.py) cập nhật danh sách tệp cần xử lý.
2. **Nhận dạng kỹ năng.** Trong [clean_jobs.py](../jobs/silver/clean_jobs.py), hàm `configure_skill_extractor()` chọn mô hình hoặc cache. Hàm `extract_job_info()` xử lý từng tin. Khi dùng NER, lớp `SkillNER` nằm trong [ner.py](../jobs/nlp/ner.py).
3. **Lưu quan hệ ở Silver.** Bảng `job_postings` lưu nội dung từng tin tuyển dụng. Trong `job_skills`, cùng một `job_id` có thể gắn với hai `skill_id`, một cho Python và một cho SQL.
4. **Tạo bảng Gold.** [build_jobs_gold.py](../jobs/gold/build_jobs_gold.py) xử lý bảng tin và danh mục kỹ năng. [build_fact_job_skill.py](../jobs/gold/build_fact_job_skill.py) tạo quan hệ phân tích. [check_job_skill_gold.py](../jobs/dq/check_job_skill_gold.py) kiểm tra kết quả.
5. **Hiển thị trên ứng dụng.** [app.py](../streamlit_app/app.py) nối `fact_job_posting` với `fact_job_skill` bằng `job_fact_key`, sau đó nối `dim_skill` bằng `skill_key`. Khi đếm tổng số tin, `COUNT(DISTINCT job_id)` giúp tin này chỉ được tính một lần.

### 3.2. Huấn luyện NER và phân tích dự báo

| Công việc | Đường dẫn |
| --- | --- |
| Chuẩn bị dữ liệu và gán nhãn | [prepare_train.py](../jobs/nlp/prepare_train.py), [annotation.py](../jobs/nlp/annotation.py), [annotation_groq.py](../jobs/nlp/annotation_groq.py) |
| Kiểm duyệt nhãn | [review_web.py](../jobs/nlp/review_web.py) và [review_web.html](../jobs/nlp/review_web.html) |
| Huấn luyện mô hình | [train_ner.py](../jobs/nlp/train_ner.py) và [train_ner_kaggle.ipynb](../jobs/nlp/train_ner_kaggle.ipynb) |
| Ánh xạ lĩnh vực và ngành | [mapping.py](../jobs/machine_learning/mapping.py) và 7 tệp trong [jobs/machine_learning/configs/](../jobs/machine_learning/configs/) |
| Tính dự báo và tổng hợp kịch bản | [education.py](../jobs/machine_learning/education.py), [economic.py](../jobs/machine_learning/economic.py) và [risk.py](../jobs/machine_learning/risk.py) |

<a id="data"></a>

## 4. Dữ liệu trong kho mã và dữ liệu tạo khi chạy

### 4.1. Năm thư mục có sẵn trong data/

| Thư mục | Số tệp | Nội dung và nơi sử dụng |
| --- | ---: | --- |
| [jobs/](../data/jobs/) | 4 | JSON thô của CareerViet và Timviec365. [load_job_posting.py](../jobs/bronze/load_job_posting.py) có thể tìm tệp bằng `input_glob` trong [sources.yml](../configs/sources.yml). |
| [education/](../data/education/) | 9 | Tám tệp `admission_YYYY.csv` giai đoạn 2019–2026 và `admission_dates.csv`. Khi bổ sung năm mới, kiểm tra cả `YEARS` trong [load_admissions.py](../jobs/bronze/load_admissions.py). |
| [economy/](../data/economy/) | 18 | CSV thống kê kinh tế, doanh nghiệp và lao động. [load_economic_labour.py](../jobs/bronze/load_economic_labour.py) đọc dữ liệu từ thư mục này. |
| [ingestion_state/](../data/ingestion_state/) | 5 | Bốn tệp lưu trữ và một manifest của các đợt nạp tuyển dụng. DAG 01 theo dõi các tệp trên MinIO bằng tracker riêng. |
| [kaggle/](../data/kaggle/) | 20 | [input/](../data/kaggle/input/) chứa thông tin nguồn, [model/](../data/kaggle/model/) chứa cấu hình và tokenizer, [source/](../data/kaggle/source/) lưu bản mã dùng cho Kaggle, [occupation_v4/](../data/kaggle/occupation_v4/) chứa bộ ánh xạ nghề. |

Nếu đầu vào là Parquet thô đã thu thập, xem [upload_local_parquet.py](../jobs/bronze/upload_local_parquet.py). Nếu cần sửa phần trích xuất kỹ năng mà Airflow thực thi, mở [jobs/silver/clean_jobs.py](../jobs/silver/clean_jobs.py). Tệp cùng tên trong `data/kaggle/source/` thuộc bộ mã dùng cho Kaggle.

### 4.2. Các đường dẫn cần chuẩn bị riêng hoặc được tạo khi chạy

| Đường dẫn trên máy | Khi nào cần? |
| --- | --- |
| `data/nlp/models/round_003000/model/` | Checkpoint NER mặc định của Silver. Có thể dùng `JOBS_NER_MODEL` để chọn vị trí khác. Thư mục `data/kaggle/model/` trong Git chỉ có cấu hình và tokenizer, chưa có trọng số. |
| `data/kaggle/output/skill_normalized_cache.sqlite` | Ví dụ về nơi đặt cache chuẩn hóa nếu chọn chế độ `JOBS_NORMALIZED_CACHE_FILE`. Biến này phải trỏ đến đường dẫn bên trong container. |
| `data/ml/outlook_2027/<run_id>/` | Thư mục đầu ra mặc định của [run.py](../jobs/machine_learning/run.py). Chương trình tạo `_SUCCESS` ở cuối lần chạy thành công. |
| `data/ml_results/` | Đường dẫn nguồn mặc định của [upload_ml.py](../scripts/upload_ml.py). Thư mục này không có sẵn sau khi clone. Kiểm tra đối số `--source` nếu kết quả lưu ở nơi khác. |

<a id="luu-tru"></a>

## 5. Tìm bảng trên MinIO và Trino

Trong cột MinIO, thành phần đầu tiên là tên bucket. Ví dụ, `gold/jobs/fact_job_posting` nằm trong bucket `gold`, dưới tiền tố `jobs/`. Bảng dưới đây dùng giá trị mặc định trong mã chạy của các DAG.

| Vị trí trên MinIO | Nội dung hoặc tên bảng trong Trino |
| --- | --- |
| `bronze/job_posting/<source>/` | Tệp tuyển dụng `part-*.parquet` của từng nguồn. |
| `bronze/job_posting/metadata/file_tracker.parquet` | Danh sách tệp tuyển dụng mà DAG 01 đồng bộ. |
| `bronze/education/` và `bronze/economic/` | Dữ liệu tuyển sinh và kinh tế sau bước nạp. |
| `silver/jobs/latest.json` | Con trỏ đến phiên bản dữ liệu tuyển dụng hiện tại. Xem [job_snapshot_state.py](../jobs/common/job_snapshot_state.py) để theo dõi cách đọc và xác nhận phiên bản. |
| `silver/education/` và `silver/economic/` | Dữ liệu tuyển sinh và kinh tế đã chuẩn hóa. |
| `gold/shared/` | `delta.shared` gồm `dim_date`, `dim_location`. |
| `gold/jobs/` | `delta.jobs` gồm `dim_company`, `dim_skill`, `fact_job_posting`, `fact_job_skill`, `bridge_job_location`. |
| `gold/education/` | `delta.education` gồm `dim_university`, `dim_major`, `dim_program`, `fact_admission`. |
| `gold/economic/` | `delta.economic` gồm `dim_industry`, `dim_occupation`, `dim_economic_indicator`, `fact_economic_statistics`. |

### Hai điểm dễ nhầm khi tìm bảng tuyển dụng

**Đường dẫn của bảng sự kiện.** [tables.yml](../configs/tables.yml) khai báo `gold/tables/` cho `fact_job_posting` và `fact_job_skill`. Trong luồng DAG 03, [mã tạo bảng tin](../jobs/gold/build_jobs_gold.py), [mã tạo bảng kỹ năng](../jobs/gold/build_fact_job_skill.py) và [mã đăng ký Trino](../jobs/gold/register_trino.py) cùng dùng `s3a://gold/jobs` theo mặc định. Kiểm tra `JOBS_GOLD_ROOT` nếu môi trường đã đổi đường dẫn.

**Bảng nghề nghiệp của Streamlit.** [build_job_occupations.py](../jobs/gold/build_job_occupations.py) tạo `dim_occupation` và `bridge_job_occupation` trong nhóm tuyển dụng khi bật `JOBS_OCCUPATION_ENABLED=1` ở bước Gold. [Ứng dụng](../streamlit_app/app.py) truy vấn cả hai trong `delta.jobs`. Danh sách đăng ký mặc định của nhóm này chưa có hai bảng đó. Bảng `delta.economic.dim_occupation` thuộc nguồn thống kê kinh tế.

<a id="van-hanh"></a>

## 6. Cấu hình và vận hành

### 6.1. Đường dẫn trong container Airflow

[Docker Compose](../docker-compose.yml) gắn các thư mục sau vào webserver và scheduler.

| Trên máy hoặc volume | Trong container | Quyền |
| --- | --- | --- |
| `./dags` | `/opt/airflow/dags` | Đọc và ghi |
| `./jobs` | `/opt/airflow/jobs` | Đọc và ghi |
| `./data` | `/opt/airflow/data` | Đọc và ghi |
| `./configs` | `/opt/airflow/configs` | Chỉ đọc |
| `./sql` | `/opt/airflow/sql` | Chỉ đọc |
| Volume `airflow-logs` | `/opt/airflow/logs` | Đọc và ghi |

Ví dụ, `data/education/admission_2026.csv` trên máy tương ứng với `/opt/airflow/data/education/admission_2026.csv` trong scheduler. Riêng `scripts/`, [Dockerfile Airflow](../docker/airflow/Dockerfile) sao chép `ensure_buckets.py` và `register_delta_tables.py` khi dựng image. Thay đổi hai tệp này trên máy cần được đưa vào image mới.

### 6.2. Chọn đúng nơi chỉnh cấu hình

| Công việc | Tệp liên quan |
| --- | --- |
| Sửa nguồn và schema | [sources.yml](../configs/sources.yml), [schemas/](../configs/schemas/) và [tables.yml](../configs/tables.yml). Hai tệp `admission.json` và `economic.json` đang rỗng. |
| Chuẩn hóa dữ liệu | [configs/mappings/](../configs/mappings/) chứa `location_dictionary.csv`, `location_aliases.csv`, `major_mapping.csv`, `job_mapping.json`, `pipeline_skill_mapping_updated.csv` và `skill_recovery_rules.csv`. |
| Kiểm tra chất lượng | [rules.yml](../configs/dq/rules.yml) và các tệp kiểm tra theo nguồn trong [jobs/dq/](../jobs/dq/). |
| Sửa cấu hình dự báo | [jobs/machine_learning/configs/](../jobs/machine_learning/configs/) nằm cùng cấp với `run.py`. |
| Đổi catalog Trino | Compose mặc định gắn [docker/trino/catalog/](../docker/trino/catalog/) vào `/etc/trino/catalog`. Kiểm tra `TRINO_CATALOG_DIR` trước khi sửa bản trong [configs/trino/catalog/](../configs/trino/catalog/). |
| Kiểm tra khởi tạo dịch vụ | [docker/airflow/](../docker/airflow/), [docker/hive/](../docker/hive/), [docker/postgres/](../docker/postgres/) và [docker/superset/](../docker/superset/). |
| Thiết lập và kiểm tra môi trường | [setup_env.py](../scripts/setup_env.py) tạo cấu hình khi chưa có `.env`. [check_stack.py](../scripts/check_stack.py) kiểm tra dịch vụ từ máy cá nhân. |
| Tra cứu dashboard và đối soát | [register_database.py](../docker/superset/register_database.py) cấu hình kết nối PostgreSQL cho Superset. Xem thêm [05_trino_checks.sql](../sql/05_trino_checks.sql) và [06_reconciliation.sql](../sql/06_reconciliation.sql). |
