# Hồ sơ thực nghiệm NLP cho mục 3.2 – Kỹ năng và nghề nghiệp trong tin tuyển dụng

### Đối chiếu với bản Word đã biên tập

Tệp làm việc là `Bao_Cao_Hoan_Thien (1).docx` (tên thực có khoảng trắng). Các dẫn chiếu tới nội dung Word cũ ở phần dưới áp dụng cho bản sao trước khi sửa `docs/Bao_Cao_Hoan_Thien (1).before_3_2.docx`, SHA-256 `ea2fdb20467411936bddc2f87930dae22e1c81574a46f0689d91dc9caaa0ee28`.

| Bảng trong mục 3.2 mới | Nơi đối chiếu trong hồ sơ này |
|---|---|
| 3.14–3.17 | Mục 1.2–1.4 và 4.1. Hình 3.11 có sẵn chỉ mô tả trạng thái công cụ hỗ trợ. |
| 3.18–3.20 | Mục 1.1 và 1.3. Tách 641 mẫu đủ điều kiện khỏi 500 mẫu dùng để tối ưu. |
| 3.21–3.24 | Mục 2 và 3.2. Cấu hình lưu, căn chỉnh nhãn và tiêu chí khớp. |
| 3.25–3.27 | Mục 3.1–3.3. Nhật ký ba epoch, validation theo văn bản và số nhãn tham chiếu test. |
| 3.28–3.30 | Mục 4.1–4.4. Bỏ công thức cũ nhân confidence với similarity vì mã tại C:649–655 lưu hai trường riêng. |
| 3.31–3.33 | Mục 5.1–5.2. Ánh xạ nghề, độ bao phủ hai phiên bản và ví dụ. |

Đã mở lại bằng Microsoft Word ở chế độ chỉ đọc. Word phân trang toàn tài liệu thành 151 trang vật lý, nhận 78 bảng. Mục 3.2 bắt đầu ở trang đánh số 80, mục 3.3 bắt đầu ở trang 93. Hai bảng 3.22 và 3.24 tiếp nối sang trang kế tiếp, có thuộc tính lặp hàng tiêu đề và không ngắt giữa hàng. Mọi thành phần trong gói DOCX ngoài `word/document.xml` trùng nội dung với bản sao lưu. Số trang có thể thay đổi tùy phông chữ và trình điều khiển máy in.

**Đề tài** Xây dựng hệ thống Data Lakehouse phục vụ phân tích nguồn nhân lực và thị trường lao động Việt Nam  
**Phạm vi kiểm tra** 23/12/2026 · HEAD `5aba792` cùng tệp cục bộ, kể cả dữ liệu ngoài Git, và lịch sử Git tại máy. Chỉ đọc và thống kê, không chạy huấn luyện, suy luận hay đánh giá lại.

## Kết luận cần giữ khi viết Chương 3

Nhóm tinh chỉnh XLM-RoBERTa Large trên **500 văn bản gán nhãn yếu** để nhận diện hai loại kỹ năng. Trên **84 văn bản validation**, mô hình đạt F1 **68,56%** khi yêu cầu khớp cả ranh giới ký tự và loại thực thể. Các nhãn tham chiếu được chấp nhận tự động cho thử nghiệm. Vì vậy kết quả phản ánh mức độ khớp với bộ nhãn yếu, chưa cho biết độ chính xác trên dữ liệu do chuyên gia đánh giá độc lập. Có 66 văn bản test cố định nhưng chưa có điểm test được lưu. Nghề nghiệp đi qua quy trình ánh xạ chức danh riêng. Tỷ lệ đề xuất nghề **57,64%** đo độ bao phủ của bản V4.

### Quy ước để truy nguồn

Mọi đường dẫn tính từ gốc dự án. Thay ký hiệu đầu đường dẫn bằng đúng thư mục trong bảng. Số dòng, bản ghi Parquet theo thứ tự đọc và dòng JSONL bắt đầu từ 1. Offset ký tự bắt đầu từ 0, không tính điểm cuối. Với SQLite dùng `rowid` trong đúng bản tệp nêu dưới đây.

| Ký hiệu | Đường dẫn hoặc phiên bản |
|---|---|
| H: | Đọc tại commit Git `01808b5` (nhánh địa phương `ngoctrinh-sync`, 17/12/2026), không phải tệp hiện diện ở HEAD |
| R | `data/nlp/models_ai_trial/round_000500` |
| M | `data/nlp/models_ai_trial/round_000500/training_manifest.json` |
| T | `jobs/nlp/train_ner.py` |
| C | `jobs/silver/clean_jobs.py` |
| K | `data/kaggle` |
| S | `data/silver/jobs/snapshots/20261222T172141_446e4967a144` |
| V | `data/kaggle/occupation_v4` |

**Đối chiếu giữa các phiên bản.** Hai báo cáo `Bao_Cao_Do_An_Hoan_Thien.docx` và `Bao_Cao_Hoan_Thien (1).docx` mô tả quy trình hỗ trợ gán nhãn và duyệt ở §3.2.1.3, đánh giá ở §3.2.3.2, Bảng 3.30. Khi viết lại, cần điều chỉnh nhận định về kiểm duyệt theo trường `human_verified` trong dữ liệu dưới đây. Mã hiện tại giải thích quy trình có thể thực thi. Không mặc định mọi dòng mã hiện nay đã tồn tại ở lần chạy cũ.

## 1. Từ tin tuyển dụng đến bộ nhãn huấn luyện

### 1.1. Nguồn và cách lấy mẫu

- `jobs/nlp/prepare_local.py:13–86,87–143` nhận dữ liệu cục bộ dạng thô hoặc Silver, chiếu về các trường chung, mặc định giới hạn 800. `jobs/nlp/annotation.py:84–108,153–214` ghép mô tả rồi yêu cầu công việc bằng xuống dòng, bỏ phần rỗng. SHA-256 của văn bản là `doc_id`. Mã tránh lặp tin và văn bản, lấy luân phiên theo nguồn và danh mục, xếp bằng hàm băm mã tin. Đây là lấy mẫu theo nhóm nguồn, không bảo đảm cân bằng loại thực thể.
- Cả 791 dòng có nhãn khớp SHA-256 của văn bản, có 791 giá trị riêng cho mỗi trường `doc_id`, `job_id`, `text`. Đối chiếu thêm bằng cách ghép hai cột `job_description` và `job_requirements` ở `data/silver/jobs/snapshots/20261222T172141_446e4967a144_gold_ee3fb5c2/job_postings.parquet` rồi băm, tìm lại được 500/500 mã tài liệu train trong M:9–510. Một văn bản có thể xuất hiện trong nhiều tin. Chưa tìm thấy dữ liệu xác nhận snapshot đầu vào ban đầu, cần lệnh chạy prepare hoặc manifest nguồn thời điểm gán nhãn.
- Quy tắc ở `jobs/nlp/annotation.py:174–175,196–205` lấy 8 ký tự hex đầu SHA-256 của `job_id`, chuyển sang số rồi chia lấy dư 100. Nhóm 0–9 là test, 10–19 validation, 20–99 train. Cả 791 dòng khớp quy tắc. Tỷ lệ thiết kế train/validation/test là 80/10/10, độc lập với seed của Trainer.

| Tệp lịch sử và phạm vi | CareerViet | Timviec365 | Tổng | Tình trạng thực tế |
|---|---:|---:|---:|---|
| H:`data/nlp/annotations_local_0.jsonl:1–800` | 449 | 351 | 800 | 653 pending, 140 proposed, 7 needs_review do sai offset/text. Cả 800 mảng entities rỗng |
| H:`data/nlp/annotations_local.jsonl:1–791` | 443 | 348 | 791 | 791 approved có nhãn, 0 dòng human_verified=true |

Hai tệp trùng 791 mã tài liệu. Chín dòng chỉ có ở bản 800 gồm 7 pending, 1 proposed và 1 needs_review. Chưa tìm thấy dữ liệu xác nhận lý do loại từng dòng, cần nhật ký lọc. Không cộng hai bản thành 1.591 tài liệu.

### 1.2. Phân biệt gán nhãn có hỗ trợ và phê duyệt thực tế

**Luồng có trong mã.** `jobs/nlp/annotation.py:263–364,416–456` hỗ trợ gọi Groq, mặc định `GROQ_MODEL=openai/gpt-oss-20b`, temperature 0. Mã kiểm tra JSON và vị trí ký tự, chuyển pending sang proposed nếu hợp lệ, chuyển lỗi dữ liệu sang needs_review, lưu từng bước. Bản tương tự ở `jobs/nlp/annotation_groq.py:269,335–352,417–443`. Giao diện `jobs/nlp/review_web.html` và `jobs/nlp/review_web.py:21–83,158` hỗ trợ người duyệt kiểm tra, sửa và lưu tên người duyệt cùng thời điểm. Đây là cơ chế Human-in-the-loop được hỗ trợ.

**Bằng chứng lần chạy.** Quét toàn bộ 791 dòng H:`data/nlp/annotations_local.jsonl` cho cùng các trường sau.

| Trường | Giá trị ở 791/791 dòng |
|---|---|
| annotation_source | `chatgpt_assisted_weak_supervision_v1` |
| ai_model | `ChatGPT-assisted phrase matching and contextual rules` |
| reviewer / review_method | `chatgpt_ai_weak_labels` / `automatic_acceptance_for_trial_only` |
| human_verified / recommended_for_trial | false / true |
| approved_at | `2026-12-13T11:20:59.821402+00:00` |
| entities so với ai_entities | Bằng nhau trên từng tài liệu |

Nhãn yếu được tạo với hỗ trợ của ChatGPT, theo mô tả là khớp cụm từ và quy tắc ngữ cảnh. **Chưa tìm thấy dữ liệu xác nhận** phiên bản ChatGPT, lời gọi Groq thực tế cho tập cuối hoặc lượt kiểm duyệt con người. Cần script sinh nhãn yếu, nhật ký mô hình và nhật ký duyệt đã ẩn thông tin nhạy cảm. `jobs/nlp/annotation.py:24–29` chỉ yêu cầu approved, reviewer có giá trị và đúng cấu trúc loại nhãn. T:17–25 áp dụng điều kiện này, không kiểm tra human_verified. Đây là lý do nhãn tự động vẫn đủ điều kiện huấn luyện.

### 1.3. Tập thực dùng và số thực thể

T:12–25,77–95,101–113 định danh mẫu bằng SHA-256 của JSON gồm `doc_id, text, entities, split` với `sort_keys=True, ensure_ascii=False`. Đối chiếu từng cặp mã và dấu vân tay với M:9–510 và H:`data/nlp/models_ai_trial/holdout.json:9–162` khớp **500/500, 84/84 và 66/66**. Dấu vân tay không chứa thông tin người duyệt. Kiểm tra thêm 8.942 thực thể trong bản 791 bằng phép cắt `text[start:end]` không thấy sai khác với chuỗi nhãn. Phép kiểm tra này chỉ xác nhận vị trí, không đánh giá ngữ nghĩa.

| Tập | Văn bản | HARD_SKILL | SOFT_SKILL | Tổng thực thể |
|---|---:|---:|---:|---:|
| Train đủ điều kiện | 641 | 5.677 | 1.701 | 7.378 |
| Validation cố định | 84 | 591 | 234 | 825 |
| Test cố định | 66 | 554 | 185 | 739 |
| **Toàn bộ approved** | **791** | **6.822** | **2.120** | **8.942** |
| Train thực dùng ở round_000500 | 500 | 4.423 | 1.291 | 5.714 |
| Train chưa dùng | 141 | 1.254 | 410 | 1.664 |

Đếm từng phần tử `entities` theo `label` ở H:`data/nlp/annotations_local.jsonl:1–791`, lọc theo split và danh sách M. Hai dòng cuối phân rã dòng đầu. Tỷ lệ quan sát trong 791 mẫu là 81,04% / 10,62% / 8,34%. Trong 650 mẫu được chọn hoặc giữ lại, tỷ lệ là 76,92% / 12,92% / 10,15% (làm tròn). Theo thứ tự CareerViet / Timviec365, train thực dùng là 282 / 218, validation 43 / 41, test 34 / 32. Không đưa 66 mẫu test vào số mẫu đã dùng để tối ưu.

### 1.4. Từ khoảng ký tự sang BIO

`jobs/nlp/annotation.py:21,66–80`, M:2–8 và T:28–52 quy định 5 nhãn theo ID 0–4 lần lượt là `O`, `B-HARD_SKILL`, `I-HARD_SKILL`, `B-SOFT_SKILL`, `I-SOFT_SKILL`. HARD chỉ kỹ năng chuyên môn, SOFT chỉ kỹ năng mềm. Không có nhãn nghề nghiệp hoặc ngoại ngữ riêng.

1. Mỗi thực thể lưu văn bản, loại, vị trí đầu và cuối. Kiểm tra khoảng hợp lệ, đúng chuỗi, không chồng nhau.
2. Tokenizer nhanh trả offset từng token con trong cửa sổ tối đa 512 token, phần gối 64. Token có hai đầu offset bằng nhau nhận −100 để bỏ qua, token ngoài thực thể nhận O.
3. Token giao một thực thể nhận B nếu bắt đầu, I nếu token trước cùng thực thể. Giao nhiều thực thể thì báo lỗi. Trạng thái bắt đầu lại ở mỗi cửa sổ. Số thực thể trên bảng không phải số token BIO.

**Ví dụ thật** H:`data/nlp/annotations_local.jsonl:433`, đối chiếu bản ban đầu dòng 438 và M:472, nguồn Timviec365, mã tài liệu `bef26af0617e61247126380fcf2ad03bf24e6e369fcb7d1105b982044a5c9bb8`. Trích dòng đầu, giữ nguyên khoảng trắng.

> Phụ trách chăm sóc sàn , phát triển sàn và bán hàng linh kiện vi tính trên trang shopee

Nhãn lưu là `[43,51) bán hàng` và `[81,87) shopee`, đều HARD_SKILL. Diễn giải ở mức từ là “bán” bắt đầu, “hàng” tiếp nối, “shopee” bắt đầu thực thể mới. Đây là mẫu train, không dùng làm bằng chứng tổng quát hóa.

## 2. Fine-tune và lựa chọn mô hình

### 2.1. Phiên bản được chứng minh

Không thấy notebook `.ipynb` liên quan trong cây dự án, gói ZIP đã kiểm tra hoặc lịch sử Git cục bộ. Không có thư mục gốc `notebooks/` hay `models/` trong bản kiểm tra. **Chưa tìm thấy dữ liệu xác nhận** tên, phiên bản hay cell của notebook cuối. Cần bản export notebook kèm output, run ID và lệnh thực tế nếu huấn luyện ngoài dự án. Tên thư mục Kaggle không xác định nơi huấn luyện.

| Bằng chứng | Kết quả |
|---|---|
| T:9,116–123 và M:511 | Khởi tạo từ `FacebookAI/xlm-roberta-large`, AutoModelForTokenClassification, 5 lớp |
| `R/model/config.json:2–40` | `XLMRobertaForTokenClassification`, Transformer encoder 24 lớp, 16 đầu attention, hidden 1.024, FFN 4.096, GELU, dropout hidden và attention 0,1, từ vựng 250.002, 514 vị trí, float32, Transformers 4.57.6 |
| `R/model/tokenizer_config.json:50–53`, T:43–52,116,123 | XLMRobertaTokenizer, AutoTokenizer yêu cầu use_fast, tokenizer.json và SentencePiece, độ dài đầu vào 512, đệm động theo batch |
| H:`R/checkpoints/checkpoint-270/trainer_state.json:2–7` | Bước tốt nhất 270, epoch 3, best_metric 0,684395383843452 |
| H:`R/checkpoints/checkpoint-270/model.safetensors` và `R/model/model.safetensors` | Cùng mã đối tượng Git `1d6c0b3322397524b49d9c65e9ff5d87a00ea6e3` |
| `R/model/model.safetensors`, `K/model/model.safetensors`, `K/metadata.json:15` | Cùng SHA-256 `ddfe31bdb198626e37fa8fa37ab5b096f2a61820dfb41661d2c3dd2463c8f75a`, nối checkpoint với cache suy luận |

T:77–115,124–133 yêu cầu tối thiểu 500 mẫu train, cố định mã và dấu vân tay hai tập giữ lại, sắp theo approved_at rồi doc_id. Lấy 500 mẫu đầu khớp đúng thứ tự M. Mỗi mốc thiết kế tăng 500 mẫu **tích lũy**. Mốc sau nạp trọng số và tokenizer của mốc trước, tạo Trainer mới, không có lệnh tiếp tục trạng thái optimizer. Nếu đã có manifest trùng khớp, mã bỏ qua mốc cũ. Chỉ tìm thấy **round_000500**. Với 641 mẫu train đủ điều kiện, không có cơ sở báo cáo một vòng 641, 800 hay 1.000 mẫu. Checkpoint 180 và 270 thuộc cùng vòng. Việc xuất model không tự động đưa nó vào vận hành.

### 2.2. Siêu tham số

Nguồn **A** là `R/model/training_args.bin`, thành viên ZIP `training_args/data.pkl`. Đọc opcode tĩnh, không thực thi pickle. Số sau A là vị trí byte của khóa hoặc vùng chứa khóa, không phải dòng mã. Tệp `K/model/training_args.bin` cùng SHA-256 `d1ae92c925c1606fbc6040bdb0726cb5ef6122e6bb8aa48544b57d9842a7436d`. Đối chiếu với T:116–124,136–145. Giá trị CLI mặc định một mình không chứng minh cấu hình đã chạy.

| Tham số | Giá trị | Nguồn |
|---|---|---|
| Learning rate / weight decay | 0,00002 / 0 | A 572–601 |
| Batch train / eval mỗi thiết bị | 1 / 1 | A 321–357 |
| Gradient accumulation | 8, tương ứng tối đa 8 cửa sổ cho bước đầy đủ trên một tiến trình | A 455 |
| Epoch / max_steps cấu hình | 3 / −1, thực tế 270 bước cập nhật | A 738–763 và trainer_state:2–7,46–49 |
| Max sequence length / stride | 512 / 64 token, thiết lập trong mã tạo dataset | T:43–52, tokenizer_config.json:50 |
| Optimizer | adamw_torch_fused, β₁ 0,9, β₂ 0,999, ε 1e−8 | A 629–681,2693–2750 |
| Clip gradient / label smoothing | max_grad_norm 1,0 / 0 | A 709,2655 |
| Scheduler / warmup | linear, ratio 0, steps 0 | A 784–926 |
| Seed / data_seed | 42 / None | A 1558–1571 |
| Eval / save / số checkpoint giữ lại | Mỗi epoch / mỗi epoch / 2 | A 208,1271–1362 |
| Chọn mô hình | load_best_model_at_end=True, tối đa hóa f1 | A 2075–2142 |
| Early stopping | Không đăng ký callback dừng sớm, đã chạy đủ 3 epoch | T:118–124, trainer_state:2–7,46 trở đi |
| Ghi log / báo cáo ngoài | 500 bước / danh sách rỗng | A 1218,2876 |
| Gradient checkpointing / workers | Bật / 0 | A 3416,1904 |
| FP16 / BF16 | false / false | A 1609–1621 |
| Thiết bị | Trạng thái lưu ghi cpu, _n_gpu=0, use_cpu=False chỉ là cờ không ép dùng CPU | A 1521,4294–4323,4523–4561 |

**Môi trường.** Đường dẫn checkpoint dùng dấu phân cách Windows. T:121 có nhánh bật FP16 khi CUDA khả dụng. Không suy ra GPU huấn luyện từ nhánh này hoặc dtype float16 của cache. **Chưa tìm thấy dữ liệu xác nhận** tên máy, GPU, phiên bản CUDA, phiên bản PyTorch và thời gian huấn luyện toàn bộ. Cần log khởi động Trainer, thông tin môi trường và train_results.json của lần chạy.

**Loss và mất cân bằng.** T:28–52,106–107,116–124 dùng đầu phân loại token và loss mặc định của mô hình, phù hợp mô tả cross-entropy theo token ở §3.2.2.4 của báo cáo hoàn thiện. Nhãn −100 được bỏ qua. Không có hàm loss tự định nghĩa trong script, không thấy trọng số lớp, focal loss hay lấy mẫu bù. Việc bắt buộc xuất hiện cả hai loại chỉ là điều kiện kiểm tra. HARD chiếm 4.423/5.714 thực thể train, không thể từ đó suy ra phân bố token O. Cửa sổ gối nhau có thể lặp một phần văn bản.

## 3. Thực nghiệm và đánh giá

Trong các bảng dưới đây, **—** nghĩa là **Chưa tìm thấy dữ liệu xác nhận**. Không thay bằng 0. Precision, Recall, F1-score và Accuracy tính theo %, loss giữ theo thang ghi trong log.

### 3.1. Theo mốc và epoch trên validation

Cùng dùng phép đo của Trainer để giữ loss và điểm số của một lần đánh giá trong cùng hàng. Nguồn **L** là H:`data/nlp/models_ai_trial/round_000500/checkpoints/checkpoint-270/trainer_state.json`. Tệp H:`R/checkpoints/checkpoint-180/trainer_state.json` lưu mốc trung gian. Không tìm thấy thư mục checkpoint-90 nhưng có log epoch 1 trong L.

| Số lượng mẫu train | Training Loss | Validation Loss | Precision | Recall | F1-score | Accuracy |
|---:|---:|---:|---:|---:|---:|---:|
| 500, checkpoint-270 | — | 0,088097 | 59,72 | 80,14 | 68,44 | — |

| Epoch | Bước | Training Loss | Validation Loss | Precision | Recall | F1-score | Accuracy | Nguồn |
|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 1 | 90 | — | 0,108976 | 44,79 | 58,05 | 50,56 | — | L:11–22 |
| 2 | 180 | — | 0,098712 | 54,45 | 78,38 | 64,26 | — | L:23–33 |
| 3 | 270 | — | 0,088097 | 59,72 | 80,14 | **68,44** | — | L:34–45 |

T:96–100 lấy argmax từng token, bỏ −100, chuyển thành chuỗi BIO rồi gọi seqeval. P/R/F1 đo **thực thể trên từng chuỗi token theo cửa sổ**, không phải tỷ lệ token đúng. L:11–49 chỉ có eval_loss, logging_steps=500 lớn hơn tổng 270 bước. Cần log train gốc theo bước hoặc epoch và dự đoán token kèm nhãn để có các ô còn thiếu. `eval_runtime` chỉ đo thời gian đánh giá.

### 3.2. Validation sau xuất mô hình, khớp chính xác theo văn bản

T:55–68,127–130 gọi SkillNER trên từng văn bản. Một dự đoán chỉ đúng khi bộ `(start,end,label)` khớp hoàn toàn trong cùng tài liệu. Đếm trên tập hợp để tránh lặp, cộng TP, FP, FN từng loại rồi tính micro. Precision = TP/(TP+FP), Recall = TP/(TP+FN), F1 = 2TP/(2TP+FP+FN), support = TP+FN. Tính lại từ số đếm khớp M:512–541.

| Loại thực thể | TP | FP | FN | Precision | Recall | F1-score | Support | Nguồn |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| HARD_SKILL | 462 | 376 | 129 | 55,13 | 78,17 | 64,66 | 591 | M:522–530 |
| SOFT_SKILL | 202 | 72 | 32 | 73,72 | 86,32 | 79,53 | 234 | M:531–539 |
| **Micro, 84 tài liệu** | **664** | **448** | **161** | **59,71** | **80,48** | **68,56** | **825** | M:512–521 |

Mô hình đưa ra 1.112 thực thể, 664 khớp nhãn. Trong 448 dự đoán không khớp, 376 thuộc HARD_SKILL. Cần kiểm tra ranh giới, nhãn thiếu và nhầm loại trước khi kết luận mọi FP đều là kỹ năng sai. Không thể quy từng lỗi cho nguyên nhân cụ thể nếu thiếu file dự đoán validation từng span. **68,44%** chọn checkpoint bằng seqeval, **68,56%** đo sau xử lý trên văn bản. Không diễn giải chênh lệch này là mức cải thiện do một lần huấn luyện mới. Manifest không lưu đầy đủ biến môi trường suy luận lúc đánh giá.

### 3.3. Test và giới hạn kết luận

| Loại thực thể | Precision | Recall | F1-score | Support |
|---|---:|---:|---:|---:|
| HARD_SKILL | — | — | — | 554 |
| SOFT_SKILL | — | — | — | 185 |
| Tổng, 66 tài liệu | — | — | — | 739 |

Support đếm từ H:`data/nlp/annotations_local.jsonl` theo 66 mã H:`data/nlp/models_ai_trial/holdout.json:95–162`. T:145–159 có tùy chọn `--test-checkpoint` kiểm tra chữ ký rồi in kết quả riêng. **Chưa tìm thấy dữ liệu xác nhận** điểm test hay bằng chứng lệnh này đã hoàn thành. Cần stdout có tên checkpoint và tập test hoặc test_results.json. Tập test cũng có nhãn yếu.

Validation loss giảm qua cả ba epoch, F1 tăng mạnh từ epoch 1 sang 2 rồi tăng chậm hơn. Epoch cuối tốt nhất trong phạm vi quan sát. Chưa thấy suy giảm trên validation nhưng ba điểm, thiếu training loss và thiếu test chuẩn độc lập không đủ để kết luận hội tụ hoàn toàn, loại trừ overfitting hay chẩn đoán underfitting. Nên ưu tiên kiểm duyệt độc lập tập đánh giá và lưu dự đoán từng tài liệu trong thí nghiệm tiếp theo.

## 4. Triển khai trích xuất và chuẩn hóa kỹ năng

### 4.1. Từ văn bản đến thực thể

1. **Đầu vào.** C:779–788 làm sạch riêng yêu cầu, mô tả và từng chuỗi kỹ năng do nguồn cung cấp. Khác với văn bản ghép khi train, các chuỗi được xử lý riêng. Không chấp nhận trực tiếp mọi thẻ kỹ năng nguồn. `jobs/nlp/annotation.py:328–337` hướng dẫn xếp công cụ, phương pháp chuyên môn, ngoại ngữ vào HARD, giao tiếp, lãnh đạo và phối hợp vào SOFT, loại trừ chức danh, bằng cấp và số năm kinh nghiệm. Đây là quy ước của prompt, không bảo đảm mọi nhãn yếu đều tuân thủ.
2. **Nạp và suy luận.** C:1383–1420 cho phép `JOBS_NER_MODEL`, mặc định `R/model`. `jobs/nlp/ner.py:7–27,87–125` kiểm tra tập nhãn, chạy chế độ eval, tách ở xuống dòng hoặc sau dấu câu có khoảng trắng, sắp đoạn theo độ dài để xử lý lô, dùng pipeline token-classification và cộng lại offset gốc. Bản mã cục bộ dùng CPU (device −1), mặc định batch 4 và 6 luồng. `dags/02_silver_transformation.py:28–48` đặt batch 2, CPU threads 2 cho pipeline này.
3. **Lọc.** `jobs/nlp/ner.py:30–82` giữ điểm hữu hạn từ 0,75 đến 1 theo ngưỡng mặc định, kiểm tra ranh giới, bỏ khoảng trắng, khôi phục phần từ bị cắt tối đa 4 ký tự mỗi phía và tổng phần thêm không dài hơn đoạn ban đầu. Khi chồng lấn, ưu tiên điểm cao, đoạn dài, rồi vị trí sớm. Confidence là điểm của một dự đoán, không phải xác suất đã hiệu chỉnh hay P/R/F1 trên một tập đánh giá.
4. **Bản đã lưu.** `K/metadata.json:2–26` ghi `skill-normalized-v4-trial`, confidence 0,75, aggregation first, stride 64, segmentation line-sentence-v1, dtype float16 của nguồn cache. Đã đối chiếu dấu vân tay của `K/input/winners.jsonl`, `jobs/nlp/ner.py`, `K/source/clean_jobs.py` và trọng số mô hình. Phiên bản clean_jobs sinh dữ liệu nguồn cache khác C hiện tại. SHA-256 nguồn NER `fa62810ed4ace03652607518c52f573be9842afc50a2ab63411428c503a124b3` khớp `K/output/ner_cache_segmented.sqlite`, không dùng nhầm `K/output/ner_cache.sqlite`.

### 4.2. Vai trò SBERT, quy tắc và cache

- **Nhánh chuẩn hóa động.** C:708–778,1615–1619 dùng `sentence-transformers/paraphrase-multilingual-mpnet-base-v2` mặc định. Mã hóa tên với normalize_embeddings=True, lấy tích vô hướng hai vector đơn vị, tương đương cosine. Xét riêng từng loại, dùng đại diện trước đó, xử lý tên mới theo tần suất giảm dần rồi tên. Nếu điểm lớn nhất ≥ 0,85 thì ghép với đại diện, nếu thấp hơn thì tạo đại diện mới. Đây là ngưỡng mặc định JOBS_SBERT_THRESHOLD, khác ngưỡng confidence. `jobs/nlp/skill_embedding.py:8–49` có thêm margin 0,05 cho bộ so khớp khác, không gán điều kiện đó cho cache V4.
- **Nhánh dùng trong snapshot S.** `S/manifest.json:8,14–15,99–100` ghi ngưỡng NER 0,75, SBERT 0,85, cache SHA-256 `c867789d81344599297a4b61e97d4ee0b7a1d86dd18d6c5992cec1363e96577f`. `K/metadata.json:5–9` xác nhận tên SBERT và dấu vân tay quy tắc. C:501–534,1405–1408,1615–1619 ưu tiên đọc `K/output/skill_normalized_cache.sqlite`, kiểm tra cấu hình và số lượng, bỏ bước SBERT động. Trường similarity_score=1,0 là giá trị quy ước cho ánh xạ được nhận. **Chưa tìm thấy dữ liệu xác nhận** điểm cosine từng cặp, ngưỡng thực thi riêng của bộ sinh cache ngoài dự án hoặc việc mọi cặp đều qua SBERT. Cần script/notebook sinh cache và bảng điểm trước lọc.
- **Cập nhật tăng dần.** DAG Silver:32–35 và C:536–625,1534–1537 cho phép tra tiếp `K/output/skill_incremental_cache.sqlite` theo chữ ký và văn bản. Nếu vẫn thiếu thì mới nạp SkillNER, đối chiếu quy tắc ngữ cảnh và tên đã có, gắn NEEDS_REVIEW nếu chưa giải quyết. Nếu không bật cache tăng dần, thiếu văn bản sẽ báo lỗi. Tệp tăng dần có 1 dòng (`SELECT COUNT(*) FROM cache`), không đủ để gán cho một DAG run cụ thể. Quy tắc ở `configs/mappings/pipeline_skill_mapping_updated.csv` và `configs/mappings/skill_recovery_rules.csv`.
- **Xuất bản.** C:630–656,1620–1625,1661–1672 kiểm tra span, trạng thái TRIAL_ACCEPTED và tên hợp lệ. Định danh kỹ năng băm theo phiên bản, loại và tên chuẩn casefold/NFC. Nếu cùng tin có nhiều lần xuất hiện của cùng mã, giữ confidence lớn nhất. `S/references/ner_skills.jsonl` là danh mục skill_id, skill_name, skill_type. `S/job_skills.parquet` chứa job_id, skill_id, tên, loại, chuỗi trích xuất, trích đoạn ngữ cảnh và hai điểm. Offset đầy đủ tra trong SQLite.
- **Gold.** `jobs/gold/build_jobs_gold.py:578–604` tra dimension theo thời điểm và kiểm tra dữ liệu lưu từ trước. `jobs/gold/build_fact_job_skill.py:17,155–199` kiểm tra cặp job_fact_key–skill_key và job_id–skill_id, giữ bằng chứng của tin lịch sử. `jobs/gold/run_jobs_gold_checked.py:17–38` gọi các bước xây dựng và kiểm tra. Không dùng số cặp của một snapshot Silver thay cho tổng Gold tích lũy.

### 4.3. Đơn vị đếm và kết quả đã lưu

| Đối tượng | Số đếm | Nguồn kiểm tra |
|---|---:|---|
| Chuỗi văn bản riêng trong cache | 49.472 | K/metadata.json:22, bảng predictions khóa text |
| Span chấp nhận | 139.276 | K/metadata.json:23, tổng phần tử mảng spans của cache chuẩn hóa |
| Các bộ đếm cách ly và loại | 1.343 quarantined_rows, 5 rejected_ner_spans, 1 recovery_quarantine_spans | K/metadata.json:24–26, không cộng thành số tin |
| Tin Silver / có liên kết / không có liên kết | 17.430 / 17.134 / 296 | data/silver/jobs/latest.json, S/metrics.json:8–13,42–43, đếm job_id phân biệt |
| Mã kỹ năng trong danh mục | 3.722 | S/references/ner_skills.jsonl:1–3722 |
| Cặp tin–kỹ năng riêng | 136.809 | S/job_skills.parquet, 98.777 HARD và 38.032 SOFT |

Số span theo `normalization_method` trong `K/output/skill_normalized_cache.sqlite` gồm MAPPED_TRIAL 115.798, RECOVERY_EXACT_NAME 17.969, CONTEXT_RECOVERED 4.733, SEMANTIC_CORRECTION_TRIAL 414, CONTEXT_PROPOSED 176, SURFACE_EXACT_MATCH 151 và EXACT_PROPOSED 35. Truy vấn kiểm tra dưới đây đếm trên văn bản riêng. `S/metrics.json:47–55` đếm trong lúc xử lý tin, có thể dùng lại văn bản. Một chuỗi có thể được dùng cho nhiều tin và một tin có thể lặp cùng kỹ năng. Không lấy 139.276 trừ 136.809 để kết luận số trùng hoặc số bị loại.

```sql
SELECT json_extract(j.value, '$.normalization_method') AS method, COUNT(*) AS n
FROM predictions AS p, json_each(p.spans) AS j
GROUP BY 1 ORDER BY n DESC;
```

### 4.4. Ba ví dụ thật có thể truy ngược

Mỗi hàng nối `K/output/ner_cache_segmented.sqlite` và `K/output/skill_normalized_cache.sqlite` theo cùng text trong bảng predictions, kiểm tra chuỗi và điểm với `S/job_skills.parquet`, tra skill_id trong `S/references/ner_skills.jsonl`. Cả ba là MAPPED_TRIAL, TRIAL_ACCEPTED. Mã tin rút gọn 12 ký tự đầu. Điểm làm tròn 6 chữ số.

| Dòng Parquet / tiền tố job_id | Chuỗi và khoảng ký tự | Loại | Confidence | Tên chuẩn | rowid NER / chuẩn hóa | Dòng JSONL |
|---|---|---|---:|---|---|---:|
| 1 / 0001751daed8 | quản lý đội nhóm [110,126) | SOFT_SKILL | 0,836002 | Quản Lý Nhóm | 22523 / 24183 | 242 |
| 10 / 000d2af3c550 | chăm sóc khách hàng [242,261) | HARD_SKILL | 0,961586 | Chăm Sóc Khách Hàng | 33631 / 6951 | 361 |
| 19 / 000f0ec18e0d | soạn thảo hợp đồng [580,598) | HARD_SKILL | 0,922610 | Soạn Hợp Đồng | 35833 / 22390 | 610 |

Đây là kết quả lưu trong pipeline, chưa có đánh giá độc lập cho từng ví dụ. Không dùng ba điểm confidence làm điểm đánh giá mô hình.

## 5. Nghề nghiệp được ánh xạ riêng

### 5.1. Nguồn và thuật toán có thể chứng minh

M:2–8 chỉ có BIO kỹ năng. Prompt `jobs/nlp/annotation.py:334–335` còn yêu cầu loại chức danh. Không có bằng chứng mô hình này gán nhãn OCCUPATION. Việc sử dụng kỹ năng làm tín hiệu phụ trong một quy trình ánh xạ nghề là bài toán khác.

- `K/input/job_occupations.csv:1` chứa job_id, source_name, category_name, job_title, job_level và experience_min_years. `K/occupation_output/job_occupation_mapping.parquet` có occupation_title_clean, mapping_method và review_status. `K/occupation_output/dim_occupation.parquet` là danh mục của bước trước. Có thêm `K/skill_input/job_postings.parquet`, `K/skill_input/job_skills.parquet`, `K/skill_input/job_occupation_mapping.parquet`, `K/skill_input/dim_occupation.parquet`. Sự hiện diện của tệp không chứng minh mọi cột đã tham gia chấm điểm.
- `K/occupation/metadata.json:2–17` mô tả V3. `V/metadata.json:2–18` mô tả V4 gồm quy tắc, khớp bí danh, SBERT, so khớp kỹ năng có trọng số và rà soát. Có thể kiểm đếm cách gán trong kết quả V4. **Chưa tìm thấy dữ liệu xác nhận** mã sinh bản V4, checkpoint SBERT dành cho nghề, công thức trọng số, ngưỡng và trình tự xử lý từng luật. Cần notebook/script xuất occupation-v4-trial, cấu hình, điểm ứng viên và nhật ký review. Không chuyển ngưỡng 0,85 của kỹ năng sang nghề nghiệp.
- **Bản được chọn trong hệ thống** là `V` theo `dags/03_gold_analytics.py:49–51`. `jobs/gold/run_jobs_gold_checked.py:25–31` chỉ chạy nếu bật cờ. DAG đã cấu hình bật cùng chế độ incremental. `jobs/gold/build_job_occupations.py:30–70` kiểm tra phiên bản, kích thước, SHA-256, số dòng, trùng khóa, trạng thái và mã nghề. Đối chiếu năm tệp tại V với mục files của metadata khớp. Các tệp gồm `occupation_catalog.csv`, `occupation_reference.csv`, `occupation_corrections.csv`, `job_occupations.parquet`, `occupation_pending_review.parquet`.
- **Chuẩn hóa trong Gold** theo `jobs/gold/build_job_occupations.py:76–110`. Chế độ cố định nối theo job_id. Chế độ tăng dần nối job_id và job_title. Khi không khớp bản phát hành và tin hiện diện trong Silver, chuẩn hóa tiêu đề và reference_text bằng Unicode NFC, casefold và gộp khoảng trắng. Tên bị chặn do từng chưa giải quyết hoặc có nhiều mã ứng viên thì HOLD_REVIEW. Khớp đúng một bí danh hợp lệ thì PROPOSED qua INCREMENTAL_EXACT_ALIAS. Không khớp thì UNRESOLVED. Dòng không được đánh giá có thể mang NOT_EVALUATED. Đây là tra cứu theo quy tắc, không gọi NER hay chạy lại SBERT tại bước nối.
- **Đầu ra** theo `jobs/gold/build_job_occupations.py:127–185` và `jobs/dq/check_job_occupation_gold.py:12–70`. Danh mục dim_occupation có occupation_id, occupation_name, occupation_family, group_code. Bảng bridge_job_occupation nối fact_job_posting qua job_fact_key, giữ job_id, occupation_id, trạng thái và phương pháp. Kiểm tra khóa, bản ghi tham chiếu và so sánh với ánh xạ kỳ vọng. Không nhầm với `delta.economic.dim_occupation` của nguồn kinh tế trong `jobs/machine_learning/inputs.py:24–30`.

### 5.2. Kết quả bản phát hành, không phải độ chính xác

| Bản | Tin | Nghề danh mục / đã dùng | Bí danh | PROPOSED | UNRESOLVED | HOLD_REVIEW | Tỷ lệ đề xuất |
|---|---:|---:|---:|---:|---:|---:|---:|
| V3 | 17.430 | 188 / 166 | 694 | 9.116 | 7.866 | 448 | 52,30% |
| V4 | 17.430 | 228 / 211 | 758 | 10.046 | 6.936 | 448 | 57,64% |

Nguồn hai metadata ở trên và toàn bộ `V/job_occupations.parquet`. Tỷ lệ = số tin PROPOSED / tổng số tin bản phát hành. V4 thêm 930 đề xuất, không đổi mã đã gán theo trường remapped_jobs=0. `V/occupation_corrections.csv:2–931` có 636 V4_BATCH1_TRIAL, 157 V4_BATCH2_TRIAL và 137 V4_HYBRID_REVIEW_TRIAL. `V/occupation_pending_review.parquet` có 7.384 dòng. Không lấy tổng số tin Gold lịch sử làm mẫu số.

Đếm mapping_method trên 17.430 dòng V4 cho thấy ngoài ba nhóm mới còn có RULE_V1 6.933, PHRASE_V2 1.493, EXACT_V2 274, PHRASE_V3 195, HYBRID_V2 104, EXACT_V3 105, FINAL_REMAP 11, HYBRID_V3 1, UNRESOLVED 6.936 và FINAL_HOLD 448. Không thể từ chữ HYBRID suy ra chính xác mô hình hay công thức.

| Dòng V/job_occupations.parquet | Chức danh nguồn | Nghề đề xuất | Nhóm | Phương pháp |
|---|---|---|---|---|
| 3 · 000f0ec18e0d | NHÂN VIÊN HÀNH CHÍNH PHÁP LÝ | Nhân Viên Hành Chính | ECO | RULE_V1 |
| 95 · 016d4756ad2c | Công nhân sản xuất | Công Nhân Sản Xuất | ENG | V4_BATCH1_TRIAL |

Cả hai là PROPOSED. Ví dụ đầu làm mất sắc thái “pháp lý”, cần kiểm duyệt trước khi coi là đúng. Ví dụ sau có previous_occupation_id rỗng. `V/metadata.json:17–18` ghi PASSED về cấu trúc, PARTIAL_REVIEW về ngữ nghĩa. **Chưa tìm thấy dữ liệu xác nhận** Accuracy, Precision, Recall hoặc F1 nghề nghiệp. Cần tập chức danh có nghề chuẩn độc lập và tệp đối chiếu dự đoán với nhãn.

## 6. Danh mục bằng chứng và gói nên gửi cho ChatGPT

### 6.1. Ưu tiên gửi

1. **Kết quả và nguồn nhãn** — báo cáo này, `data/nlp/models_ai_trial/round_000500/training_manifest.json`, H:`data/nlp/models_ai_trial/round_000500/checkpoints/checkpoint-270/trainer_state.json`, H:`data/nlp/models_ai_trial/holdout.json` và trích đoạn ẩn danh của H:`data/nlp/annotations_local.jsonl` có trường provenance, loại nhãn và kiểm duyệt. Dùng H:`data/nlp/annotations_local_0.jsonl` nếu cần phân tích giai đoạn trước.
2. **Mã NLP** — `jobs/nlp/prepare_local.py`, `jobs/nlp/annotation.py`, `jobs/nlp/review_web.py`, `jobs/nlp/train_ner.py`, `jobs/nlp/ner.py`. Kèm `R/model/config.json` và `R/model/tokenizer_config.json`. Cấu hình nhị phân đã được diễn giải ở mục 2.2.
3. **Tích hợp** — `jobs/silver/clean_jobs.py`, `dags/02_silver_transformation.py`, `K/metadata.json`, `S/manifest.json`, `S/metrics.json`, `jobs/gold/build_fact_job_skill.py`, `V/metadata.json`, `jobs/gold/build_job_occupations.py`, `jobs/dq/check_job_occupation_gold.py` và `dags/03_gold_analytics.py`. Nếu cần minh họa, chỉ gửi các dòng đã chọn tại mục 4.4 và 5.2.
4. **Còn thiếu** — Chưa tìm thấy dữ liệu xác nhận từ notebook có output, `train_results.json`, `eval_results.json`, `test_results.json` hay `all_results.json` thuộc lần chạy. Không có đường dẫn hiện hữu để gửi các tệp này. Nếu bổ sung, cần bản xuất gắn với round_000500 và đúng dấu vân tay dữ liệu. Không cần gửi trọng số, optimizer, toàn bộ SQLite, văn bản tuyển dụng có thông tin cá nhân, khóa API hoặc tệp môi trường.

Để đọc tệp chỉ còn ở lịch sử mà không đổi nhánh hoặc khôi phục dữ liệu vào thư mục làm việc, dùng dạng lệnh sau. H: là ký hiệu trong báo cáo, dùng mã commit thật trong lệnh.

```powershell
git show 01808b5:data/nlp/models_ai_trial/round_000500/checkpoints/checkpoint-270/trainer_state.json
git show 01808b5:data/nlp/models_ai_trial/holdout.json
git ls-tree -r --name-only 01808b5 data/nlp
```

### 6.2. Tệp đối chiếu bổ sung

Các tên trong cùng một dòng dùng chung tiền tố đường dẫn. Tệp phụ trợ và bản sao được liệt kê để phân biệt với luồng hoạt động.

| Đường dẫn | Vai trò |
|---|---|
| `jobs/nlp/__init__.py`, `jobs/nlp/annotation_groq.py`, `jobs/nlp/review_web.html`, `jobs/nlp/skill_embedding.py` | Gói NLP, bản xử lý Groq, giao diện duyệt và phương án so khớp khác |
| `jobs/silver/extract_job_info.py:25–46`, `jobs/silver/normalize_skill.py:53–112`, `jobs/silver/clean_jobs_backup.py` | Tiện ích trích xuất, kiểm tra danh mục và bản sao, không thay cho C |
| `jobs/common/normalization.py`, `jobs/silver/incremental_jobs.py`, `jobs/dq/check_jobs_silver.py` | Hàm chuẩn hóa chung, cập nhật và kiểm tra Silver |
| `jobs/gold/build_jobs_gold.py`, `jobs/gold/build_shared_dimensions.py`, `jobs/gold/run_jobs_gold_checked.py`, `jobs/dq/check_job_skill_gold.py`, `jobs/gold/skill_demand.py` | Nạp chiều, kiểm tra và khai thác kỹ năng ở Gold |
| `K/clean_jobs_backup.py`, `K/source/clean_jobs.py`, `K/source/ner.py`, `K/source/normalization.py`, `K/source/extract_job_info.py`, `K/source/incremental_jobs.py`, `K/source/job_snapshot_state.py` | Mã đóng gói cùng dữ liệu Kaggle, không chứng minh một notebook cụ thể đã chạy |
| `R/model/` và `K/model/` | Mỗi thư mục có config.json, model.safetensors, training_args.bin, sentencepiece.bpe.model, special_tokens_map.json, tokenizer.json, tokenizer_config.json |
| H:`R/checkpoints/checkpoint-180/` và H:`R/checkpoints/checkpoint-270/` | Mỗi thư mục có bộ tệp mô hình trên cùng trainer_state.json, optimizer.pt, scheduler.pt, rng_state.pth |
| `data/silver/jobs/latest.json:1`, `S/references/normalized_cache_metadata.json` | Con trỏ snapshot và metadata bản chuẩn hóa. Dùng S để tra tệp kỹ năng đầy đủ thay vì giả định bản hậu xử lý có cùng mọi tệp |

**Giới hạn tái lập.** Bản ghi lịch sử dùng commit đầy đủ `01808b53f3aaf9819348b57d0b7e24e923bbf472`. Các bảng điểm dựa trên log và manifest hiện hữu. Các số đếm trong báo cáo được tổng hợp trực tiếp từ tệp lưu, không đánh giá lại mô hình. Cần giữ nguyên sự phân biệt giữa nhãn yếu, điểm validation, độ bao phủ dữ liệu và chất lượng ngữ nghĩa khi trích dẫn.
