# Rà soát Machine Learning (2026-12-19)

## Phạm vi và lỗi đã sửa

Rà soát từ `main` tại commit `3296f69d20afc8c76328138f952a987179874083`, giữ nguyên kiến trúc Gold → Python/sklearn → Delta/Trino → Superset. Không thay đổi NLP/NER hoặc dữ liệu Gold.

| Vấn đề | Điều chỉnh |
|---|---|
| Thiếu `jobs/machine_learning/errors.py` dù forecast, potential và CLI import module này | Bổ sung exception dùng chung; xác nhận CLI khởi động. |
| Chọn RF/naive/MA dựa trên chính tập test; 12 dòng huấn luyện có thể chỉ gồm rất ít tháng | Walk-forward: chọn phương pháp trên các tháng validation trước test, giữ hai tháng gốc cuối làm test. Mỗi lần fit chỉ dùng target đã quan sát tại tháng gốc. RF cần ≥3 tháng gốc train, ≥12 dòng, ≥2 mốc validation đủ điều kiện. |
| MAE validation bị dùng như sai số test; chỉ so MA(3) khi lịch sử ngắn | Công bố MAE/RMSE test độc lập của phương pháp đã chọn; so cả hai baseline trong mọi chế độ; không bịa RF metric khi thiếu dữ liệu. |
| K-means cố định k=3 kể cả khi mẫu nhỏ; tỷ lệ lương 100% chỉ từ 2–3 tin vẫn có thể được dùng | Ngưỡng cấu hình thăm dò 10 tin/nhóm, 5 quan sát lương. Dùng tập đặc trưng chung, không điền 0 cho đặc trưng thiếu; thử k=2,3 khi đủ nhóm, mỗi cụm ≥2 thành viên; chọn silhouette nội bộ cao nhất. |
| TF-IDF fit riêng theo từng cặp khiến IDF thay đổi giữa ngành; thiếu dữ liệu chương trình đào tạo và cờ yêu cầu kỹ năng | Dùng từ vựng/IDF chung, giữ proxy tên ngành thay vì diễn giải thành năng lực thực tế. Báo cờ/độ phủ và giới hạn của tỷ lệ yêu cầu. Không thay NULL bằng false. |
| Không có tin quan sát nhưng dễ hiểu nhầm là không có nhu cầu | Thêm `observed_posting_evidence`, nhãn `no_observed_postings`; lưu nguồn và attestation độ phủ crawl, không đồng nhất mapping coverage với completeness. |
| Gap/potential thiếu năm hoặc quota trả ValueError, không được xử lý skip; DAG dùng chung thư mục inputs và không sync khi 1 model skip | Dùng InsufficientDataError với các điều kiện thiếu dữ liệu; DAG tách snapshot theo run và đồng bộ view khi có task hoàn thành, không revive lần hoàn thành cũ sau lần skip. |
| Trino migration chỉ bổ sung vài cột cứng; upload_ml quét nhầm `data/ml` | Thêm cột thiếu theo schema; ghi ml_runs cuối cùng; mặc định upload `data/ml_results` và chỉ thư mục có marker. |

## Kết quả thực nghiệm offline (snapshot đã lưu trong GitHub)

Nguồn tái lập: nhánh `feature/thaotien` tại `abaa75545d8f66e2b62f0199fba7f9415758f54d`, thư mục `data/ml_results/2226b10fe0994850bfd19efd063d299a/inputs`. Bốn file CSV đã được đối chiếu Git blob SHA với nhánh nguồn. Không mở rộng khoảng thời gian được cấu hình khi chưa xác nhận chất lượng crawl.

- Đầu vào: 9.723 tin tuyển dụng, 7.081 dòng tuyển sinh, 41.899 dòng kỹ năng, 8.976 dòng chỉ tiêu kinh tế. Năm 2025 chỉ có **344 tin** (toàn bộ từ timviec365), **323 tin ánh xạ duy nhất** (93,90%). Tháng 1 chỉ có 1 tin. 2026-10 có 7.778 tin trong snapshot, độ phủ thu thập rất không đều; số tin không đại diện số vị trí tuyển dụng hoặc toàn thị trường Việt Nam.
- 12 tháng được cấu hình từ 2025-01 đến 2025-12; 8 nhóm ngành. Chỉ dự báo 1–3 tháng từ 2025-12 (phục vụ thử nghiệm lịch sử), không tuyên bố dự báo 2027–2030.
- Bảng cũ trên nhánh feature/thaotien chọn mô hình từ test (1 tháng: naive; 2 và 3 tháng: RF). Bảng mới chọn trên validation, đánh giá trên test khác:

| Horizon | Validation origins | Test origins | Selected | Validation MAE | Test MAE | Test RMSE | RF test MAE |
|---:|---|---|---|---:|---:|---:|---:|
| 1 | 2025-06–09 | 2025-10–11 | MA(3) | 1.8333 | 1.3125 | 1.8200 | 1.5331 |
| 2 | 2025-03–07 | 2025-09–10 | MA(3) | 1.3833 | 1.8542 | 2.8395 | không đủ validation |
| 3 | 2025-03–05 | 2025-08–09 | MA(3) | 1.5139 | 1.8750 | 2.9368 | không đủ validation |

MAE/RMSE tính theo số tin quan sát trên mỗi nhóm/tháng đích. Test có 16 cặp mỗi horizon; không so trực tiếp horizon khác nhau để kết luận dự báo xa dễ hơn. Vì baseline thắng validation, không lưu RF như model triển khai; forecast artifact không chứa estimator RF. `features` trong metric là đặc trưng RF đánh giá tại mốc test đầu tiên, nếu RF có đủ điều kiện. `validation_mae` lưu sai số validation, `selected_test_mae`, `selected_test_rmse` lưu sai số test.

- K-means: 4 nhóm đạt ngưỡng (ECO, ENG, IT, SOC); AGR=2, ART=3, EDU=0, SCI=0 tin nên không xếp hạng. k=2, silhouette ≈0,3714 (trước đó ≈0,2977 với 6 nhóm/k=3 trên artifact cũ). Hai lần chạy có tập nhóm và k khác nhau, nên không khẳng định mô hình đã tốt hơn chỉ dựa trên tăng silhouette. Nhãn tương đối theo trung bình cụm, điểm/xếp hạng cá nhân theo directional z-score; không dự đoán xác suất có việc làm.
- Gap: 8 nhóm, 308 cặp nhóm–kỹ năng; tất cả 1.150 cặp tin–kỹ năng trong bảng đều thiếu cờ required (đếm theo cặp, không phải số tin duy nhất). Không có dữ liệu curriculum_skill_ids để xác định thiếu kỹ năng đào tạo. Chỉ tiêu tuyển sinh là quota đầu vào, không phải số lao động tốt nghiệp hoặc nguồn cung thực tế.

## Chạy lại

Từ root repo, sau khi checkout nhánh sửa (hoặc merge PR). Dùng môi trường Python có các thư viện trong Dockerfile Airflow.

```bash
# Nếu chưa có CSV offline
git fetch origin feature/thaotien
git archive -o ml-inputs.tar FETCH_HEAD data/ml_results/2226b10fe0994850bfd19efd063d299a/inputs
tar -xf ml-inputs.tar

python -m unittest discover -s tests -v
python -m jobs.machine_learning.run --inputs data/ml_results/2226b10fe0994850bfd19efd063d299a/inputs --config configs/ml/config.json --model all
```

Hoặc khi stack Docker/Gold đã sẵn sàng:

```bash
docker compose exec airflow-scheduler bash -lc "cd /opt/airflow && python -m jobs.machine_learning.run --extract-only data/ml_inputs/manual"
docker compose exec airflow-scheduler bash -lc "cd /opt/airflow && OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python -m jobs.machine_learning.run --inputs data/ml_inputs/manual --model all --publish"
docker compose exec airflow-scheduler bash -lc "cd /opt/airflow && python -m jobs.machine_learning.sync_dashboard --views-only"
```

Các CSV mới nằm trong `data/ml_results/<run_id>/`. Nếu một model thiếu dữ liệu, chạy riêng với `--skip-insufficient` để nhận exit code 99 và status.json; DAG `05_machine_learning` làm việc này tự động. View latest trả rỗng nếu lần thử gần nhất thiếu dữ liệu, tránh biểu diễn kết quả cũ như mới. Nếu chưa có đủ bảng, chỉ refresh view đã có và hoãn import dashboard. Điều chỉnh biểu đồ/tên cột Superset dùng `selected_test_mae` và `selected_test_rmse` để biểu diễn kết quả mô hình triển khai; RF metric có thể NULL.

## Kiểm thử và công việc tiếp theo

Đã chạy CLI và pipeline offline đầy đủ 3 module, kiểm tra 9 unit test hồi quy, trạng thái thiếu dữ liệu và compile Python. Phiên bản test: pandas 2.2.3, numpy 2.3.5, scikit-learn 1.8.0. Chưa chạy publish trên Trino/MinIO thực tế hoặc khởi động Airflow/Superset vì dịch vụ không nằm trong môi trường kiểm thử.

Cần xác minh completeness theo nguồn/tháng (crawl manifest, khoảng ngày, tỉ lệ thu thập, duplicates, thay đổi nguồn). Bổ sung ít nhất 24–36 tháng có độ phủ ổn định, lưu actual publication timestamp của dữ liệu giáo dục/kinh tế thay cho giả định trễ hai năm, bổ sung dữ liệu tốt nghiệp/curriculum. Sau đó mới cân nhắc RF hoặc mô hình chuỗi thời gian và đánh giá ngoài mẫu dài hơn. Không hạ ngưỡng dữ liệu để ép RF hoặc K-means chạy. Cần cập nhật phần ML của báo cáo và dashboard theo số liệu lần chạy mới, không dùng kết quả cũ như kết quả đã được sửa.
