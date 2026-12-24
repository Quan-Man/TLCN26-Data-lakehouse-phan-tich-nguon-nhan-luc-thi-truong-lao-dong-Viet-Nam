# Xác minh nguồn dữ liệu Dashboard V7.1

Ngày 22/12/2026 · Một dashboard, 7 tab, 23 chart · Đối chiếu ZIP, Git, dữ liệu trên đĩa, MinIO và Trino ở chế độ chỉ đọc.

## Kết luận

**Dashboard trỏ đến kho dữ liệu của nhóm.** Đã kiểm tra cả 10 virtual dataset trên một kết nối Trino và 15 bảng Delta. Không có chart dùng database examples của Superset. Không phát hiện bản ghi khớp bộ giả lập DEMO001–004 hoặc chart có đủ căn cứ gắn FAKE. Vẫn có dữ liệu từng xuất hiện trong thư mục sample và thiếu chứng từ đầu nguồn của hai miền CSV. Không thể chứng nhận toàn bộ kho là dữ liệu thật.

|Trạng thái|Số chart|Số thứ tự hiện tại|
|---|---:|---|
|REAL|5|01, 02, 10, 11, 13|
|DERIVED|6|03, 12, 19–22|
|MODEL_OUTPUT|1|23|
|FAKE|0|Không xác nhận trường hợp nào|
|UNKNOWN|11|04–09, 14–18|

Phân loại theo đại lượng chính, mỗi chart tính đúng một lần. REAL là đếm trực tiếp tin hoặc doanh nghiệp có bằng chứng thu thập và đối chiếu được nguồn. Chuẩn hóa nhãn và đếm phân biệt vẫn thuộc nhóm này. DERIVED là lương giữa khoảng hoặc liên kết kỹ năng qua xử lý trên tin đã truy vết. MODEL_OUTPUT yêu cầu xác minh tập đầu vào được mô hình đã chọn sử dụng. UNKNOWN áp dụng khi ít nhất một miền quyết định nội dung chart thiếu bằng chứng gốc, kể cả khi phép tổng hợp đúng. REAL không xác nhận nhà tuyển dụng đã thực sự tuyển hay mọi thông tin đăng đều chính xác.

## Bảng xác minh toàn bộ chart

Số thứ tự theo thứ tự đọc trong cây TAB. Tất cả dòng dùng `databases/Trino.yaml`. Đường dẫn trong ZIP tính từ `dashboard_export_v7_1/`. Mỗi dòng dẫn tới bằng chứng chi tiết bên dưới.

|STT|Tên chart|Virtual Dataset|Catalog.Schema.Table|Nguồn dữ liệu gốc|Trạng thái xác minh|Có dấu hiệu fake data không|Bằng chứng|
|---:|---|---|---|---|---|---|---|
|01|Tổng số tin tuyển dụng|`v7_jobs`|`delta.jobs.fact_job_posting`<br>`delta.shared.dim_location`<br>`delta.jobs.dim_company`|CareerViet và Timviec365|REAL|Không thấy dấu DEMO. Có URL từng ở sample|J · `charts/tab_chart_01.yaml`|
|02|Doanh nghiệp tuyển dụng|`v7_jobs`|`delta.jobs.fact_job_posting`<br>`delta.shared.dim_location`<br>`delta.jobs.dim_company`|CareerViet và Timviec365|REAL|Không thấy dấu DEMO. Có URL từng ở sample|J · `charts/tab_chart_02.yaml`|
|03|Lương trung vị (triệu đồng)|`v7_jobs`|`delta.jobs.fact_job_posting`<br>`delta.shared.dim_location`<br>`delta.jobs.dim_company`|CareerViet và Timviec365|DERIVED|Không thấy dấu DEMO. Có URL từng ở sample|J · `charts/tab_chart_03.yaml`|
|04|Trường khảo sát|`v71_survey_schools`|`delta.education.fact_admission`<br>`delta.education.dim_university`|CSV tuyển sinh 2019–2026|UNKNOWN|Thiếu hồ sơ trường, có giao với sample 2025|E · `charts/tab_chart_04.yaml`|
|05|Lực lượng lao động và việc làm (nghìn người)|`v7_economic`|`delta.economic.fact_economic_statistics`<br>`delta.shared.dim_date`<br>`delta.shared.dim_location`<br>`delta.economic.dim_economic_indicator`<br>`delta.economic.dim_industry`|CSV kinh tế 05, 06|UNKNOWN|Không thấy cờ giả, thiếu bản công bố|K · `charts/tab_chart_05.yaml`|
|06|Cơ cấu lao động theo ngành (%)|`v7_economic`|`delta.economic.fact_economic_statistics`<br>`delta.shared.dim_date`<br>`delta.shared.dim_location`<br>`delta.economic.dim_economic_indicator`<br>`delta.economic.dim_industry`|CSV kinh tế 16|UNKNOWN|Không thấy cờ giả, thiếu bản công bố|K · `charts/tab_chart_06.yaml`|
|07|Tỷ lệ thất nghiệp (%)|`v7_economic`|`delta.economic.fact_economic_statistics`<br>`delta.shared.dim_date`<br>`delta.shared.dim_location`<br>`delta.economic.dim_economic_indicator`<br>`delta.economic.dim_industry`|CSV kinh tế 07|UNKNOWN|Không thấy cờ giả, thiếu bản công bố|K · `charts/tab_chart_07.yaml`|
|08|Lao động qua đào tạo (%)|`v7_economic`|`delta.economic.fact_economic_statistics`<br>`delta.shared.dim_date`<br>`delta.shared.dim_location`<br>`delta.economic.dim_economic_indicator`<br>`delta.economic.dim_industry`|CSV kinh tế 17|UNKNOWN|Không thấy cờ giả, thiếu bản công bố|K · `charts/tab_chart_08.yaml`|
|09|Thu nhập bình quân (nghìn đồng/tháng)|`v7_economic`|`delta.economic.fact_economic_statistics`<br>`delta.shared.dim_date`<br>`delta.shared.dim_location`<br>`delta.economic.dim_economic_indicator`<br>`delta.economic.dim_industry`|CSV kinh tế 08|UNKNOWN|Không thấy cờ giả, thiếu bản công bố|K · `charts/tab_chart_09.yaml`|
|10|10 địa phương có nhiều tin nhất|`v7_jobs`|`delta.jobs.fact_job_posting`<br>`delta.shared.dim_location`<br>`delta.jobs.dim_company`|CareerViet và Timviec365|REAL|Không thấy dấu DEMO. Có URL từng ở sample|J · `charts/tab_chart_10.yaml`|
|11|Trình độ học vấn trong tin tuyển dụng|`v7_jobs`|`delta.jobs.fact_job_posting`<br>`delta.shared.dim_location`<br>`delta.jobs.dim_company`|CareerViet và Timviec365|REAL|Không thấy dấu DEMO. Có URL từng ở sample|J · `charts/tab_chart_11.yaml`|
|12|Lương theo trình độ (triệu đồng)|`v7_jobs`|`delta.jobs.fact_job_posting`<br>`delta.shared.dim_location`<br>`delta.jobs.dim_company`|CareerViet và Timviec365|DERIVED|Không thấy dấu DEMO. Có URL từng ở sample|J · `charts/tab_chart_12.yaml`|
|13|10 doanh nghiệp có nhiều tin nhất|`v71_company_labels`|`delta.jobs.fact_job_posting`<br>`delta.shared.dim_location`<br>`delta.jobs.dim_company`|CareerViet và Timviec365|REAL|Không thấy dấu DEMO. Có URL từng ở sample|J · `charts/tab_chart_13.yaml`|
|14|Chỉ tiêu tuyển sinh theo năm|`v7_education`|`delta.education.fact_admission`<br>`delta.education.dim_major`<br>`delta.education.dim_university`|CSV tuyển sinh 2019–2026|UNKNOWN|Thiếu hồ sơ trường, có giao với sample 2025|E · `charts/tab_chart_14.yaml`|
|15|Chỉ tiêu theo nhóm ngành năm 2026|`v7_education`|`delta.education.fact_admission`<br>`delta.education.dim_major`<br>`delta.education.dim_university`|CSV tuyển sinh 2026|UNKNOWN|Thiếu hồ sơ trường|E · `charts/tab_chart_15.yaml`|
|16|Lương đăng tuyển và thu nhập thống kê (triệu đồng)|`v7_regional`|`delta.jobs.fact_job_posting`<br>`delta.economic.fact_economic_statistics`<br>`delta.economic.dim_economic_indicator`<br>`delta.shared.dim_date`<br>`delta.shared.dim_location`|Timviec365 2025 và CSV 08|UNKNOWN|Thiếu xác nhận nguồn thu nhập|J, K · `charts/tab_chart_16.yaml`|
|17|Chỉ tiêu tuyển sinh và lao động qua đào tạo theo địa phương|`v71_education_economy`|`delta.education.fact_admission`<br>`delta.economic.fact_economic_statistics`<br>`delta.shared.dim_date`<br>`delta.economic.dim_economic_indicator`<br>`delta.shared.dim_location`|Tuyển sinh 2025 và CSV 17|UNKNOWN|Có giao sample 2025|E, K · `charts/tab_chart_17.yaml`|
|18|Tỷ trọng tin tuyển dụng và chỉ tiêu đào tạo theo nhóm ngành (%)|`v7_gap`|`delta.ml.ml_training_gap`<br>`delta.ml.ml_runs`|Tin và chỉ tiêu 2025 qua gap|UNKNOWN|Đầu vào tuyển sinh có giao sample|J, E, M · `charts/tab_chart_18.yaml`|
|19|Cơ cấu liên kết tin và kỹ năng|`v71_skill_pairs`|`delta.jobs.fact_job_skill`<br>`delta.jobs.dim_skill`|Văn bản tin và liên kết kỹ năng lịch sử|DERIVED|Không thấy DEMO, có liên kết cũ|J, S · `charts/tab_chart_19.yaml`|
|20|15 kỹ năng được nhiều tin đề cập nhất|`v71_skill_pairs`|`delta.jobs.fact_job_skill`<br>`delta.jobs.dim_skill`|Văn bản tin và liên kết kỹ năng lịch sử|DERIVED|Không thấy DEMO, có liên kết cũ|J, S · `charts/tab_chart_20.yaml`|
|21|10 kỹ năng cứng theo số tin|`v71_skill_pairs`|`delta.jobs.fact_job_skill`<br>`delta.jobs.dim_skill`|Văn bản tin và liên kết kỹ năng lịch sử|DERIVED|Không thấy DEMO, có liên kết cũ|J, S · `charts/tab_chart_21.yaml`|
|22|10 kỹ năng mềm theo số tin|`v71_skill_pairs`|`delta.jobs.fact_job_skill`<br>`delta.jobs.dim_skill`|Văn bản tin và liên kết kỹ năng lịch sử|DERIVED|Không thấy DEMO, có liên kết cũ|J, S · `charts/tab_chart_22.yaml`|
|23|Số tin theo ngành từ tháng 12/2025 đến tháng 03/2026|`v7_forecast`|`delta.ml.ml_labor_demand_forecast`<br>`delta.ml.ml_runs`|Tin Timviec365 năm 2025, trung bình trượt|MODEL_OUTPUT|Dự báo có đầu vào được kiểm chứng|J, M · `charts/tab_chart_23.yaml`|

## Kiểm tra gói và kết nối

- `metadata.yaml` loại Dashboard, version 1.0.0. Mỗi `charts/*.yaml` phân giải qua dataset_uuid đến đúng `datasets/Trino/*.yaml`. Tất cả database_uuid khớp database Trino của gói. URI đã được kiểm tra theo driver, tên dịch vụ nội bộ, cổng và catalog, không chép thông tin kết nối. Không đọc mật khẩu hoặc cấu hình bí mật vào báo cáo. Cấu hình dùng catalog delta với schema mặc định default, mọi quan hệ trong SQL được định danh đủ ba thành phần.
- `v71_education_economy` khai báo schema metadata jobs dù dùng education, economic và shared. `v7_regional` cũng đặt jobs cho truy vấn liên miền. Không thấy đọc nhầm bảng vì SQL chỉ rõ catalog và schema. Không thay đổi cấu hình này.
- Không có FROM/ JOIN tới examples, bảng demo, test, đường dẫn file, CSV trực tiếp hoặc bảng mock. Không có khối VALUES hay SELECT số liệu minh họa trong 10 dataset. Có đúng một UNION ALL tại v7_forecast nối số tin tháng gốc với dự báo cùng run. Không coi đây là tạo mẫu.
- Các hằng số có vai trò bộ lọc năm, mã chỉ báo, mốc nhóm lương, đổi đơn vị, phân vị, giới hạn top và ngưỡng ít nhất 10 mẫu lương. v71_company_labels có ánh xạ viết tắt tên doanh nghiệp. KPI dùng COUNT DISTINCT và approx_percentile. Không phát hiện giá trị KPI điền sẵn. 23 query_context đều null. Đã đọc cả params và kiểm tra metric SQL. Trong 8 khối Markdown chỉ có phạm vi, mốc thời gian, địa giới 63 tỉnh thành và mô tả phương pháp. Tiêu đề năm cố định có thể cũ đi khi run thay đổi.
- Không thấy CSV nhúng trong ZIP. Dữ liệu CSV đầu nguồn kinh tế và tuyển sinh vẫn cần kiểm chứng độc lập. Kiểm tra là trên gói và môi trường Trino của repository. Không kiểm tra một dashboard đã import ở máy chủ khác.

## Lịch sử dữ liệu thử nghiệm

1. Git `09c71f8:jobs/demo_pipeline.py` đọc sample_data/job_postings.json, ghi vùng demo/job_postings ở Bronze và Silver, demo/job_counts ở Gold và PostgreSQL. `09c71f8:data/sample/job_postings.json` có 5 dòng, DEMO001 lặp, DEMO004 có nhãn Invalid sample. File dữ liệu bị bỏ tại 065d2d3, script bị bỏ tại 9ea01ce. `scripts/verify.py:1–27` và `docker-compose.yml:241–262` còn tham chiếu công cụ thử nghiệm. Đường dẫn đích trong script khác bảng Dashboard. Không chạy các lệnh demo.
2. Git `6474ae5:data/sample/` chứa cả dữ liệu có vẻ là bản trích từ nghiệp vụ. File CareerViet cũ có 2.242 URL riêng trên careerviet.vn, 642 URL cũng có trong Silver hiện hành. File tuyển sinh cũ có 936 dòng năm 2025 và 1.000 dòng rỗng. Hai file bị bỏ ở 09c71f8. Tên thư mục và các dòng trùng không chứng minh nội dung do máy tạo hoặc đường nạp trực tiếp từ thư mục sample.
3. Liệt kê MinIO chỉ đọc tại thời điểm kiểm tra thấy 249 object Bronze, 347 Silver, 199 Gold. Không thấy thành phần đường dẫn khớp demo, test, sample, fake, mock, synthetic. Đây không phải lịch sử đầy đủ của mọi object đã bị xóa hoặc ghi đè.
4. Trino time travel trên fact_job_posting v0, v1, v2 lần lượt có 10.148, 17.508, 17.508 dòng. Không có miền URL ngoài careerviet.vn và timviec365.vn hoặc dấu DEMO001–004, Invalid sample, example.com, localhost, synthetic, dummy, fake job, mock job hay test data trong ID, URL, tiêu đề được quét. 17 tin có từ test/testing/tester mang nội dung công việc kiểm thử. Ba tiêu đề có Sample Room hoặc Sample Material. Một tên công ty chứa TEST là DYNAMIC TEST SOLUTIONS VIỆT NAM với 3 tin. Chưa có căn cứ coi những từ này là dấu giả lập.
5. Không có bằng chứng demo từng ghi vào các bảng đang dùng. Không thể loại trừ mọi lần ghi trước phiên bản Delta đầu tiên còn truy cập được, dữ liệu thử nghiệm không mang dấu hiệu nhận biết, hoặc cách tạo thủ công trước khi CSV vào Git.

## J · Tuyển dụng và các trường dùng phân tích

Nguồn `data/jobs/*raw*.json`, dữ liệu crawler và Bronze Parquet → `jobs/bronze/load_job_posting.py`, `jobs/bronze/sync_job_tracker.py`, `jobs/common/job_parquet.py` → `jobs/silver/clean_jobs.py` → `jobs/gold/build_jobs_gold.py` và `jobs/gold/register_trino.py`. Xem cấu hình `configs/sources.yml` và `dags/01_bronze_ingestion.py:33`. Task hiện tại đồng bộ tracker, không tự chứng minh toàn bộ các đợt thu thập trước đó.

- Cả 4 tệp JSON có bản original.json khớp từng byte trong Bronze cục bộ. 5.076 tin gốc JSON khớp cặp ID nguồn và URL. Với 12.666 dòng Parquet Bronze trên MinIO, dấu vân tay ID nguồn, URL và tiêu đề khớp tập bản ghi Parquet trong state/winners.jsonl. Sau khử trùng còn 12.432 tin nhóm này.
- `data/silver/jobs/snapshots/20261217T185252_ff3b2f2da249/` có 17.430 tin hiện hành. Bổ sung 78 tin lịch sử từ `20261130T093350_f0a2609cc9bd/` theo job_id. Đối chiếu source_file và source_record_index về state/winners.jsonl xác nhận ID nguồn và URL của cả 17.508 tin. Từng dấu vân tay job_id ghép với URL, tiêu đề, ngày đăng, company_id, education_level, primary_location_id và salary_midpoint_vnd đều khớp Gold. Đã dùng nhánh IS NULL trước format vì Trino format số null có thể trả chuỗi. 9.498 tin có lương giữa khoảng, không có sai khác so với trung bình hai cận ở các dòng kiểm tra được.
- CareerViet 15.779 tin từ 15/09/2026 đến 11/12/2026 với 682 ngày đăng thiếu. Timviec365 1.729 tin từ 30/04/2018 đến 11/12/2026. Năm 2025 chỉ có 957 tin Timviec365, không đại diện toàn thị trường. Chart 16 còn phụ thuộc nguồn thu nhập thống kê. Cột lương đăng tuyển chưa xác minh kỳ trả đồng nhất.

## S · Kỹ năng

`jobs/silver/clean_jobs.py:1308–1374` và `jobs/gold/build_fact_job_skill.py:174–206` cho thấy Gold giữ lại bằng chứng lịch sử ngoài Silver hiện hành. Có 138.184 cặp trong snapshot hiện hành và 334 cặp từ 78 tin lịch sử. Dấu vân tay hợp nhất theo job_id và skill_id khớp 138.518 cặp Trino. 334 dòng cũ có raw_skill_text và 119 mã khớp `configs/mappings/skill_dictionary.csv`. Không đồng nhất tất cả kết quả với NER. Đây là dữ liệu dẫn xuất từ tin có nguồn truy vết, không bảo đảm mỗi nhãn kỹ năng đúng hoặc bắt buộc.

## E · Giáo dục

`data/education/admission_2019.csv` đến `admission_2026.csv` → `jobs/bronze/load_admissions.py:236–242` → Bronze education/university_admissions → `jobs/silver/clean_admissions.py:325,422` → Silver education/admissions → `jobs/gold/build_education_gold.py` → delta.education.fact_admission.

- 7.081 dòng với 21 mã trường mỗi năm. Tệp và Bronze khớp theo mã trường, mã ngành, tên chương trình, năm và chỉ tiêu thô. Tập raw_id Bronze khớp source_raw_id Silver. admission_id Silver khớp Gold. Không tìm thấy tên trường hoặc ngành mang dấu thử nghiệm rõ. Dữ liệu không có liên kết đến thông báo chính thức trên từng dòng. admission_dates.csv chỉ cung cấp ngày.
- 2019–2026 có lần lượt 774, 816, 859, 893, 829, 893, 936, 1.081 dòng. 2025 tổng quota_total_contribution là 93.165, 2026 là 101.808. Dữ liệu chỉ tiêu chung được xử lý tại Gold.
- So với `6474ae5:data/sample/admission_2025.csv`, 65 dòng trùng toàn bộ trường CSV, 786/936 trùng theo bộ mã trường, mã ngành, năm, chỉ tiêu sau khi chuẩn hóa chữ và khoảng trắng, tính cả số lần xuất hiện. 779 dòng còn trùng khi thêm tên chương trình. Chưa xác minh được bản nào là nguồn của bản nào. Liên quan trực tiếp 04, 14, 17, 18. Chart 15 lọc 2026 nên không áp dấu trùng năm 2025 cho chart này. Cần đề án hoặc thông báo tuyển sinh theo trường và năm để xác nhận giá trị gốc.

## K · Kinh tế

`data/economy/*.csv` → `jobs/bronze/load_economic_labour.py:27–57` → `jobs/silver/clean_economic.py:102–134` → `jobs/gold/build_economy_gold.py:97–117` → delta.economic.fact_economic_statistics. `configs/sources.yml` còn mô tả XLSX, trong khi `dags/01_bronze_ingestion.py:63–66`, loader CSV và metadata Bronze chứng minh luồng quan sát dùng CSV.

- 805 raw_id Bronze bao phủ toàn bộ source_raw_id Silver. 8.976 ID thống kê Silver khớp source_statistic_id Gold. Cả 3.696 giá trị của sáu chuỗi dùng trên dashboard đều khớp CSV theo chỉ báo, năm, địa phương hoặc ngành sau chuẩn hóa alias. Dữ liệu năm 2015–2025 gắn trạng thái ACTUAL. Không thấy ghi chú chứa dấu demo, fake, mock, synthetic, sample hoặc dummy.
- `5_luc_luong_lao_dong.csv`, `6_co_viec_lam.csv`, `7_that_nghiep.csv`, `8_thu_nhap.csv`, `17_dao_tao.csv` mỗi tệp 693 giá trị theo địa phương. `16_co_cau_lao_dong.csv` dùng 231 giá trị share theo ngành. Các tệp mô tả chỉ tiêu nhưng chưa có bằng chứng kiểm chứng toàn bộ số liệu với bản phát hành gốc của cơ quan thống kê. Vì vậy các chart 05–09, 16 và 17 vẫn là UNKNOWN về tính xác thực đầu nguồn.

## M · Kiểm tra đầu vào và đầu ra ML

`dags/05_machine_learning.py` và `jobs/machine_learning/inputs.py:8–60` trích xuất Gold. Cả hai run chọn theo model_selection, status completed, created_at và run_id giảm dần. Đã so từng byte bốn file trong `data/ml_inputs/20261219T061959/` với cả hai thư mục `data/ml_results/<run_id>/inputs/`. Cả tám phép so sánh khớp. Đây là bản trích dữ liệu, không phải truy vấn CSV trong dashboard.

|Tệp|Dòng|Đối chiếu với Trino|
|---|---:|---|
|jobs.csv|16.826|job_fact_key, tiêu đề, ngày đăng, nguồn trên tin có ngày. Khớp riêng 957 dòng năm 2025.|
|education.csv|7.081|admission_fact_key, năm, university_key, quota, quota_group_id|
|economy.csv|8.976|Năm, chỉ báo, địa phương, ngành, nghề, giá trị 6 chữ số thập phân|
|skills.csv|138.518|job_fact_key và skill_id|

**Chart 18** · Run gap `f8decafa095a417c94ed72ac31da190f`, mapping `candidate-local-groups-2025-title-review-v3`. Tệp ml_mapping_coverage.csv có 785 tin phân nhóm trong 957 tin năm 2025. Chỉ tiêu trực tiếp là 92.925 do bỏ nhóm dùng chung. Đối chiếu ml_training_gap.csv với bảng 8 dòng theo mã nhóm, hai mẫu số thành phần và hai tỷ trọng làm tròn 8 chữ số khớp. Đây là so sánh dẫn xuất theo `jobs/machine_learning/gap.py:17–36`, chưa đủ chứng cứ cho đầu nguồn chỉ tiêu nên xếp UNKNOWN.

**Chart 23** · Run forecast `bda67041274e41fcb9e2475ae058e516`, cùng mapping. Tập quan sát 01–12/2025 gồm 956 tin từ đầu vào Parquet và 1 tin từ JSON. Cấu hình mapping_approved=true, crawl_coverage_verified=false và economy_series rỗng. Mô hình đã chọn moving_average_3 dùng rolling3 của số tin, xem `jobs/machine_learning/forecast.py:119–125`. Không lấy dữ liệu đào tạo hay chỉ báo kinh tế làm giá trị dự đoán của nhánh này. Đối chiếu ml_labor_demand_forecast.csv khớp 24 hàng theo mã nhóm, tháng gốc, tháng dự báo, forecast_postings và last_month_postings ở 4 chữ số thập phân. Mỗi tháng 01–03/2026 có tổng dự báo 43 tin. Giá trị lặp phù hợp công thức, không phải căn cứ gắn fake. Dashboard ghép tháng quan sát 12/2025 với ba tháng dự báo. Mốc tĩnh trên giao diện có thể lệch khi có run mới.

## Các bảng và lịch sử ghi

Đã đọc delta.information_schema.columns, COUNT(*) và các bảng $history liên quan trên Trino. Chính sách đăng ký được mô tả trong `jobs/gold/register_trino.py:22–35`. Không có catalog Superset examples trong kết nối truy vấn, chỉ thấy delta và system.

|Bảng Delta|Dòng|Vai trò hoặc phiên bản quan sát|
|---|---:|---|
|jobs.fact_job_posting|17.508|v0–2, WRITE và hai MERGE, 30/11–18/12/2026|
|jobs.fact_job_skill|138.518|v0–4, WRITE và bốn MERGE, 30/11–18/12/2026|
|jobs.dim_company|4.129|Tên doanh nghiệp|
|jobs.dim_skill|7.803|Từ điển gồm cả mã không dùng|
|education.fact_admission|7.081|v0 WRITE, 30/11/2026|
|education.dim_university|21|Trường trong khảo sát|
|education.dim_major|282|Nhóm ngành|
|economic.fact_economic_statistics|8.976|v0 WRITE, 30/11/2026|
|economic.dim_economic_indicator|48|Mã, đơn vị chỉ báo|
|economic.dim_industry|25|Ngành|
|shared.dim_location|65|Khóa địa phương dùng chung|
|shared.dim_date|5.845|Kỳ thống kê|
|ml.ml_runs|3|v0–3, 19/12/2026|
|ml.ml_training_gap|8|v0–1, 19/12/2026|
|ml.ml_labor_demand_forecast|24|v0–1, 19/12/2026|

### Phương pháp kiểm tra và giới hạn

So sánh dấu vân tay theo đa tập để không phụ thuộc thứ tự dòng. Trên hai phía, nối các trường đã chọn theo cùng định dạng, SHA-256 từng dòng, chuyển hex in hoa, sắp xếp, ghép và SHA-256 lần cuối. Ví dụ đối với mã tin, kết quả là `4b9b515462abe0f1298d4f4e7a4002dfb4e59f79d7a466f0288113cd0f10ac80`.

```sql
WITH keys AS (
  SELECT to_hex(sha256(to_utf8(job_id))) AS h
  FROM delta.jobs.fact_job_posting
)
SELECT count(*), lower(to_hex(sha256(to_utf8(array_join(array_agg(h ORDER BY h), '')))))
FROM keys
```

Các phép khớp ở cấp cột đã nêu không xác minh toàn bộ trường khác, thông tin gốc ngoài hệ thống hoặc mọi phiên bản đã mất. Không có lý do tự động xóa dữ liệu. Bước ưu tiên để giải quyết UNKNOWN là đối chiếu tài liệu công bố với CSV, đặc biệt nguồn lịch sử tuyển sinh 2025.

## Hai biểu đồ được yêu cầu loại bỏ

Đã truy tên trong position và liên kết meta.uuid tới chart YAML của `Labor_Market_Dashboard_V7.1.before_tabs.zip`. Cả hai đã bị loại trước lần kiểm tra này.

|Tên cũ|UUID cũ|Dataset cũ|
|---|---|---|
|21.2 · Độ phủ kỹ năng theo nguồn tin|`c3c4804f-89ff-4fab-a326-dcf535571c26`|`v71_skill_counts`|
|21.4 · Đánh giá NER trên 84 văn bản đã gán nhãn|`1c0201ba-331c-4204-a899-c45742b6a1d1`|`v71_ner_validation`|

Trong V7.1 hiện tại, chart 21 và 22 là top kỹ năng cứng và mềm. Không có 21.2 hoặc 21.4 trong chart, vị trí, cấu hình, phạm vi lọc hoặc dataset. Không thay hai chart này bằng hai đối tượng khác. Dataset validation chứa VALUES ở bản cũ không còn trong gói 7 tab.

- Bản sao nguyên trạng `Labor_Market_Dashboard_V7.1.before_verification.zip` có SHA-256 `52566159b82cb1637f41f77e9e9e8fa8a9745b0dded86a91e38583aa5d9d99c7`.
- Bản xuất lại `Labor_Market_Dashboard_V7.1.zip` có SHA-256 `b987e7f28e530d1b29d7cdfc10df7b7d5b52b833a5146b7c2acde0281733ce54`.
- Trước và sau đều có 23 chart, 10 dataset, 1 database, 1 dashboard. Không giảm thêm 2 vì không có hai chart mục tiêu. Không có chart hay dataset dư. Kiểm tra CRC, 36 YAML với khóa duy nhất, JSON serialize/parse, 35 UUID tài sản, đủ đường liên kết và phạm vi của 3 Native Filter đều đạt. Các tab lần lượt có 4, 5, 4, 2, 3, 4, 1 chart. Không có hàng rỗng. GRID_ID dự phòng được giữ đúng cấu trúc tab cấp cao nhất.
- So sánh từng byte nội dung đã giải nén của 36 tệp đều khớp trước và sau, bao gồm CSS, header, SQL, metric, bộ lọc và vị trí. Chỉ đóng gói lại. Không import Superset, không sửa pipeline hoặc chạy lại công việc, không thay đổi dữ liệu trong Lakehouse.

## Chỉ mục câu lệnh SQL đã đọc

### v71_company_labels

`datasets/Trino/v71_company_labels.yaml` · catalog delta · schema jobs

```sql
WITH jobs AS (
SELECT j.job_id,j.company_id,j.source_name,j.posted_date,CAST(year(j.posted_date) AS varchar) AS job_year,coalesce(l.province_name,'Không xác định') province,coalesce(c.company_name,'Không xác định') company,CASE j.education_level WHEN 'UNIVERSITY' THEN 'Đại học' WHEN 'COLLEGE' THEN 'Cao đẳng' WHEN 'INTERMEDIATE' THEN 'Trung cấp' WHEN 'HIGH_SCHOOL' THEN 'THPT' WHEN 'NOT_REQUIRED' THEN 'Không yêu cầu' WHEN 'CERTIFICATE' THEN 'Chứng chỉ' WHEN 'POSTGRADUATE' THEN 'Sau đại học' WHEN 'MASTER' THEN 'Thạc sĩ' ELSE 'Không có thông tin' END education,CAST(j.salary_midpoint_vnd AS double)/1000000 salary_million,CASE WHEN j.salary_midpoint_vnd IS NULL THEN NULL WHEN j.salary_midpoint_vnd < 5000000 THEN '01. Dưới 5' WHEN j.salary_midpoint_vnd < 10000000 THEN '02. 5–10' WHEN j.salary_midpoint_vnd < 20000000 THEN '03. 10–20' WHEN j.salary_midpoint_vnd < 30000000 THEN '04. 20–30' WHEN j.salary_midpoint_vnd < 50000000 THEN '05. 30–50' ELSE '06. Từ 50' END salary_band FROM delta.jobs.fact_job_posting j LEFT JOIN delta.shared.dim_location l ON j.location_key=l.location_key LEFT JOIN delta.jobs.dim_company c ON j.company_key=c.company_key
), simplified AS (
 SELECT jobs.*,
 CASE lower(trim(company))
 WHEN 'ngân hàng tmcp quân đội' THEN 'NH Quân Đội'
 WHEN 'công ty cp giáo dục đại dương' THEN 'GD Đại Dương'
 WHEN 'ngân hàng tmcp việt nam thịnh vượng - vpbank' THEN 'VPBank'
 WHEN 'ngân hàng tmcp lộc phát việt nam (lpbank)' THEN 'LPBank'
 WHEN 'ngân hàng tmcp phát triển tp.hcm (hdbank)' THEN 'HDBank'
 WHEN 'ngân hàng tmcp quốc tế việt nam' THEN 'NH Quốc Tế VN'
 WHEN 'ngân hàng thương mại cổ phần sài gòn tài lộc (sacombank)' THEN 'Sacombank'
 WHEN 'ngân hàng tmcp đại chúng việt nam - pvcombank' THEN 'PVcomBank'
 WHEN 'headhunter hrchannels group' THEN 'HRchannels'
 ELSE regexp_replace(trim(company),'(?i)^(công ty|cty|công ty trách nhiệm hữu hạn)\s+((tnhh|cổ phần|cp|tnhh mtv)\s+)?','')
 END AS short_name
 FROM jobs
), candidates AS (
 SELECT *, replace(CASE WHEN length(short_name)>18 THEN concat(substr(short_name,1,17),'…')
 WHEN short_name='' THEN substr(company,1,18) ELSE short_name END,'#','＃') AS base_label
 FROM simplified
), labels AS (
 SELECT *, dense_rank() OVER (PARTITION BY base_label ORDER BY company) AS idx,
 min(company) OVER (PARTITION BY base_label) <> max(company) OVER (PARTITION BY base_label) AS repeated_label
 FROM candidates
)
SELECT job_id, company_id, source_name, posted_date, job_year, province, company, education, salary_million, salary_band,
 CASE WHEN repeated_label THEN concat(base_label,' #',cast(idx AS varchar)) ELSE base_label END AS company_display
FROM labels
```

### v71_education_economy

`datasets/Trino/v71_education_economy.yaml` · catalog delta · schema jobs

```sql
WITH edu AS (
 SELECT admission_year AS yr, location_key,
        COUNT(DISTINCT university_key) AS schools,
        SUM(quota_total_contribution) AS places
 FROM delta.education.fact_admission
 WHERE admission_year = 2025
 GROUP BY admission_year, location_key
), eco AS (
 SELECT d.year_number AS yr, f.location_key,
        MAX(CAST(f.indicator_value AS double)) AS trained_pct
 FROM delta.economic.fact_economic_statistics f
 JOIN delta.shared.dim_date d ON d.date_key = f.date_key
 JOIN delta.economic.dim_economic_indicator i ON i.indicator_key = f.indicator_key
 WHERE d.year_number = 2025 AND i.indicator_code = 'trained_labour_rate'
 GROUP BY d.year_number, f.location_key
 HAVING COUNT(*) = 1 AND COUNT(f.indicator_value) = 1
)
SELECT l.province_name AS province, a.schools, a.places, e.trained_pct
FROM edu a JOIN eco e ON a.yr = e.yr AND a.location_key = e.location_key
JOIN delta.shared.dim_location l ON a.location_key = l.location_key
WHERE l.location_code <> 'VN' AND a.places IS NOT NULL
```

### v71_skill_pairs

`datasets/Trino/v71_skill_pairs.yaml` · catalog delta · schema jobs

```sql
WITH pairs AS (
 SELECT DISTINCT f.job_id, f.skill_id, f.skill_key
 FROM delta.jobs.fact_job_skill f
 WHERE f.job_id IS NOT NULL AND f.skill_id IS NOT NULL
), labels AS (
 SELECT p.job_id,p.skill_id,
        COALESCE(NULLIF(TRIM(s.canonical_name),''),p.skill_id) AS skill_name,
        CASE UPPER(TRIM(s.skill_type))
          WHEN 'HARD_SKILL' THEN 'Kỹ năng cứng'
          WHEN 'SOFT_SKILL' THEN 'Kỹ năng mềm'
          WHEN 'LANGUAGE' THEN 'Ngoại ngữ'
          ELSE 'Khác hoặc chưa rõ' END AS skill_type
 FROM pairs p LEFT JOIN delta.jobs.dim_skill s
 ON p.skill_key=s.skill_key AND p.skill_id=s.skill_id
)
SELECT job_id,skill_id,skill_type,
 CASE WHEN MIN(skill_id) OVER (PARTITION BY skill_name) <> MAX(skill_id) OVER (PARTITION BY skill_name)
 THEN concat(skill_name,' (',skill_type,')') ELSE skill_name END AS skill_name
FROM labels
```

### v71_survey_schools

`datasets/Trino/v71_survey_schools.yaml` · catalog delta · schema education

```sql
SELECT DISTINCT a.university_key
FROM delta.education.fact_admission a
JOIN delta.education.dim_university u
  ON u.university_key = a.university_key
WHERE lower(trim(u.university_key)) NOT IN ('', 'unknown', '0', '-1')
  AND lower(trim(u.university_id)) NOT IN ('', 'unknown', 'uni_unknown', 'university_unknown')
  AND lower(trim(u.university_name)) NOT IN ('', 'unknown', 'không xác định')
  AND lower(trim(coalesce(u.university_code, ''))) <> 'unknown'
```

### v7_economic

`datasets/Trino/v7_economic.yaml` · catalog delta · schema economic

```sql
SELECT CAST(d.year_number AS varchar) year_label,l.location_code,l.province_name AS province,i.indicator_code,i.indicator_name,ind.industry_code,ind.industry_name,CAST(f.indicator_value AS double) AS val FROM delta.economic.fact_economic_statistics f JOIN delta.shared.dim_date d ON f.date_key=d.date_key JOIN delta.shared.dim_location l ON f.location_key=l.location_key JOIN delta.economic.dim_economic_indicator i ON f.indicator_key=i.indicator_key LEFT JOIN delta.economic.dim_industry ind ON f.industry_key=ind.industry_key
```

### v7_education

`datasets/Trino/v7_education.yaml` · catalog delta · schema education

```sql
SELECT a.admission_year,CAST(a.admission_year AS varchar) AS year_label,m.field_group_name AS major_group,u.university_name AS university,a.quota_total_contribution AS quota,a.tuition_avg/1000000 AS tuition_million,a.tuition_unit FROM delta.education.fact_admission a LEFT JOIN delta.education.dim_major m ON a.major_key=m.major_key LEFT JOIN delta.education.dim_university u ON a.university_key=u.university_key
```

### v7_forecast

`datasets/Trino/v7_forecast.yaml` · catalog delta · schema ml

```sql
WITH b AS (SELECT group_name, forecast_month, origin_month, forecast_postings, last_month_postings FROM delta.ml.ml_labor_demand_forecast WHERE run_id=(SELECT run_id FROM delta.ml.ml_runs WHERE model_selection='forecast' AND status='completed' ORDER BY created_at DESC,run_id DESC LIMIT 1)) SELECT group_name, forecast_month, origin_month, forecast_postings, 'Dự báo' AS period_type FROM b UNION ALL SELECT group_name, origin_month AS forecast_month, origin_month, MAX(last_month_postings) AS forecast_postings, 'Quan sát tháng gốc' AS period_type FROM b GROUP BY group_name,origin_month
```

### v7_gap

`datasets/Trino/v7_gap.yaml` · catalog delta · schema ml

```sql
SELECT group_name, group_code, demand_share, training_share, gap_pp, posting_count, quota FROM delta.ml.ml_training_gap WHERE run_id=(SELECT run_id FROM delta.ml.ml_runs WHERE model_selection='gap' AND status='completed' ORDER BY created_at DESC,run_id DESC LIMIT 1)
```

### v7_jobs

`datasets/Trino/v7_jobs.yaml` · catalog delta · schema jobs

```sql
SELECT j.job_id,j.company_id,j.source_name,j.posted_date,CAST(year(j.posted_date) AS varchar) AS job_year,coalesce(l.province_name,'Không xác định') province,coalesce(c.company_name,'Không xác định') company,CASE j.education_level WHEN 'UNIVERSITY' THEN 'Đại học' WHEN 'COLLEGE' THEN 'Cao đẳng' WHEN 'INTERMEDIATE' THEN 'Trung cấp' WHEN 'HIGH_SCHOOL' THEN 'THPT' WHEN 'NOT_REQUIRED' THEN 'Không yêu cầu' WHEN 'CERTIFICATE' THEN 'Chứng chỉ' WHEN 'POSTGRADUATE' THEN 'Sau đại học' WHEN 'MASTER' THEN 'Thạc sĩ' ELSE 'Không có thông tin' END education,CAST(j.salary_midpoint_vnd AS double)/1000000 salary_million,CASE WHEN j.salary_midpoint_vnd IS NULL THEN NULL WHEN j.salary_midpoint_vnd < 5000000 THEN '01. Dưới 5' WHEN j.salary_midpoint_vnd < 10000000 THEN '02. 5–10' WHEN j.salary_midpoint_vnd < 20000000 THEN '03. 10–20' WHEN j.salary_midpoint_vnd < 30000000 THEN '04. 20–30' WHEN j.salary_midpoint_vnd < 50000000 THEN '05. 30–50' ELSE '06. Từ 50' END salary_band FROM delta.jobs.fact_job_posting j LEFT JOIN delta.shared.dim_location l ON j.location_key=l.location_key LEFT JOIN delta.jobs.dim_company c ON j.company_key=c.company_key
```

### v7_regional

`datasets/Trino/v7_regional.yaml` · catalog delta · schema jobs

```sql
WITH j AS (SELECT location_key,COUNT(*) AS salary_samples,approx_percentile(CAST(salary_midpoint_vnd AS double),0.5)/1000000 AS advertised FROM delta.jobs.fact_job_posting WHERE year(posted_date)=2025 AND salary_midpoint_vnd IS NOT NULL GROUP BY 1 HAVING COUNT(*)>=10), e AS (SELECT f.location_key,MAX(CAST(f.indicator_value AS double))/1000 AS income FROM delta.economic.fact_economic_statistics f JOIN delta.economic.dim_economic_indicator i ON f.indicator_key=i.indicator_key JOIN delta.shared.dim_date d ON f.date_key=d.date_key WHERE i.indicator_code='average_monthly_income' AND d.year_number=2025 GROUP BY 1) SELECT l.province_name province,j.salary_samples,round(j.advertised,2) AS advertised,round(e.income,2) AS income FROM j JOIN e ON j.location_key=e.location_key JOIN delta.shared.dim_location l ON j.location_key=l.location_key
```
