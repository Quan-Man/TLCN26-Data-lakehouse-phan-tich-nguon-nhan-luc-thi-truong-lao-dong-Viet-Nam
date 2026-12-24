# Kỹ năng trong Dashboard V7.1 · Kiểm chứng ngày 22/12/2026

**17.204 trong 17.508 tin có liên kết kỹ năng (98,26%).** Con số này mô tả độ phủ trong Gold. F1 của mô hình khi khớp chính xác thực thể trên tập validation riêng là **68,56%**. Không dùng độ phủ hoặc số kỹ năng trung bình để đánh giá độ chính xác.

Tệp cập nhật `Labor_Market_Dashboard_V7.1.zip` · bản sao gốc `Labor_Market_Dashboard_V7.1.before_skills.zip`. Dashboard vẫn có slug `labor-market-v7-1-research` và UUID `07ffb25e-054a-488a-8e8f-e3f01659ab4f`. Ba chart Skills cũ được thay bằng 12 chart mới có UUID riêng. Word Cloud được bỏ vì lặp nội dung xếp hạng. Dùng số phụ 19.1–21.4 để giữ nguyên chart dự báo 22 và 18 chart trước phần Skills.

## Nguồn gốc kỹ năng

|Bước|Bằng chứng trong repository|Vai trò|
|---|---|---|
|Luồng chạy|dags/02_silver_transformation.py L28–45, jobs/silver/clean_jobs.py L1246–1338|DAG gọi clean_jobs.py. Các đoạn mã xử lý từ điển trong jobs/silver/normalize_skill.py, jobs/silver/extract_job_info.py và jobs/nlp/skill_embedding.py không phải bằng chứng rằng DAG đang thêm độc lập các kỹ năng dò theo từ điển.|
|Văn bản|jobs/silver/clean_jobs.py L41–90, 505–514|Bỏ HTML, script và style, xử lý xuống dòng, khoảng trắng. Yêu cầu, mô tả và cả nhãn kỹ năng từ nguồn đều đi qua NER.|
|Tách đoạn và nhận diện|jobs/nlp/ner.py L7–126, data/nlp/models_ai_trial/round_000500/model/config.json|XLM-RoBERTa phân loại token theo BIO, cho vị trí và loại HARD_SKILL hoặc SOFT_SKILL. Regex chia theo dòng và ranh giới câu rồi trả offset về văn bản gốc. Tokenizer của mô hình xử lý từng đoạn. Chưa thấy một bước tách từ tiếng Việt chuyên biệt trong luồng này.|
|Quy tắc|jobs/nlp/ner.py, jobs/silver/clean_jobs.py L301–439|Ngưỡng tin cậy 0,75, chỉnh ranh giới từ, cắt dấu câu, loại vùng chồng và kiểm tra cấu trúc. Kiểu cứng hoặc mềm đến từ nhãn mô hình. Không suy ra mức độ bắt buộc.|
|Khử trùng và chuẩn hóa|jobs/silver/clean_jobs.py L440–504, 600–647, 1015–1074, 1330–1337|Chọn bản ghi thắng theo định danh, khử trùng nghiệp vụ, giữ kỹ năng của phiên bản mới nhất. Casefold và NFC, gom cùng loại bằng SBERT ở ngưỡng 0,85. Tạo mã từ loại và tên đại diện. Mỗi cặp giữ bằng chứng tốt nhất theo độ tin cậy và tương đồng.|
|Cache|jobs/silver/clean_jobs.py L344–410, 1130–1150, data/kaggle/output/ner_cache_segmented.sqlite|Có bộ nhớ đệm và tùy chọn SQLite chỉ đọc. Hai file ner_cache.sqlite và ner_cache_segmented.sqlite đều có 49.472 khóa văn bản. Bản segmented khớp dấu vân tay mã NER, normalization và trọng số round_000500, aggregation first, ngưỡng 0,75. Bản còn lại khác mã NER. Khi cấu hình SQLite, thiếu văn bản sẽ báo lỗi. Không xác nhận file nào đã bật chỉ bằng số hit.|
|Gold|jobs/gold/build_jobs_gold.py L39–75, jobs/gold/build_fact_job_skill.py L153–206|Tra dimension theo khóa hiệu lực. Tin còn trong Silver lấy bằng chứng hiện hành. Tin được giữ lại ngoài Silver tiếp tục dùng cặp cũ. Gold hiện có 138.184 liên kết hiện hành và 334 liên kết lịch sử. Cả 119 mã lịch sử khớp configs/mappings/skill_dictionary.csv. Chưa thể chứng minh cách phát hiện từng liên kết cũ.|
|ML|jobs/machine_learning/gap.py L84–104|Mỗi nhóm và skill_id đếm job_fact_key duy nhất rồi chia số tin của nhóm. Tỷ lệ có trạng thái bắt buộc xác định lớn nhất bằng 0 ở dữ liệu kiểm tra.|
|Đánh giá|jobs/nlp/train_ner.py L55–70 và `data/nlp/models_ai_trial/round_000500/training_manifest.json`|Một dự đoán đúng khi trùng start, end và label. Chart 21.4 dùng số TP, FP, FN lưu sẵn, không chạy lại huấn luyện hoặc suy luận.|

## Đối soát Silver và Gold

Trino có catalog delta và system. Không thấy schema Silver hoặc bảng NER riêng trong danh mục Delta đã kiểm tra. Đọc cục bộ `data/silver/jobs/latest.json` trỏ tới `data/silver/jobs/snapshots/20261217T185252_ff3b2f2da249/`. Manifest ghi ner-sbert-dynamic-v3 và checkpoint round_000500. metrics.json ghi 49.989 cache hit, 67.114 miss và 5 span bị từ chối ở bước kiểm tra. Không cộng các số này thành số thực thể.

- job_skills.parquet có 138.184 cặp riêng trên 17.134 trong 17.430 tin Silver. Số này khớp số dòng hiện hành trong Gold ở cấp tổng hợp.
- Có 13.655 chuỗi extracted_skill_name khác nhau trên các dòng còn lại. Sau casefold và NFC, phân biệt cả loại thì có 10.268 tên cứng và 1.088 tên mềm. Sau chuẩn hóa có 3.598 mã (3.305 cứng và 293 mềm), 3.589 tên nếu bỏ qua loại. 46.407 dòng có chuỗi đã gấp chữ khác tên đại diện. Đây là thống kê trên bản ghi đã khử trùng, không khôi phục được toàn bộ dự đoán ban đầu để đo mức giảm trước và sau SBERT.
- Gold có thêm 78 tin lịch sử. 334 cặp cũ gồm 227 cứng, 105 mềm và 2 ngoại ngữ. Giữ ngoại ngữ riêng trên donut. Nhãn chưa biết sẽ vào nhóm khác, số quan sát hiện tại bằng 0.
- Đọc schema bằng delta.information_schema.columns. fact_job_posting có 17.508 dòng, 17.508 job_id và job_fact_key. fact_job_skill có 138.518 dòng và đúng 138.518 cặp (job_id, skill_id), không thiếu ID. dim_skill có 7.803 khóa riêng. Ghép skill_key và kiểm tra skill_id không tăng dòng. Không dùng toàn bộ dimension để đếm kỹ năng có quan sát.
- Gold ghi nhận 3.717 mã, 3.708 tên. Top kỹ năng phân biệt nhãn trùng bằng loại, đối chiếu được 3.717 nhãn sau xử lý. Kỹ năng cứng có 99.854 liên kết và 3.407 mã. Kỹ năng mềm có 38.662 liên kết và 309 mã. Ngoại ngữ có 2 liên kết và 1 mã.
- Trung bình 7,9117 kỹ năng/tin, trung vị 7, lớn nhất 49. Số 0 ở đây chỉ có nghĩa không có cặp kỹ năng trong Gold. Trung vị xác nhận qua phân bố tần số từng số nguyên.
- Careerviet có 15.548/15.779 tin (98,54%), Timviec365 có 1.656/1.729 tin (95,78%). Khác biệt độ phủ có thể liên quan tới nội dung và nguồn, chưa cho thấy mô hình chính xác hơn ở nguồn nào.

|Số kỹ năng trên tin|0|1–5|6–10|11–15|16–20|21–25|26–30|31–35|36–40|41–45|46–50|
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|Tin|304|5.665|7.309|2.932|921|275|71|19|8|1|3|

## Đánh giá NER có gán nhãn

84 văn bản, 825 thực thể. Precision = TP/(TP+FP), Recall = TP/(TP+FN), F1 = 2TP/(2TP+FP+FN). Dòng chung tính từ tổng số đếm. Kết quả áp dụng cho tập validation của checkpoint, không đánh giá SBERT hoặc toàn bộ Gold.

|Loại|TP|FP|FN|Precision|Recall|F1|
|---|---:|---:|---:|---:|---:|---:|
|Chung|664|448|161|59.71%|80.48%|68.56%|
|Kỹ năng cứng|462|376|129|55.13%|78.17%|64.66%|
|Kỹ năng mềm|202|72|32|73.72%|86.32%|79.53%|

## Danh mục Skills và vai trò phân tích

|Chart|Dataset|Metric SQL|Chiều, giới hạn và cách đọc|
|---|---|---|---|
|19.1 · Tin có kỹ năng|v71_skill_pairs|`COUNT(DISTINCT job_id)`|Toàn mẫu. Đếm mỗi tin có ít nhất một liên kết kỹ năng đúng một lần.|
|19.2 · Kỹ năng khác nhau|v71_skill_pairs|`COUNT(DISTINCT skill_id)`|Toàn mẫu. Đếm mã xuất hiện trên tin, kể cả khi nhiều mã trùng tên.|
|19.3 · Liên kết tin – kỹ năng|v71_skill_pairs|`COUNT(*)`|Toàn mẫu. Mỗi cặp job_id và skill_id chỉ đóng góp một lần.|
|19.4 · Tỷ lệ tin có kỹ năng|v71_skill_counts|`1e0*COUNT(DISTINCT IF(skill_count>0,job_id,NULL))/NULLIF(COUNT(DISTINCT job_id),0)`|Toàn mẫu. Độ phủ của kết quả khai thác kỹ năng trên toàn bộ tin trong Gold.|
|20.1 · 15 kỹ năng được nhiều tin đề cập nhất|v71_skill_pairs|`COUNT(DISTINCT job_id)`|skill_name. Đếm mã tin riêng theo kỹ năng sau chuẩn hóa. Nhãn trùng tên được phân biệt theo loại.|
|20.2 · Cơ cấu liên kết theo loại kỹ năng|v71_skill_pairs|`COUNT(*)`|skill_type. Mẫu số là số cặp tin và kỹ năng. Ngoại ngữ được giữ riêng. Loại thiếu hoặc lạ vào nhóm khác.|
|20.3 · 10 kỹ năng cứng theo số tin|v71_skill_pairs|`COUNT(DISTINCT job_id)`|skill_name. Đếm mã tin riêng theo kỹ năng sau chuẩn hóa. Nhãn trùng tên được phân biệt theo loại.|
|20.4 · 10 kỹ năng mềm theo số tin|v71_skill_pairs|`COUNT(DISTINCT job_id)`|skill_name. Đếm mã tin riêng theo kỹ năng sau chuẩn hóa. Nhãn trùng tên được phân biệt theo loại.|
|21.1 · Phân bố số kỹ năng trên mỗi tin|v71_skill_counts|`COUNT(DISTINCT job_id)`|skill_bin. Mỗi cột đếm số tin theo khoảng số kỹ năng khác nhau. 00 là tin chưa có liên kết.|
|21.2 · Độ phủ kỹ năng theo nguồn tin|v71_skill_counts|`1e0*COUNT(DISTINCT IF(skill_count>0,job_id,NULL))/NULLIF(COUNT(DISTINCT job_id),0)`|source_name. Tỷ lệ tin có ít nhất một kỹ năng trong mỗi nguồn, gồm cả tin lịch sử.|
|21.3 · Tỷ lệ tin đề cập 12 kỹ năng phổ biến theo nhóm ngành (%)|v71_skill_sector|`ROUND(MAX(share_value)*100,2)`|sector × skill_label. Xếp theo tổng số tin nhắc tới từng mã kỹ năng. Ô hiển thị phần trăm trong nhóm, giữ trống nếu thiếu dữ liệu.|
|21.4 · Đánh giá NER trên 84 văn bản đã gán nhãn|v71_ner_validation|`MAX(p_score)`<br>`MAX(r_score)`<br>`MAX(f_score)`|category. Kết quả validation cố định của round_000500. Đúng khi khớp cả vị trí bắt đầu, kết thúc và loại kỹ năng.|

Hai bảng xếp hạng theo loại dùng điều kiện skill_type bằng Kỹ năng cứng hoặc Kỹ năng mềm. Mỗi biểu đồ giới hạn 10 dòng, bảng tổng giới hạn 15. Donut đếm cặp. Histogram dùng cột ECharts trên khoảng rời rạc có nhóm 0 riêng. Biểu đồ theo nguồn và đánh giá NER là hai biểu đồ bổ sung. Kết quả đánh giá chỉ thay đổi khi cập nhật manifest và xuất lại dataset.

Heatmap dùng run gap hoàn thành gần nhất, khi kiểm tra là năm 2025, mapping candidate-local-groups-2025-title-review-v3. Đối chiếu 1.242 dòng ml_skill_gap với mẫu số ml_training_gap, sai số tỷ phần tối đa dưới 6 × 10⁻¹⁷. Có 915 mã, 7 nhóm có quan sát. Top 12 toàn mẫu cho 52 ô có dữ liệu ở 6 nhóm AGR (2 tin), ECO (175), EDU (4), ENG (442), IT (78), SOC (82). ART có tin nhưng không có ô trong top 12. SCI có mẫu số 0. Không nội suy ô thiếu. Chú ý tỷ lệ lớn ở nhóm rất nhỏ.

## SQL virtual dataset đã kiểm tra trên Trino

### v71_skill_pairs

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

### v71_skill_counts

```sql
WITH per_job AS (
 SELECT j.job_id, j.source_name, COUNT(DISTINCT f.skill_id) AS skill_count
 FROM delta.jobs.fact_job_posting j
 LEFT JOIN delta.jobs.fact_job_skill f ON j.job_id=f.job_id
 GROUP BY j.job_id,j.source_name
)
SELECT job_id,source_name,skill_count,
 CASE WHEN skill_count=0 THEN '00'
 ELSE concat(format('%02d',5*((skill_count-1)/5)+1),'-',format('%02d',5*((skill_count-1)/5)+5)) END AS skill_bin
FROM per_job
```

### v71_skill_sector

```sql
WITH latest AS (
 SELECT run_id FROM delta.ml.ml_runs
 WHERE model_selection='gap' AND status='completed'
 ORDER BY created_at DESC,run_id DESC LIMIT 1
), evidence AS (
 SELECT g.group_code, g.skill_id, g.skill_name, g.mentioned_postings,
        g.mentioned_posting_share, t.posting_count
 FROM delta.ml.ml_skill_gap g
 JOIN latest r ON g.run_id=r.run_id
 JOIN delta.ml.ml_training_gap t ON g.run_id=t.run_id AND g.group_code=t.group_code
 WHERE t.posting_count>0 AND g.mentioned_posting_share IS NOT NULL
), ranked AS (
 SELECT skill_id, MIN(skill_name) AS label,
        ROW_NUMBER() OVER (ORDER BY SUM(mentioned_postings) DESC,skill_id) AS rk
 FROM evidence GROUP BY skill_id
)
SELECT concat(e.group_code,' (',cast(cast(e.posting_count AS bigint) AS varchar),')') AS sector,
       concat(format('%02d',r.rk),' ',r.label) AS skill_label,
       e.mentioned_posting_share AS share_value
FROM evidence e JOIN ranked r ON e.skill_id=r.skill_id
WHERE r.rk<=12
```

### v71_ner_validation

```sql
SELECT category,
  CAST(tp AS double)/NULLIF(tp+fp,0) AS p_score,
  CAST(tp AS double)/NULLIF(tp+fn,0) AS r_score,
  2e0*tp/NULLIF(2e0*tp+fp+fn,0) AS f_score
FROM (VALUES ('Chung',664,448,161),('Kỹ năng cứng',462,376,129),('Kỹ năng mềm',202,72,32)) AS v(category,tp,fp,fn)
```

## Kiểm tra gói

31 chart, 12 virtual dataset, 1 database, 1 dashboard. Kiểm CRC, khóa YAML trùng, chuyển đổi JSON, 45 UUID tài sản, ánh xạ dataset, trường metric, cây bố cục và 3 phạm vi Native Filter. Các filter tuyển dụng vẫn áp dụng cho 01–03 và 10–13. Toàn bộ Skills nằm ngoài phạm vi để giữ mẫu số toàn kỳ. Không có truy vấn con trong metric. Các chart ngoài Skills và dataset còn lại giữ nguyên nội dung tệp. Chưa import hoặc kiểm tra render thực tế, bao gồm màu, nhãn, phiên bản plugin heatmap và chính sách chạy SQL của Superset. Không có kết quả đánh giá độc lập trên toàn bộ kho tin.

SHA-256 bản trước `27e5d23a58649d466072aae9712472c948090089a4edc0969f48bb3d7b278de6`

SHA-256 bản mới `397d3217da73db97795dc019f825a454f6fe85c91ec93c134e3f35001e358c7d`