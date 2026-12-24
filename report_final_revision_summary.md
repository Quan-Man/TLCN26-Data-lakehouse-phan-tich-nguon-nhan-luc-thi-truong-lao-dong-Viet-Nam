# Nhật ký hoàn thiện báo cáo Data Lakehouse

Bản gốc `Bao_Cao_Do_An_Cap_Nhat_Dashboard.docx` trùng bản đã rà soát, nên các mốc P và T sau đây đều chỉ đoạn XML và bảng **trước** chỉnh sửa. Bản giao `Bao_Cao_Do_An_Hoan_Thien.docx` giữ toàn bộ bốn chương. Nhóm có thể tiếp tục chỉnh trên bản giao sau khi bổ sung bốn ảnh thật ở mục 4.1.

| SHA-256 | Giá trị |
|---|---|
| Đầu vào trước | `66209cabb6554c7213f2594d2e952a37d56de64a3eeb8cf7369e0fb0e7190b34` |
| Đầu vào sau | `66209cabb6554c7213f2594d2e952a37d56de64a3eeb8cf7369e0fb0e7190b34` |
| Bản giao | `fdac4df4ef7568b976e460415b8554974f3bd726b4b5927a1e710976119a833a` |
| Khối XML mục 4.2 ở cả hai bản | `0b8f7f0c070da03c6080996af633ee63b2a1344500f1b2b50410dd61f28d5cad` |

## Kết quả theo 127 dòng trong report_full_review.md

Đơn vị đếm là một dòng rà soát theo tiêu đề. Một dòng có thể bao gồm nhiều thay đổi. Các điểm hành chính và giới hạn hệ thống tách riêng, tránh đếm hai lần.

| Nhóm | Tổng | FIXED | PARTIALLY_FIXED | NEED_IMAGE | PRESERVED | Còn mở hoặc giữ theo ràng buộc |
|---|---:|---:|---:|---:|---:|---:|
|P0|15|14|1|0|0|1|
|P1|45|36|7|2|0|9|
|P2|3|1|0|0|2|2|
|KEEP|64|0|0|0|64|0|

P0 còn mở ở dòng 089 về hồ sơ gốc. Số 11.461 không được dùng làm số dòng Bronze nghiệm thu. Chưa có cơ sở xác định lô và phiên bản tạo ra số này. Hai dòng P2 giữ nguyên vì tiêu đề được khóa. FIXED ghi nhận đã sửa nội dung Word, không hàm ý đã sửa hệ thống hay đã nghiệm thu một chức năng còn thiếu.

## Dữ liệu và bằng chứng thay đổi

Đã dùng báo cáo chính, report_full_review.md, report_structure_review.md, dashboard_analysis_verified.md, dashboard_report_content.md, report_revision_summary.md, 14 ảnh trong dashboard.docx và cấu hình Labor_Market_Dashboard_V7.1.zip. Đối chiếu lại các kết quả truy vấn chỉ đọc trong nhật ký Q của report_full_review.md. 20 đối chiếu trùng kết quả lưu gồm schema, run, counts, metrics, cluster, gap, more, ner, jobs, educ, multi, qc, ag, missing, cov, sharedQuota, fc2, skill, sstatus, scores. Không huấn luyện, nạp dữ liệu, chạy DAG hoặc sửa mã.

| Phạm vi | Căn cứ và cách đọc kết quả |
|---|---|
| Kinh tế | 805 dòng đầu vào cho 8.976 quan sát, 48 chỉ tiêu. Đổi dạng bảng làm thay đổi đơn vị đếm. Chuỗi chung 2015–2025, từng so sánh có thể ngắn hơn. |
| Jobs | 19.596 quan sát tích lũy trừ 2.166 dòng trùng còn 17.430 tin Silver. Gold giữ 78 tin lịch sử, thành 17.508. 4.117 doanh nghiệp được sử dụng khác với 4.129 dòng chiều. Không coi ngày crawl là ngày đăng. |
| Địa bàn | 1.792 tin thiếu địa phương chính. Đếm tin phân biệt sau khi nối nhiều địa điểm. Không cộng các đếm theo tỉnh thành tổng tin cả nước. |
| Kỹ năng | 138.184 liên kết hiện hành và 334 lịch sử. 17.204/17.508 tin có kỹ năng, đạt 98,26%. Trong 7.803 dòng dim_skill chỉ 3.717 mã có quan hệ với fact. Phân biệt số mã, số tin và số cặp. |
| NER | Vòng 500, 84 văn bản validation, 825 thực thể chuẩn. F1 đúng biên và loại 68,56%. Chưa có kết quả test độc lập tương ứng. |
| Tuyển sinh | 7.081 dòng, 21 trường, 282 dòng chiều ngành và 4.176 chương trình. Tám năm 2019–2026. Dùng quota_total_contribution để tránh cộng lặp 150 chỉ tiêu chung mỗi năm của hai nhóm QSB. |
| Liên miền | Đối sánh 785/957 tin năm 2025, 92.925/93.165 chỉ tiêu. 240 chỉ tiêu sức khỏe ngoài phạm vi. Hiệu tỷ trọng tính bằng điểm phần trăm. Địa bàn trường không xác định nơi làm việc sau tốt nghiệp. |
| Khai thác | 10 dimension, 4 fact và bridge_job_location, tách kết quả ML. Dùng chung ngày và địa phương, chọn đúng grain trước khi ghép. 13 tập dữ liệu ảo, 4 KPI và 21 biểu đồ trong 5 thẻ. |

Ba lần xử lý hoàn tất ngày 19/12/2026, dữ liệu tháng 1–12/2025, theo Q run, Q metrics, Q fc2, Q cluster và Q gap.

- potential — `7f97b7c1350f40c287b35d72f0ac5e92`
- forecast — `bda67041274e41fcb9e2475ae058e516`
- gap — `f8decafa095a417c94ed72ac31da190f`

Trung bình ba tháng được chọn theo MAE xác thực 2,865 / 3,133 / 3,042. MAE kiểm thử 3,833 / 5,438 / 5,625. Giữ tháng cuối tốt hơn trên tập kiểm thử kỳ 1 và 2. Random Forest chỉ có kết quả ở kỳ 1. Dự báo quý I/2026 là thực nghiệm lịch sử. Phân cụm dùng bốn nhóm đủ dữ liệu, hai cụm. Không suy ra kỹ năng bắt buộc khi required_postings khuyết.

## Bảng, hình và tài liệu tham khảo

- Sửa T5–6, T13–16, bổ sung iso_year ở T20, đối chiếu T30–33. T40 giữ cấu hình JSON với phạm vi riêng, T41–42 ghi luồng Parquet và đối soát. T56, T65 dùng bằng chứng NER và khớp tên. Không thay đổi bảng hành chính.
- Sơ đồ dạng bảng Word thay các đối tượng tại P595,624,632,1263,1635,1724,1759,2681. Các sơ đồ trình bày luồng và quan hệ logic, không phải ảnh giao diện chạy. Hai hình ML tại P2728,2736 được thay bằng số liệu thực nghiệm. Các bảng bổ sung gồm Bảng 3.30, 3.34–3.36 và 4.1.
- Sửa URL [1], sửa căn cứ P459,519, gắn nguồn Transformer vào Hình 1.6 và 1.7. Giữ số các nguồn cũ. Các bài bổ sung đã đối chiếu theo đường dẫn sau.

- [56] A. Vaswani et al., “Attention Is All You Need,” Advances in Neural Information Processing Systems, 2017. https://arxiv.org/abs/1706.03762
- [57] A. Conneau et al., “Unsupervised Cross-lingual Representation Learning at Scale,” ACL, 2020. https://aclanthology.org/2020.acl-main.747/
- [58] T. Kudo and J. Richardson, “SentencePiece: A simple and language independent subword tokenizer and detokenizer for Neural Text Processing,” EMNLP System Demonstrations, 2018. https://aclanthology.org/D18-2012/
- [59] N. Reimers and I. Gurevych, “Sentence-BERT: Sentence Embeddings using Siamese BERT-Networks,” EMNLP-IJCNLP, 2019. https://aclanthology.org/D19-1410/

Không thấy dấu dẫn đơn [n] trực tiếp ở thân bài cho các số 8, 9, 10, 11, 12, 13, 14, 15, 16, 18, 23, 25, 35, 37, 38, 40, 42, 43, 44, 45, 46, 47, 48, 52. Cần kiểm lại dẫn theo nhóm và nguồn chỉ dùng tham khảo trước khi quyết định lược bỏ. Không gán tác giả hình chỉ dựa vào nội dung tương tự. Chưa xác nhận từng DOI, ngày truy cập và liên kết động của toàn bộ danh mục.

## Bốn ảnh cần chụp

Thay đúng dòng đỏ bằng ảnh cùng tỷ lệ, giữ chú thích ngay dưới ảnh. Chụp từ lần chạy sẵn có, che khóa, tài khoản và đường dẫn nhạy cảm.

| Chương và mục | Vị trí trước chú thích | Tên hình | Nội dung cần hiển thị | Nguồn | Hướng dẫn | Chú thích |
|---|---|---|---|---|---|---|
|4 · 4.1.1|P2753, trang đánh số 129|Docker Compose|Bảy dịch vụ và trạng thái chạy|Docker Desktop, mở dự án và ẩn thông tin kết nối|Mở rộng nhóm container, lấy cả tên và trạng thái.|Hình 4.1. Môi trường triển khai hệ thống bằng Docker Compose.|
|4 · 4.1.2|P2759, trang đánh số 129|MinIO|Các đường dẫn Bronze, Silver và Gold|Object Browser, mở vùng lưu trữ dữ liệu|Mở cây đối tượng, giữ tiền tố lớp và miền.|Hình 4.2. Cấu trúc lưu trữ dữ liệu trên MinIO.|
|4 · 4.1.2|P2762, trang đánh số 130|Apache Spark|Tên ứng dụng, tác vụ và trạng thái hoàn thành|Nhật ký tác vụ Spark đã chạy trong Airflow|Mở log đã lưu, giữ tên ứng dụng và trạng thái kết thúc.|Hình 4.3. Môi trường xử lý dữ liệu bằng Apache Spark.|
|4 · 4.1.2|P2765, trang đánh số 130|Airflow|Tên DAG và quan hệ giữa các tác vụ Gold|Graph của 03_gold_analytics trong Airflow|Chọn lần chạy đã có, lấy đủ bảy nút và chiều mũi tên.|Hình 4.4. Giao diện điều phối và giám sát pipeline trên Apache Airflow.|

## Việc cần xác nhận và giới hạn ngoài Word

| Mã | Trạng thái | Câu hỏi và lý do |
|---|---|---|
| HC | NEED_USER_CONFIRMATION | Khoa yêu cầu mẫu tiểu luận chuyên ngành hay mẫu tốt nghiệp? Bìa đang ghi tiểu luận. Có cho phép sửa nhãn MSSV 2 ở P61,96,135, ngày P136 và hai tiêu đề có lỗi ở dòng 031,093 không? Mẫu và số sinh viên giữ nguyên. |
| IN | NEED_USER_CONFIRMATION | Trang vật lý 4 trắng có chủ ý để in hai mặt không? Có giữ cách đánh lại số trang ở các phần đầu không? |
| S | NEED_USER_CONFIRMATION | Có tệp gốc và nhật ký của lô 11.461 tin không? Có công bố trường tương ứng 65/936 dòng trùng tệp mẫu năm 2025 không? Trùng nội dung chưa đủ kết luận nguồn thật hay giả. |
| J | UNVERIFIED | Nguồn có xác nhận kỳ trả lương đồng nhất và quy tắc địa giới cho từng năm không? Chưa đủ để chuyển lương đăng tuyển thành lương tháng hoặc ngoại suy toàn thị trường. |
| N | UNVERIFIED | Có tập duyệt tương ứng 791 văn bản, 8.942 thực thể, 66 mẫu test và mã checkpoint từng lô không? Cần đủ hồ sơ trước khi đưa lại số liệu. |
| M | NEED_USER_CONFIRMATION | Ba run nêu trên có phải bộ nghiệm thu cuối không? Nếu muốn so sánh 344 tin và sáu nhóm cũ, cần mã lần chạy và tập đầu vào riêng. |
| R | NEED_USER_CONFIRMATION | Nhóm có bản nguồn hoặc URL và ngày lấy Hình 1.1–1.5, các ảnh công thức và hồ sơ từng trường không? Cần xác nhận quyền dùng, xuất xứ và độ rõ bản in. |
| O | UNVERIFIED | Có DAG ngoài repository hoặc log master hoàn tất không? Sáu tên trigger trong dags/00_master_pipeline.py không khớp bộ DAG 01–05. Đối soát ID và phụ thuộc trước khi thử riêng, không kết luận tự động hóa đầu cuối. |
| A | UNVERIFIED | Có dịch vụ MLflow ngoài Compose và mã lần chạy đối ứng không? Chỉ thấy kết quả bằng tệp và bảng. Chưa có benchmark tải, mở rộng hay thử tranh chấp giao dịch. |
| V | NEED_USER_CONFIRMATION | Bản xuất nào sẽ dùng khi bảo vệ? Trong Word, ảnh P2819 đã mang số 17. ZIP ở gốc vẫn ghi 18A cho chuỗi 2019–2025 và 17 cho học phí. Không cần chụp lại, không sửa ZIP hay mục 4.2. |

## Kiểm tra Word

- Word COM mở chỉ đọc và phân trang được cả hai bản, 168 trang trước và sau ở môi trường kiểm tra. Đã xem ảnh thu nhỏ chọn lọc ở đầu tài liệu, danh mục, các chương, công thức, bảng, sơ đồ, kết luận và nguồn. Sau điều chỉnh đã xem lại các trang vật lý 84, 119, 132, 141, 145, 154, 155 và 168. Không khẳng định đã soát trực quan từng trang. Trang 4 trống như bản đầu.
- So khớp nguyên thứ tự, style và nội dung 127 tiêu đề có chữ, giữ cả các đoạn heading rỗng. Bảo toàn 4 phần trang, 9 thẻ ngắt, 179 cặp bookmark, 6 dấu trường, mọi thành phần ngoài XML thân bài, quan hệ và 10 ảnh lỗi thời đã thay. Đã kiểm CRC, phân tích XML, kiểm liên kết ảnh và so byte các ảnh còn sử dụng. Bản mới có 78 bảng vật lý kể cả bảng biểu mẫu và sơ đồ, 49 đối tượng ảnh nhúng kể cả công thức, logo. Số này khác số chú thích.
- Mục 4.2 từ P2769 đến hết P2848 trùng từng byte, gồm thứ tự, tham chiếu, nội dung phân tích, chú thích và 14 ảnh đã đối chiếu nhị phân. Không sửa biểu đồ.
- Mục lục chính giữ trường Word và cập nhật số trang lưu theo phân trang Word. Trường mục lục lặp trống dưới danh mục hình được khóa để tránh chèn nhầm danh sách tiêu đề. Hai danh mục hình và bảng dùng danh sách tĩnh có số trang lấy từ Word. Đối chiếu lần cuối đủ 244 vị trí. Sau khi thêm ảnh nên cập nhật riêng số trang mục lục chính, rà lại thủ công số trang hai danh mục và in thử các bảng dài. Không cập nhật hàng loạt mọi trường.
- Không chỉnh bất kỳ nguồn, hệ thống hoặc bản Word đầu vào nào.

## Mã bằng chứng trong report_full_review.md

- **W** — Word P1–2945, styles.xml, trang kết xuất và bảng hình trong hồ sơ rà soát.
- **R** — [1],[2], P2886–2944 và kiểm toán trích dẫn trong hồ sơ rà soát.
- **A** — docker-compose.yml:5,43–247, docker/airflow/Dockerfile:22, configs/trino/catalog/delta.properties:1–3, docker/superset/superset_config.py:6–8.
- **S** — T34–46, data/education, data/economy, Q jobs, educ, eco, cov.
- **G** — Q schema, counts, multi, ag và bảng khóa trong hồ sơ rà soát.
- **Q** — Q jobs, more, bridge, ner, qc, cov, cluster, metrics.
- **D** — jobs/bronze/load_economic_labour.py:123–170, jobs/silver/clean_jobs.py:1198–1239, jobs/gold/build_economy_gold.py:171–207.
- **B** — dags/01_bronze_ingestion.py:29–81, jobs/common/job_parquet.py:100–229, jobs/silver/incremental_jobs.py:17–42.
- **J** — jobs/silver/clean_jobs.py:117–284,318–502,1015–1150, snapshot Jobs và Q ner.
- **U** — jobs/silver/clean_admissions.py:49–118,327–483, jobs/gold/build_education_gold.py:151–274, Q sharedQuota, educ.
- **E** — jobs/silver/clean_economic.py:90–172, jobs/gold/build_economy_gold.py:142–207, Q eco, ag.
- **N** — jobs/nlp/annotation.py:66–108,199–205,429–477, train_ner.py:47–159, jobs/nlp/ner.py:21–120, manifest NER.
- **O** — dags/00_master_pipeline.py:28–210, dags/01…05, jobs/gold/run_jobs_gold_checked.py:14–30.
- **V** — Labor_Market_Dashboard_V7.1.zip, dashboards/, charts/, datasets/Trino/, P2769–2848.
- **M** — jobs/machine_learning/inputs.py:10–149, configs/ml/config.json, Q run, cov, month.
- **F** — jobs/machine_learning/forecast.py:11–175, Q metrics, fc2.
- **C** — jobs/machine_learning/potential.py:23–97, Q cluster, potential.

## Theo dõi từng tiêu đề

Các mã R theo thứ tự bảng rà soát gốc. Dòng KEEP bảo toàn nội dung học thuật, có thể có chú thích, số trang, dẫn nguồn hoặc hiệu chỉnh câu kỹ thuật cục bộ. Trang ở cột mục là số trang Word mới. P, T trong cột bằng chứng thuộc bản ban đầu.


### P0

| Mã | Mục | Ưu tiên | Trước chỉnh sửa | Sau chỉnh sửa | Bằng chứng | Trạng thái | Còn lại |
|---|---|---|---|---|---|---|---|
|R035|1.4.2.2. Cấu trúc tổng thể của Transformer · tr. 21|P0|P459 gắn cơ chế đầu ra Decoder với [12] về chất lượng thông tin. Sửa căn cứ trích dẫn, phân biệt sơ đồ đầy đủ với bộ mã hóa dùng cho NER.|Thay căn cứ về chất lượng thông tin bằng Transformer [56].|R · P451–459|FIXED|—|
|R046|1.4.4.2. Phương pháp tiền huấn luyện của XLM-RoBERTa · tr. 31|P0|P519 dẫn [26],[27] của Delta cho SentencePiece và từ vựng. Sửa trích dẫn theo bài XLM-R và cấu hình, giữ giải thích đơn vị từ con.|Dùng [57], [58] cho vốn từ và tách đơn vị con.|R · P515–520|FIXED|—|
|R055|2.2.1. Kiến trúc tổng quan hệ thống · tr. 36|P0|P595 vẽ MLflow nối Gold nhưng không có dịch vụ hoặc mã ghi run tương ứng trong triển khai đã kiểm. Phân biệt luồng đã vận hành và dự kiến, chỉ rõ đường metadata và điều phối.|Thay hình bằng các luồng lưu trữ, xử lý, truy vấn, điều phối và metadata.|A · P594–595|FIXED|—|
|R058|2.2.2.2. Intelligence Layer · tr. 37|P0|P609 có kỹ năng nhưng run phân cụm không có biến này. P610 quy quản lý thử nghiệm cho MLflow. Chỉ rõ hiện vật CSV, joblib, ml_runs và giới hạn dự báo lịch sử thay cho mô tả hiện hành đó.|Nêu đúng biến phân cụm và nơi ghi nhận kết quả từng lần chạy.|A · P603–610|FIXED|—|
|R074|2.4.9. PostgreSQL · tr. 46|P0|P700 gán PostgreSQL cho MLflow. Compose và cấu hình chứng minh backend cho Airflow, HMS và Superset. Cần tách giả định tracking riêng.|Phân biệt PostgreSQL quản trị dịch vụ với kho dữ liệu.|A · P695–701|FIXED|—|
|R075|2.4.10. MLflow · tr. 47|P0|P704 mô tả MLflow đang lưu thí nghiệm. Giữ định nghĩa P703, xác định trạng thái dự kiến trừ khi có tracking URI đã ẩn bí mật và bằng chứng run.|Đưa MLflow về mục tiêu dự kiến, tách lưu tệp và quản trị mô hình.|A · P702–704|FIXED|—|
|R078|2.5.1. Cấu trúc lưu trữ lớp Bronze · tr. 47|P0|P712–758, T5–6 nhầm đường dẫn nguồn với lưu vật lý. manifest.json không phải thư mục. Đối chiếu Parquet, metadata và bảng Delta theo miền.|Sửa cây đường dẫn, bảng nguồn và cách ghi từng miền.|B · P709–758|FIXED|—|
|R081|2.5.2.2. Mô hình dữ liệu tuyển dụng · tr. 51|P0|T13–16 ghi primary_location và ba trường điều kiện kỹ năng không có trong snapshot. Sửa theo danh sách chênh cột chi tiết, giữ các trường nhận diện.|Đối chiếu cột tin và kỹ năng theo schema Silver hiện hành.|J · P938–1092|FIXED|—|
|R089|3.1.2. Dữ liệu tuyển dụng · tr. 74|P0|T40–42 gắn load_job_posting.py cùng JSON/JSONL với task hiện hành. P2001 ghi 11.461 thiếu phiên bản. Xác định lần chạy cũ, không lấy số Gold điền số Bronze.|Tách cấu hình JSON khỏi tác vụ tracker. Thay số cũ bằng đối soát đầu vào tích lũy.|B · P1898–2001|PARTIALLY_FIXED|Hồ sơ lô 11.461|
|R105|3.2.4. Tích hợp mô hình vào pipeline xử lý dữ liệu tuyển dụng · tr. 105|P0|P2579–2605, T65 và P2599 gán SkillMatcher, margin và tích hai điểm cho đường chạy hiện tại. Mã đang giữ riêng hai điểm và gom trong cùng loại.|Sửa cách khớp ngữ nghĩa, điều kiện và ý nghĩa hai loại điểm riêng.|J · P2531–2616|FIXED|—|
|R114|3.4.1. Chuẩn bị dữ liệu và xây dựng đặc trưng · tr. 123|P0|P2719 dùng 323/344 của mẫu tái lập. Khi nói triển khai hiện tại dùng 785/957, giữ số cũ chỉ khi ghi rõ mã lần chạy và tệp mẫu.|Dùng 785/957 và phạm vi chỉ tiêu đã đối sánh.|M · P2716–2721|FIXED|—|
|R115|3.4.2. Huấn luyện mô hình dự báo nhu cầu tuyển dụng · tr. 124|P0|P2725–2728 thiếu ngưỡng số tháng, điều kiện chọn phương pháp và dữ liệu khả dụng. Đường dự báo biến thiên trên hình không khớp lần chạy mới nhất.|Thay biểu đồ mẫu cũ bằng bảng dự báo, ghi ngưỡng và tiêu chí chọn.|F · P2722–2729|FIXED|—|
|R116|3.4.3. Phân cụm nhóm ngành theo đặc điểm thị trường lao động · tr. 125|P0|P2733–2739 và Hình 3.4-2 dùng 101/167, sáu ngành, ba cụm. Lần chạy hiện tại có 269/442 ở ENG và bốn nhóm chia hai cụm.|Bốn nhóm hợp lệ, hai cụm. Ghi rõ bốn nhóm thiếu dữ liệu.|C · P2730–2739|FIXED|—|
|R117|3.4.4. Đánh giá và phân tích kết quả mô hình · tr. 127|P0|P2741–2746 dùng sai phạm vi đánh giá hiện hành. Thay đối chiếu MAE, RMSE, silhouette theo run. P2743 dẫn cột nhưng thiếu hình tương ứng.|Đối chiếu MAE, RMSE, phân cụm và giới hạn mẫu theo đúng đợt.|F · P2740–2746|FIXED|—|
|R124|KẾT QUẢ ĐẠT ĐƯỢC · tr. 145|P0|P2861,2863,2865,2866 còn số kỹ năng cũ, thiếu bridge, ghi bốn nhóm và MLflow. Xử lý riêng từng câu theo bảng nghiệm thu. Giữ nhận xét về mô hình chiều.|Đồng bộ số liệu kỹ năng, Gold, Superset, ML và năm mục tiêu.|Q · P2855–2867|FIXED|—|

### P1

| Mã | Mục | Ưu tiên | Trước chỉnh sửa | Sau chỉnh sửa | Bằng chứng | Trạng thái | Còn lại |
|---|---|---|---|---|---|---|---|
|R002|MỤC LỤC · tr. 5|P1|Mục lục lưu Chương 1 ở trang 8, Chương 4 ở 124 và kết luận ở 127. Word hiện phân trang vật lý 21, 142, 158. Kiểm tra lại quy ước trang rồi làm mới sau dàn trang.|Cập nhật kết quả mục lục theo số trang Word của 127 tiêu đề.|W · P140–271|FIXED|—|
|R003|DANH MỤC HÌNH ẢNH · tr. 5|P1|Trang 11 chỉ có tiêu đề. Liên kết lại chú thích thật sau khi xử lý các hình trùng số.|Lập 49 dòng danh mục hình, kể cả bốn vị trí chờ ở mục 4.1.|W · P272–275|FIXED|—|
|R004|DANH MỤC BẢNG · tr. 7|P1|Trang 12 chỉ có tiêu đề. Kiểm tra danh sách bảng nội dung, bỏ qua bảng dùng dàn trang.|Lập 67 dòng danh mục bảng nội dung, loại bảng biểu mẫu và sơ đồ.|W · P276|FIXED|—|
|R007|2. MỤC TIÊU ĐỀ TÀI · tr. 2|P1|P287–291 phân biệt mục tiêu với nghiệm thu. Đối chiếu năm mục tiêu ở bảng bên dưới, nhất là tự động hóa, khả năng mở rộng và dự báo trên giao diện.|Giữ năm mục tiêu. Đánh giá mức hoàn thành từng mục tại kết luận.|A · P285–291|FIXED|—|
|R009|3.1. Phương pháp nghiên cứu lý thuyết · tr. 3|P1|Sau phần phương pháp nghiên cứu tài liệu, chỉ rõ nguồn nào làm căn cứ chọn kiến trúc và mô hình. Các tài liệu này hầu như chưa được dẫn trong thân bài.|Gắn nguồn về kiến trúc, lưu trữ và NLP với phương pháp nghiên cứu.|R · P293–295|FIXED|—|
|R012|3.4. Phương pháp thực nghiệm triển khai · tr. 4|P1|P303,305 nói MLflow thuộc Compose và đang được sử dụng. Kiểm tra lại với P704. Phân biệt triển khai thử trên Docker với đánh giá vận hành dài hạn. Nêu lần chạy dùng làm căn cứ ngay sau mô tả thực nghiệm.|Tách cấu hình đã dùng khỏi dự kiến quản lý vòng đời bằng MLflow.|A · P302–306|FIXED|—|
|R013|3.5. Phương pháp đánh giá · tr. 5|P1|Gắn tiêu chí đánh giá với khóa trùng, liên kết thiếu, số mẫu và bản ghi bị loại. Chưa có phép đo tải hoặc mở rộng.|Bổ sung tiêu chí kiểm tra khóa, độ đầy đủ, tham chiếu và đơn vị đánh giá.|Q · P307–310|FIXED|—|
|R016|4.2. Phạm vi nghiên cứu · tr. 6|P1|P317 ghi tuyển dụng năm 2026. Ghi rõ đây là kỳ thu thập, có ngày đăng từ 2018 và 682 tin thiếu ngày. Phân biệt phạm vi phân tích tại P319 với Dashboard.|Phân biệt năm thu thập, ngày đăng, kỳ thống kê và thời gian tuyển sinh.|S · P316–319|FIXED|—|
|R017|5. KẾT QUẢ DỰ KIẾN ĐẠT ĐƯỢC · tr. 6|P1|P323,328–329 nêu MLflow và bốn nhóm giao diện dự kiến. Giữ dưới dạng dự kiến, nêu chênh lệch khi nghiệm thu ở P2865–2866.|Đặt kết quả dự kiến trong tương quan với phạm vi giao diện nghiệm thu.|A · P320–333|FIXED|—|
|R023|1.1.2.1. Data Warehouse · tr. 9|P1|Hình P349 mô tả kho có tầng biến đổi, tổng hợp và truy vấn. Cần ghi xuất xứ tại hình và căn cứ cho giới hạn P351, tránh quy chậm cho mọi kho.|Bổ sung căn cứ Inmon và chú thích Hình 1.1.|R · P341–351|PARTIALLY_FIXED|Nguồn ảnh 1.1|
|R024|1.1.2.2. Data Lake · tr. 11|P1|Hình P356 mô tả các lớp của hồ dữ liệu. Dẫn nguồn và phân biệt khả năng tiếp nhận luồng trong lý thuyết với xử lý theo lô của nhóm.|Gắn tài liệu hồ dữ liệu, tách tính năng chung khỏi xử lý theo lô.|R · P352–363|PARTIALLY_FIXED|Nguồn ảnh 1.2|
|R026|1.2.1. Tổng quan về Data Lakehouse · tr. 12|P1|P366–378 giới hạn đảm bảo giao dịch ở phạm vi bảng được quản lý. Hình P368 cần nguồn, không dùng làm bằng chứng benchmark.|Giới hạn giao dịch ở bảng Delta. Chú thích Hình 1.3.|D · P365–379|PARTIALLY_FIXED|Nguồn ảnh 1.3|
|R029|1.3.1. Kiến trúc Medallion. · tr. 16|P1|P401,409 và hình P402 cần chú thích nguồn. Không áp dụng Delta cho mọi tệp Bronze Jobs. Nêu trường hợp đọc phiên bản cụ thể.|Tách Bronze dạng tệp khỏi bảng Delta. Thêm căn cứ Medallion.|B · P399–410|PARTIALLY_FIXED|URL gốc ảnh 1.4|
|R034|1.4.2.1. Tổng quan và bối cảnh ra đời · tr. 20|P1|Bổ sung căn cứ bài Transformer gốc tại đoạn giới thiệu và hình P453.|Sửa Transform, dẫn bài gốc và ghi nguồn Hình 1.6, 1.7.|R · P447–450|FIXED|—|
|R045|1.4.4.1. Giới thiệu mô hình XLM-RoBERTa · tr. 30|P1|Tại phần giới thiệu cần nguồn chính cho mô hình đa ngôn ngữ. Cấu hình cục bộ xác nhận mô hình đã nạp, không thay thế nguồn học thuật.|Bổ sung [57] và nối phần lý thuyết với cấu hình bộ mã hóa.|R · P508–514|FIXED|—|
|R051|2.1.1. Dữ liệu tuyển sinh đại học · tr. 34|P1|P564–572 giữ 21 trường và tám năm. Thiếu dấu vết thông báo từng trường, nhất là 65 dòng trùng tệp mẫu cũ năm 2025.|Ghi phạm vi 21 trường và 65/936 dòng năm 2025 cần truy xuất nguồn.|S · P563–572|PARTIALLY_FIXED|Thông báo tuyển sinh gốc|
|R052|2.1.2. Dữ liệu tuyển dụng · tr. 34|P1|P574 ghi năm thu thập. Nêu rõ nguồn nào có ngày đăng 2025 và phạm vi địa phương chính tại cuối đoạn nguồn.|Tách mốc đăng tin hai nguồn khỏi năm tiếp nhận và thời hạn.|S · P573–582|FIXED|—|
|R053|2.1.3. Dữ liệu kinh tế - lao động · tr. 35|P1|P584 giới hạn 2019–2025, khác chuỗi 2015–2025 ở P317 và Hình 4.6. Chỉ giới hạn giai đoạn ngắn nếu nêu đúng chỉ tiêu.|Thống nhất 2015–2025, giới hạn các so sánh theo năm chung.|E · P583–592|FIXED|—|
|R057|2.2.2.1. Application Layer · tr. 36|P1|P599–602 đối chiếu phạm vi ứng dụng với bộ lọc thực. Giao diện dùng một Dashboard năm thẻ, không chứng minh chức năng phục vụ riêng từng vai trò.|Phân biệt năm tab với đầu ra nâng cao dự kiến.|V · P598–602|FIXED|—|
|R059|2.2.2.3. Data Layer · tr. 38|P1|P613–616 ghi rõ Jobs có snapshot cục bộ Parquet và các bảng Delta khi xuất bằng chế độ MinIO. Tránh gộp định dạng mọi lớp.|Bổ sung đường Parquet cục bộ và bước xuất bản bảng Delta.|D · P611–617|FIXED|—|
|R061|2.3.1. Sơ đồ luồng dữ liệu mức 0 (DFD Level 0) · tr. 39|P1|P624 mũi tên tới người tìm việc có dự báo. Ghi là đầu ra dự kiến nếu không chứng minh kênh cung cấp riêng. Chỉ rõ người dùng đọc qua Superset.|Sửa quan hệ đầu vào và kết quả phục vụ người dùng.|V · P620–625|FIXED|—|
|R063|2.3.2.1. Luồng xử lý dữ liệu (Processing) · tr. 40|P1|P629 cũng nhầm silver_processed với silver_process. P632 tách P0 huấn luyện khỏi đường chạy định kỳ, chỉ đưa checkpoint sang Silver. Phân biệt CSV nguồn, bảng Delta và Parquet theo miền.|Tách huấn luyện và suy luận, đồng bộ silver_process.|B · P627–632|FIXED|—|
|R064|2.3.2.2. Thiết kế cơ chế xử lý dữ liệu gia tăng · tr. 41|P1|P637 ghi silver_processed. Dùng silver_process như P2691 và jobs/common/job_parquet.py:178–232. P635–638 phản ánh phát hiện và theo dõi tệp. Áp dụng cho Jobs. Giữ cách xử lý thành công và lỗi.|Đồng bộ tên trường tracker với mã và P2691.|B · P633–639|FIXED|—|
|R066|2.4.1. Apache Spark · tr. 42|P1|P642 công cụ có khả năng phân tán. Ghi cấu hình local và chưa có kết quả thử trên cụm khi liên hệ hệ thống.|Ghi chế độ cục bộ và giới hạn suy rộng sang cụm.|A · P641–642|FIXED|—|
|R069|2.4.4. Delta Lake · tr. 43|P1|P650–652 chưa có thử nghiệm ghi tranh chấp hay đo mức tăng tốc. Ghi đây là năng lực công nghệ, nêu versionAsOf làm bằng chứng giới hạn.|Giới hạn bảo đảm giao dịch, phiên bản và hiệu năng.|D · P648–653|FIXED|—|
|R072|2.4.7. Apache Airflow · tr. 45|P1|Sau P684, nêu giới hạn điều phối tự động do lệch tên DAG. Giữ mô tả nhiệm vụ scheduler và giám sát.|Ghi giới hạn kích hoạt do tên DAG, chỉ khẳng định điều phối nội bộ.|O · P683–684|FIXED|—|
|R080|2.5.2.1. Mô hình dữ liệu tuyển sinh đại học · tr. 48|P1|T7–12 đối chiếu học phí và nhóm dùng chung với chuẩn hóa. Cần nêu phạm vi ngoại lệ QSB và sự khác nhau giữa năm tuyển sinh, ngày công bố.|Giải thích ngoại lệ học phí và cách tính chỉ tiêu theo nhóm ở phần xử lý.|U · P762–937|FIXED|—|
|R083|2.5.3. Mô hình dữ liệu lớp Gold · tr. 57|P1|P1263 thiếu bridge_job_location. Bổ sung quan hệ logic với tin và địa phương tại chú giải ERD. Kiểm tra mũi tên giữa các khóa trong bảng chi tiết.|Bổ sung bảng nối và thay sơ đồ quan hệ theo khóa logic.|G · P1256–1263|FIXED|—|
|R084|2.3.3.1. Thiết kế các bảng Dimension · tr. 58|P1|T20 thiếu iso_year. Ghi chú khóa phiên bản và dòng không xác định trong diễn giải chiều. P1264 mang số 2.3.3.1 dưới 2.5.3, chỉ ghi nhận.|Thêm iso_year, phân biệt lịch và phiên bản của chiều.|G · P1264–1559|FIXED|—|
|R085|2.5.3.2. Thiết kế các bảng Fact · tr. 64|P1|T30–33 khớp tên và kiểu. Thiếu ví dụ sai số khi nối nhiều địa điểm với nhiều kỹ năng, cần chỉ rõ mức chi tiết và vai trò các khóa ngày.|Nêu rủi ro tích số giữa nhiều kỹ năng và địa điểm, cách tổng hợp riêng.|G · P1560–1821|FIXED|—|
|R087|3.1. TRIỂN KHAI THU THẬP VÀ LƯU TRỮ DỮ LIỆU Ở TẦNG BRONZE · tr. 70|P1|P1846 khớp tên task, T35 cần tách phát hiện tệp Jobs khỏi crawl. Chỉ ra metadata và thời điểm commit.|Phân biệt phát hiện tệp Parquet với bước thu thập.|B · P1823–1858|FIXED|—|
|R097|3.2.2.1. Thống kê tập dữ liệu · tr. 92|P1|T56 xác nhận được 500 train, 84 validation. Chưa có tập duyệt tương ứng để xác minh độc lập 791 văn bản, 8.942 thực thể và 66 test.|Thay thống kê thiếu hồ sơ bằng mẫu có manifest và kết quả xác thực.|N · P2271–2302|PARTIALLY_FIXED|Tập duyệt và mẫu test|
|R098|3.2.2.2. Chiến lược phân chia tập dữ liệu · tr. 93|P1|T57–58 phân biệt tỷ lệ đích theo hàm băm với số mẫu thật. 500 là kích thước vòng đầu, chưa chứng minh đã chạy các vòng lớn hơn.|Tách tỷ lệ theo thiết kế và vòng huấn luyện có chứng cứ.|N · P2303–2336|FIXED|—|
|R102|3.2.3. Kết quả thực nghiệm và đánh giá mô hình · tr. 101|P1|Giữ phân biệt đánh giá từng loại, cần liên kết checkpoint với kết quả cụ thể tại phần sau.|Liên hệ checkpoint với kết quả xác thực toàn văn bản.|N · P2478|FIXED|—|
|R104|3.2.3.2. Kết quả thực nghiệm · tr. 103|P1|P2523–2530 mô tả đánh giá nhưng thiếu số. Đưa kết quả validation đã lưu ngay sau P2525. Chưa xác nhận test riêng.|Bổ sung bảng đúng biên và loại cho từng nhóm. Không công bố điểm test.|N · P2517–2530|FIXED|—|
|R108|3.3.1.1. Cơ chế xử lý dữ liệu tuyển sinh đại học · tr. 110|P1|P2627 mô tả tổng quát. Nêu hai nhóm 13 và 12 dòng tại QSB và quy tắc đóng góp tại Gold. Giữ phân biệt miễn phí với thiếu dữ liệu.|Nêu hai nhóm dùng chung và cách cộng phần đóng góp.|U · P2623–2638|FIXED|—|
|R109|3.3.1.2. Cơ chế xử lý dữ liệu tuyển dụng · tr. 112|P1|P2640–2641 chỉ nêu sự khác biệt nguồn, thiếu quy tắc tách lương, ngày lỗi, công ty, trùng nghiệp vụ và số dòng đối soát. Đặt sau P2641.|Phân biệt hợp nhất bản ghi, chuẩn hóa lương, công ty, ngày và lịch sử.|J · P2639–2641|FIXED|—|
|R111|3.3.2. Triển khai tích hợp và mô hình hóa dữ liệu tại lớp Gold bằng Apache Spark · tr. 117|P1|P2681 cần đối chiếu lại số nút với 7 task của DAG 03. P2682–2685 bổ sung điều kiện kiểm khóa và đăng ký Trino sau kiểm tra.|Thay DAG cũ bằng sơ đồ bảy tác vụ và kiểm tra tính toàn vẹn Gold.|O · P2674–2685|FIXED|—|
|R113|3.4. HUẤN LUYỆN VÀ ĐÁNH GIÁ MÔ HÌNH HỌC MÁY · tr. 122|P1|P2713–2715 cần tách phạm vi toàn kho khỏi tập năm 2025 chỉ có Timviec365. Nêu vai trò gap, potential và forecast ở mức ứng dụng.|Phân biệt mẫu 2025 với dữ liệu toàn kho, chỉ rõ nguồn.|M · P2712–2715|FIXED|—|
|R119|4.1. TRIỂN KHAI HỆ THỐNG DATA LAKEHOUSE · tr. 128|P1|Cần bổ sung bằng chứng điều phối trong phần triển khai, nêu trạng thái DAG tổng bên cạnh DAG riêng.|Bổ sung đường triển khai, trạng thái xác minh và bảng chất lượng.|O · P2748|FIXED|—|
|R120|4.1.1. Môi trường phát triển và triển khai · tr. 128|P1|P2753 có chú thích Hình 4.1 nhưng không có đối tượng hình. Giữ mô tả Docker, bổ sung ảnh trạng thái thực đã che thông tin nhạy cảm.|Bổ sung thông tin môi trường và vị trí Hình 4.1.|A · P2749–2753|NEED_IMAGE|Chụp Hình 4.1|
|R121|4.1.2. Triển khai các thành phần trong hệ thống Data Lakehouse · tr. 129|P1|Hình 4.2–4.4 chỉ có chú thích P2759,2762,2765. P2757 phân biệt lại Parquet và Delta trên MinIO. Giữ mô tả Trino và BI.|Phân biệt tệp và bảng Delta, giữ chỗ Hình 4.2–4.4.|D · P2754–2768|NEED_IMAGE|Chụp Hình 4.2–4.4|
|R123|PHẦN KẾT LUẬN · tr. 145|P1|P2851–2854 phản ánh đúng hướng triển khai, cần dùng nhất quán tên đề tài trên bìa và giới hạn kết quả theo mẫu. Đối chiếu trực tiếp năm mục tiêu.|Đồng bộ tên trong kết luận với bìa, giữ nguyên thông tin hành chính.|V · P2850–2854|FIXED|—|
|R125|HẠN CHẾ · tr. 147|P1|P2873 thiên về từ điển. Nêu giới hạn NER, SBERT, nhãn gần nghĩa và nguồn lịch sử. Giữ hạn chế phạm vi, thời gian, cục bộ và khác biệt chỉ tiêu.|Ghi giới hạn chuẩn hóa ngữ nghĩa, nguồn và phạm vi suy rộng.|J · P2868–2878|FIXED|—|
|R127|TÀI LIỆU THAM KHẢO · tr. 150|P1|Danh mục 55 nguồn thiếu liên kết với lời văn, nhất là NLP. Rà lại các chỉ dẫn cụ thể ở bảng tài liệu, không tự loại nguồn vắng trích dẫn.|Hiệu chỉnh [1], bổ sung [56]–[59] và sửa các trích dẫn lệch lĩnh vực.|R · P2885–2945|PARTIALLY_FIXED|Nguồn ảnh, phiên bản và ngày truy cập thật|

### P2

| Mã | Mục | Ưu tiên | Trước chỉnh sửa | Sau chỉnh sửa | Bằng chứng | Trạng thái | Còn lại |
|---|---|---|---|---|---|---|---|
|R031|1.4.. CƠ SỞ LÝ THUYẾT VỀ XỬ LÝ NGÔN NGỮ TỰ NHIÊN · tr. 19|P2|Tiêu đề gốc có hai dấu chấm ở 1.4.. Ghi nhận để nhóm quyết định khi soát bản in, giữ nguyên dàn ý.|Giữ nguyên dấu chấm đôi do yêu cầu khóa tiêu đề.|W · P438|PRESERVED|Chỉ sửa nếu được mở khóa tiêu đề|
|R048|1.4.5. Phương pháp học đa nhãn (Multi-label Learning) · tr. 33|P2|P529–559 mô tả sigmoid đa nhãn khá dài. Chỉ rõ vai trò đối chiếu ngay tại đoạn kết, tránh hiểu đó là hàm mất mát đã chạy.|Tách sigmoid đa nhãn khỏi quyết định BIO từng token, bỏ đoạn trắng.|N · P529–559|FIXED|—|
|R093|3.2.1.1. Lý do lựa pháp gán nhãn đa loại thực thể (Multi-type NER) · tr. 83|P2|P2075 có cụm “Lý do lựa pháp”. Ghi nhận lỗi đánh máy, giữ nguyên nhãn và ví dụ hai loại thực thể.|Khóa nguyên văn nhãn mục theo yêu cầu.|N · P2075–2089|PRESERVED|Chỉ sửa nếu được mở khóa tiêu đề|

### KEEP

| Mã | Mục | Ưu tiên | Trước chỉnh sửa | Sau chỉnh sửa | Bằng chứng | Trạng thái | Còn lại |
|---|---|---|---|---|---|---|---|
|R001|LỜI CẢM ƠN · tr. 4|KEEP|Lời đầu tiên, chúng em xin gửi lời cảm ơn chân thành đến tất cả… · T3|Lời cảm ơn phù hợp với bối cảnh tiểu luận. Giữ lời ghi nhận đóng góp.|W · P120–139|PRESERVED|—|
|R005|PHẦN MỞ ĐẦU · tr. 1|KEEP|Mốc bố cục|Đúng vai trò dẫn vào vấn đề, mục tiêu, phương pháp và giới hạn. Giữ thứ tự.|W · P277|PRESERVED|—|
|R006|1. TÍNH CẤP THIẾT CỦA ĐỀ TÀI · tr. 1|KEEP|Trong những năm gần đây, quá trình hội nhập quốc tế, chuyển đổi…|Động cơ kết hợp ba nguồn phù hợp với việc phải đối chiếu các đơn vị quan sát khác nhau. Giữ ở mức đặt vấn đề.|S · P278–284|PRESERVED|—|
|R008|3. PHƯƠNG PHÁP NGHIÊN CỨU · tr. 3|KEEP|Mốc bố cục|Giữ cách tách nghiên cứu lý thuyết, thu thập, thiết kế, triển khai và đánh giá.|W · P292|PRESERVED|—|
|R010|3.2. Phương pháp thu thập và phân tích dữ liệu · tr. 3|KEEP|Đề tài tiến hành thu thập dữ liệu từ ba nhóm nguồn chính. Nhóm …|Đúng ba loại đầu vào. Giữ phân biệt xử lý tệp với thu thập trên website.|S · P296–298|PRESERVED|—|
|R011|3.3. Phương pháp phân tích và thiết kế hệ thống · tr. 4|KEEP|Nhóm nghiên cứu phân tích các yêu cầu nghiệp vụ và yêu cầu kỹ t…|Giữ phương pháp thiết kế lớp và mô hình đa chiều. Có hiện vật triển khai tương ứng.|G · P299–301|PRESERVED|—|
|R014|4. ĐỐI TƯỢNG VÀ PHẠM VI NGHIÊN CỨU · tr. 5|KEEP|Mốc bố cục|Cách tách đối tượng và phạm vi hợp lý.|S · P311|PRESERVED|—|
|R015|4.1. Đối tượng nghiên cứu · tr. 5|KEEP|Đối tượng nghiên cứu của đề tài là dữ liệu liên quan đến nguồn …|Giữ ba đối tượng dữ liệu và hệ thống xử lý. Không mở rộng thành khảo sát đại diện dân số.|S · P312–315|PRESERVED|—|
|R018|PHẦN NỘI DUNG · tr. 9|KEEP|Mốc bố cục|Mốc chuyển sang bốn chương rõ ràng.|W · P334|PRESERVED|—|
|R019|CHƯƠNG 1: CƠ SỞ LÝ THUYẾT · tr. 9|KEEP|Mốc bố cục|Giữ nền tảng kiến trúc và xử lý văn bản. Những điểm cần sửa cục bộ được ghi riêng.|R · P335|PRESERVED|—|
|R020|1.1. KIẾN TRÚC DỮ LIỆU · tr. 9|KEEP|Mốc bố cục|Giữ cách đặt vấn đề từ các mô hình lưu trữ tới Lakehouse.|R · P336|PRESERVED|—|
|R021|1.1.1. Khái niệm kiến trúc dữ liệu · tr. 9|KEEP|Kiến trúc dữ liệu (Data Architecture) là khung thiết kế tổng th…|Khái niệm tổ chức luồng dữ liệu phù hợp với phần thiết kế tiếp theo.|R · P337–339|PRESERVED|—|
|R022|1.1.2. Các mô hình kiến trúc dữ liệu · tr. 9|KEEP|Mốc bố cục|Giữ phân biệt kho dữ liệu và hồ dữ liệu ở mức khái niệm.|R · P340|PRESERVED|—|
|R025|1.2. KIẾN TRÚC HỆ THỐNG DATA LAKEHOUSE · tr. 12|KEEP|Mốc bố cục|Giữ liên hệ lưu trữ đối tượng, định dạng bảng và công cụ tính toán.|R · P364|PRESERVED|—|
|R027|1.2.2. Các thành phần của kiến trúc Data Lakehouse · tr. 15|KEEP|Kiến trúc Data Lakehouse được tổ chức thành các lớp chức năng k…|Giữ mô tả chức năng lưu trữ, metadata, xử lý và truy vấn độc lập.|A · P380–397|PRESERVED|—|
|R028|1.3. CÁCH TỔ CHỨC DỮ LIỆU TRONG LAKEHOUSE PLATFORM. · tr. 16|KEEP|Mốc bố cục|Giữ cách tổ chức theo mức độ tinh chế.|D · P398|PRESERVED|—|
|R030|1.3.2. Các tầng của kiến trúc Medallion. · tr. 17|KEEP|Lớp Bronze - Dữ liệu thô (Raw Data Layer)|Giữ mô tả mục đích ba tầng, để chi tiết định dạng và chuẩn hóa ở Chương 2–3.|D · P411–437|PRESERVED|—|
|R032|1.4.1. Tổng quan về xử lý ngôn ngữ tự nhiên (NLP) · tr. 19|KEEP|Xử lý ngôn ngữ tự nhiên (Natural Language Processing – NLP) là …|Giữ liên hệ giữa NLP và trường mô tả công việc. Hình P445 chỉ minh họa phạm vi NLP.|N · P439–445|PRESERVED|—|
|R033|1.4.2. Kiến trúc Transformer · tr. 20|KEEP|Mốc bố cục|Khung lý thuyết Transformer phù hợp để giải thích bộ mã hóa.|N · P446|PRESERVED|—|
|R036|1.4.2.3. Cơ chế tự chú ý (Self-Attention) · tr. 23|KEEP|Self-Attention là cơ chế cho phép mô hình xác định mức độ liên …|Công thức P469 có hệ số căn bậc hai của chiều khóa, phù hợp phép chú ý tích vô hướng.|R · P460–472|PRESERVED|—|
|R037|1.4.2.4. Cơ chế chú ý đa đầu (Multi-Head Attention) · tr. 24|KEEP|Multi-Head Attention được phát triển nhằm mở rộng khả năng biểu…|Giữ phân biệt nhiều đầu với một đầu. Ghi nguồn chung với hình P477 khi xử lý trích dẫn.|R · P473–479|PRESERVED|—|
|R038|1.4.2.5. Mã hóa vị trí (Positional Encoding) · tr. 25|KEEP|Do cơ chế Attention không tự cung cấp thông tin về thứ tự xuất …|Giữ cách giải thích vai trò thứ tự trong chuỗi ở mức lý thuyết.|R · P480–483|PRESERVED|—|
|R039|1.4.2.6. Cơ chế xếp chồng các tầng (Stacked Layers) · tr. 25|KEEP|Transformer sử dụng nhiều tầng xử lý được tổ chức theo cấu trúc…|Giữ giải thích xếp tầng, không quy cấu trúc Decoder cho checkpoint phân loại token.|R · P484–488|PRESERVED|—|
|R040|1.4.3. Nhận dạng thực thể có tên (NER) · tr. 26|KEEP|Mốc bố cục|Phân tích NER gắn đúng mục đích khai thác kỹ năng.|N · P489|PRESERVED|—|
|R041|1.4.3.1. Định nghĩa và giới thiệu · tr. 26|KEEP|Sự kết hợp giữa các thành phần trên giúp Transformer nâng cao k…|Giữ định nghĩa thực thể và phạm vi văn bản.|N · P490–496|PRESERVED|—|
|R042|1.4.3.2. Các phương pháp tiếp cận bài toán NER · tr. 27|KEEP|Quá trình phát triển của bài toán nhận dạng thực thể có tên gắn…|Phân loại các hướng nhận diện hợp lý khi dùng làm tổng quan.|N · P497–503|PRESERVED|—|
|R043|1.4.3.3. Nguyên lý hoạt động · tr. 29|KEEP|Nguyên lý hoạt động của nhận dạng thực thể có tên (NER) dựa trê…|Giữ liên hệ giữa gán nhãn và nhận diện ranh giới.|N · P504–506|PRESERVED|—|
|R044|1.4.4. Mô hình XLM-RoBERTa · tr. 30|KEEP|Mốc bố cục|Mô hình có checkpoint phù hợp trong kho.|N · P507|PRESERVED|—|
|R047|1.4.4.3. Cơ chế Fine-tuning cho tác vụ NER · tr. 32|KEEP|Fine-tuning là phương pháp tinh chỉnh mô hình ngôn ngữ đã được …|Đầu ra Softmax P525 phù hợp phân loại một nhãn BIO cho mỗi token.|N · P521–528|PRESERVED|—|
|R049|CHƯƠNG 2: XÂY DỰNG KIẾN TRÚC HỆ THỐNG · tr. 34|KEEP|Mốc bố cục|Mạch từ nguồn đến kiến trúc và mô hình vật lý phù hợp.|A · P560|PRESERVED|—|
|R050|2.1. GIỚI THIỆU NGUỒN DỮ LIỆU · tr. 34|KEEP|Hệ thống sử dụng ba nhóm dữ liệu chính gồm dữ liệu tuyển sinh đ…|Giữ cách chia Economic, Education, Jobs.|S · P561–562|PRESERVED|—|
|R054|2.2. KIẾN TRÚC HỆ THỐNG · tr. 36|KEEP|Mốc bố cục|Giữ phân lớp và vai trò thành phần. Đánh giá sơ đồ riêng dưới đây.|A · P593|PRESERVED|—|
|R056|2.2.2. Các tầng kiến trúc (Layered Architecture) · tr. 36|KEEP|Để hiện thực hóa các nguyên lý thiết kế đã đề ra, kiến trúc hệ …|Giữ cách phân biệt ứng dụng, phân tích và dữ liệu.|A · P596–597|PRESERVED|—|
|R060|2.3. LUỒNG DỊCH CHUYỂN DỮ LIỆU · tr. 39|KEEP|Luồng dịch chuyển dữ liệu trong hệ thống được xây dựng theo kiế…|Giữ phân biệt luồng dữ liệu tổng thể và xử lý chi tiết.|B · P618–619|PRESERVED|—|
|R062|2.3.2. Sơ đồ luồng dữ liệu mức 1 (DFD Level 1) · tr. 40|KEEP|Mốc bố cục|Giữ cách tách xử lý theo tầng và quản lý gia tăng.|B · P626|PRESERVED|—|
|R065|2.4. VAI TRÒ CỦA CÁC THÀNH PHẦN TRONG HỆ THỐNG · tr. 42|KEEP|Mốc bố cục|Giữ trình tự giải thích các vai trò công nghệ.|A · P640|PRESERVED|—|
|R067|2.4.2. MinIO · tr. 43|KEEP|Trong hệ thống, MinIO đóng vai trò là kho lưu trữ trung tâm, ti…|MinIO lưu đối tượng. Giữ phân biệt nơi lưu vật lý với catalog.|A · P643–644|PRESERVED|—|
|R068|2.4.3. Apache Parquet · tr. 43|KEEP|Apache Parquet là định dạng tệp mã nguồn mở lưu trữ dữ liệu the…|Giữ Parquet là định dạng tệp cột, phân biệt với bảng có nhật ký.|B · P645–647|PRESERVED|—|
|R070|2.4.5. Trino · tr. 44|KEEP|Trino là công cụ truy vấn SQL phân tán (Distributed SQL Query E…|Giữ Trino là lớp truy vấn, có truy vấn thực tế trên năm schema.|A · P654–660|PRESERVED|—|
|R071|2.4.6. Apache Superset · tr. 44|KEEP|Apache Superset được triển khai nhằm cung cấp giao diện khai th… · T4|Giữ vai trò kết nối và trực quan hóa qua tập dữ liệu ảo. T4 là bảng khái niệm.|V · P661–682|PRESERVED|—|
|R073|2.4.8. Hive Metastore · tr. 45|KEEP|Trong hệ thống Data Lakehouse của đề tài, Hive Metastore đóng v…|Giữ vai trò tra cứu metadata thay vì lưu tệp phân tích.|A · P685–694|PRESERVED|—|
|R076|2.4.11. Docker · tr. 47|KEEP|Trong hệ thống, với Docker các công cụ như Airflow, Spark, MinI…|Giữ mô tả đóng gói bằng Docker Compose.|A · P705–707|PRESERVED|—|
|R077|2.5. THIẾT KẾ MÔ HÌNH DỮ LIỆU Ở CÁC LỚP · tr. 47|KEEP|Mốc bố cục|Giữ trình tự ba lớp và mô hình chiều.|G · P708|PRESERVED|—|
|R079|2.5.2. Cấu trúc dữ liệu lớp Silver · tr. 48|KEEP|Định dạng lưu trữ ở MinIO: Delta|Giữ mô hình theo thực thể. Số bảng logic khớp 6 + 4 + 3.|D · P759–761|PRESERVED|—|
|R082|2.5.2.3. Mô hình dữ liệu kinh tế – lao động · tr. 54|KEEP|a. Bảng economic_statistics · T17–19|T17–19 tách economic, enterprise và labour. Giữ giá trị, đơn vị, trạng thái và nguồn của phép biến đổi rộng sang dài.|E · P1093–1255|PRESERVED|—|
|R086|CHƯƠNG 3: XÂY DỰNG PIPELINE XỬ LÝ DỮ LIỆU VÀ ĐÁNH GIÁ MÔ HÌNH · tr. 70|KEEP|Mốc bố cục|Giữ vị trí trình bày triển khai theo tầng. Đánh giá ML là ứng dụng của dữ liệu đã chuẩn hóa.|O · P1822|PRESERVED|—|
|R088|3.1.1. Dữ liệu tuyển sinh đại học · tr. 72|KEEP|Dữ liệu tuyển sinh đại học được thu thập nhằm phản ánh quy mô t… · T36–37|T36–37 giữ hai loại tệp, 7.081 dòng tuyển sinh và 168 dòng lịch. Không dùng tổng 7.249 làm số chương trình.|U · P1859–1897|PRESERVED|—|
|R090|3.1.3. Dữ liệu kinh tế – lao động · tr. 79|KEEP|Dữ liệu kinh tế - lao động được thu thập nhằm cung cấp thông ti… · T43–46|T43–46 giữ 18 nguồn tệp và 805 dòng rộng. Đây là số đã có đối chứng trước, không phải số dòng fact.|E · P2002–2069|PRESERVED|—|
|R091|3.2. HUẤN LUYỆN VÀ ĐÁNH GIÁ MÔ HÌNH TRÍCH XUẤT KỸ NĂNG · tr. 83|KEEP|Mốc bố cục|Giữ quy trình gán nhãn, tinh chỉnh và tích hợp. Phần số đo thiếu nằm tại kết quả thực nghiệm.|N · P2070|PRESERVED|—|
|R092|3.2.1. Quy trình chuẩn bị và gán nhãn lại tập dữ liệu · tr. 83|KEEP|Dữ liệu tuyển dụng được thu thập từ các nền tảng tuyển dụng trự…|Giữ kiểm duyệt thủ công và điều kiện nhận văn bản.|N · P2071–2074|PRESERVED|—|
|R094|3.2.1.2. Quy tắc gán nhãn · tr. 84|KEEP|Để đảm bảo tính nhất quán của tập dữ liệu huấn luyện, nhóm xây … · T48–52|T48–52 giữ phân biệt ranh giới thực thể, loại kỹ năng và năm nhãn BIO.|N · P2090–2183|PRESERVED|—|
|R095|3.2.1.3. Quy trình gán nhãn dữ liệu · tr. 87|KEEP|Quy trình chuẩn bị và gán nhãn dữ liệu được xây dựng theo hướng… · T53–55|Giữ chuỗi đề xuất, duyệt và approved. Hình P2265 cần hoàn tất số hình cùng các hình Chương 3.|N · P2184–2268|PRESERVED|—|
|R096|3.2.2. Fine-tune mô hình XLM-Roberta Large · tr. 92|KEEP|Sau khi hoàn thành quá trình chuẩn bị và gán nhãn dữ liệu, nhóm…|Có mô hình cục bộ và manifest. Cách gọi XLM-RoBERTa Large nên thống nhất khi nhắc trong văn bản.|N · P2269–2270|PRESERVED|—|
|R099|3.2.2.3. Kiến trúc mô hình XLM-RoBERTa Large và thiết lập Tokenizer · tr. 94|KEEP|XLM-RoBERTa (Cross-lingual Language Model – RoBERTa) là mô hình… · T59–60|T59–60 phù hợp bộ mã hóa và cách chia cửa sổ 512, chồng 64. Giữ phần ánh xạ offset.|N · P2337–2404|PRESERVED|—|
|R100|3.2.2.4. Hàm mất mát · tr. 97|KEEP|Trong bài toán nhận diện thực thể kỹ năng, mô hình XLM-RoBERTa …|Giữ Softmax và entropy chéo cho token được gán nhãn. Không dùng sigmoid đa nhãn cho nhánh này.|N · P2405–2417|PRESERVED|—|
|R101|3.2.2.5. Siêu tham số huấn luyện · tr. 98|KEEP|Quá trình tinh chỉnh mô hình được triển khai bằng thư viện PyTo… · T61|T61 phù hợp các mặc định mã huấn luyện. Không suy từ FP16 có điều kiện rằng máy đã dùng GPU.|N · P2418–2477|PRESERVED|—|
|R103|3.2.3.1. Phương pháp và các chỉ số đánh giá · tr. 101|KEEP|Đối với bài toán nhận diện thực thể có tên (NER), việc sử dụng … · T62|T62 và công thức P2503–2515 đúng theo TP, FP, FN. Giữ phân biệt đánh giá chuỗi token và exact span.|N · P2479–2516|PRESERVED|—|
|R106|3.3. TRIỂN KHAI TẦNG XỬ LÝ DỮ LIỆU · tr. 110|KEEP|Mốc bố cục|Giữ phân biệt làm sạch, tích hợp và cơ chế cập nhật.|O · P2617|PRESERVED|—|
|R107|3.3.1. Triển khai làm sạch và chuẩn hóa dữ liệu tại lớp Silver bằng Apache Spark · tr. 110|KEEP|DAG 02_silver_transformation chịu trách nhiệm điều phối quá trì…|Hình P2621 đúng sáu task nối tiếp. Không suy thành mọi bước NER đều là phép biến đổi Spark phân tán.|D · P2618–2622|PRESERVED|—|
|R110|3.3.1.3. Cơ chế xử lý dữ liệu kinh tế - lao động · tr. 113|KEEP|Dữ liệu kinh tế – lao động tại tầng Bronze được tiếp nhận từ 18…|P2647–2670 minh họa đúng phép chuyển 805 dòng thành 8.976 quan sát. Giữ ví dụ Hà Nội, giải thích chỉ báo và đơn vị.|E · P2642–2673|PRESERVED|—|
|R112|3.3.3. Triển khai cơ chế xử lý dữ liệu gia tăng · tr. 119|KEEP|Trong hệ thống Data Lakehouse, dữ liệu tuyển dụng được thu thập…|P2688–2710 đúng giới hạn phát hiện tệp mới, snapshot và xét lại trạng thái. Không suy chỉ đọc dòng mới trong mọi bước.|B · P2686–2711|PRESERVED|—|
|R118|CHƯƠNG 4: TRIỂN KHAI HỆ THỐNG VÀ KẾT QUẢ PHÂN TÍCH · tr. 128|KEEP|Mốc bố cục|Giữ mạch môi trường, kết quả triển khai rồi phân tích.|V · P2747|PRESERVED|—|
|R122|4.2. XÂY DỰNG HỆ THỐNG TRỰC QUAN HÓA PHÂN TÍCH NGUỒN NHÂN LỰC VÀ THỊ TRƯỜNG LAO ĐỘNG. · tr. 131|KEEP|Sau khi dữ liệu được xử lý, chuẩn hóa và tổng hợp tại tầng Gold…|Giữ nguyên phần người dùng đã hoàn thiện, gồm hình 4.14 mang số 17. Đối chiếu theo tên và bộ lọc thay vì áp số của ZIP.|V · P2769–2849|PRESERVED|—|
|R126|HƯỚNG PHÁT TRIỂN · tr. 149|KEEP|Trong thời gian tới, hệ thống có thể được tiếp tục phát triển t…|P2881–2882 phù hợp nhu cầu tăng lịch sử và kiểm định độc lập. Giữ ở thì dự kiến.|Q · P2879–2884|PRESERVED|—|
