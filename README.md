# Xây dựng Data Lakehouse phân tích nguồn nhân lực và thị trường lao động tại Việt Nam

## Nhóm thực hiện

| Thành viên | Mã số sinh viên |
| --- | --- |
| Quan Gia Mẫn | 23133042 |
| Trần Thảo Tiến | 23133076 |
| Nguyễn Thị Ngọc Trinh | 23133079 |

**Giảng viên hướng dẫn:** ThS. Trần Trọng Bình.

**Chuyên ngành:** Kỹ thuật dữ liệu.

> Tiểu luận chuyên ngành Kỹ thuật dữ liệu — Nhóm 3.

Dự án kết hợp tin tuyển dụng, chỉ tiêu tuyển sinh đại học và số liệu kinh tế – lao động để phân tích thị trường lao động Việt Nam. Từ một tin tuyển dụng, hệ thống trích xuất kỹ năng trong mô tả công việc, chuẩn hóa tên kỹ năng và liên kết kết quả với doanh nghiệp, địa điểm và thời gian đăng tin.

## Câu hỏi phân tích

| Câu hỏi | Dữ liệu sử dụng |
| --- | --- |
| Kỹ năng nào xuất hiện trong nhiều tin tuyển dụng nhất? | Tin tuyển dụng từ CareerViet và Timviec365, kết quả nhận dạng kỹ năng bằng NER |
| Chỉ tiêu tuyển sinh thay đổi thế nào theo trường, ngành và năm? | Dữ liệu tuyển sinh giai đoạn 2019–2026 trong [data/education](data/education) |
| Việc làm, thu nhập và năng suất lao động thay đổi ra sao? | Các bảng thống kê trong [data/economy](data/economy) |
| Những lĩnh vực đào tạo nào cần theo dõi trong năm 2027? | Các kịch bản về chỉ tiêu tuyển sinh và việc làm theo ngành kinh tế, đối chiếu với mẫu tin tuyển dụng |

Khi đọc kết quả, cần phân biệt **số tin tuyển dụng**, **số người có việc làm** và **chỉ tiêu tuyển sinh**. Một tin có thể tuyển nhiều người, còn chỉ tiêu là số chỗ dự kiến tuyển. Không thể lấy hiệu giữa số tin và chỉ tiêu để kết luận một ngành đang thiếu bao nhiêu lao động.

<a id="kien-truc"></a>
## Kiến trúc dữ liệu

![Kiến trúc dữ liệu](image.png)

[Apache Airflow](dags) điều phối các tác vụ Python và PySpark. MinIO lưu dữ liệu của ba tầng. Hive Metastore quản lý thông tin bảng để Trino truy vấn. Docker Compose cũng khởi tạo PostgreSQL và Apache Superset để quản lý dữ liệu ứng dụng và phục vụ dashboard.

| Tầng | Xử lý | Ví dụ đầu ra |
| --- | --- | --- |
| [Bronze](jobs/bronze) | Tiếp nhận dữ liệu nguồn và theo dõi các tệp tuyển dụng | `job_posting/<source>/part-*.parquet`, `job_posting/metadata/file_tracker.parquet` |
| [Silver](jobs/silver) | Làm sạch, loại trùng, chuẩn hóa địa điểm và nhận dạng kỹ năng | `job_postings`, `job_skills` |
| [Gold](jobs/gold) | Xây dựng bảng phân tích theo chủ đề và đăng ký bảng với Trino | `fact_job_posting`, `fact_job_skill`, `fact_admission`, `fact_economic_statistics` |

**Ví dụ về kỹ năng.** Nếu một tin yêu cầu cả Python và SQL, bảng `job_skills` ở Silver liên kết cùng một `job_id` với hai `skill_id`. Ở Gold, `fact_job_skill` liên kết tin với danh mục `dim_skill`. Tin đó được tính một lần cho mỗi kỹ năng và chỉ một lần khi đếm tổng số tin.

</details>

<a id="cai-dat"></a>
## Cài đặt trên máy cá nhân

Cần Git, Python 3, Docker và Docker Compose v2. Các lệnh bên dưới dùng PowerShell. Sau khi tải mã nguồn, chạy các lệnh còn lại từ thư mục gốc của dự án.

### 1. Tải mã nguồn

```powershell
git clone https://github.com/Quan-Man/TLCN26-Data-lakehouse-phan-tich-nguon-nhan-luc-thi-truong-lao-dong-Viet-Nam.git
Set-Location TLCN26-Data-lakehouse-phan-tich-nguon-nhan-luc-thi-truong-lao-dong-Viet-Nam
```

### 2. Thiết lập biến môi trường

[setup_env.py](scripts/setup_env.py) tạo `.env` từ [.env.example](.env.example) và sinh mật khẩu cùng các khóa ứng dụng. Script giữ nguyên tệp đã tồn tại.

**Trên máy mới**, nếu bản clone có sẵn `.env` từ Git, hãy chuyển tệp đó ra ngoài thư mục dự án trước khi tạo bộ khóa riêng. Với môi trường đang có dữ liệu, giữ nguyên thông tin đăng nhập và khóa mã hóa tương ứng với các volume hiện tại. Không commit thông tin đăng nhập cá nhân.

```powershell
python scripts/setup_env.py
docker compose config --quiet
```

### 3. Khởi động và kiểm tra dịch vụ

```powershell
docker compose build
docker compose up -d
docker compose ps
```

Chờ Airflow webserver khởi tạo các bucket MinIO, cơ sở dữ liệu và tài khoản quản trị. Sau khi scheduler sẵn sàng, kiểm tra DAG và tạo pool cho phép chạy lần lượt từng tác vụ tuyển dụng trên môi trường mới.

```powershell
docker compose exec airflow-scheduler airflow dags list-import-errors
docker compose exec airflow-scheduler airflow dags list
docker compose exec airflow-scheduler airflow pools set jobs_etl_serial 1 "Jobs ETL"
```

| Dịch vụ | Địa chỉ theo cấu hình mẫu | Cách sử dụng |
| --- | --- | --- |
| Airflow | [localhost:8080](http://localhost:8080) | Chạy DAG và đọc log từng tác vụ |
| MinIO Console | [localhost:9001](http://localhost:9001) | Kiểm tra bucket và tệp dữ liệu |
| Trino | [localhost:8085](http://localhost:8085) | Theo dõi truy vấn, kết nối bằng SQL client |
| Superset | [localhost:8088](http://localhost:8088) | Tạo hoặc nhập dashboard sau khi cấu hình nguồn dữ liệu |
| Streamlit | [localhost:8501](http://localhost:8501) | Tra cứu nghề, kỹ năng và tin tuyển dụng khi đủ bảng nghề nghiệp |

Đối chiếu cổng thực tế bằng `docker compose ps`. Tên tài khoản và mật khẩu Airflow, MinIO, Superset nằm trong `.env` của máy chạy.

<a id="du-lieu"></a>
## Chuẩn bị dữ liệu

Thư mục `data/` trên máy được gắn vào `/opt/airflow/data/` trong container. Kiểm tra các đầu vào dưới đây trước khi chạy DAG.

### Tin tuyển dụng

Các [crawler](jobs/crawlers) ghi Parquet vào bucket `bronze` theo từng nguồn. Tác vụ `load_job_postings` trong DAG Bronze chỉ [đồng bộ danh sách tệp](jobs/bronze/sync_job_tracker.py). Tác vụ này không chạy crawler hay tự chuyển các tệp JSON trong `data/jobs/` thành Parquet.

Nếu đã có dữ liệu Parquet thô của crawler, đặt tệp vào `data/jobs/`. Ví dụ dưới đây dùng tên minh họa `careerviet.parquet`. Thay tên bằng tệp thực tế, chạy thử với `--dry-run` rồi mới nạp vào MinIO.

```powershell
docker compose exec airflow-scheduler python -m jobs.bronze.upload_local_parquet --source careerviet --input data/jobs/careerviet.parquet --dry-run
docker compose exec airflow-scheduler python -m jobs.bronze.upload_local_parquet --source careerviet --input data/jobs/careerviet.parquet
```

Với Timviec365, đổi nguồn thành `--source timviec365` và chọn tệp tương ứng. [Trình nạp](jobs/bronze/upload_local_parquet.py) yêu cầu dữ liệu thô. Chỉ chạy một tiến trình ghi cho mỗi nguồn tại một thời điểm.

### Tuyển sinh và kinh tế

- **Tuyển sinh** dùng các tệp `data/education/admission_YYYY.csv` và `data/education/admission_dates.csv`.
- **Kinh tế – lao động** dùng các tệp CSV trong `data/economy/`. Giữ tên tệp và cấu trúc cột để [trình nạp](jobs/bronze/load_economic_labour.py) nhận diện đúng chỉ tiêu.

### Trích xuất kỹ năng

[clean_jobs.py](jobs/silver/clean_jobs.py) hỗ trợ hai cách xử lý. Chọn một cách phù hợp với dữ liệu đang có.

| Cách xử lý | Chuẩn bị |
| --- | --- |
| NER và chuẩn hóa bằng SBERT theo cấu hình mặc định | Đặt checkpoint đã huấn luyện, gồm `config.json`, trọng số và tokenizer, trong `data/nlp/models/round_003000/model/`. Có thể đổi đường dẫn bằng `JOBS_NER_MODEL`. |
| Dùng lại kết quả chuẩn hóa có sẵn | Đặt tệp SQLite tương thích tại `data/kaggle/output/skill_normalized_cache.sqlite` và truyền `JOBS_NORMALIZED_CACHE_FILE` vào môi trường Airflow. Cache cần bao phủ dữ liệu đang xử lý nếu không bật xử lý tăng dần. |

Checkpoint mặc định và cache SQLite cần được chuẩn bị riêng. Để dùng cache, thêm dòng sau **bên trong** khối `x-airflow-env` của [docker-compose.yml](docker-compose.yml), cùng mức thụt lề với `PYTHONPATH`, rồi chạy lại `docker compose up -d`.

```yaml
  JOBS_NORMALIZED_CACHE_FILE: /opt/airflow/data/kaggle/output/skill_normalized_cache.sqlite
```

<details>
<summary>Kiểm tra cache chuẩn hóa do nhóm cung cấp</summary>

```powershell
Get-FileHash -Algorithm SHA256 -LiteralPath data/kaggle/output/skill_normalized_cache.sqlite
```

Nhóm đã ghi nhận mã SHA-256 của bản cache là `C867789D81344599297A4B61E97D4EE0B7A1D86DD18D6C5992CEC1363E96577F`. Chỉ dùng mã này để đối chiếu đúng phiên bản đó.

</details>

Mã huấn luyện nằm trong [jobs/nlp](jobs/nlp), gồm [chuẩn bị dữ liệu](jobs/nlp/prepare_train.py), [gán nhãn](jobs/nlp/annotation.py), [kiểm duyệt](jobs/nlp/review_web.py) và [notebook huấn luyện trên Kaggle](jobs/nlp/train_ner_kaggle.ipynb).

<a id="pipeline"></a>
## Chạy pipeline trên Airflow

Các DAG mới được tạo ở trạng thái tạm dừng. Mở Airflow, bật từng DAG trong bảng và chọn **Trigger DAG**. Chờ lần chạy hiện tại đạt trạng thái `success` trước khi chuyển sang bước tiếp theo.

> [!WARNING]
> DAG Bronze cho phép ghi đè dữ liệu kinh tế tại `s3a://bronze/economic`. Nếu bucket đã có dữ liệu cần giữ, sao lưu trước khi chạy.

| Thứ tự | DAG | Kết quả cần kiểm tra |
| --- | --- | --- |
| 1 | [01_bronze_ingestion](dags/01_bronze_ingestion.py) | Log tracker ghi nhận tệp tuyển dụng. Dữ liệu tuyển sinh và kinh tế đã được nạp vào Bronze. |
| 2 | [02_silver_transformation](dags/02_silver_transformation.py) | Các tác vụ làm sạch và kiểm tra chất lượng của ba nguồn đều thành công. |
| 3 | [03_gold_analytics](dags/03_gold_analytics.py) | Các bảng Gold được tạo và tác vụ `register_trino` hoàn tất. |

**Tình trạng điều phối.** Giữ [00_master_pipeline](dags/00_master_pipeline.py) ở trạng thái tạm dừng. DAG này vẫn gọi các ID cũ như `01_job_market_ingestion` và `04_silver_transformation`. Các DAG hiện có dùng ID khác với danh sách đó.

<a id="truy-van"></a>
## Kiểm tra kết quả trên Trino

Sau khi đăng ký bảng, mở Trino CLI từ thư mục dự án.

```powershell
docker compose exec trino trino
```

Kiểm tra danh sách bảng và tìm 10 kỹ năng xuất hiện trong nhiều tin tuyển dụng nhất ở lần cập nhật Silver gần nhất.

```sql
SHOW TABLES FROM delta.jobs;

SELECT
    s.canonical_name AS ky_nang,
    COUNT(DISTINCT j.job_id) AS so_tin
FROM delta.jobs.fact_job_posting AS j
JOIN delta.jobs.fact_job_skill AS f
    ON j.job_fact_key = f.job_fact_key
JOIN delta.jobs.dim_skill AS s
    ON f.skill_key = s.skill_key
WHERE j.seen_in_silver = TRUE
  AND s.is_current = TRUE
GROUP BY s.canonical_name
ORDER BY so_tin DESC, ky_nang
LIMIT 10;
```

**Tra cứu theo nghề trên Streamlit.** [Ứng dụng](streamlit_app/app.py) còn cần `delta.jobs.dim_occupation` và `delta.jobs.bridge_job_occupation`. Để tạo dữ liệu nghề, truyền `JOBS_OCCUPATION_ENABLED: "1"` trong `x-airflow-env` trước khi chạy Gold và kiểm tra bộ [dữ liệu ánh xạ nghề](data/kaggle/occupation_v4). Hai bảng này cần được đăng ký riêng vì [danh sách mặc định](jobs/gold/register_trino.py) chưa bao gồm chúng trong nhóm `jobs`.

## Vận hành

| Tình huống | Cách kiểm tra |
| --- | --- |
| Tác vụ tuyển dụng chờ lâu | Kiểm tra pool `jobs_etl_serial` trong **Admin → Pools** và trạng thái scheduler. |
| Silver báo thiếu mô hình hoặc cache | Kiểm tra đường dẫn bên trong container và biến môi trường trong `x-airflow-env`. |
| Trino báo thiếu bảng | Xem log của `register_trino`, sau đó chạy `SHOW TABLES FROM delta.jobs` để đối chiếu. |
| Dịch vụ chưa sẵn sàng | Chạy `docker compose logs --tail 100 airflow-webserver airflow-scheduler` để xem log khởi động. |

Dùng `docker compose stop` để tạm dừng các dịch vụ và `docker compose start` để chạy lại. Giữ nguyên các volume của PostgreSQL và MinIO nếu cần dùng lại dữ liệu.