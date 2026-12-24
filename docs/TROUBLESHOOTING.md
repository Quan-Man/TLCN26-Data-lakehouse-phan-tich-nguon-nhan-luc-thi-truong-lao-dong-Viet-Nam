# Lỗi thường gặp và cách xử lý

**TLCN26 · Nhóm 3** · Data Lakehouse phân tích nguồn nhân lực và thị trường lao động tại Việt Nam  
Đối chiếu nhánh `main` tại [665c44e](https://github.com/Quan-Man/TLCN26-Data-lakehouse-phan-tich-nguon-nhan-luc-thi-truong-lao-dong-Viet-Nam/tree/665c44e1fa1d39987922a60fb565e8ced1cc5d05) · 24/12/2026

Các lệnh dùng **PowerShell** tại thư mục chứa `docker-compose.yml`. Lệnh SQL ở mục 6 chạy trong Trino CLI. Nếu cần tra đường dẫn trên máy, trong container hoặc trên MinIO, xem [Cấu trúc thư mục](DIRECTORY_GUIDE.md).

## 1. Tìm lỗi đầu tiên

| Dấu hiệu | Xem ngay |
| --- | --- |
| Docker không khởi động, cổng bị chiếm, lỗi biến môi trường | [Docker và cấu hình](#docker) |
| Airflow báo Broken DAG, DagNotFound hoặc tác vụ chờ lâu | [Airflow và pool](#airflow) |
| Bronze không có tin, thiếu CSV, lỗi xác thực S3 | [Dữ liệu đầu vào và MinIO](#bronze) |
| Thiếu mô hình, cache không khớp, kiểm tra chất lượng thất bại | [Silver và NER](#silver) |
| Gold lỗi snapshot, Trino thiếu bảng, Spark không đọc được Delta | [Gold, Spark và Trino](#gold) |
| Streamlit trống hoặc Superset không hiển thị dữ liệu | [Ứng dụng và dashboard](#dashboard) |
| DAG 04 hoặc 05 báo thiếu module | [Công bố và dự báo](#dag-04-05) |

Chạy nhóm lệnh sau để phân biệt lỗi môi trường với lỗi tác vụ.

```powershell
docker version
docker compose version
docker compose config --quiet
docker compose ps -a
docker compose logs --tail 100 airflow-webserver airflow-scheduler
```

- Nếu `docker version` chỉ hiện thông tin Client và báo không kết nối được Server, mở Docker Desktop và chờ Docker Engine sẵn sàng.
- Nếu kiểm tra cấu hình thất bại, xử lý lỗi biến môi trường hoặc YAML trước khi khởi động lại.
- Khi dịch vụ đã lên, chạy `python scripts/check_stack.py` từ máy cá nhân để kiểm tra MinIO, các bucket, PostgreSQL, Hive Metastore, Airflow và Trino. Dùng `--json` nếu cần lưu kết quả kiểm tra.
- Nếu chỉ một DAG thất bại, mở **Airflow → DAG → Grid → lần chạy bị lỗi → tác vụ failed đầu tiên → Logs**. Đọc ngoại lệ gốc và các dòng ngay trước đó. Trạng thái `upstream_failed` thường do bước trước chưa thành công.

> [!WARNING]
> Giữ nguyên các volume PostgreSQL và MinIO khi chẩn đoán. Tránh dùng `docker compose down -v`, xóa `_delta_log`, sửa tay `latest.json` hoặc xóa cache để thử khắc phục lỗi. Sao lưu dữ liệu liên quan trước khi thực hiện thao tác ghi đè.

<a id="docker"></a>

## 2. Docker và cấu hình

### 2.1. Compose báo thiếu AIRFLOW_FERNET_KEY hoặc không tạo được tài khoản

Kiểm tra tệp cấu hình và tên biến còn giá trị mẫu mà không in mật khẩu.

```powershell
Test-Path .env
Test-Path .env.example
if (Test-Path .env) {
    Get-Content .env | Where-Object { $_ -match '^[A-Za-z0-9_]+=REPLACE_ME' } | ForEach-Object { ($_ -split '=', 2)[0] }
}
```

**Cách xử lý**

- Với môi trường mới chưa có `.env`, chạy `python scripts/setup_env.py`. [Script](../scripts/setup_env.py) chỉ tạo tệp khi chưa tồn tại.
- Nếu tệp đã tồn tại, kiểm tra các biến còn trống hoặc chưa thay. Với cơ sở dữ liệu đã dùng, khôi phục đúng khóa Fernet, khóa ứng dụng và thông tin đăng nhập cũ. Sinh khóa khác có thể khiến Airflow không đọc được dữ liệu mã hóa trước đó.
- Sau khi chỉnh cấu hình, chạy `docker compose config --quiet` rồi `docker compose up -d`. Chờ webserver khởi tạo xong trước khi kiểm tra scheduler.

**Dấu hiệu đã khắc phục** — Compose đọc được cấu hình và webserver đạt trạng thái `healthy`.

### 2.2. Port is already allocated hoặc connection refused

Xem cổng đã ánh xạ bằng `docker compose ps`. Ví dụ, để tìm tiến trình đang nghe trên cổng 8080 của Windows, chạy lệnh dưới đây.

```powershell
Get-NetTCPConnection -LocalPort 8080 -State Listen -ErrorAction SilentlyContinue
docker compose port airflow-webserver 8080
docker compose port trino 8080
```

| Dịch vụ | Trên máy theo `.env.example` | Từ container cùng mạng |
| --- | --- | --- |
| Airflow | [localhost:8080](http://localhost:8080) | `airflow-webserver:8080` |
| MinIO API | `localhost:9000` | `minio:9000` |
| MinIO Console | [localhost:9001](http://localhost:9001) | `minio:9001` |
| PostgreSQL | `localhost:5433` | `postgres:5432` |
| Hive Metastore | `localhost:9083` | `hive-metastore:9083` |
| Trino | [localhost:8085](http://localhost:8085) | `trino:8080` |
| Superset | [localhost:8088](http://localhost:8088) | `superset:8088` |
| Streamlit | [localhost:8501](http://localhost:8501) | `streamlit:8501` |

Đổi cổng phía máy cá nhân bằng biến tương ứng trong `.env`, ví dụ `AIRFLOW_PORT=8081`, rồi chạy `docker compose up -d`. Streamlit ánh xạ cổng trực tiếp trong Compose. Giữ cổng nội bộ của dịch vụ. Trong scheduler, `localhost` chỉ chính container scheduler.

### 2.3. Scheduler không khởi động hoặc một dịch vụ báo unhealthy

```powershell
docker compose logs --tail 100 postgres minio hive-metastore
docker compose logs --tail 100 airflow-webserver trino airflow-scheduler
```

Đọc log theo quan hệ phụ thuộc trong [docker-compose.yml](../docker-compose.yml). Webserver cần PostgreSQL và MinIO để khởi tạo. Trino chờ Hive Metastore và webserver. Scheduler chờ cả ba dịch vụ. Xử lý dịch vụ lỗi đầu tiên rồi kiểm tra lại bằng `docker compose ps -a`.

Nếu vừa sửa [Dockerfile](../docker/airflow/Dockerfile), danh sách thư viện hoặc script được sao chép vào image, đợi các tác vụ đang chạy kết thúc rồi dựng lại image dùng chung.

```powershell
docker compose build airflow-webserver
docker compose up -d airflow-webserver airflow-scheduler
```

<a id="airflow"></a>

## 3. Airflow và pool

### 3.1. DAG không xuất hiện hoặc báo Broken DAG

```powershell
docker compose exec airflow-scheduler ls -la /opt/airflow/dags
docker compose exec airflow-scheduler airflow dags list-import-errors
docker compose exec airflow-scheduler airflow dags list
```

Nếu thiếu tệp trong container, kiểm tra ánh xạ `./dags:/opt/airflow/dags`. Nếu có traceback, sửa chính tệp và dòng được báo. Với lỗi thư viện, kiểm tra trong container dùng để chạy tác vụ. Việc cài gói vào Python trên Windows không thay đổi image Airflow.

**Xác nhận** — DAG xuất hiện trong danh sách và không còn lỗi import liên quan. Một số module được nạp bên trong tác vụ, nên vẫn có thể phát sinh lỗi khi chạy DAG 04 hoặc 05.

### 3.2. DAG 00 báo DagNotFound hoặc chờ DAG con

Bản [00_master_pipeline.py](../dags/00_master_pipeline.py) trên `main` gọi các ID cũ, trong khi ba nguồn đầu vào đã gộp vào một DAG Bronze. Tạm dừng DAG 00 và kiểm tra các lần chạy còn hoạt động trước khi chạy thủ công.

1. Bật `01_bronze_ingestion`, `02_silver_transformation` và `03_gold_analytics`. Compose mặc định tạm dừng DAG mới tạo.
2. Kiểm tra pool ở mục 3.3 và dữ liệu ở mục 4. Nếu đã có dữ liệu kinh tế cần giữ, sao lưu trước khi kích hoạt Bronze.
3. Chọn **Trigger DAG** cho 01. Khi 01 thành công, chạy 02 rồi 03 theo cùng cách.
4. Xác nhận tác vụ `register_trino` của 03 thành công. Các bước kiểm tra chất lượng đã nằm trong 02 và 03.

Nếu đã thay tệp 00 bằng phiên bản gọi đúng ba ID, kiểm tra các DAG con đã bật trước khi sử dụng lại lịch tự động. Không khởi chạy thủ công cùng lúc với lượt chạy của DAG 00.

### 3.3. build_job_silver hoặc build_fact_job_posting chờ lâu

Hai tác vụ dùng pool `jobs_etl_serial`. Kiểm tra **Admin → Pools** hoặc chạy lệnh sau.

```powershell
docker compose exec airflow-scheduler airflow pools list
```

Chỉ khi pool chưa tồn tại, tạo pool có một vị trí chạy.

```powershell
docker compose exec airflow-scheduler airflow pools set jobs_etl_serial 1 "Jobs ETL"
```

Nếu pool đã có, xem tác vụ nào đang chiếm vị trí. Cấu hình hiện tại giới hạn hai tác vụ toàn hệ thống và một tác vụ đang chạy trên mỗi DAG. Khi tác vụ trước kết thúc, tác vụ kế tiếp cần chuyển sang `running`. Nếu vẫn chờ, kiểm tra scheduler và trạng thái các tác vụ phụ thuộc.

<a id="bronze"></a>

## 4. Dữ liệu đầu vào và MinIO

### 4.1. Bronze thành công nhưng không có tin tuyển dụng

Trong log `load_job_postings`, tìm dòng `Bronze tracker: ... files, ... pending`. Nếu có tệp nhưng `0 pending`, có thể tất cả đã được xử lý. Nếu tổng số tệp bằng 0, mở MinIO Console và kiểm tra `bronze/job_posting/careerviet/` và `bronze/job_posting/timviec365/`.

[Đồng bộ tracker](../jobs/bronze/sync_job_tracker.py) chỉ phát hiện tệp đã có. Dữ liệu JSON trong `data/jobs/` không tự chuyển thành Parquet. Nếu có Parquet thô từ crawler, thay tên minh họa dưới đây bằng tên tệp thật.

```powershell
docker compose exec airflow-scheduler python -m jobs.bronze.upload_local_parquet --source careerviet --input data/jobs/careerviet.parquet --dry-run
```

Khi thấy `[DRY RUN OK]` và số dòng phù hợp, bỏ `--dry-run` để nạp tệp. Với nguồn còn lại, dùng `--source timviec365`. Lỗi `Silver schema detected` cho biết đã chọn dữ liệu qua xử lý. Hãy lấy đúng Parquet thô.

Chỉ cần chạy lại tác vụ đồng bộ tracker để nhận tệp mới nếu các bước Bronze khác đã hoàn tất. Kiểm tra lại tổng số tệp và `bronze/job_posting/metadata/file_tracker.parquet`.

### 4.2. RAW file not found hoặc thiếu dữ liệu theo năm

```powershell
docker compose exec airflow-scheduler ls -l /opt/airflow/data/education
docker compose exec airflow-scheduler ls -l /opt/airflow/data/economy
```

[Trình nạp tuyển sinh](../jobs/bronze/load_admissions.py) duyệt các năm 2019–2026 và đọc thêm `admission_dates.csv` ở tác vụ riêng. Kiểm tra tên tệp, thư mục bị lồng khi giải nén và tiêu đề cột. Không tạo tệp rỗng để bỏ qua lỗi thiếu dữ liệu.

> [!CAUTION]
> Tác vụ `load_economic_labour` của [DAG 01](../dags/01_bronze_ingestion.py) truyền `--allow-production-overwrite` và biến xác nhận ghi đè. Kiểm tra đầy đủ dữ liệu nguồn và sao lưu `s3a://bronze/economic` trước khi chạy lại tác vụ này.

### 4.3. AccessDenied, InvalidAccessKeyId hoặc SignatureDoesNotMatch

Kiểm tra endpoint và danh sách bucket từ máy bằng `python scripts/check_stack.py`. Trong Airflow, endpoint API là `http://minio:9000`. Cổng 9001 dành cho giao diện. Đối chiếu cặp biến `MINIO_ROOT_USER`, `MINIO_ROOT_PASSWORD` với cấu hình dịch vụ và quyền truy cập bucket.

Sau khi đồng bộ cấu hình, kiểm tra log webserver. [ensure_buckets.py](../scripts/ensure_buckets.py) chạy lúc webserver khởi tạo và kiểm tra ba bucket `bronze`, `silver`, `gold`. Xác nhận cả ba đều truy cập được trước khi chạy tiếp.

<a id="silver"></a>

## 5. Silver và trích xuất kỹ năng

### 5.1. Không tìm thấy checkpoint NER hợp lệ

Xem đường dẫn thực tế từ bên trong scheduler.

```powershell
docker compose exec airflow-scheduler ls -la /opt/airflow/data/nlp/models/round_003000/model
docker compose exec airflow-scheduler python -c "import os; print(os.getenv('JOBS_NER_MODEL'), os.getenv('JOBS_NORMALIZED_CACHE_FILE'))"
```

[clean_jobs.py](../jobs/silver/clean_jobs.py) chọn cách chạy theo biến môi trường. Nếu hai giá trị đều là `None`, chương trình dùng checkpoint mặc định.

- **Dùng NER** — Đặt đầy đủ `config.json`, trọng số và tokenizer của cùng một lần huấn luyện trong thư mục mô hình. Nếu lưu nơi khác, truyền `JOBS_NER_MODEL` bằng đường dẫn nhìn thấy từ container.
- **Dùng cache chuẩn hóa** — Chuẩn bị tệp SQLite đúng phiên bản, sau đó khai báo đường dẫn trong khối `x-airflow-env` của [docker-compose.yml](../docker-compose.yml), cùng cấp với `PYTHONPATH`.

```yaml
  JOBS_NORMALIZED_CACHE_FILE: /opt/airflow/data/kaggle/output/skill_normalized_cache.sqlite
```

Chỉ thêm biến vào `.env` chưa đủ nếu Compose chưa truyền nó cho Airflow. Khi không còn tác vụ đang chạy, áp dụng cấu hình bằng `docker compose up -d airflow-webserver airflow-scheduler`. Kiểm tra lại biến trong container và dòng log cho biết chế độ được chọn.

### 5.2. Cache SQLite không tương thích

| Thông báo trong log | Cách xử lý |
| --- | --- |
| `Unsupported normalized cache version` | Dùng đúng cache `skill-normalized-v4-trial` với `schema_version` bằng 1. Kiểm tra xem có chọn nhầm cache dự đoán NER hay không. |
| `Normalized cache source configuration mismatch` hoặc `Kaggle cache configuration mismatch` | Đối chiếu phiên bản model, mã NER, mã chuẩn hóa và các tham số tạo cache. Khôi phục bộ tương thích hoặc tạo lại cache. |
| `Missing normalized cache text` | Cache chưa bao phủ văn bản mới. Tạo lại cache cho dữ liệu hiện tại hoặc cấu hình xử lý tăng dần với checkpoint phù hợp. |
| `Incremental cache must differ from V4 cache` | Dùng tệp riêng có quyền ghi cho `JOBS_SKILL_INCREMENTAL_CACHE_FILE`. Giữ nguyên cache chuẩn hóa gốc. |
| `Normalized SQLite integrity failure` | Kiểm tra quá trình sao chép và khôi phục từ bản nguyên vẹn. Không sửa metadata để bỏ qua bước xác minh. |

### 5.3. Tác vụ check_* thất bại sau khi tạo bảng

Mở log tác vụ kiểm tra trong Airflow. Ghi lại tên bảng, cột, quy tắc, số dòng vi phạm và snapshot liên quan. Đối chiếu [jobs/dq/](../jobs/dq/) với dữ liệu nguồn và [danh mục ánh xạ](../configs/mappings/). Nếu sai dữ liệu, sửa nguồn hoặc bước tạo bảng rồi chạy lại bước đó trước khi kiểm tra lại.

Chỉ đi tiếp khi tác vụ kiểm tra thành công trên đúng phiên bản dữ liệu. Chạy lại riêng phần kiểm tra sẽ đọc lại kết quả cũ nếu bảng chưa được tạo lại.

<a id="gold"></a>

## 6. Gold, Spark và Trino

### 6.1. Silver changed during Gold hoặc Silver pointer changed

Gold chụp trạng thái `silver/jobs/latest.json` trước khi xử lý và [kiểm tra lại](../jobs/common/job_snapshot_state.py) trước khi xác nhận. Lỗi này cho biết Silver đã chuyển sang snapshot khác trong khoảng thời gian đó.

1. Kiểm tra các lượt chạy Silver và Gold, kể cả lệnh chạy tay ngoài Airflow. Chờ tiến trình ghi hiện tại kết thúc.
2. Kiểm tra snapshot mà `latest.json` trỏ tới và manifest đi kèm trong MinIO. Xác nhận `check_job_silver` đã thành công cho snapshot cần dùng.
3. Chạy lại bước Gold liên quan trên cùng snapshot ổn định, sau đó kiểm tra các tác vụ phụ thuộc. Không đổi con trỏ thủ công để đánh dấu thành công.

### 6.2. Spark báo ClassNotFoundException hoặc không đọc được s3a

Nếu thông báo nhắc tới `S3AFileSystem`, `DeltaSparkSessionExtension` hoặc `delta.DefaultSource`, kiểm tra thư viện Python và log dựng image.

```powershell
docker compose exec airflow-scheduler python -m pip show pyspark delta-spark
docker compose exec airflow-scheduler java -version
```

[Dockerfile Airflow](../docker/airflow/Dockerfile) dùng Java 17, PySpark 3.5.5 và Delta Spark 3.3.0. [download_jars.py](../docker/airflow/download_jars.py) chuẩn bị JAR khi dựng image. Nếu thiếu JAR, kiểm tra lỗi tải trong quá trình build và dựng lại image theo mục 2.3. Nếu log báo lỗi quyền truy cập S3, quay lại mục 4.3.

### 6.3. Trino báo Catalog not found, Schema not found hoặc Table not found

Từ PowerShell, kiểm tra ánh xạ dự kiến và mở trình truy vấn.

```powershell
docker compose exec airflow-scheduler python -m jobs.gold.register_trino --dry-run
docker compose exec trino trino
```

Lệnh `--dry-run` chỉ in kế hoạch. Chạy từng câu SQL bên dưới trong Trino CLI và dừng ở bước đầu tiên bị lỗi.

```sql
SHOW CATALOGS;
SHOW SCHEMAS FROM delta;
SHOW TABLES FROM delta.jobs;
SELECT COUNT(*) AS so_dong FROM delta.jobs.fact_job_posting;
```

| Kết quả | Bước xử lý |
| --- | --- |
| Thiếu catalog `delta` | Kiểm tra `TRINO_CATALOG_DIR` và tệp [delta.properties](../docker/trino/catalog/delta.properties) được gắn vào `/etc/trino/catalog`. Xem log `docker compose logs --tail 100 trino`. |
| Trino không liên lạc được Hive Metastore | Kiểm tra `docker compose logs --tail 100 hive-metastore postgres` và địa chỉ nội bộ `thrift://hive-metastore:9083`. |
| Có catalog nhưng thiếu bảng | Kiểm tra tác vụ tạo bảng Gold và `_delta_log` tại thư mục bảng. Khi dữ liệu đã hợp lệ, chạy lại tác vụ `register_trino` của 03. |
| Tìm bảng kinh tế trong `delta.economy` không thấy | Tên schema mặc định là `delta.economic`. Thử `SHOW TABLES FROM delta.economic`. |
| Đọc được bảng nhưng số dòng bằng 0 | Đối chiếu số liệu Bronze, snapshot Silver và điều kiện lọc của bảng Gold. Kiểm tra bảng có dữ liệu trước khi xử lý giao diện. |

Nếu log báo `Use the table directory, not its _delta_log subdirectory`, sửa đường dẫn đăng ký về thư mục gốc của bảng, ví dụ `s3a://gold/jobs/fact_job_posting`.

<a id="dashboard"></a>

## 7. Streamlit và Superset

### 7.1. Streamlit mở được nhưng danh sách nghề trống

[Ứng dụng](../streamlit_app/app.py) nối tin tuyển dụng với hai bảng nghề nghiệp. Kiểm tra trên Trino.

```sql
SHOW TABLES FROM delta.jobs LIKE '%occupation%';
```

Cần có cả `dim_occupation` và `bridge_job_occupation` trong schema `delta.jobs`. Bảng `delta.economic.dim_occupation` thuộc nhóm dữ liệu khác.

- **Nếu chưa có dữ liệu nghề trên MinIO**, kiểm tra [bộ ánh xạ nghề](../data/kaggle/occupation_v4/), truyền `JOBS_OCCUPATION_ENABLED: "1"` vào `x-airflow-env`, áp dụng Compose và chạy lại bước tạo bảng tuyển dụng của Gold khi đầu vào đã sẵn sàng.
- **Nếu đã có bảng Delta nhưng Trino chưa thấy**, kiểm tra `DOMAIN_TABLES['jobs']` trong [register_trino.py](../jobs/gold/register_trino.py). Phiên bản này chưa liệt kê hai bảng nghề. Cần bổ sung ánh xạ hoặc đăng ký riêng đúng hai thư mục bảng trước khi truy vấn lại.

Khi cả hai bảng đã xuất hiện, kiểm tra số tin nối được với danh mục nghề bằng truy vấn sau.

```sql
SELECT COUNT(DISTINCT j.job_id) AS so_tin_co_nghe
FROM delta.jobs.fact_job_posting AS j
JOIN delta.jobs.bridge_job_occupation AS b
  ON j.job_fact_key = b.job_fact_key AND j.job_id = b.job_id
JOIN delta.jobs.dim_occupation AS o
  ON b.occupation_id = o.occupation_id
WHERE j.seen_in_silver = TRUE;
```

Nếu kết quả bằng 0, kiểm tra mức độ khớp giữa bộ ánh xạ nghề và snapshot tuyển dụng hiện tại.

### 7.2. Superset đăng nhập được nhưng biểu đồ không có dữ liệu

[Script khởi tạo](../docker/superset/register_database.py) tạo kết nối `Vietnam Lakehouse` tới PostgreSQL bằng tài khoản `bi_reader`. Trước khi sửa dashboard, mở dataset để xem chính xác kết nối, schema, bảng hoặc view mà biểu đồ dùng.

1. Kiểm tra kết nối trong Superset và thử truy vấn dataset trong SQL Lab.
2. Nếu chỉ thấy dữ liệu ở Trino, kiểm tra bước đưa dữ liệu đến nguồn mà dataset thực sự sử dụng. Đăng ký bảng ở Trino không tự tạo bảng tương ứng trong PostgreSQL.
3. Nếu dữ liệu có trong SQL Lab, kiểm tra bộ lọc thời gian, cột ngày, quyền đọc và liên kết dataset sau khi nhập ZIP. Xác nhận bằng một biểu đồ có kỳ dữ liệu đã biết.

<a id="dag-04-05"></a>

## 8. DAG 04 và 05 cần bổ sung mã nguồn

Các vấn đề dưới đây được xác định từ mã tại phiên bản ghi ở đầu tài liệu. Khởi động lại Docker đơn thuần sẽ không bổ sung các tệp còn thiếu.

### 8.1. DAG 04 báo thiếu dq.gold_integrity hoặc stage_publication

[Module công bố](../jobs/gold/publish_analytics.py) nhập `dq.gold_integrity`, nhưng chưa có `jobs/dq/gold_integrity.py`. [DAG 04](../dags/04_publish_analytics.py) còn gọi `stage_publication` mà module hiện tại chưa định nghĩa.

Khôi phục đúng phiên bản của các module công bố hoặc đồng bộ các hàm mà DAG gọi. Sau khi xử lý lỗi import, kiểm tra tham số `batch_id`, `period` và `as_of` theo lô thực tế. Dùng ngày ISO dạng `YYYY-MM-DD` cho `as_of`. Nếu tác vụ `wait_for_accepted_sources` chờ lâu, đối chiếu trạng thái các nguồn `reference`, `education`, `jobs`, `economy` theo [publication.json](../configs/publication.json).

### 8.2. DAG 05 báo No module named jobs.inputs hoặc jobs.publish

[run.py](../jobs/machine_learning/run.py) cần `SQL`, `connect`, `query` từ `jobs.inputs` và `publish` từ `jobs.publish`. Cả hai module đều chưa có trong cây mã nguồn đang xét. Khôi phục các module của dự án hoặc sửa import tới đúng phần triển khai. Không cài gói trùng tên tùy ý từ PyPI.

Sau khi sửa, kiểm tra khả năng nạp chương trình mà chưa chạy dự báo.

```powershell
docker compose exec airflow-scheduler python -m jobs.machine_learning.run --help
```

Khi lệnh hiển thị trợ giúp và `03_gold_analytics.register_trino` đã thành công, có thể thử DAG 05. Đối chiếu log của lượt chạy với thư mục `data/ml/outlook_2027/<run_id>/` và tệp `_SUCCESS` tương ứng.

## 9. Thông tin cần ghi lại nếu lỗi còn lặp lại

- Phiên bản mã nguồn từ `git rev-parse --short HEAD`, thời điểm lỗi và lệnh vừa chạy.
- Tên dịch vụ hoặc bộ ba `dag_id`, `task_id`, `run_id`.
- Ngoại lệ đầu tiên cùng khoảng 20 dòng log xung quanh và kết quả `docker compose ps -a`.
- Tên bucket, bảng hoặc mã snapshot liên quan, các bước đã thử và kết quả từng bước.

Che thông tin đăng nhập, token và dữ liệu cá nhân trong log. Không gửi tệp `.env` hoặc toàn bộ chuỗi kết nối.
