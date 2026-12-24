# Rà soát toàn văn báo cáo Data Lakehouse

**Bản chuẩn** là `Bao_Cao_Do_An_Cap_Nhat_Dashboard.docx`, 8.316.948 byte, sửa lúc 11:34:27 ngày 22/12/2026 theo hệ thống tệp. Đây là báo cáo đầy đủ duy nhất trong hai DOCX ở gốc. `dashboard.docx` sửa lúc 10:22:55 chỉ có 14 ảnh. Bản đầy đủ được lưu sau cả hai tệp nội dung và tổng kết lần sửa trước. P2819 hiện ghi **17** trên biểu đồ chỉ tiêu và lao động. Không dùng lại khuyến nghị chụp ảnh 18A cũ.

**Nhận định chung.** Phần có giá trị nhất là khả năng theo dõi cùng nguồn qua nhiều mức chi tiết. Từ tin gốc đến liên kết kỹ năng, từ kế hoạch tuyển sinh đến chỉ tiêu đóng góp và từ bảng thống kê rộng đến các quan sát theo năm đều có bằng chứng. Nên dành công sức sửa cho sự khác nhau giữa lần chạy, sơ đồ và số liệu nghiệm thu. Không cần viết lại phần nền tảng hoặc mục 4.2.

## Cách đọc và phạm vi

- Rà theo thứ tự 2.945 đoạn XML gồm ô bảng, 65 bảng và 59 đối tượng hình trong thân bài. P là vị trí đoạn kể từ 1, T là thứ tự bảng vật lý kể cả biểu mẫu. Mốc trang lấy từ Word mở chỉ đọc sau phân trang, không lấy số cũ trong mục lục. Xem ảnh nhúng trực tiếp và kết xuất mẫu trang 4, 11, 12, 66, 86, 139, 142, 163. Không soát bản in từng điểm ảnh trên 168 trang.
- Đối chiếu 127 tiêu đề có chữ với bảng nguyên văn trong `report_structure_review.md` cho kết quả trùng cả tên và thứ tự, kể cả cách đánh số chưa đồng nhất. Hai đoạn Heading rỗng không tính. P2770–2848 có lời văn và chú thích khớp `dashboard_report_content.md`. Đã tham khảo `report_revision_summary.md`, truy vết và SQL tại `dashboard_analysis_verified.md`, `dashboard.docx` và bản ZIP V7.1 không có hậu tố sao lưu. Dùng Word mới để quyết định tình trạng ảnh.
- Thứ tự bằng chứng là SELECT hiện tại, hiện vật đúng run, mã được DAG gọi, cấu hình, sau đó hồ sơ trước. Không đánh đồng một hàm có trong kho với đường chạy chính. Kiểm tra Docker bằng danh sách container đang chạy, không kích hoạt DAG, crawl, huấn luyện, import hay ghi dữ liệu. Không kiểm tra trực tiếp trang Superset đang phục vụ. Bằng chứng từ kho dữ liệu là ảnh chụp logic tại thời điểm kiểm, không có giao dịch chung bao trùm các truy vấn.
- Mỗi dòng đánh giá là **một quyết định theo tiêu đề**, lấy mức ưu tiên chính. Nhiều biểu hiện cùng dòng chỉ tính một lần. Cùng một nguyên nhân có thể ảnh hưởng nhiều mục. Bảng minh chứng và danh sách phụ không cộng lại. KEEP ở tiêu đề cha chỉ áp dụng cho phần dẫn hoặc cấu trúc, không xóa phát hiện ở mục con. P0 cần xử lý trước khi dùng làm kết quả hiện hành. Khi báo cáo gọi số liệu là “mẫu tái lập”, lỗi là dùng lẫn phiên bản, chưa có cơ sở phủ nhận một lần chạy cũ.

## Đối chiếu đầu vào và mục tiêu

|Vị trí|Trạng thái|Nhận xét và cách xử lý tại chỗ|
|---|---|---|
|Bìa P1–48|KEEP|Hai bìa ghi tiểu luận chuyên ngành, cùng chủ đề, nhóm và năm. Hỏi nhóm tên đã đăng ký vì P2851 thêm “phục vụ” so với P7–9. Không tự đổi tên.|
|Phiếu và đề cương P50–139|FORMAT P2|P61,96,135 ghi sinh viên 3 nhưng nhãn MSSV 2. Kiểm nhãn chứ không thay mã. P136 ghi “Từ ngày” nhưng chỉ ghi tháng. Giữ chỗ nhận xét cho giảng viên.|
|Tóm tắt, viết tắt, phụ lục|UNVERIFIED|Không thấy phần độc lập trong dàn ý hoặc nội dung tương ứng. Chưa có mẫu bắt buộc của khoa, không suy thành thiếu mục, không đề nghị thêm tiêu đề. Kiểm tra giải nghĩa chữ viết tắt tại lần xuất hiện đầu.|
|P287,322–323|Đạt một phần|Ba lớp và năm schema có bằng chứng. Delta có version và kiểm lược đồ. Chưa có thí nghiệm mở rộng hoặc vận hành đồng thời. MLflow không được xác lập.|
|P288,325,327|Đạt phần thiết kế và xử lý theo lô|Có dữ liệu, khóa, kiểm tra chất lượng, DAG con. Không xác nhận tự động hóa xuyên suốt vì các DAG đích của master không khớp.|
|P289,326|Đạt một phần|Có mô hình, 500 tài liệu huấn luyện và điểm validation. Thiếu kết quả test độc lập truy vết được.|
|P290,328|Đã có thực nghiệm, cần đồng bộ|Có kết quả dự báo lịch sử, phân cụm, chênh lệch tỷ trọng và thống kê kỹ năng. Chương 3 dẫn số khác lần đang công bố.|
|P291,329–330|Đạt một phần|Đạt phân tích ba miền và khai thác kỹ năng. Không thấy thẻ dự báo, biểu đồ cụm hoặc bằng chứng đánh giá người dùng. Nêu thay đổi phạm vi ở P2865, không chỉnh 4.2.|

## Sổ rà soát theo dàn ý thực tế

Trong mỗi dòng, giữ các ý đúng ghi ở cột cuối. Với dòng cần sửa, chỉ can thiệp vào phát biểu, bảng hoặc hình được chỉ ra trong mục đó. Trích đoạn ngắn định vị phần đang nói, không nhất thiết là câu sai. Mã chứng cứ được giải ngay dưới bảng. Các điểm cần nhóm xác nhận được gom theo mã ở cuối tài liệu.

**Kết quả trên 127 tiêu đề** gồm 64 KEEP, 15 P0, 45 P1 và 3 P2. Lỗi nhãn trên biểu mẫu đầu báo cáo được ghi riêng ngoài dàn ý.

|STT · mục nguyên văn|Trang · đoạn|Trạng thái|Ưu tiên|Mốc nội dung và hiện vật|Căn cứ|Đánh giá và xử lý trong mục|
|---|---|---|---|---|---|---|
|1 · LỜI CẢM ƠN|6 · P120–139|KEEP|—|Lời đầu tiên, chúng em xin gửi lời cảm ơn chân thành đến tất cả… · T3|W|Lời cảm ơn phù hợp với bối cảnh tiểu luận. Giữ lời ghi nhận đóng góp.|
|2 · MỤC LỤC|7 · P140–271|FORMAT|P1|1. TÍNH CẤP THIẾT CỦA ĐỀ TÀI1|W|Mục lục lưu Chương 1 ở trang 8, Chương 4 ở 124 và kết luận ở 127. Word hiện phân trang vật lý 21, 142, 158. Kiểm tra lại quy ước trang rồi làm mới sau dàn trang.|
|3 · DANH MỤC HÌNH ẢNH|11 · P272–275|FORMAT|P1|Mốc bố cục|W|Trang 11 chỉ có tiêu đề. Liên kết lại chú thích thật sau khi xử lý các hình trùng số.|
|4 · DANH MỤC BẢNG|12 · P276|FORMAT|P1|Mốc bố cục|W|Trang 12 chỉ có tiêu đề. Kiểm tra danh sách bảng nội dung, bỏ qua bảng dùng dàn trang.|
|5 · PHẦN MỞ ĐẦU|13 · P277|KEEP|—|Mốc bố cục|W|Đúng vai trò dẫn vào vấn đề, mục tiêu, phương pháp và giới hạn. Giữ thứ tự.|
|6 · 1. TÍNH CẤP THIẾT CỦA ĐỀ TÀI|13 · P278–284|KEEP|—|Trong những năm gần đây, quá trình hội nhập quốc tế, chuyển đổi…|S|Động cơ kết hợp ba nguồn phù hợp với việc phải đối chiếu các đơn vị quan sát khác nhau. Giữ ở mức đặt vấn đề.|
|7 · 2. MỤC TIÊU ĐỀ TÀI|14 · P285–291|UPDATE|P1|Đề tài nhằm thiết kế và xây dựng hệ thống Data Lakehouse phục v…|A|P287–291 phân biệt mục tiêu với nghiệm thu. Đối chiếu năm mục tiêu ở bảng bên dưới, nhất là tự động hóa, khả năng mở rộng và dự báo trên giao diện.|
|8 · 3. PHƯƠNG PHÁP NGHIÊN CỨU|15 · P292|KEEP|—|Mốc bố cục|W|Giữ cách tách nghiên cứu lý thuyết, thu thập, thiết kế, triển khai và đánh giá.|
|9 · 3.1. Phương pháp nghiên cứu lý thuyết|15 · P293–295|MISSING|P1|Nhóm nghiên cứu tiến hành tổng hợp và phân tích các kiến thức l…|R|Sau phần phương pháp nghiên cứu tài liệu, chỉ rõ nguồn nào làm căn cứ chọn kiến trúc và mô hình. Các tài liệu này hầu như chưa được dẫn trong thân bài.|
|10 · 3.2. Phương pháp thu thập và phân tích dữ liệu|15 · P296–298|KEEP|—|Đề tài tiến hành thu thập dữ liệu từ ba nhóm nguồn chính. Nhóm …|S|Đúng ba loại đầu vào. Giữ phân biệt xử lý tệp với thu thập trên website.|
|11 · 3.3. Phương pháp phân tích và thiết kế hệ thống|16 · P299–301|KEEP|—|Nhóm nghiên cứu phân tích các yêu cầu nghiệp vụ và yêu cầu kỹ t…|G|Giữ phương pháp thiết kế lớp và mô hình đa chiều. Có hiện vật triển khai tương ứng.|
|12 · 3.4. Phương pháp thực nghiệm triển khai|16 · P302–306|UPDATE|P1|Hệ thống được triển khai thực nghiệm trong môi trường Docker Co…|A|P303,305 nói MLflow thuộc Compose và đang được sử dụng. Kiểm tra lại với P704. Phân biệt triển khai thử trên Docker với đánh giá vận hành dài hạn. Nêu lần chạy dùng làm căn cứ ngay sau mô tả thực nghiệm.|
|13 · 3.5. Phương pháp đánh giá|17 · P307–310|MISSING|P1|Hệ thống được đánh giá dựa trên khả năng thu thập và tích hợp d…|Q|Gắn tiêu chí đánh giá với khóa trùng, liên kết thiếu, số mẫu và bản ghi bị loại. Chưa có phép đo tải hoặc mở rộng.|
|14 · 4. ĐỐI TƯỢNG VÀ PHẠM VI NGHIÊN CỨU|17 · P311|KEEP|—|Mốc bố cục|S|Cách tách đối tượng và phạm vi hợp lý.|
|15 · 4.1. Đối tượng nghiên cứu|17 · P312–315|KEEP|—|Đối tượng nghiên cứu của đề tài là dữ liệu liên quan đến nguồn …|S|Giữ ba đối tượng dữ liệu và hệ thống xử lý. Không mở rộng thành khảo sát đại diện dân số.|
|16 · 4.2. Phạm vi nghiên cứu|18 · P316–319|UPDATE|P1|Về phạm vi dữ liệu, đề tài tập trung nghiên cứu nguồn nhân lực …|S|P317 ghi tuyển dụng năm 2026. Ghi rõ đây là kỳ thu thập, có ngày đăng từ 2018 và 682 tin thiếu ngày. Phân biệt phạm vi phân tích tại P319 với Dashboard.|
|17 · 5. KẾT QUẢ DỰ KIẾN ĐẠT ĐƯỢC|18 · P320–333|UPDATE|P1|Sau khi hoàn thành, đề tài dự kiến đạt được các kết quả sau:|A|P323,328–329 nêu MLflow và bốn nhóm giao diện dự kiến. Giữ dưới dạng dự kiến, nêu chênh lệch khi nghiệm thu ở P2865–2866.|
|18 · PHẦN NỘI DUNG|21 · P334|KEEP|—|Mốc bố cục|W|Mốc chuyển sang bốn chương rõ ràng.|
|19 · CHƯƠNG 1: CƠ SỞ LÝ THUYẾT|21 · P335|KEEP|—|Mốc bố cục|R|Giữ nền tảng kiến trúc và xử lý văn bản. Những điểm cần sửa cục bộ được ghi riêng.|
|20 · 1.1. KIẾN TRÚC DỮ LIỆU|21 · P336|KEEP|—|Mốc bố cục|R|Giữ cách đặt vấn đề từ các mô hình lưu trữ tới Lakehouse.|
|21 · 1.1.1. Khái niệm kiến trúc dữ liệu|21 · P337–339|KEEP|—|Kiến trúc dữ liệu (Data Architecture) là khung thiết kế tổng th…|R|Khái niệm tổ chức luồng dữ liệu phù hợp với phần thiết kế tiếp theo.|
|22 · 1.1.2. Các mô hình kiến trúc dữ liệu|21 · P340|KEEP|—|Mốc bố cục|R|Giữ phân biệt kho dữ liệu và hồ dữ liệu ở mức khái niệm.|
|23 · 1.1.2.1. Data Warehouse|21 · P341–351|MISSING|P1|Data Warehouse (kho dữ liệu) là hệ thống được thiết kế nhằm lưu…|R|Hình P349 mô tả kho có tầng biến đổi, tổng hợp và truy vấn. Cần ghi xuất xứ tại hình và căn cứ cho giới hạn P351, tránh quy chậm cho mọi kho.|
|24 · 1.1.2.2. Data Lake|23 · P352–363|MISSING|P1|Data Lake (Hồ dữ liệu) là hệ thống lưu trữ tập trung, được thiế…|R|Hình P356 mô tả các lớp của hồ dữ liệu. Dẫn nguồn và phân biệt khả năng tiếp nhận luồng trong lý thuyết với xử lý theo lô của nhóm.|
|25 · 1.2. KIẾN TRÚC HỆ THỐNG DATA LAKEHOUSE|24 · P364|KEEP|—|Mốc bố cục|R|Giữ liên hệ lưu trữ đối tượng, định dạng bảng và công cụ tính toán.|
|26 · 1.2.1. Tổng quan về Data Lakehouse|24 · P365–379|UPDATE|P1|Data Lakehouse là kiến trúc dữ liệu hiện đại, kết hợp ưu điểm c…|D|P366–378 giới hạn đảm bảo giao dịch ở phạm vi bảng được quản lý. Hình P368 cần nguồn, không dùng làm bằng chứng benchmark.|
|27 · 1.2.2. Các thành phần của kiến trúc Data Lakehouse|27 · P380–397|KEEP|—|Kiến trúc Data Lakehouse được tổ chức thành các lớp chức năng k…|A|Giữ mô tả chức năng lưu trữ, metadata, xử lý và truy vấn độc lập.|
|28 · 1.3. CÁCH TỔ CHỨC DỮ LIỆU TRONG LAKEHOUSE PLATFORM.|28 · P398|KEEP|—|Mốc bố cục|D|Giữ cách tổ chức theo mức độ tinh chế.|
|29 · 1.3.1. Kiến trúc Medallion.|28 · P399–410|UPDATE|P1|Kiến trúc Medallion là một mẫu thiết kế tổ chức dữ liệu phổ biế…|B|P401,409 và hình P402 cần chú thích nguồn. Không áp dụng Delta cho mọi tệp Bronze Jobs. Nêu trường hợp đọc phiên bản cụ thể.|
|30 · 1.3.2. Các tầng của kiến trúc Medallion.|29 · P411–437|KEEP|—|Lớp Bronze - Dữ liệu thô (Raw Data Layer)|D|Giữ mô tả mục đích ba tầng, để chi tiết định dạng và chuẩn hóa ở Chương 2–3.|
|31 · 1.4.. CƠ SỞ LÝ THUYẾT VỀ XỬ LÝ NGÔN NGỮ TỰ NHIÊN|31 · P438|FORMAT|P2|Mốc bố cục|W|Tiêu đề gốc có hai dấu chấm ở 1.4.. Ghi nhận để nhóm quyết định khi soát bản in, giữ nguyên dàn ý.|
|32 · 1.4.1. Tổng quan về xử lý ngôn ngữ tự nhiên (NLP)|31 · P439–445|KEEP|—|Xử lý ngôn ngữ tự nhiên (Natural Language Processing – NLP) là …|N|Giữ liên hệ giữa NLP và trường mô tả công việc. Hình P445 chỉ minh họa phạm vi NLP.|
|33 · 1.4.2. Kiến trúc Transformer|32 · P446|KEEP|—|Mốc bố cục|N|Khung lý thuyết Transformer phù hợp để giải thích bộ mã hóa.|
|34 · 1.4.2.1. Tổng quan và bối cảnh ra đời|32 · P447–450|MISSING|P1|Trước khi kiến trúc Transform xuất hiện, các mô hình mạng nơ-ro…|R|Bổ sung căn cứ bài Transformer gốc tại đoạn giới thiệu và hình P453.|
|35 · 1.4.2.2. Cấu trúc tổng thể của Transformer|33 · P451–459|INCORRECT|P0|Kiến trúc Transformer nguyên bản được xây dựng theo mô hình Enc…|R|P459 gắn cơ chế đầu ra Decoder với [12] về chất lượng thông tin. Sửa căn cứ trích dẫn, phân biệt sơ đồ đầy đủ với bộ mã hóa dùng cho NER.|
|36 · 1.4.2.3. Cơ chế tự chú ý (Self-Attention)|35 · P460–472|KEEP|—|Self-Attention là cơ chế cho phép mô hình xác định mức độ liên …|R|Công thức P469 có hệ số căn bậc hai của chiều khóa, phù hợp phép chú ý tích vô hướng.|
|37 · 1.4.2.4. Cơ chế chú ý đa đầu (Multi-Head Attention)|36 · P473–479|KEEP|—|Multi-Head Attention được phát triển nhằm mở rộng khả năng biểu…|R|Giữ phân biệt nhiều đầu với một đầu. Ghi nguồn chung với hình P477 khi xử lý trích dẫn.|
|38 · 1.4.2.5. Mã hóa vị trí (Positional Encoding)|37 · P480–483|KEEP|—|Do cơ chế Attention không tự cung cấp thông tin về thứ tự xuất …|R|Giữ cách giải thích vai trò thứ tự trong chuỗi ở mức lý thuyết.|
|39 · 1.4.2.6. Cơ chế xếp chồng các tầng (Stacked Layers)|37 · P484–488|KEEP|—|Transformer sử dụng nhiều tầng xử lý được tổ chức theo cấu trúc…|R|Giữ giải thích xếp tầng, không quy cấu trúc Decoder cho checkpoint phân loại token.|
|40 · 1.4.3. Nhận dạng thực thể có tên (NER)|38 · P489|KEEP|—|Mốc bố cục|N|Phân tích NER gắn đúng mục đích khai thác kỹ năng.|
|41 · 1.4.3.1. Định nghĩa và giới thiệu|38 · P490–496|KEEP|—|Sự kết hợp giữa các thành phần trên giúp Transformer nâng cao k…|N|Giữ định nghĩa thực thể và phạm vi văn bản.|
|42 · 1.4.3.2. Các phương pháp tiếp cận bài toán NER|39 · P497–503|KEEP|—|Quá trình phát triển của bài toán nhận dạng thực thể có tên gắn…|N|Phân loại các hướng nhận diện hợp lý khi dùng làm tổng quan.|
|43 · 1.4.3.3. Nguyên lý hoạt động|41 · P504–506|KEEP|—|Nguyên lý hoạt động của nhận dạng thực thể có tên (NER) dựa trê…|N|Giữ liên hệ giữa gán nhãn và nhận diện ranh giới.|
|44 · 1.4.4. Mô hình XLM-RoBERTa|42 · P507|KEEP|—|Mốc bố cục|N|Mô hình có checkpoint phù hợp trong kho.|
|45 · 1.4.4.1. Giới thiệu mô hình XLM-RoBERTa|42 · P508–514|MISSING|P1|XLM-RoBERTa (Cross-lingual RoBERTa), thường được viết tắt là XL…|R|Tại phần giới thiệu cần nguồn chính cho mô hình đa ngôn ngữ. Cấu hình cục bộ xác nhận mô hình đã nạp, không thay thế nguồn học thuật.|
|46 · 1.4.4.2. Phương pháp tiền huấn luyện của XLM-RoBERTa|43 · P515–520|INCORRECT|P0|Khả năng biểu diễn ngôn ngữ của XLM-RoBERTa được hình thành thô…|R|P519 dẫn [26],[27] của Delta cho SentencePiece và từ vựng. Sửa trích dẫn theo bài XLM-R và cấu hình, giữ giải thích đơn vị từ con.|
|47 · 1.4.4.3. Cơ chế Fine-tuning cho tác vụ NER|44 · P521–528|KEEP|—|Fine-tuning là phương pháp tinh chỉnh mô hình ngôn ngữ đã được …|N|Đầu ra Softmax P525 phù hợp phân loại một nhãn BIO cho mỗi token.|
|48 · 1.4.5. Phương pháp học đa nhãn (Multi-label Learning)|45 · P529–559|REDUNDANT|P2|Học đa nhãn (Multi-label Learning) là một phương pháp học máy c…|N|P529–559 mô tả sigmoid đa nhãn khá dài. Chỉ rõ vai trò đối chiếu ngay tại đoạn kết, tránh hiểu đó là hàm mất mát đã chạy.|
|49 · CHƯƠNG 2: XÂY DỰNG KIẾN TRÚC HỆ THỐNG|47 · P560|KEEP|—|Mốc bố cục|A|Mạch từ nguồn đến kiến trúc và mô hình vật lý phù hợp.|
|50 · 2.1. GIỚI THIỆU NGUỒN DỮ LIỆU|47 · P561–562|KEEP|—|Hệ thống sử dụng ba nhóm dữ liệu chính gồm dữ liệu tuyển sinh đ…|S|Giữ cách chia Economic, Education, Jobs.|
|51 · 2.1.1. Dữ liệu tuyển sinh đại học|47 · P563–572|MISSING|P1|Dữ liệu tuyển sinh được thu thập từ thông tin tuyển sinh của 21…|S|P564–572 giữ 21 trường và tám năm. Thiếu dấu vết thông báo từng trường, nhất là 65 dòng trùng tệp mẫu cũ năm 2025.|
|52 · 2.1.2. Dữ liệu tuyển dụng|47 · P573–582|UPDATE|P1|Dữ liệu tuyển dụng được thu thập từ hai nền tảng tuyển dụng trự…|S|P574 ghi năm thu thập. Nêu rõ nguồn nào có ngày đăng 2025 và phạm vi địa phương chính tại cuối đoạn nguồn.|
|53 · 2.1.3. Dữ liệu kinh tế - lao động|48 · P583–592|UPDATE|P1|Dữ liệu kinh tế - lao động được thu thập từ Cục Thống kê thông …|E|P584 giới hạn 2019–2025, khác chuỗi 2015–2025 ở P317 và Hình 4.6. Chỉ giới hạn giai đoạn ngắn nếu nêu đúng chỉ tiêu.|
|54 · 2.2. KIẾN TRÚC HỆ THỐNG|49 · P593|KEEP|—|Mốc bố cục|A|Giữ phân lớp và vai trò thành phần. Đánh giá sơ đồ riêng dưới đây.|
|55 · 2.2.1. Kiến trúc tổng quan hệ thống|49 · P594–595|UNVERIFIED|P0|Mốc bố cục|A|P595 vẽ MLflow nối Gold nhưng không có dịch vụ hoặc mã ghi run tương ứng trong triển khai đã kiểm. Phân biệt luồng đã vận hành và dự kiến, chỉ rõ đường metadata và điều phối.|
|56 · 2.2.2. Các tầng kiến trúc (Layered Architecture)|49 · P596–597|KEEP|—|Để hiện thực hóa các nguyên lý thiết kế đã đề ra, kiến trúc hệ …|A|Giữ cách phân biệt ứng dụng, phân tích và dữ liệu.|
|57 · 2.2.2.1. Application Layer|49 · P598–602|UPDATE|P1|Application Layer là tầng tương tác trực tiếp với người dùng, c…|V|P599–602 đối chiếu phạm vi ứng dụng với bộ lọc thực. Giao diện dùng một Dashboard năm thẻ, không chứng minh chức năng phục vụ riêng từng vai trò.|
|58 · 2.2.2.2. Intelligence Layer|50 · P603–610|INCORRECT|P0|Intelligence Layer đóng vai trò là tầng phân tích và khai thác …|A|P609 có kỹ năng nhưng run phân cụm không có biến này. P610 quy quản lý thử nghiệm cho MLflow. Chỉ rõ hiện vật CSV, joblib, ml_runs và giới hạn dự báo lịch sử thay cho mô tả hiện hành đó.|
|59 · 2.2.2.3. Data Layer|51 · P611–617|UPDATE|P1|Data Layer đóng vai trò là nền tảng lưu trữ và xử lý dữ liệu củ…|D|P613–616 ghi rõ Jobs có snapshot cục bộ Parquet và các bảng Delta khi xuất bằng chế độ MinIO. Tránh gộp định dạng mọi lớp.|
|60 · 2.3. LUỒNG DỊCH CHUYỂN DỮ LIỆU|52 · P618–619|KEEP|—|Luồng dịch chuyển dữ liệu trong hệ thống được xây dựng theo kiế…|B|Giữ phân biệt luồng dữ liệu tổng thể và xử lý chi tiết.|
|61 · 2.3.1. Sơ đồ luồng dữ liệu mức 0 (DFD Level 0)|53 · P620–625|UPDATE|P1|Ở mức tổng quan, hệ thống Data Lakehouse được biểu diễn như một…|V|P624 mũi tên tới người tìm việc có dự báo. Ghi là đầu ra dự kiến nếu không chứng minh kênh cung cấp riêng. Chỉ rõ người dùng đọc qua Superset.|
|62 · 2.3.2. Sơ đồ luồng dữ liệu mức 1 (DFD Level 1)|54 · P626|KEEP|—|Mốc bố cục|B|Giữ cách tách xử lý theo tầng và quản lý gia tăng.|
|63 · 2.3.2.1. Luồng xử lý dữ liệu (Processing)|54 · P627–632|UPDATE|P1|Luồng xử lý dữ liệu bắt đầu từ ba nguồn chính, bao gồm dữ liệu …|B|P629 cũng nhầm silver_processed với silver_process. P632 tách P0 huấn luyện khỏi đường chạy định kỳ, chỉ đưa checkpoint sang Silver. Phân biệt CSV nguồn, bảng Delta và Parquet theo miền.|
|64 · 2.3.2.2. Thiết kế cơ chế xử lý dữ liệu gia tăng|55 · P633–639|UPDATE|P1|Trong quá trình vận hành hệ thống Data Lakehouse, dữ liệu tuyển…|B|P637 ghi silver_processed. Dùng silver_process như P2691 và jobs/common/job_parquet.py:178–232. P635–638 phản ánh phát hiện và theo dõi tệp. Áp dụng cho Jobs. Giữ cách xử lý thành công và lỗi.|
|65 · 2.4. VAI TRÒ CỦA CÁC THÀNH PHẦN TRONG HỆ THỐNG|57 · P640|KEEP|—|Mốc bố cục|A|Giữ trình tự giải thích các vai trò công nghệ.|
|66 · 2.4.1. Apache Spark|57 · P641–642|UPDATE|P1|Trong hệ thống, Apache Spark đóng vai trò là công cụ xử lý dữ l…|A|P642 công cụ có khả năng phân tán. Ghi cấu hình local và chưa có kết quả thử trên cụm khi liên hệ hệ thống.|
|67 · 2.4.2. MinIO|57 · P643–644|KEEP|—|Trong hệ thống, MinIO đóng vai trò là kho lưu trữ trung tâm, ti…|A|MinIO lưu đối tượng. Giữ phân biệt nơi lưu vật lý với catalog.|
|68 · 2.4.3. Apache Parquet|57 · P645–647|KEEP|—|Apache Parquet là định dạng tệp mã nguồn mở lưu trữ dữ liệu the…|B|Giữ Parquet là định dạng tệp cột, phân biệt với bảng có nhật ký.|
|69 · 2.4.4. Delta Lake|57 · P648–653|UNVERIFIED|P1|Trong kiến trúc, Delta Lake được sử dụng làm định dạng lưu trữ …|D|P650–652 chưa có thử nghiệm ghi tranh chấp hay đo mức tăng tốc. Ghi đây là năng lực công nghệ, nêu versionAsOf làm bằng chứng giới hạn.|
|70 · 2.4.5. Trino|58 · P654–660|KEEP|—|Trino là công cụ truy vấn SQL phân tán (Distributed SQL Query E…|A|Giữ Trino là lớp truy vấn, có truy vấn thực tế trên năm schema.|
|71 · 2.4.6. Apache Superset|58 · P661–682|KEEP|—|Apache Superset được triển khai nhằm cung cấp giao diện khai th… · T4|V|Giữ vai trò kết nối và trực quan hóa qua tập dữ liệu ảo. T4 là bảng khái niệm.|
|72 · 2.4.7. Apache Airflow|59 · P683–684|MISSING|P1|Trong hệ thống, Apache Airflow đóng vai trò là công cụ điều phố…|O|Sau P684, nêu giới hạn điều phối tự động do lệch tên DAG. Giữ mô tả nhiệm vụ scheduler và giám sát.|
|73 · 2.4.8. Hive Metastore|59 · P685–694|KEEP|—|Trong hệ thống Data Lakehouse của đề tài, Hive Metastore đóng v…|A|Giữ vai trò tra cứu metadata thay vì lưu tệp phân tích.|
|74 · 2.4.9. PostgreSQL|60 · P695–701|UNVERIFIED|P0|Trong hệ thống Data Lakehouse của đề tài, PostgreSQL được sử dụ…|A|P700 gán PostgreSQL cho MLflow. Compose và cấu hình chứng minh backend cho Airflow, HMS và Superset. Cần tách giả định tracking riêng.|
|75 · 2.4.10. MLflow|61 · P702–704|UNVERIFIED|P0|MLflow là nền tảng mã nguồn mở hỗ trợ quản lý vòng đời mô hình …|A|P704 mô tả MLflow đang lưu thí nghiệm. Giữ định nghĩa P703, xác định trạng thái dự kiến trừ khi có tracking URI đã ẩn bí mật và bằng chứng run.|
|76 · 2.4.11. Docker|61 · P705–707|KEEP|—|Trong hệ thống, với Docker các công cụ như Airflow, Spark, MinI…|A|Giữ mô tả đóng gói bằng Docker Compose.|
|77 · 2.5. THIẾT KẾ MÔ HÌNH DỮ LIỆU Ở CÁC LỚP|61 · P708|KEEP|—|Mốc bố cục|G|Giữ trình tự ba lớp và mô hình chiều.|
|78 · 2.5.1. Cấu trúc lưu trữ lớp Bronze|61 · P709–758|INCORRECT|P0|Trong hệ thống, dữ liệu đầu vào được lưu trữ nguyên bản (as-is)… · T5–6|B|P712–758, T5–6 nhầm đường dẫn nguồn với lưu vật lý. manifest.json không phải thư mục. Đối chiếu Parquet, metadata và bảng Delta theo miền.|
|79 · 2.5.2. Cấu trúc dữ liệu lớp Silver|63 · P759–761|KEEP|—|Định dạng lưu trữ ở MinIO: Delta|D|Giữ mô hình theo thực thể. Số bảng logic khớp 6 + 4 + 3.|
|80 · 2.5.2.1. Mô hình dữ liệu tuyển sinh đại học|63 · P762–937|UPDATE|P1|Mã định danh bản ghi tuyển sinh · T7–12|U|T7–12 đối chiếu học phí và nhóm dùng chung với chuẩn hóa. Cần nêu phạm vi ngoại lệ QSB và sự khác nhau giữa năm tuyển sinh, ngày công bố.|
|81 · 2.5.2.2. Mô hình dữ liệu tuyển dụng|66 · P938–1092|INCORRECT|P0|Mã định danh duy nhất của tin tuyển dụng sau chuẩn hóa. · T13–16|J|T13–16 ghi primary_location và ba trường điều kiện kỹ năng không có trong snapshot. Sửa theo danh sách chênh cột chi tiết, giữ các trường nhận diện.|
|82 · 2.5.2.3. Mô hình dữ liệu kinh tế – lao động|70 · P1093–1255|KEEP|—|a. Bảng economic_statistics · T17–19|E|T17–19 tách economic, enterprise và labour. Giữ giá trị, đơn vị, trạng thái và nguồn của phép biến đổi rộng sang dài.|
|83 · 2.5.3. Mô hình dữ liệu lớp Gold|73 · P1256–1263|MISSING|P1|Lớp Gold là lớp dữ liệu cuối cùng trong kiến trúc Medallion, đư…|G|P1263 thiếu bridge_job_location. Bổ sung quan hệ logic với tin và địa phương tại chú giải ERD. Kiểm tra mũi tên giữa các khóa trong bảng chi tiết.|
|84 · 2.3.3.1. Thiết kế các bảng Dimension|74 · P1264–1559|UPDATE|P1|Các bảng Dimension tại lớp Gold lưu trữ thông tin mô tả về các … · T20–29|G|T20 thiếu iso_year. Ghi chú khóa phiên bản và dòng không xác định trong diễn giải chiều. P1264 mang số 2.3.3.1 dưới 2.5.3, chỉ ghi nhận.|
|85 · 2.5.3.2. Thiết kế các bảng Fact|79 · P1560–1821|MISSING|P1|Các bảng Fact lưu trữ dữ liệu nghiệp vụ, các giá trị đo lường v… · T30–33|G|T30–33 khớp tên và kiểu. Thiếu ví dụ sai số khi nối nhiều địa điểm với nhiều kỹ năng, cần chỉ rõ mức chi tiết và vai trò các khóa ngày.|
|86 · CHƯƠNG 3: XÂY DỰNG PIPELINE XỬ LÝ DỮ LIỆU VÀ ĐÁNH GIÁ MÔ HÌNH|86 · P1822|KEEP|—|Mốc bố cục|O|Giữ vị trí trình bày triển khai theo tầng. Đánh giá ML là ứng dụng của dữ liệu đã chuẩn hóa.|
|87 · 3.1. TRIỂN KHAI THU THẬP VÀ LƯU TRỮ DỮ LIỆU Ở TẦNG BRONZE|86 · P1823–1858|UPDATE|P1|Trong kiến trúc Data Lakehouse của đề tài, tầng Bronze đóng vai… · T34–35|B|P1846 khớp tên task, T35 cần tách phát hiện tệp Jobs khỏi crawl. Chỉ ra metadata và thời điểm commit.|
|88 · 3.1.1. Dữ liệu tuyển sinh đại học|88 · P1859–1897|KEEP|—|Dữ liệu tuyển sinh đại học được thu thập nhằm phản ánh quy mô t… · T36–37|U|T36–37 giữ hai loại tệp, 7.081 dòng tuyển sinh và 168 dòng lịch. Không dùng tổng 7.249 làm số chương trình.|
|89 · 3.1.2. Dữ liệu tuyển dụng|90 · P1898–2001|INCORRECT|P0|Dữ liệu tuyển dụng được thu thập nhằm phản ánh nhu cầu nhân lực… · T38–42|B|T40–42 gắn load_job_posting.py cùng JSON/JSONL với task hiện hành. P2001 ghi 11.461 thiếu phiên bản. Xác định lần chạy cũ, không lấy số Gold điền số Bronze.|
|90 · 3.1.3. Dữ liệu kinh tế – lao động|95 · P2002–2069|KEEP|—|Dữ liệu kinh tế - lao động được thu thập nhằm cung cấp thông ti… · T43–46|E|T43–46 giữ 18 nguồn tệp và 805 dòng rộng. Đây là số đã có đối chứng trước, không phải số dòng fact.|
|91 · 3.2. HUẤN LUYỆN VÀ ĐÁNH GIÁ MÔ HÌNH TRÍCH XUẤT KỸ NĂNG|98 · P2070|KEEP|—|Mốc bố cục|N|Giữ quy trình gán nhãn, tinh chỉnh và tích hợp. Phần số đo thiếu nằm tại kết quả thực nghiệm.|
|92 · 3.2.1. Quy trình chuẩn bị và gán nhãn lại tập dữ liệu|98 · P2071–2074|KEEP|—|Dữ liệu tuyển dụng được thu thập từ các nền tảng tuyển dụng trự…|N|Giữ kiểm duyệt thủ công và điều kiện nhận văn bản.|
|93 · 3.2.1.1. Lý do lựa pháp gán nhãn đa loại thực thể (Multi-type NER)|99 · P2075–2089|FORMAT|P2|Trong thực tế, một bản tin tuyển dụng thường chứa đồng thời nhi… · T47|N|P2075 có cụm “Lý do lựa pháp”. Ghi nhận lỗi đánh máy, giữ nguyên nhãn và ví dụ hai loại thực thể.|
|94 · 3.2.1.2. Quy tắc gán nhãn|100 · P2090–2183|KEEP|—|Để đảm bảo tính nhất quán của tập dữ liệu huấn luyện, nhóm xây … · T48–52|N|T48–52 giữ phân biệt ranh giới thực thể, loại kỹ năng và năm nhãn BIO.|
|95 · 3.2.1.3. Quy trình gán nhãn dữ liệu|103 · P2184–2268|KEEP|—|Quy trình chuẩn bị và gán nhãn dữ liệu được xây dựng theo hướng… · T53–55|N|Giữ chuỗi đề xuất, duyệt và approved. Hình P2265 cần hoàn tất số hình cùng các hình Chương 3.|
|96 · 3.2.2. Fine-tune mô hình XLM-Roberta Large|107 · P2269–2270|KEEP|—|Sau khi hoàn thành quá trình chuẩn bị và gán nhãn dữ liệu, nhóm…|N|Có mô hình cục bộ và manifest. Cách gọi XLM-RoBERTa Large nên thống nhất khi nhắc trong văn bản.|
|97 · 3.2.2.1. Thống kê tập dữ liệu|108 · P2271–2302|UNVERIFIED|P1|Các thông tin thống kê tổng quan về tập dữ liệu được trình bày … · T56|N|T56 xác nhận được 500 train, 84 validation. Chưa có tập duyệt tương ứng để xác minh độc lập 791 văn bản, 8.942 thực thể và 66 test.|
|98 · 3.2.2.2. Chiến lược phân chia tập dữ liệu|109 · P2303–2336|UPDATE|P1|Để đánh giá khả năng tổng quát hóa của mô hình và hạn chế hiện … · T57–58|N|T57–58 phân biệt tỷ lệ đích theo hàm băm với số mẫu thật. 500 là kích thước vòng đầu, chưa chứng minh đã chạy các vòng lớn hơn.|
|99 · 3.2.2.3. Kiến trúc mô hình XLM-RoBERTa Large và thiết lập Tokenizer|110 · P2337–2404|KEEP|—|XLM-RoBERTa (Cross-lingual Language Model – RoBERTa) là mô hình… · T59–60|N|T59–60 phù hợp bộ mã hóa và cách chia cửa sổ 512, chồng 64. Giữ phần ánh xạ offset.|
|100 · 3.2.2.4. Hàm mất mát|113 · P2405–2417|KEEP|—|Trong bài toán nhận diện thực thể kỹ năng, mô hình XLM-RoBERTa …|N|Giữ Softmax và entropy chéo cho token được gán nhãn. Không dùng sigmoid đa nhãn cho nhánh này.|
|101 · 3.2.2.5. Siêu tham số huấn luyện|114 · P2418–2477|KEEP|—|Quá trình tinh chỉnh mô hình được triển khai bằng thư viện PyTo… · T61|N|T61 phù hợp các mặc định mã huấn luyện. Không suy từ FP16 có điều kiện rằng máy đã dùng GPU.|
|102 · 3.2.3. Kết quả thực nghiệm và đánh giá mô hình|116 · P2478|MISSING|P1|Mốc bố cục|N|Giữ phân biệt đánh giá từng loại, cần liên kết checkpoint với kết quả cụ thể tại phần sau.|
|103 · 3.2.3.1. Phương pháp và các chỉ số đánh giá|116 · P2479–2516|KEEP|—|Đối với bài toán nhận diện thực thể có tên (NER), việc sử dụng … · T62|N|T62 và công thức P2503–2515 đúng theo TP, FP, FN. Giữ phân biệt đánh giá chuỗi token và exact span.|
|104 · 3.2.3.2. Kết quả thực nghiệm|118 · P2517–2530|MISSING|P1|Mô hình XLM-RoBERTa Large được tinh chỉnh trên tập dữ liệu tuyể…|N|P2523–2530 mô tả đánh giá nhưng thiếu số. Đưa kết quả validation đã lưu ngay sau P2525. Chưa xác nhận test riêng.|
|105 · 3.2.4. Tích hợp mô hình vào pipeline xử lý dữ liệu tuyển dụng|120 · P2531–2616|INCORRECT|P0|Sau quá trình huấn luyện và đánh giá, mô hình XLM-RoBERTa Large… · T63–65|J|P2579–2605, T65 và P2599 gán SkillMatcher, margin và tích hai điểm cho đường chạy hiện tại. Mã đang giữ riêng hai điểm và gom trong cùng loại.|
|106 · 3.3. TRIỂN KHAI TẦNG XỬ LÝ DỮ LIỆU|125 · P2617|KEEP|—|Mốc bố cục|O|Giữ phân biệt làm sạch, tích hợp và cơ chế cập nhật.|
|107 · 3.3.1. Triển khai làm sạch và chuẩn hóa dữ liệu tại lớp Silver bằng Apache Spark|125 · P2618–2622|KEEP|—|DAG 02_silver_transformation chịu trách nhiệm điều phối quá trì…|D|Hình P2621 đúng sáu task nối tiếp. Không suy thành mọi bước NER đều là phép biến đổi Spark phân tán.|
|108 · 3.3.1.1. Cơ chế xử lý dữ liệu tuyển sinh đại học|125 · P2623–2638|UPDATE|P1|Dữ liệu tuyển sinh đại học tại lớp Bronze được lưu trữ trong ha…|U|P2627 mô tả tổng quát. Nêu hai nhóm 13 và 12 dòng tại QSB và quy tắc đóng góp tại Gold. Giữ phân biệt miễn phí với thiếu dữ liệu.|
|109 · 3.3.1.2. Cơ chế xử lý dữ liệu tuyển dụng|127 · P2639–2641|MISSING|P1|Dữ liệu tuyển dụng tại tầng Bronze được tiếp nhận từ hai nền tả…|J|P2640–2641 chỉ nêu sự khác biệt nguồn, thiếu quy tắc tách lương, ngày lỗi, công ty, trùng nghiệp vụ và số dòng đối soát. Đặt sau P2641.|
|110 · 3.3.1.3. Cơ chế xử lý dữ liệu kinh tế - lao động|127 · P2642–2673|KEEP|—|Dữ liệu kinh tế – lao động tại tầng Bronze được tiếp nhận từ 18…|E|P2647–2670 minh họa đúng phép chuyển 805 dòng thành 8.976 quan sát. Giữ ví dụ Hà Nội, giải thích chỉ báo và đơn vị.|
|111 · 3.3.2. Triển khai tích hợp và mô hình hóa dữ liệu tại lớp Gold bằng Apache Spark|132 · P2674–2685|UPDATE|P1|Sau khi dữ liệu được làm sạch và chuẩn hóa tại lớp Silver, hệ t…|O|P2681 cần đối chiếu lại số nút với 7 task của DAG 03. P2682–2685 bổ sung điều kiện kiểm khóa và đăng ký Trino sau kiểm tra.|
|112 · 3.3.3. Triển khai cơ chế xử lý dữ liệu gia tăng|133 · P2686–2711|KEEP|—|Trong hệ thống Data Lakehouse, dữ liệu tuyển dụng được thu thập…|B|P2688–2710 đúng giới hạn phát hiện tệp mới, snapshot và xét lại trạng thái. Không suy chỉ đọc dòng mới trong mọi bước.|
|113 · 3.4. HUẤN LUYỆN VÀ ĐÁNH GIÁ MÔ HÌNH HỌC MÁY|136 · P2712–2715|UPDATE|P1|Sau khi dữ liệu tuyển dụng, tuyển sinh và kinh tế - lao động đư…|M|P2713–2715 cần tách phạm vi toàn kho khỏi tập năm 2025 chỉ có Timviec365. Nêu vai trò gap, potential và forecast ở mức ứng dụng.|
|114 · 3.4.1. Chuẩn bị dữ liệu và xây dựng đặc trưng|136 · P2716–2721|INCORRECT|P0|Ở miền tuyển dụng, bảng fact_job_posting lưu thông tin của từng…|M|P2719 dùng 323/344 của mẫu tái lập. Khi nói triển khai hiện tại dùng 785/957, giữ số cũ chỉ khi ghi rõ mã lần chạy và tệp mẫu.|
|115 · 3.4.2. Huấn luyện mô hình dự báo nhu cầu tuyển dụng|138 · P2722–2729|INCORRECT|P0|Dự án huấn luyện và so sánh các phương pháp riêng cho từng khoả…|F|P2725–2728 thiếu ngưỡng số tháng, điều kiện chọn phương pháp và dữ liệu khả dụng. Đường dự báo biến thiên trên hình không khớp lần chạy mới nhất.|
|116 · 3.4.3. Phân cụm nhóm ngành theo đặc điểm thị trường lao động|139 · P2730–2739|INCORRECT|P0|Hai ngành có số tin gần nhau vẫn có thể khác nhau về chỉ tiêu t…|C|P2733–2739 và Hình 3.4-2 dùng 101/167, sáu ngành, ba cụm. Lần chạy hiện tại có 269/442 ở ENG và bốn nhóm chia hai cụm.|
|117 · 3.4.4. Đánh giá và phân tích kết quả mô hình|141 · P2740–2746|INCORRECT|P0|Với dự báo, số tin thực tế của tháng đích là căn cứ để đo sai s…|F|P2741–2746 dùng sai phạm vi đánh giá hiện hành. Thay đối chiếu MAE, RMSE, silhouette theo run. P2743 dẫn cột nhưng thiếu hình tương ứng.|
|118 · CHƯƠNG 4: TRIỂN KHAI HỆ THỐNG VÀ KẾT QUẢ PHÂN TÍCH|142 · P2747|KEEP|—|Mốc bố cục|V|Giữ mạch môi trường, kết quả triển khai rồi phân tích.|
|119 · 4.1. TRIỂN KHAI HỆ THỐNG DATA LAKEHOUSE|142 · P2748|MISSING|P1|Mốc bố cục|O|Cần bổ sung bằng chứng điều phối trong phần triển khai, nêu trạng thái DAG tổng bên cạnh DAG riêng.|
|120 · 4.1.1. Môi trường phát triển và triển khai|142 · P2749–2753|FORMAT|P1|Hệ thống Data Lakehouse được xây dựng và triển khai trên môi tr…|A|P2753 có chú thích Hình 4.1 nhưng không có đối tượng hình. Giữ mô tả Docker, bổ sung ảnh trạng thái thực đã che thông tin nhạy cảm.|
|121 · 4.1.2. Triển khai các thành phần trong hệ thống Data Lakehouse|143 · P2754–2768|FORMAT|P1|Hạ tầng Data Lakehouse được triển khai với các thành phần chính…|D|Hình 4.2–4.4 chỉ có chú thích P2759,2762,2765. P2757 phân biệt lại Parquet và Delta trên MinIO. Giữ mô tả Trino và BI.|
|122 · 4.2. XÂY DỰNG HỆ THỐNG TRỰC QUAN HÓA PHÂN TÍCH NGUỒN NHÂN LỰC VÀ THỊ TRƯỜNG LAO ĐỘNG.|144 · P2769–2849|KEEP|—|Sau khi dữ liệu được xử lý, chuẩn hóa và tổng hợp tại tầng Gold…|V|Giữ nguyên phần người dùng đã hoàn thiện, gồm hình 4.14 mang số 17. Đối chiếu theo tên và bộ lọc thay vì áp số của ZIP.|
|123 · PHẦN KẾT LUẬN|158 · P2850–2854|UPDATE|P1|Đề tài “Xây dựng Data Lakehouse phục vụ phân tích nguồn nhân lự…|V|P2851–2854 phản ánh đúng hướng triển khai, cần dùng nhất quán tên đề tài trên bìa và giới hạn kết quả theo mẫu. Đối chiếu trực tiếp năm mục tiêu.|
|124 · KẾT QUẢ ĐẠT ĐƯỢC|159 · P2855–2867|INCORRECT|P0|Trong quá trình nghiên cứu và thực hiện đề tài “Xây dựng Data L…|Q|P2861,2863,2865,2866 còn số kỹ năng cũ, thiếu bridge, ghi bốn nhóm và MLflow. Xử lý riêng từng câu theo bảng nghiệm thu. Giữ nhận xét về mô hình chiều.|
|125 · HẠN CHẾ|161 · P2868–2878|UPDATE|P1|Mặc dù đã đạt được các mục tiêu chính đề ra, hệ thống vẫn còn m…|J|P2873 thiên về từ điển. Nêu giới hạn NER, SBERT, nhãn gần nghĩa và nguồn lịch sử. Giữ hạn chế phạm vi, thời gian, cục bộ và khác biệt chỉ tiêu.|
|126 · HƯỚNG PHÁT TRIỂN|162 · P2879–2884|KEEP|—|Trong thời gian tới, hệ thống có thể được tiếp tục phát triển t…|Q|P2881–2882 phù hợp nhu cầu tăng lịch sử và kiểm định độc lập. Giữ ở thì dự kiến.|
|127 · TÀI LIỆU THAM KHẢO|164 · P2885–2945|MISSING|P1|[1] M. Armbrust, A. Ghodsi, R. Xin, and M. Zaharia, “Lakehouse:…|R|Danh mục 55 nguồn thiếu liên kết với lời văn, nhất là NLP. Rà lại các chỉ dẫn cụ thể ở bảng tài liệu, không tự loại nguồn vắng trích dẫn.|

### Chỉ dẫn mã bằng chứng

- **W** — Word P1–2945, styles.xml, trang kết xuất và bảng hình bên dưới.
- **R** — [1],[2], P2886–2944 và kiểm toán trích dẫn bên dưới.
- **A** — docker-compose.yml:5,43–247, docker/airflow/Dockerfile:22, configs/trino/catalog/delta.properties:1–3, docker/superset/superset_config.py:6–8.
- **S** — T34–46, data/education, data/economy, Q jobs, educ, eco, cov.
- **G** — Q schema, counts, multi, ag và bảng khóa bên dưới.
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

## Kiến trúc và đường chạy cần trình bày đúng

**P303, P305, P595, P610, P700, P704, P2866.** Danh sách container đang chạy có bảy dịch vụ. Gồm PostgreSQL 16.8-bookworm, MinIO gắn thẻ latest (không xác định được bản cố định từ thẻ), Hive Metastore 3.1.3, Trino 476, Superset 4.1.2 và scheduler cùng webserver dùng ảnh Airflow 2.10.5 – Spark 3.5.5. Đây là phiên bản theo thẻ ảnh. Dockerfile Airflow và download_jars.py:18–19 chỉ định Delta 3.3.0. LocalExecutor trong Compose, mặc định Spark local[2] trong jobs/common/settings.py:114,172. Chưa đọc cấu hình hiệu lực từng phiên Spark. Không có căn cứ báo cáo mức tăng tốc, số nút cụm hay khả năng chịu lỗi.

**Mũi tên P595.** Giữ luồng đọc Superset → Trino → catalog delta. Trino tra Hive Metastore qua Thrift và đọc dữ liệu đối tượng bằng giao tiếp S3. MinIO giữ tệp dữ liệu cùng nhật ký Delta. PostgreSQL là backend metadata, có cơ sở dữ liệu ứng dụng riêng cho Airflow, Superset và metastore. Không vẽ đường dữ liệu nghiệp vụ đi qua PostgreSQL. Với DAG chạy Bash, thể hiện Airflow ra lệnh chạy Python/Spark và nhận trạng thái. Các script mới là nơi xử lý. Vai trò ML có bằng chứng là đọc Gold qua Trino, ghi kết quả và dấu hoàn tất, Superset dùng một kết quả gap. Không thấy tích hợp MLflow trong jobs, dags, docker-compose.yml hay container chạy. Nếu dùng máy chủ ngoài cần cung cấp mã chạy hoặc xuất tracking ẩn thông tin kết nối. Không coi thư mục CSV, models.joblib là bằng chứng dùng MLflow.

**Giới hạn đảm bảo.** Tại P371,409,650–652 phân biệt ACID từng bảng Delta với tính nhất quán cả đợt. jobs/bronze/load_economic_labour.py:123 đọc versionAsOf, là ví dụ truy lại phiên bản. Dòng 158 trong tệp này và jobs/silver/clean_admissions.py:483 có overwriteSchema khi ghi lại. Không suy thành mọi thay đổi schema đều tương thích tự động. build_economy_gold.py:171–207 kiểm khóa, so kiểu trước khi ghi. Chưa chứng minh khôi phục xuyên bảng, kiểm thử xung đột, đích thời gian phản hồi hay so sánh với kho truyền thống. Có thể giữ phân biệt Data Lake lưu tệp đa dạng, Data Warehouse tổ chức dữ liệu phân tích và Lakehouse thêm quản lý bảng trên kho đối tượng. Tránh giả định mọi kho dữ liệu đều chậm. Căn cứ lý thuyết ở [bài CIDR](https://www.cidrdb.org/cidr2021/papers/cidr2021_paper17.pdf), [bài Delta Lake](https://www.vldb.org/pvldb/vol13/p3411-armbrust.pdf) và [tài liệu đọc, ghi bảng](https://docs.delta.io/delta-batch/).

|DAG trong dags/ cùng tên .py|Bằng chứng và điểm đối chiếu|
|---|---|
|00_master_pipeline:13–44,64–210|02:00 hằng ngày theo Asia/Ho_Chi_Minh, retry mặc định 1. **P0 nếu tuyên bố chạy tự động trọn chuỗi**. Sáu trigger chỉ đến 01_job_market_ingestion, 02_education_ingestion, 03_labor_statistics_ingestion, 04_silver_transformation, 05_gold_analytics, 06_data_quality. Không có định nghĩa cùng ID trong bộ DAG 01–05 hiện có. Không kết luận DAG đã lỗi trên máy nếu chưa có lịch sử run hoặc DAG nạp ngoài.|
|01_bronze_ingestion:14–81|Không lịch riêng, retry 2. load_job_postings gọi sync_job_tracker.py. Sau đó hai tác vụ tuyển sinh, ngày công bố chạy song song, rồi load_economic_labour. Crawler chạy riêng.|
|02_silver_transformation:14–92|Không lịch riêng, retry 2. build_job_silver → check_job_silver → build_education_silver → check_education_silver → build_economic_silver → check_economic_silver. Giữ hình P2621.|
|03_gold_analytics:19–105|Không lịch riêng, retry 2. build_shared_dimensions → build_fact_job_posting → build_education_gold → check_education_gold → build_economy_gold → check_economy_gold → register_trino. Tác vụ Jobs dùng run_jobs_gold_checked.py:14–30 gọi build_jobs_gold, build_fact_job_skill, build_job_bridges và check_job_skill_gold, kiểm lại snapshot trước khi xác nhận. P2681 còn tách build_job_skill, build_job_bridge và check_jobs_gold thành ba nút ngoài.|
|04_publish_analytics:78–102|Không lịch riêng, retry 2 mặc định, sensor chờ không retry, timeout 6 giờ. Chuỗi chuẩn bị pool, lập kế hoạch, đợi nguồn, stage, kiểm view, kích hoạt. Không đồng nhất xuất view với việc mọi dataset V7.1 đều dùng view này.|
|05_machine_learning:11–29|Không lịch riêng, retry 0, giới hạn 2 giờ, tối đa một tác vụ hoạt động. extract_inputs dẫn đến ba nhánh train_gap, train_forecast, train_potential. Cấu trúc phân nhánh không bảo đảm chạy đồng thời. Phần đồng bộ Superset trong chú thích không phải tác vụ đang chạy.|

P2688–2710 nên giữ cách giải thích cơ chế kiểm lại tệp. jobs/common/job_parquet.py:168–229 lưu file_tracker.parquet, phát hiện, đọc, complete hoặc fail. jobs/silver/incremental_jobs.py:17–42 khóa phiên, xử lý phần chờ, cập nhật khi hoàn tất hoặc báo lỗi. Snapshot và nhật ký có ích khi điều tra chạy lại. Retry không tự chứng minh xử lý đúng một lần. Ghi đè, MERGE và kiểm con trỏ là các cơ chế khác nhau. Chưa thử phát lại cùng lô, gián đoạn giữa hai lần ghi hay xác nhận lịch chạy ổn định.

## Đối soát nguồn, Bronze và Silver

|Miền|Nguồn, mức chi tiết và đường đi|Bằng chứng, khác biệt và giới hạn|
|---|---|---|
|Education|T34,36–37, data/education/admission_2019.csv … admission_2026.csv và admission_dates.csv. Tài liệu tuyển sinh từng trường → CSV → jobs/bronze/load_admissions.py:185,266–276,319–329 ghi hai bảng Delta trên MinIO. Trường, mã ngành, chương trình, năm, chỉ tiêu và học phí ở mức dòng tuyển sinh. Ngày công bố là dữ liệu riêng.|7.081 dòng và 168 dòng ngày, cộng thành 7.249 dòng đầu vào của hai loại. Không dùng 7.249 làm chỉ tiêu. 21 trường mỗi năm. P564 cần chỉ dẫn URL thông báo, năm và ngày trích xuất cho từng trường, không lấy cổng của một trường [55] đại diện tất cả. Không xác nhận lịch tự động hằng năm.|
|Jobs|[CareerViet](https://careerviet.vn/vi/) và [Timviec365](https://timviec365.vn/) theo T38. jobs/crawlers/careerviet-crawl.py, timviec365-crawl.py, bronze_sink.py và jobs/common/job_parquet.py:100–168. Layout hiện tại job_posting/&lt;source&gt;/part-00000000.parquet, hỗ trợ đọc bố cục raw có run_id cũ. Metadata gồm nguồn, thời điểm, ID hoặc URL và nội dung. jobs/bronze/load_job_posting.py:275–339 còn đường JSONL và manifest cũ.|T6,41–42 cần tách hiện vật JSON cũ ra khỏi đường chạy có tracker. configs/mappings/job_mapping.json là tên số ít. Không biết 11.461 thuộc lô nào, chưa đếm trực tiếp toàn bucket Bronze. Q jobs cho CareerViet 15.779 tin, ngày đăng có giá trị từ 15/09 tới 11/12/2026, thiếu 682 ngày. Timviec365 1.729 tin, 30/04/2018 tới 11/12/2026. Không suy lịch crawl liên tục từ ngày đăng.|
|Economic|T43, [PX-Web](https://pxweb.nso.gov.vn/), [trang số liệu](https://www.nso.gov.vn/so-lieu-thong-ke/), thư mục data/economy. 18 CSV, jobs/bronze/load_economic_labour.py:123–170 ghi bảng Delta. Tệp chỉ báo theo năm, địa phương hoặc phân ngành. Phân biệt kỳ thống kê năm với tần suất tải.|805 dòng rộng theo T46 và đối chứng lưu trước. P2670 và Q eco, ag khớp 8.976 quan sát Gold 2015–2025, 64 khóa địa phương gồm dòng cả nước. Không lấy trung bình tỉnh làm tỷ lệ quốc gia. Chưa có đối chiếu độc lập từng bảng công bố hoặc ngày tải.|

**Nguồn thử.** Hồ sơ dashboard_analysis_verified.md, phần truy vết, đã đối chiếu 65/936 dòng tuyển sinh 2025 trùng đa tập nguyên dòng với Git 6474ae5:data/sample/admission_2025.csv. Chưa biết chiều sao chép. Không kết luận đó là dữ liệu giả. Cần xác nhận bảng gốc và tệp thông báo khi dùng năm 2025. Không thấy nguồn examples, demo, seed hoặc SQL sinh số minh họa trong tập dataset dùng. Chưa kiểm lại từng đối tượng Bronze hay lịch sử ghi của mọi phiên bản. Tách bảng thống kê đã làm sạch, số tổng hợp, đầu ra mô hình và dữ liệu thử khi trình bày. Hai đợt thu hồi tin 2025 vào 02/11 và 11/12/2026 có 1 và 956 tin theo đối chứng cột crawled_at trước đó.

**Jobs tại P2640–2641.** jobs/silver/clean_jobs.py:117–284 xác định tin theo nguồn với ID hoặc URL, chuẩn hóa tên công ty trong nguồn, ngày lỗi có cờ. Lương MISSING, NEGOTIABLE và UNPARSED khác nhau. Giữ cận, tiền tệ, giá trị giữa khi tính được, không thay ô thiếu bằng 0 hay tự thêm đơn vị tháng. Dòng 1015–1111 xử lý trùng nghiệp vụ trong nguồn. Có mã tuyển thì xét mã với công ty và địa bàn. Thiếu mã xét nội dung chuẩn hóa, thuộc tính và thời gian giao nhau hoặc đủ gần theo quy tắc bảy ngày. Không hợp nhất tùy tiện hai nguồn.

Tại `data/silver/jobs/snapshots/20261217T185252_ff3b2f2da249/metrics.json`, input_records bằng 0, previous_state_records và unique_observations cùng 19.596. Đây là trạng thái dùng lại, không phải đếm tệp Bronze mới. Trừ 2.166 trùng nghiệp vụ còn 17.430 tin. Bốn tệp Parquet lần lượt có 17.430 job_postings, 4.117 companies, 16.722 job_locations, 138.184 job_skills. Hồ sơ H1–H2 trước đối chiếu thêm 78 tin và 334 liên kết lịch sử từ snapshot 20261130T093350_f0a2609cc9bd. Q jobs, ner xác nhận 17.508 và 138.518 ở Gold. Cờ INDUSTRY_UNRESOLVED và OCCUPATION_UNRESOLVED mỗi loại 17.430 trong snapshot. Vì vậy không suy đã ánh xạ đầy đủ ngành và nghề Jobs từ việc có dim_industry, dim_occupation. 2.716 cờ EXPIRATION_DATE_PARSE_FAILED cần kiểm trước khi phân tích hạn tuyển.

**Silver Jobs xuất lên MinIO.** clean_jobs.py:1198–1239,1427–1432 đọc Parquet cục bộ rồi ghi Delta khi dùng chế độ --minio trong DAG 02. Con trỏ lưu phiên bản, có nhánh MERGE và đồng bộ bản ghi không còn trong nguồn. Mô tả P2757 chỉ đúng cho phần tệp. T13 cần đổi trường primary_location thành primary_location_id và đối chiếu thêm occupation_id, source_industry_labels, source_field_labels, source_requirement_items, ingestion_batch_id, source_record_index, ingested_at, data_quality_flags, unresolved_location_labels, business_hash, gold_process, gold_content_hash, gold_processed_at. T14 và T16 lẫn hậu tố “: string” trong ô tên. T15 không thấy is_required, required_level, years_required ở snapshot. Bốn cột còn thiếu là skill_name, skill_type, extracted_skill_name, similarity_score. Đối chiếu trực tiếp tám trường với tệp job_skills.parquet.

**Education và Economic.** clean_admissions.py:49–118,327–483 tách học phí, trạng thái miễn và thiếu, đơn vị, nhóm chỉ tiêu và ngày công bố MISSING, INVALID, VALID. Kiểm mã QSB và gán 150 cho đúng nhóm xác định bằng điều kiện và danh sách mã. Đây là ngoại lệ có cấu hình trong mã, chưa chứng minh tổng quát cho mọi trường. Q sharedQuota cho 13 dòng năm 2024 và 12 dòng năm 2026, mỗi năm đúng một dòng đóng góp dương và tổng nhóm 150. Năm 2025 không có nhóm chung. build_education_gold.py:231–246 dùng dòng đại diện, chỉ tiêu riêng giữ riêng. Năm 2026 có bốn đóng góp NULL. clean_economic.py:90–172 chuẩn hóa địa bàn, giá trị, đơn vị và trạng thái, chuyển các cột đo thành quan sát. Phân biệt ALL, NOT_APPLICABLE, UNKNOWN và MISSING. Giữ ví dụ P2647–2648, một dòng Hà Nội thành 11 năm. Lưu ý clean_admissions.py:49–67 có ngoại lệ đã gán thủ công, như chuỗi “3400.000 đ/năm” được đưa về 34 triệu đồng/năm. Cần căn cứ duyệt từ trường trước khi khẳng định đúng đơn vị. Cần xác minh độc lập tổng cơ cấu 99,59% năm 2025 trước khi giải thích sai khác.

## Đối chiếu Gold, Shared và kết quả ML

Q schema trả 22 quan hệ trên năm schema. Có 10 dimension, 4 fact, một bridge và 7 bảng kết quả hoặc nhật ký ML. Kiểm từng cặp tên cột – kiểu trong T20–33 với information_schema.columns. **13 bảng khớp trọn bộ, T20 thiếu iso_year integer**. Các bảng còn lại dưới đây là bằng chứng bổ sung, không yêu cầu thêm mục. Dòng / khóa là COUNT(*) và số khóa phân biệt. Với ML cột thứ hai chỉ đếm run_id, chưa phải kiểm duy nhất khóa ghép nghiệp vụ. Q counts không có NULL ở cột đầu được đo.

|Quan hệ trong delta|Bảng Word|Dòng / khóa|Mục đích, khóa và cách dùng|
|---|---|---:|---|
|shared.dim_date|T20|5845 / 5845|Lịch theo ngày, date_key số ngày dạng YYYYMMDD và dòng 0 cho chưa biết. 1900-01-01 là mốc kỹ thuật, không phải năm có tin. iso_year khác year_number ở 26 dòng. Dùng chung cả ngày đăng và hết hạn.|
|shared.dim_location|T21|65 / 65|Một khóa theo location_id chuẩn. SHA-256 theo biểu diễn có độ dài. 63 đơn vị lịch sử, COUNTRY_VN và __UNKNOWN__. Dùng tỉnh chính của tin, nơi đặt trường, địa bàn thống kê theo đúng vai trò.|
|education.dim_major|T22|282 / 282|Mỗi major_id băm thành major_key. field_group_code là căn cứ nhóm ngành, không nối trực tiếp với occupation_key.|
|education.dim_program|T23|4176 / 4176|Một program_id băm. university_key và major_key liên kết chương trình với trường, ngành. Chương trình có thể lặp qua năm.|
|education.dim_university|T24|21 / 21|Một university_id băm, location_key theo địa chỉ trường. Đếm khóa có fact, không đếm mọi dòng trường như số người tốt nghiệp.|
|jobs.dim_skill|T25|7803 / 7803|Khóa phiên bản kỹ năng, nhãn chuẩn và loại. 7.803 skill_id, 3.599 dòng is_current. Chỉ 3.717 mã có fact. Không lọc current khi cần giữ bằng chứng lịch sử.|
|economic.dim_occupation|T26|13 / 13|Một mã định danh nghề của miền thống kê. Nối với fact kinh tế theo occupation_key, không có khóa này trên fact tin.|
|economic.dim_industry|T27|25 / 25|Một ngành thống kê theo ID, nối fact kinh tế. Không mặc định company.industry_key đã được phân loại đúng chỉ vì có trường cùng tên.|
|jobs.dim_company|T28|4129 / 4129|Khóa phiên bản theo nhận diện công ty và hiệu lực. 4.124 company_id, 4.124 dòng current, 4.117 mã trên tin. Không suy 4.129 pháp nhân.|
|economic.dim_economic_indicator|T29|48 / 48|Một mã chỉ báo được băm. Dùng unit, aggregation_method và frequency. Q ind chỉ cho SUM với đại lượng cộng được, NONE với thu nhập và tỷ lệ.|
|education.fact_admission|T30|7081 / 7081|Một admission_id băm. Khóa trường, chương trình, ngành, địa bàn và ngày công bố. Dùng admission_year cho kỳ tuyển sinh. SUM phần đóng góp thay vì quota lặp.|
|jobs.fact_job_posting|T31|17508 / 17508|Một job_id, SHA-256 của mảng namespace và ID. Ngày đăng và hết hạn dùng cùng lịch, công ty và địa phương chính. MERGE bằng job_id, có trạng thái lịch sử.|
|jobs.fact_job_skill|T32|138518 / 138518|Cặp job_fact_key và skill_key. Kế thừa ngày đăng, địa phương và bối cảnh tin. Đếm cặp khác đếm tin hay số lần từ xuất hiện.|
|economic.fact_economic_statistics|T33|8976 / 8976|Tổ hợp date, location, industry, occupation, indicator. statistic_fact_key băm theo năm chiều, ngày 01/01 quy ước cho năm. Không cộng VN với tỉnh.|
|jobs.bridge_job_location|—|1078 / 1078|Cặp job_fact_key và location_key, địa điểm của tin có nhiều nơi. Cần biểu diễn thêm ở ERD, không thay khóa chính của fact.|
|ml.ml_runs|—|3 / 3|Một run, trạng thái, phiên bản ánh xạ, khoảng kỳ, loại tác vụ.|
|ml.ml_mapping_coverage|—|36 / 3|Một tháng trong run. Chỉ cộng sau khi cố định run.|
|ml.ml_forecast_metrics|—|3 / 1|Một horizon trong run dự báo, các cột validation và test riêng.|
|ml.ml_labor_demand_forecast|—|24 / 1|Nhóm × tháng gốc × horizon trong run. Tránh cộng lặp last_month_postings.|
|ml.ml_training_gap|—|8 / 1|Nhóm × năm so sánh trong run gap. Tỷ trọng tính trên hai tổng riêng.|
|ml.ml_skill_gap|—|1242 / 1|Nhóm × kỹ năng × kỳ trong run gap. Phân biệt mention và required.|
|ml.ml_career_potential|—|8 / 1|Nhóm × năm trong run potential. Nhóm thiếu điều kiện vẫn có dòng với nhãn cụm NULL.|

**Khóa, cập nhật và quan hệ.** Xem jobs/gold/build_shared_dimensions.py:87–145,248–296,393–415,646–657, jobs/common/keys.py:121–145, build_jobs_gold.py:318–443,605, build_fact_job_skill.py:145–199, build_job_bridges.py:127–150 trong jobs/gold. Có kiểm lịch sử valid_from, valid_to, is_current ở các chiều phiên bản. Không suy mọi chiều đều SCD 2 hoặc khai báo PK/FK vật lý. Shared kiểm khóa và ghép thay đổi, Jobs có Delta MERGE, Education và Economic có nhánh ghi lại bảng tại build_education_gold.py:88–111,151–275 và build_economy_gold.py:142–207. ML ghi theo run và đánh dấu hoàn tất ở jobs/machine_learning/publish.py:31 trở đi. Chưa kiểm chứng khả năng tái lập toàn bộ bảng tại một thời điểm lịch sử.

**Kiểm chứng liên kết.** Q jobs, educ, missing, eco, qc, multi không phát hiện mồ côi trên các cặp khóa đã thử. Không quy thành đúng toàn bộ nghiệp vụ. 1.792 tin thiếu primary_location_id nhưng vẫn ghép được chiều. 1.078 dòng bridge thuộc 442 tin, tối đa 10 nơi/tin, tất cả is_primary NULL và các tin này không có địa điểm chính. Không gán NULL thành false. Lấy địa bàn chính từ fact cho phân tích như mục 4.2. Khi hỏi nơi làm việc có thể xuất hiện, phải nêu quy tắc hợp nhất và đếm DISTINCT job_id theo nơi, không cộng số tỉnh để ra tổng tin. Ghép đồng thời k kỹ năng và m địa điểm của cùng tin sẽ có k × m cặp. Tổng hợp hoặc khử trùng theo câu hỏi trước khi JOIN.

**ERD.** Tại P1263 cần thể hiện rõ hai liên kết của bridge và hai vai trò ngày đăng, hết hạn. P1635 cần thể hiện cả hai đường từ fact_job_posting tới dim_date, chú thích trường hợp nhiều địa điểm, không vẽ đường suy diễn công ty → ngành đào tạo. P1263,1635,1724,1759 kiểm lại hộp lịch cho iso_year. Hình P1724 cần liên kết trực tiếp job_fact_key với fact_job_posting hoặc tham chiếu rõ tới sơ đồ cha. Giữ hai khóa ghép và chiều kỹ năng. P1759 giữ năm khóa của fact thống kê. Không nối hai bảng fact theo tên địa phương tự do.

<details><summary>Từ điển cột thực tế theo đúng thứ tự Trino, dùng đối chiếu từng ô</summary>

**shared.dim_date**  
`date_key integer`, `full_date date`, `day_number integer`, `day_name varchar`, `week_number integer`, `iso_year integer`, `month_number integer`, `month_name varchar`, `quarter_number integer`, `year_number integer`, `year_month varchar`, `year_quarter varchar`, `academic_year varchar`, `is_weekend boolean`

**shared.dim_location**  
`location_key varchar`, `location_id varchar`, `location_code varchar`, `province_name varchar`, `economic_region varchar`, `location_name_normalized varchar`, `country_code varchar`

**education.dim_major**  
`major_key varchar`, `major_id varchar`, `major_code varchar`, `major_name varchar`, `field_group_code varchar`, `field_group_name varchar`, `major_code_status varchar`

**education.dim_program**  
`program_key varchar`, `program_id varchar`, `major_key varchar`, `university_key varchar`, `admission_code varchar`, `program_name varchar`, `program_type varchar`, `education_level varchar`, `language varchar`, `duration_years double`

**education.dim_university**  
`university_key varchar`, `university_id varchar`, `university_code varchar`, `university_name varchar`, `university_type varchar`, `location_key varchar`

**jobs.dim_skill**  
`skill_key varchar`, `skill_id varchar`, `canonical_name varchar`, `normalized_name varchar`, `skill_type varchar`, `skill_category varchar`, `cluster_id varchar`, `validation_status varchar`, `valid_from date`, `valid_to date`, `is_current boolean`, `effective_date_basis varchar`

**economic.dim_occupation**  
`occupation_key varchar`, `occupation_id varchar`, `occupation_code varchar`, `occupation_name varchar`

**economic.dim_industry**  
`industry_key varchar`, `industry_id varchar`, `industry_code varchar`, `industry_name varchar`

**jobs.dim_company**  
`company_key varchar`, `company_id varchar`, `company_name varchar`, `normalized_name varchar`, `industry_key varchar`, `location_key varchar`, `valid_from date`, `valid_to date`, `is_current boolean`, `effective_date_basis varchar`

**economic.dim_economic_indicator**  
`indicator_key varchar`, `indicator_code varchar`, `indicator_name varchar`, `indicator_group varchar`, `indicator_type varchar`, `unit varchar`, `aggregation_method varchar`, `frequency varchar`

**education.fact_admission**  
`admission_fact_key varchar`, `admission_id varchar`, `date_key integer`, `university_key varchar`, `major_key varchar`, `location_key varchar`, `program_key varchar`, `admission_year integer`, `admission_code varchar`, `quota bigint`, `quota_status varchar`, `quota_group_id varchar`, `quota_total_contribution bigint`, `tuition_min double`, `tuition_max double`, `tuition_unit varchar`, `tuition_status varchar`, `tuition_is_free boolean`, `tuition_avg double`, `loaded_at timestamp(3) with time zone`

**jobs.fact_job_posting**  
`job_fact_key varchar`, `job_id varchar`, `posted_date_key integer`, `expiration_date_key integer`, `location_key varchar`, `company_key varchar`, `source_name varchar`, `job_title varchar`, `education_level varchar`, `salary_min_vnd decimal(20,2)`, `salary_max_vnd decimal(20,2)`, `salary_midpoint_vnd decimal(20,2)`, `experience_min_years decimal(8,2)`, `experience_max_years decimal(8,2)`, `has_salary boolean`, `reference_date date`, `skill_count_as_of date`, `dimension_date_policy varchar`, `activity_status varchar`, `seen_in_silver boolean`, `record_status varchar`, `posted_date date`, `expiration_date date`, `company_id varchar`, `primary_location_id varchar`, `source_url varchar`, `loaded_at timestamp(3) with time zone`

**jobs.fact_job_skill**  
`job_fact_key varchar`, `skill_key varchar`, `date_key integer`, `location_key varchar`, `job_id varchar`, `skill_id varchar`, `reference_date date`, `skill_source_as_of date`, `loaded_at timestamp(3) with time zone`

**economic.fact_economic_statistics**  
`statistic_fact_key varchar`, `date_key integer`, `location_key varchar`, `industry_key varchar`, `occupation_key varchar`, `indicator_key varchar`, `indicator_value decimal(24,6)`, `previous_year_value decimal(24,6)`, `growth_rate double`, `absolute_change decimal(25,6)`, `value_status varchar`, `notes varchar`, `source_statistic_id varchar`, `loaded_at timestamp(3) with time zone`

**jobs.bridge_job_location**  
`job_fact_key varchar`, `location_key varchar`, `job_id varchar`, `location_id varchar`, `is_primary boolean`, `reference_date date`, `location_source_as_of date`, `loaded_at timestamp(3) with time zone`

**ml.ml_runs**  
`run_id varchar`, `mapping_version varchar`, `created_at varchar`, `model_selection varchar`, `status varchar`, `reason varchar`, `first_month varchar`, `last_month varchar`, `economy_feature_count double`

**ml.ml_mapping_coverage**  
`month varchar`, `total_jobs double`, `mapped_jobs double`, `mapping_coverage double`, `source_count double`, `sources varchar`, `crawl_coverage_verified boolean`, `run_id varchar`, `mapping_version varchar`, `created_at varchar`

**ml.ml_forecast_metrics**  
`horizon bigint`, `train_rows bigint`, `train_origin_months bigint`, `test_rows bigint`, `test_start varchar`, `test_origins bigint`, `validation_start varchar`, `validation_end varchar`, `validation_origins bigint`, `validation_rows bigint`, `rf_mae double`, `rf_rmse double`, `naive_mae double`, `moving_average_mae double`, `validation_rf_mae double`, `validation_naive_mae double`, `validation_moving_average_mae double`, `selected_model varchar`, `selected_validation_mae double`, `selected_test_mae double`, `selected_test_rmse double`, `features varchar`, `analysis_mode varchar`, `limitation varchar`, `run_id varchar`, `mapping_version varchar`, `created_at varchar`

**ml.ml_labor_demand_forecast**  
`group_code varchar`, `origin_month varchar`, `forecast_month varchar`, `horizon bigint`, `forecast_postings double`, `last_month_postings double`, `growth_pct double`, `selected_model varchar`, `validation_mae double`, `selected_test_mae double`, `selected_test_rmse double`, `lagged_quota double`, `lagged_quota_year bigint`, `group_name varchar`, `spearman_forecast_lagged_quota double`, `analysis_mode varchar`, `limitation varchar`, `run_id varchar`, `mapping_version varchar`, `created_at varchar`

**ml.ml_training_gap**  
`group_code varchar`, `posting_count double`, `year double`, `group_name varchar`, `quota double`, `quota_rows double`, `admission_rows double`, `school_count double`, `tuition double`, `tuition_rows double`, `quota_coverage double`, `tuition_coverage double`, `salary_vnd double`, `salary_count double`, `salary_coverage double`, `demand_share double`, `training_share double`, `gap_pp double`, `gap_label varchar`, `spearman_quota_postings double`, `comparison_year bigint`, `observed_posting_evidence boolean`, `analysis_mode varchar`, `limitation varchar`, `text_similarity double`, `similarity_basis varchar`, `run_id varchar`, `mapping_version varchar`, `created_at varchar`

**ml.ml_skill_gap**  
`group_code varchar`, `comparison_year bigint`, `skill_id varchar`, `skill_name varchar`, `mentioned_postings bigint`, `mentioned_posting_share double`, `requirement_known_postings bigint`, `requirement_unknown_postings bigint`, `required_postings bigint`, `required_posting_share double`, `curriculum_evidence varchar`, `requirement_status_coverage double`, `required_share_is_lower_bound boolean`, `analysis_mode varchar`, `limitation varchar`, `run_id varchar`, `mapping_version varchar`, `created_at varchar`

**ml.ml_career_potential**  
`group_code varchar`, `posting_count double`, `year double`, `group_name varchar`, `quota double`, `quota_rows double`, `admission_rows double`, `school_count double`, `tuition double`, `tuition_rows double`, `quota_coverage double`, `tuition_coverage double`, `salary_vnd double`, `salary_count double`, `salary_coverage double`, `demand_share double`, `training_share double`, `gap_pp double`, `previous_postings double`, `growth_pct double`, `cluster_id bigint`, `potential_group varchar`, `potential_score double`, `cluster_mean_score double`, `potential_rank double`, `analysis_mode varchar`, `limitation varchar`, `comparison_year bigint`, `silhouette double`, `n_clusters bigint`, `eligible_group_count bigint`, `features_used varchar`, `run_id varchar`, `mapping_version varchar`, `created_at varchar`

</details>

## Kỹ năng và thực nghiệm hỗ trợ

**NER.** jobs/nlp/annotation.py:66–108,199–205,429–477 và review_web.py:26–56 tách đề xuất với phê duyệt. Phân tập qua số dư băm với ngưỡng 10 và 20, không bảo đảm tỷ lệ thực đúng 80/10/10. T51 kiểm được Python ở [11,17) và SQL ở [21,24) trong ví dụ. T64 là minh họa, chưa có căn cứ coi 0,985 và 0,942 là điểm đánh giá mô hình. jobs/nlp/train_ner.py:47–159 dùng tokenizer cửa sổ 512, stride 64, chọn checkpoint theo F1 đánh giá trong huấn luyện. Đánh giá exact span riêng và kiểm thử bằng tùy chọn test độc lập. Không xem F1 theo token hoặc cửa sổ là điểm exact span của văn bản.

|Bằng chứng lưu tại data/nlp/models_ai_trial/round_000500/training_manifest.json|TP / FP / FN|Precision|Recall|F1|
|---|---|---:|---:|---:|
|Validation exact span, 84 văn bản, 825 thực thể|664 / 448 / 161|59,71%|80,48%|68,56%|
|HARD_SKILL|462 / 376 / 129|55,13%|78,17%|64,66%|
|SOFT_SKILL|202 / 72 / 32|73,72%|86,32%|79,53%|

Manifest ghi 500 tài liệu huấn luyện, gốc FacebookAI/xlm-roberta-large, model/config.json có năm nhãn BIO. Chưa thấy báo cáo exact span test tương ứng trong thư mục này. Không nói đã chứng minh độ chính xác trên 66 văn bản test. P2523–2526 chỉ cần một đối chiếu nhỏ. Ví dụ, 376 trong 448 dương giả là nhãn chuyên môn. Không suy nguyên nhân hoặc chất lượng toàn kho từ một tập validation.

**Từ văn bản đến fact.** jobs/nlp/ner.py:21–120 phân đoạn theo xuống dòng hoặc dấu câu phù hợp, dự đoán token và hiệu chỉnh biên theo ký tự. Không có căn cứ cho bước tách từ tiếng Việt độc lập trong đường này. clean_jobs.py:318–502,1109–1150 kiểm mô hình, ngưỡng mặc định 0,75 và tùy chọn cache SQLite chỉ đọc có kiểm cấu hình. Khi dùng cache, thiếu dự đoán có thể làm dừng xử lý. Bước SBERT chuẩn hóa theo nhóm loại, dùng tên đại diện, ngưỡng mặc định 0,85, khử trùng và giữ riêng confidence_score, similarity_score. jobs/nlp/skill_embedding.py:9–49 thực sự có margin 0,05 nhưng không phải bằng chứng clean_jobs gọi nhánh đó. Hình công thức P2599 không phù hợp cho đường đang chạy. Không đồng nhất tất cả liên kết lịch sử với một lần NER. Các nhãn “bán”, “bán hàng” và “tiếng Anh”, “English” cần xem tập tin giao nhau và loại trước khi gộp.

**ML.** Căn cứ Q run, các CSV cùng run trong data/ml_results và jobs/machine_learning/{inputs,forecast,gap,potential,run,publish}.py. configs/ml/config.json có mapping_approved=true, khác bản candidate có cờ false. Đây là phê duyệt trong cấu hình, chưa xác nhận đánh giá độc lập độ đúng ánh xạ. Giai đoạn 01–12/2025, mapping candidate-local-groups-2025-title-review-v3. Cả ba run có economy_feature_count bằng 0. Không ghi đã sử dụng biến kinh tế để huấn luyện trong các run này.

|Điểm sửa|Trong Word|Bằng chứng hiện tại và ý nghĩa|
|---|---|---|
|P2715,2719|Hai nguồn, 323/344, tháng 1 chỉ một tin|Nguồn Timviec365, 785/957 tin gán đúng một nhóm theo quy tắc, 82,03%. Tháng 1 có 4/4, tháng 3 có 104/133, thấp nhất cả năm là 90/118 tháng 7. Không tháng nào xác nhận độ phủ crawl.|
|P2725–2727|12 dòng, mục tiêu sớm hơn mốc|forecast.py:11–28,98–118 kiểm tối thiểu 12 dòng, ba tháng gốc huấn luyện và hai gốc validation phù hợp cho RF. Cho phép target_month **bằng** tháng gốc nếu đã quan sát hết tháng. Ví dụ P2726 loại tháng 7 có đích tháng 9 vì bằng mốc 9 không khớp toán tử.|
|P2728–2729|Đường dự đoán thay đổi theo tháng|Run mới cho cùng giá trị từng ngành ở ba kỳ, tổng 43 tin ước lượng mỗi kỳ. Kỹ thuật khoảng 22,33 mỗi tháng. Bốn trong tám tỷ lệ biến động có giá trị mỗi kỳ. Không suy dự báo tăng trưởng khi gốc bằng 0. Đây là dự báo lịch sử quý I/2026 từ tháng 12/2025.|
|P2733–2739,2746|101/167, ba cụm, sáu nhóm, silhouette 0,319|ENG 269/442 có lương. Bốn nhóm đủ điều kiện, hai cụm, silhouette 0,59595. ENG và ECO thuộc monitor, SOC và IT thuộc high. Hạng cá nhân ENG là 1, khác nhãn trung bình cụm. Không diễn giải là xác suất có việc.|
|P2743–2745|Cột MAE vắng, điểm RF ở h2, h3, dùng tập cuối để chọn|Không có RF đã đánh giá ở hai kỳ này. Tách tập lựa chọn khỏi hai gốc test cuối. Không lấy test nhỏ nhất làm kết quả lựa chọn.|

|Horizon|Dòng train RF tại gốc test đầu / validation / test|MAE validation RF / giữ tháng cuối / trung bình 3 tháng|MAE test theo cùng thứ tự|RMSE test phương pháp chọn|
|---|---|---|---|---:|
|1|56 / 32 / 16|2,880 / 3,594 / 2,865|2,827 / 2,375 / 3,833|6,636|
|2|0 / 40 / 16|NULL / 4,250 / 3,133|NULL / 4,188 / 5,438|10,100|
|3|0 / 24 / 16|NULL / 5,083 / 3,042|NULL / 5,938 / 5,625|10,781|

Cả ba chọn moving_average_3 trên validation. Ở h1, RF thua trung bình trượt khoảng 0,015 trên validation. Trên test, RF tốt hơn trung bình trượt nhưng kém giữ nguyên tháng trước. Ở h2, giữ nguyên tháng trước cũng tốt hơn phương pháp chọn trên test. Không kết luận phương pháp phức tạp trội hơn. Số 0 dòng train h2–3 do cờ không dùng RF, không phải toàn panel trống. Mục tiêu là tin theo nhóm ở t+h. RF có 200 cây, min_samples_leaf 2, biến số tin, lag1, lag2, rolling3, sin/cos tháng, mã nhóm, quota và school_count trễ hai năm. Giữ nhận định P2720 về năm 2023. Phép trễ không xác nhận ngày công bố thật. Không thấy dùng nhãn tương lai trực tiếp trong phép chia tuần tự, nhưng tin được thu hồi muộn và mapping có thể được xây trên toàn mẫu. Chưa chứng minh đầu vào khả dụng tại thời điểm lịch sử hoặc loại hết rò rỉ. Không dùng dữ liệu thu thập năm 2026 khác nguồn để gọi là đánh giá ngoài mẫu tương thích.

**Phân cụm và tỷ trọng.** potential.py:23–97 lọc tối thiểu 10 tin và quota có giá trị. Kiểm thêm độ phủ, số mẫu lương trước khi dùng đặc trưng. Chuẩn hóa log1p số tin, lương và log1p quota. Thử k theo điều kiện, tối thiểu hai thành viên mỗi cụm, không ép k=3. EDU 4 tin, AGR 2, ART 2, SCI 0 đều insufficient_data. Không điền số 0 cho nhãn thiếu. Không có nhãn thật hoặc bài toán train/test cho phân cụm. P609 cần bỏ kỹ năng khỏi danh sách biến của lần chạy này.

gap.py tính thống kê dẫn xuất, không có thuật toán dự báo hay baseline riêng. Tổng số tin được gán và chỉ tiêu trực tiếp thuộc tám nhóm là 785 và 92.925. Tỷ trọng tính riêng, chênh bằng 100 lần hiệu hai tỷ trọng. ENG 442 tin và 31.714 chỉ tiêu cho +22,18 điểm phần trăm. Chênh 240 so với 93.165 là nhóm sức khỏe ngoài phạm vi, không do chỉ tiêu chung. Q sstatus và skill có 1.242 dòng thiếu căn cứ chương trình, tổng số tin biết trạng thái yêu cầu bằng 0, required_postings đều NULL. inputs.py:57–60 thay cột is_required vắng bằng NULL. Chưa thể đo thiếu hụt kỹ năng của người tốt nghiệp. Không bổ sung biểu đồ ML vào 4.2.

## Đối chiếu riêng với phần đã hoàn thiện

Giữ nguyên P2769–2848. ZIP có một Dashboard, 25 định nghĩa cùng kết nối Trino qua 13 Virtual Dataset, bốn KPI ngoài năm thẻ. Ảnh P2819 mang số 17, không cần sửa lại thành 18A. ZIP còn nhãn 18A và bộ lọc địa phương khảo sát · 18A, số 17 của ZIP là học phí. Đây là lệch số giữa hiện vật. Nếu đem demo, xác nhận bản export khớp giao diện. Đối chiếu theo nội dung thay vì số.

|Hình|Đối chiếu cấu hình và nội dung nên giữ|
|---|---|
|4.5|v7_jobs đếm mã tin và doanh nghiệp, trung vị xấp xỉ mức giữa khoảng lương. Q scores khớp 17.508, 4.117, 16,93 triệu đồng. v71_survey_schools có 21 trường trong mẫu. Ba bộ lọc nguồn, nơi, năm chỉ ảnh hưởng KPI tuyển dụng và bốn biểu đồ tin.|
|4.6–4.8|v7_economic và v71_income_regions. Loại VN khi cộng lực lượng, dùng tỷ trọng đã công bố cho cơ cấu cả nước. Hộp thu nhập là phân bố tỉnh trong vùng.|
|4.9–4.10|v7_jobs và v71_company_labels. Giữ phân biệt mẫu có địa điểm chính, thiếu thông tin học vấn, mức giữa khoảng và nhãn doanh nghiệp. P2865 không nên nêu có biểu đồ kinh nghiệm riêng.|
|4.11–4.12|v7_education, v71_quota_shares, v71_program_fees. Giữ tổng đóng góp, tỷ trọng trong năm và học phí có đơn vị năm.|
|4.13–4.16|v7_regional, v71_education_economy, v7_gap, v71_enterprises_postings. Giữ cách gom riêng theo kỳ và địa phương hoặc mã ngành, bộ lọc riêng thành phố, phân biệt 917 tin có nơi, 785 tin có ngành và 474 quan sát lương đủ điều kiện. Mặc định TP.HCM xác nhận qua cấu hình, biểu tượng lọc không tự chứng minh tên nơi lúc chụp.|
|4.17–4.18|v71_skill_pairs. Giữ phân biệt cặp liên kết và tin duy nhất. 17.204/17.508 là 98,26% có liên kết, không phải điểm NER.|

## Hình, bảng và định dạng Word

|Đối tượng đã xem trực tiếp|Nhận xét và thao tác cần thiết|
|---|---|
|P1,5|Khung bìa và logo. Chiều rộng khung vượt khối chữ là trường hợp trang trí bìa, chưa phải lỗi tràn. Giữ nếu đúng mẫu khoa.|
|P349,356,368,402|Kiến trúc kho, hồ, so sánh nền tảng và ba tầng Delta. Giữ để minh họa, xác định tác giả, nguồn và chú thích. P368 có kích thước sát khối chữ, kiểm tra chữ nhỏ khi in.|
|P445,453,469,477,525,532|Sơ đồ tác vụ NLP, Transformer, chú ý, nhiều đầu, Softmax, sigmoid. Phân biệt công thức với hình cần vào danh mục. Thiếu nguồn cho các hình kiến trúc, đặc biệt P453.|
|P595,624,632,635|Sửa luồng MLflow và dự báo như bảng kiến trúc. Giữ đường tracker song song với đọc dữ liệu, tách dữ liệu nhãn khỏi dữ liệu tin đại trà. Sơ đồ luồng cần tên, số và câu dẫn riêng.|
|P1263,1635,1724,1759|Sơ đồ chung quá dày để đọc toàn bộ chữ ở cỡ trang. Dùng bảng cột kiểm chính xác, rà các đường ngày, quan hệ tin và kỹ năng, bridge. Không thay toàn bộ phần fact.|
|P1846,1857|DAG Bronze đúng quan hệ. Ảnh trình duyệt đối tượng nhỏ chỉ chứng minh có giao diện. P1857 là đoạn Heading rỗng chứa hình, kiểm tránh tạo mục lục rỗng.|
|P1865,1867,1947,1948,1950,1974|Ảnh tuyển sinh, bảng dữ liệu, hai trang tuyển dụng, JSON và cấu hình. Giữ ảnh nguồn. P1868 và P1951 cùng ghi Hình 3.7. Ảnh JSON, cấu hình chỉ phù hợp khi chú thích là giai đoạn thu thập. Cần bằng chứng cho Parquet và tracker nếu dùng để chứng minh Bronze hiện tại.|
|P2034,2038|Giao diện chọn chỉ tiêu PX-Web và danh sách 18 tệp. Giữ. Bổ sung mã bảng, khoảng năm và ngày lấy trong đoạn giải thích nếu có hồ sơ.|
|P2265,2408,2414,2503,2507,2511,2515,2599|Giữ sơ đồ duyệt, công thức Softmax, hàm mất mát, P/R/F1/support. Rà P2599 và lời giải thích vì tích hai điểm không khớp mã.|
|P2621,2647,2648,2671|Giữ DAG Silver và ví dụ trước, sau chuẩn hóa. Ảnh log P2671 chữ nhỏ, chỉ minh họa trạng thái tác vụ. Hoàn tất số chú thích.|
|P2681|Thay ảnh 10 nút bằng ảnh DAG 03 hiện hành 7 nút hoặc ghi rõ phiên bản cũ khi so sánh. Cần thấy task_id và trạng thái cùng lần.|
|P2728,2736|Cả hai cần đồng bộ với run được chọn hoặc xác định rõ hình lịch sử. P2743 đang dẫn “cột thấp hơn” nhưng không có hình cột tương ứng. Dẫn đến bảng sai số thực tại đoạn này hoặc bỏ câu dẫn khi chỉnh.|
|P2753,2759,2762,2765|Chỉ có chú thích 4.1–4.4. Tại chính các chú thích này cần ảnh Compose, MinIO, thực thi Spark và Airflow. Không chụp token, URI chứa mật khẩu, thông tin đăng nhập.|
|P2773,2779,2784,2788,2792,2797,2802,2807,2813,2819,2826,2833,2839,2844|Đủ 14 hình 4.5–4.18, giữ nguyên. Khung P2819 đã mang số 17. Không lấy lại ảnh cũ từ dashboard.docx. Không thấy mâu thuẫn nghiêm trọng cần can thiệp vào 4.2.|

**Bảng theo vị trí.** T1–3 dùng cho biểu mẫu, T4 giới thiệu Superset, T5–6 cấu trúc thư mục, T7–19 Silver, T20–33 Gold, T34–46 nguồn và Bronze, T47–65 NER. T37,46 giữ số và ghi kỳ. T42 cần xác minh lô. T56 giữ số đã kiểm, đánh dấu phần chưa kiểm. T58 là kế hoạch các vòng, không phải bằng chứng hoàn tất mọi vòng. T59–61 cần phân biệt mặc định tham số với cấu hình thực nghiệm. T65 cập nhật nhánh thực. Những bảng còn lại giữ nội dung phù hợp nhận xét theo từng mục.

**Trang và kiểu.** Khổ A4 dọc, lề trái khoảng 3 cm, còn lại khoảng 2 cm theo sectPr. Mặc định 13 pt, giãn 1,5 dòng, canh đều và thụt đầu dòng khoảng 1 cm. Heading 1 đậm 14 pt. Tên font không cố định tại docDefaults, có 127 khai báo Times New Roman trực tiếp và một số đoạn kiểu toán. Không kết luận tất cả chữ đều dùng cùng font. Kiểm tra font hiệu lực khi xuất bản. Header và footer không có chữ hoặc trường PAGE trong phần XML đã xem. Đối chiếu trang 4 và 163 trắng trên bản render, xác nhận chủ đích in hai mặt trước khi xử lý. Trang 11–12 chỉ có tiêu đề danh mục. Trang 86 có khoảng trống lớn giữa phần cuối bảng và đầu chương 3. Trang 142 có chú thích thiếu ảnh. Mục lục có trường TOC, không thấy trường SEQ cho nhóm chú thích trong thân bài. Không tự cập nhật hoặc lưu lại tài liệu.

**Các bảng đi qua ranh giới trang.** T4 (58–59), T6 (62–63), T7 (63–64), T8 (64–65), T11 (65–66), T13 (67–68), T17 (70–71), T18 (71–72), T19 (72–73), T21 (75–76), T30 (79–80), T31 (81–83), T32 (83–84), T33 (85–86), T39 (91–92), T45 (97–98), T52 (102–103), T54 (105–106), T61 (114–115), T63 (121–122). Chỉ T7–19 có đánh dấu lặp dòng tiêu đề trong XML. Trang 66 minh họa bảng tiếp nối và trang 86 có phần cuối T33. Ưu tiên kiểm tra lặp tiêu đề T20–33 và dòng bị chia đôi sau khi chèn hình. Không coi mọi bảng qua trang là lỗi.

**Văn phong và liên kết.** P2266,2622,2647,2649,2672 còn Hình 3.x, P2135 còn Bảng 3.., P2182,2263,2297,2317,2334,2363,2391,2461 còn Bảng 3.x. Hình 3.4-1, 3.4-2 khác cách đánh số ở Chương 4. Cần soát lại tham chiếu sau khi chốt hình, không sửa số tiêu đề. T6 có “carreerviet”, T41 “job_mappings.json”, P703 còn đuôi “MLflow AI Platform”. Thống nhất cách viết XLM-RoBERTa, Economic và tên hiển thị Dashboard. 27 đoạn dài hơn 600 ký tự, đây chỉ là dấu hiệu để đọc soát. P281 và P501–502 vượt 1.000 ký tự, ưu tiên ngắt câu tại ranh giới luận điểm nếu khó đọc. P615 nên tránh lặp danh sách thao tác Silver đã có ở P2623–2673. Giữ P2742 giải thích MAE/RMSE, giữ nhận xét giới hạn P2870–2878 ngoài điểm về từ điển. Không thêm lý thuyết vào 4.2.

## Rà soát tài liệu tham khảo

Đọc 55 mục từ [1] đến [55], liên tục và không thấy trùng nguyên mục. Thân bài có hai đoạn chứa dẫn số dạng ngoặc vuông, dùng ba số [12], [26], [27]. Không có số ngoài danh mục theo mẫu này. **52 mục chưa thấy dẫn số trực tiếp**, gồm [1]–[11], [13]–[25], [28]–[55]. Một số nguồn đã được nhắc tên hoặc đưa URL vào bảng. Chưa dẫn số không đồng nghĩa tác giả không dùng. Kiểm tra lại liên kết tới danh mục tại từng đoạn, không gắn hàng loạt chỉ để đủ số.

|Vị trí|Kết quả|
|---|---|
|[1], [2]|Đã đối chiếu tác giả chính, nhan đề và năm với [Armbrust và cộng sự, CIDR 2021](https://www.cidrdb.org/cidr2021/papers/cidr2021_paper17.pdf) và [PVLDB 13(12), 2020, tr. 3411–3424](https://www.vldb.org/pvldb/vol13/p3411-armbrust.pdf). Dùng làm căn cứ tại P366–378 và P649–653 nếu phù hợp. Chưa xác nhận toàn bộ đường dẫn in trong Word.|
|P459 → [12] P2898|Batini và Scannapieco viết về chất lượng thông tin. Không phù hợp làm căn cứ trực tiếp cho Decoder Transformer. Đối chiếu [Vaswani và cộng sự, 2017](https://arxiv.org/abs/1706.03762), nhất là sơ đồ P453.|
|P519 → [26] P2913, [27] P2915|Hai mục viết về Delta và giao thức giao dịch, không chứng minh SentencePiece. Kiểm [Conneau và cộng sự, ACL 2020](https://aclanthology.org/2020.acl-main.747/) cùng cấu hình tokenizer nếu dùng thông số cụ thể.|
|[3]–[11], [13]–[16]|Sách, bài nghiên cứu có thông tin tác giả, năm ở các mức chi tiết khác nhau. Chưa kiểm độc lập từng DOI, ISBN, lần tái bản hoặc trang. Kiểm độ liên quan của nguồn kinh tế quốc tế với phát biểu thực sự sử dụng.|
|[17]–[45]|Nhiều liên kết tài liệu động như latest, current hoặc trang chủ. Bổ sung ngày truy cập có thật và phiên bản phù hợp image. Cặp [30]–[32] cùng nền tảng nhưng khác phạm vi, không xóa tự động. URL tài liệu Trino 476 chưa kiểm được qua lần đọc web này.|
|[46]–[48]|Tên, cơ quan và ngày ban hành khớp [27/2018](https://vanban.chinhphu.vn/?docid=194154&pageid=27160), [34/2020](https://vanban.chinhphu.vn/default.aspx?docid=201721&pageid=27160), [09/2022](https://vanban.chinhphu.vn/?docid=205986&pageid=27160). Không suy về hiệu lực hiện hành hoặc việc đã dùng đúng phiên bản mã trong từng năm từ đối chiếu thư mục này.|
|[49]–[55]|URL chung và cổng tuyển sinh một trường không đủ truy lại từng CSV của 21 trường. Đối chiếu URL thực ở T38,43, ngày thu thập và đường dẫn gốc thay vì suy từ trang chủ. Chưa xác minh từng công bố và tình trạng truy cập của mọi liên kết.|

## Nhật ký truy vấn chỉ đọc

Các câu SELECT đã chạy trên Trino. Q schema đã trình bày ở từ điển cột. Dữ liệu trả về bên dưới sắp theo thứ tự cột của SELECT. Mỗi hàng là một mảng, null là giá trị thiếu. Các chỉ số bổ sung như phân vị hộp, kiểm nguồn lịch sử và số tin chi tiết từng kỹ năng dùng lại hồ sơ dashboard_analysis_verified.md. Không có phép đo benchmark.

<details><summary>Q schema</summary>

```sql
SELECT table_schema, table_name,column_name,data_type FROM delta.information_schema.columns WHERE table_schema IN ('jobs','education','economic','shared','ml') ORDER BY 1,2,ordinal_position
```

Xem tên cột và kiểu theo quan hệ ở trên.

</details>

<details><summary>Q counts</summary>

```sql
SELECT 'economic.dim_economic_indicator', count(*),count(distinct indicator_key),count_if(indicator_key IS NULL) FROM delta.economic.dim_economic_indicator
UNION ALL
SELECT 'economic.dim_industry', count(*),count(distinct industry_key),count_if(industry_key IS NULL) FROM delta.economic.dim_industry
UNION ALL
SELECT 'economic.dim_occupation', count(*),count(distinct occupation_key),count_if(occupation_key IS NULL) FROM delta.economic.dim_occupation
UNION ALL
SELECT 'economic.fact_economic_statistics', count(*),count(distinct statistic_fact_key),count_if(statistic_fact_key IS NULL) FROM delta.economic.fact_economic_statistics
UNION ALL
SELECT 'education.dim_major', count(*),count(distinct major_key),count_if(major_key IS NULL) FROM delta.education.dim_major
UNION ALL
SELECT 'education.dim_program', count(*),count(distinct program_key),count_if(program_key IS NULL) FROM delta.education.dim_program
UNION ALL
SELECT 'education.dim_university', count(*),count(distinct university_key),count_if(university_key IS NULL) FROM delta.education.dim_university
UNION ALL
SELECT 'education.fact_admission', count(*),count(distinct admission_fact_key),count_if(admission_fact_key IS NULL) FROM delta.education.fact_admission
UNION ALL
SELECT 'jobs.bridge_job_location', count(*),count(distinct row(job_fact_key,location_key)),count_if(job_fact_key IS NULL) FROM delta.jobs.bridge_job_location
UNION ALL
SELECT 'jobs.dim_company', count(*),count(distinct company_key),count_if(company_key IS NULL) FROM delta.jobs.dim_company
UNION ALL
SELECT 'jobs.dim_skill', count(*),count(distinct skill_key),count_if(skill_key IS NULL) FROM delta.jobs.dim_skill
UNION ALL
SELECT 'jobs.fact_job_posting', count(*),count(distinct job_fact_key),count_if(job_fact_key IS NULL) FROM delta.jobs.fact_job_posting
UNION ALL
SELECT 'jobs.fact_job_skill', count(*),count(distinct row(job_fact_key,skill_key)),count_if(job_fact_key IS NULL) FROM delta.jobs.fact_job_skill
UNION ALL
SELECT 'ml.ml_career_potential', count(*),count(distinct run_id),count_if(group_code IS NULL) FROM delta.ml.ml_career_potential
UNION ALL
SELECT 'ml.ml_forecast_metrics', count(*),count(distinct run_id),count_if(horizon IS NULL) FROM delta.ml.ml_forecast_metrics
UNION ALL
SELECT 'ml.ml_labor_demand_forecast', count(*),count(distinct run_id),count_if(group_code IS NULL) FROM delta.ml.ml_labor_demand_forecast
UNION ALL
SELECT 'ml.ml_mapping_coverage', count(*),count(distinct run_id),count_if(month IS NULL) FROM delta.ml.ml_mapping_coverage
UNION ALL
SELECT 'ml.ml_runs', count(*),count(distinct run_id),count_if(run_id IS NULL) FROM delta.ml.ml_runs
UNION ALL
SELECT 'ml.ml_skill_gap', count(*),count(distinct run_id),count_if(group_code IS NULL) FROM delta.ml.ml_skill_gap
UNION ALL
SELECT 'ml.ml_training_gap', count(*),count(distinct run_id),count_if(group_code IS NULL) FROM delta.ml.ml_training_gap
UNION ALL
SELECT 'shared.dim_date', count(*),count(distinct date_key),count_if(date_key IS NULL) FROM delta.shared.dim_date
UNION ALL
SELECT 'shared.dim_location', count(*),count(distinct location_key),count_if(location_key IS NULL) FROM delta.shared.dim_location
```

```text
["ml.ml_skill_gap",1242,1,0]
["economic.fact_economic_statistics",8976,8976,0]
["ml.ml_mapping_coverage",36,3,0]
["ml.ml_forecast_metrics",3,1,0]
["jobs.fact_job_posting",17508,17508,0]
["jobs.dim_skill",7803,7803,0]
["shared.dim_date",5845,5845,0]
["jobs.dim_company",4129,4129,0]
["economic.dim_industry",25,25,0]
["education.fact_admission",7081,7081,0]
["education.dim_major",282,282,0]
["education.dim_university",21,21,0]
["shared.dim_location",65,65,0]
["ml.ml_labor_demand_forecast",24,1,0]
["ml.ml_runs",3,3,0]
["education.dim_program",4176,4176,0]
["economic.dim_economic_indicator",48,48,0]
["jobs.bridge_job_location",1078,1078,0]
["economic.dim_occupation",13,13,0]
["ml.ml_training_gap",8,1,0]
["ml.ml_career_potential",8,1,0]
["jobs.fact_job_skill",138518,138518,0]
```

</details>

<details><summary>Q run</summary>

```sql
SELECT model_selection,status,run_id,first_month,last_month,economy_feature_count,created_at FROM delta.ml.ml_runs ORDER BY created_at DESC LIMIT 8
```

```text
["potential","completed","7f97b7c1350f40c287b35d72f0ac5e92","2025-01","2025-12",0,"2026-12-19T06:20:42.400160+00:00"]
["forecast","completed","bda67041274e41fcb9e2475ae058e516","2025-01","2025-12",0,"2026-12-19T06:20:32.459689+00:00"]
["gap","completed","f8decafa095a417c94ed72ac31da190f","2025-01","2025-12",0,"2026-12-19T06:20:17.283344+00:00"]
```

</details>

<details><summary>Q metrics</summary>

```sql
SELECT horizon,train_rows,validation_rows,test_rows,validation_rf_mae,validation_naive_mae,validation_moving_average_mae,selected_model,selected_test_mae,selected_test_rmse,rf_mae,naive_mae,moving_average_mae,validation_start,validation_end,test_start,features FROM delta.ml.ml_forecast_metrics WHERE run_id=(SELECT run_id FROM delta.ml.ml_runs WHERE status='completed' AND model_selection='forecast' ORDER BY created_at DESC,run_id DESC LIMIT 1)
```

```text
[1,56,32,16,2.8799411582341277,3.59375,2.8645833333333335,"moving_average_3",3.833333333333333,6.636389580688182,2.827076636904761,2.375,3.833333333333333,"2025-06","2025-09","2025-10","posting_count,lag1,lag2,rolling3,month_sin,month_cos,quota,school_count"]
[2,0,40,16,null,4.25,3.1333333333333333,"moving_average_3",5.4375,10.09984873374074,null,4.1875,5.4375,"2025-03","2025-07","2025-09",""]
[3,0,24,16,null,5.083333333333333,3.0416666666666665,"moving_average_3",5.625,10.780641085864152,null,5.9375,5.625,"2025-03","2025-05","2025-08",""]
```

</details>

<details><summary>Q potential</summary>

```sql
SELECT group_name,cluster_id,potential_rank,silhouette,n_clusters,features_used FROM delta.ml.ml_career_potential WHERE run_id=(SELECT run_id FROM delta.ml.ml_runs WHERE status='completed' AND model_selection='potential' ORDER BY created_at DESC,run_id DESC LIMIT 1)
```

```text
["Nông lâm thủy sản và môi trường",null,null,0.5959497300328236,2,"log_postings,salary_vnd,log_quota"]
["Nghệ thuật",null,null,0.5959497300328236,2,"log_postings,salary_vnd,log_quota"]
["Kinh doanh và quản lý",0,4,0.5959497300328236,2,"log_postings,salary_vnd,log_quota"]
["Khoa học giáo dục",null,null,0.5959497300328236,2,"log_postings,salary_vnd,log_quota"]
["Kỹ thuật và công nghệ",0,1,0.5959497300328236,2,"log_postings,salary_vnd,log_quota"]
["Máy tính và công nghệ thông tin",1,3,0.5959497300328236,2,"log_postings,salary_vnd,log_quota"]
["Khoa học tự nhiên",null,null,0.5959497300328236,2,"log_postings,salary_vnd,log_quota"]
["Khoa học xã hội",1,2,0.5959497300328236,2,"log_postings,salary_vnd,log_quota"]
```

</details>

<details><summary>Q skill</summary>

```sql
SELECT count(*),sum(requirement_known_postings),count(required_postings),count(curriculum_evidence) FROM delta.ml.ml_skill_gap WHERE run_id=(SELECT run_id FROM delta.ml.ml_runs WHERE status='completed' AND model_selection='gap' ORDER BY created_at DESC,run_id DESC LIMIT 1)
```

```text
[1242,0,0,1242]
```

</details>

<details><summary>Q fc</summary>

```sql
SELECT origin_month,forecast_month,count(*),sum(forecast_postings),min(forecast_postings),max(forecast_postings),count(growth_pct) FROM delta.ml.ml_labor_demand_forecast WHERE run_id=(SELECT run_id FROM delta.ml.ml_runs WHERE status='completed' AND model_selection='forecast' ORDER BY created_at DESC,run_id DESC LIMIT 1) GROUP BY 1,2
```

```text
["2025-12","2026-03",8,43,0,22.333333333333332,4]
["2025-12","2026-01",8,43,0,22.333333333333332,4]
["2025-12","2026-02",8,43,0,22.333333333333332,4]
```

</details>

<details><summary>Q jobs</summary>

```sql
SELECT source_name,count(*),count(distinct job_id),min(posted_date),max(posted_date),count_if(posted_date IS NULL),count(salary_midpoint_vnd),count_if(c.company_key IS NULL),count_if(l.location_key IS NULL) FROM delta.jobs.fact_job_posting j
LEFT JOIN delta.jobs.dim_company c ON j.company_key=c.company_key
LEFT JOIN delta.shared.dim_location l ON j.location_key=l.location_key GROUP BY 1
```

```text
["careerviet",15779,15779,"2026-09-15","2026-12-11",682,8362,0,0]
["timviec365",1729,1729,"2018-04-30","2026-12-11",0,1136,0,0]
```

</details>

<details><summary>Q bridge</summary>

```sql
SELECT count(*),count_if(n>1),count_if(p<>1),max(n) FROM (SELECT job_fact_key,count(*) n,count_if(is_primary) p FROM delta.jobs.bridge_job_location GROUP BY 1)
```

```text
[442,442,442,10]
```

</details>

<details><summary>Q educ</summary>

```sql
SELECT admission_year,count(*),count(distinct a.university_key),sum(quota_total_contribution),count_if(quota_total_contribution IS NULL),count_if(p.program_key IS NULL OR u.university_key IS NULL OR m.major_key IS NULL) FROM delta.education.fact_admission a
LEFT JOIN delta.education.dim_program p ON p.program_key=a.program_key
LEFT JOIN delta.education.dim_university u ON a.university_key=u.university_key
LEFT JOIN delta.education.dim_major m ON a.major_key=m.major_key GROUP BY 1 ORDER BY 1
```

```text
[2019,774,21,74822,0,0]
[2020,816,21,76744,0,0]
[2021,859,21,82142,0,0]
[2022,893,21,83543,0,0]
[2023,829,21,83564,0,0]
[2024,893,21,91470,0,0]
[2025,936,21,93165,0,0]
[2026,1081,21,101808,4,0]
```

</details>

<details><summary>Q eco</summary>

```sql
SELECT min(year_number),max(year_number),count(distinct f.location_key),count_if(indicator_value IS NULL),count_if(d.date_key IS NULL OR l.location_key IS NULL OR i.indicator_key IS NULL) FROM delta.economic.fact_economic_statistics f
LEFT JOIN delta.shared.dim_date d ON f.date_key=d.date_key
LEFT JOIN delta.shared.dim_location l ON f.location_key=l.location_key
LEFT JOIN delta.economic.dim_economic_indicator i ON f.indicator_key=i.indicator_key
```

```text
[2015,2025,64,0,0]
```

</details>

<details><summary>Q ner</summary>

```sql
SELECT count(*),count(distinct f.job_id),count(distinct f.skill_id),count_if(s.skill_key IS NULL OR j.job_fact_key IS NULL) FROM delta.jobs.fact_job_skill f
LEFT JOIN delta.jobs.dim_skill s ON f.skill_key=s.skill_key
LEFT JOIN delta.jobs.fact_job_posting j ON f.job_fact_key=j.job_fact_key
```

```text
[138518,17204,3717,0]
```

</details>

<details><summary>Q more</summary>

```sql
SELECT 'company',count(distinct company_id),count_if(is_current),count_if(company_key IS NULL) FROM delta.jobs.dim_company
UNION ALL
SELECT 'skill',count(distinct skill_id),count_if(is_current),count_if(skill_key IS NULL) FROM delta.jobs.dim_skill
UNION ALL
SELECT 'job',count(distinct company_id),count_if(primary_location_id IS NULL),count_if(posted_date IS NULL) FROM delta.jobs.fact_job_posting
```

```text
["job",4117,1792,682]
["skill",7803,3599,0]
["company",4124,4124,0]
```

</details>

<details><summary>Q multi</summary>

```sql
SELECT is_primary,count(*),count(distinct b.job_fact_key),count_if(j.primary_location_id IS NULL),count_if(j.job_fact_key IS NULL OR l.location_key IS NULL) FROM delta.jobs.bridge_job_location b
LEFT JOIN delta.jobs.fact_job_posting j ON j.job_fact_key=b.job_fact_key
LEFT JOIN delta.shared.dim_location l ON b.location_key=l.location_key GROUP BY 1
```

```text
[null,1078,442,1078,0]
```

</details>

<details><summary>Q cluster</summary>

```sql
SELECT group_code,posting_count,salary_count,cluster_id,potential_group,potential_rank FROM delta.ml.ml_career_potential ORDER BY 2 DESC
```

```text
["ENG",442,269,0,"monitor",1]
["ECO",175,111,0,"monitor",4]
["SOC",82,47,1,"high",2]
["IT",78,49,1,"high",3]
["EDU",4,2,null,"insufficient_data",null]
["AGR",2,2,null,"insufficient_data",null]
["ART",2,2,null,"insufficient_data",null]
["SCI",0,null,null,"insufficient_data",null]
```

</details>

<details><summary>Q gap</summary>

```sql
SELECT group_code,posting_count,quota,gap_pp FROM delta.ml.ml_training_gap ORDER BY 2 DESC
```

```text
["ENG",442,31714,22.177134152088268]
["ECO",175,21834,-1.2033744081676705]
["SOC",82,15493,-6.226725545736664]
["IT",78,10304,-1.152206508570537]
["EDU",4,5185,-5.070214490488699]
["AGR",2,3947,-3.992734363888418]
["ART",2,340,-0.1111093975176886]
["SCI",0,4108,-4.42076943771859]
```

</details>

<details><summary>Q loc</summary>

```sql
SELECT location_id,province_name FROM delta.shared.dim_location WHERE location_id NOT LIKE 'LOC%' LIMIT 5
```

```text
["__UNKNOWN__","Không xác định"]
["COUNTRY_VN","Cả nước"]
```

</details>

<details><summary>Q cov</summary>

```sql
SELECT run_id,sum(total_jobs),sum(mapped_jobs),min(mapping_coverage),max(mapping_coverage),max(sources),count_if(crawl_coverage_verified),max(mapping_version) FROM delta.ml.ml_mapping_coverage GROUP BY 1
```

```text
["f8decafa095a417c94ed72ac31da190f",957,785,0.7627118644067796,1,"timviec365",0,"candidate-local-groups-2025-title-review-v3"]
["7f97b7c1350f40c287b35d72f0ac5e92",957,785,0.7627118644067796,1,"timviec365",0,"candidate-local-groups-2025-title-review-v3"]
["bda67041274e41fcb9e2475ae058e516",957,785,0.7627118644067796,1,"timviec365",0,"candidate-local-groups-2025-title-review-v3"]
```

</details>

<details><summary>Q dates</summary>

```sql
SELECT min(full_date),max(full_date),count_if(full_date IS NULL) FROM delta.shared.dim_date
```

```text
["1900-01-01","2030-12-31",0]
```

</details>

<details><summary>Q qc</summary>

```sql
SELECT count(*),count_if(f.date_key IS NULL),count_if(d.date_key IS NULL OR l.location_key IS NULL OR s.skill_key IS NULL OR j.job_fact_key IS NULL) FROM delta.jobs.fact_job_skill f
LEFT JOIN delta.shared.dim_date d ON d.date_key=f.date_key
LEFT JOIN delta.shared.dim_location l ON l.location_key=f.location_key
LEFT JOIN delta.jobs.dim_skill s ON s.skill_key=f.skill_key
LEFT JOIN delta.jobs.fact_job_posting j ON j.job_fact_key=f.job_fact_key
```

```text
[138518,0,0]
```

</details>

<details><summary>Q fc2</summary>

```sql
SELECT group_code,min(forecast_postings),max(forecast_postings),max(last_month_postings) FROM delta.ml.ml_labor_demand_forecast GROUP BY 1
```

```text
["ART",0,0,0]
["EDU",0,0,0]
["SCI",0,0,0]
["ECO",9.666666666666666,9.666666666666666,9]
["IT",5.333333333333333,5.333333333333333,2]
["SOC",5,5,3]
["AGR",0.6666666666666666,0.6666666666666666,0]
["ENG",22.333333333333332,22.333333333333332,21]
```

</details>

<details><summary>Q ind</summary>

```sql
SELECT indicator_code,unit,aggregation_method FROM delta.economic.dim_economic_indicator WHERE indicator_code IN ('unemployment_rate','trained_labour_rate','average_monthly_income','enterprise_count','labour_force')
```

```text
["unemployment_rate","%","NONE"]
["average_monthly_income","Nghìn đồng/tháng","NONE"]
["trained_labour_rate","%","NONE"]
["labour_force","Nghìn người","SUM"]
["enterprise_count","Doanh nghiệp","SUM"]
```

</details>

<details><summary>Q sstatus</summary>

```sql
SELECT curriculum_evidence,count(*) FROM delta.ml.ml_skill_gap GROUP BY 1
```

```text
["unknown_no_curriculum_data",1242]
```

</details>

<details><summary>Q geo</summary>

```sql
SELECT count(*),count_if(date_key=0),count_if(iso_year<>year_number) FROM delta.shared.dim_date
```

```text
[5845,1,26]
```

</details>

<details><summary>Q scores</summary>

```sql
SELECT count(distinct job_id),count(distinct company_id),approx_percentile(salary_midpoint_vnd,0.5)/1e6 FROM delta.jobs.fact_job_posting
```

```text
[17508,4117,16.931768]
```

</details>

<details><summary>Q ag</summary>

```sql
SELECT count(*),count(distinct row(date_key,location_key,industry_key,occupation_key,indicator_key)),count_if(occupation_key IS NULL OR industry_key IS NULL) FROM delta.economic.fact_economic_statistics
```

```text
[8976,8976,0]
```

</details>

<details><summary>Q dups</summary>

```sql
SELECT count(distinct admission_id),count(distinct program_key),count_if(date_key=0),count_if(location_key IS NULL) FROM delta.education.fact_admission
```

```text
[7081,4176,0,0]
```

</details>

<details><summary>Q missing</summary>

```sql
SELECT count_if(i.industry_key IS NULL),count_if(o.occupation_key IS NULL) FROM delta.economic.fact_economic_statistics f
LEFT JOIN delta.economic.dim_industry i ON f.industry_key=i.industry_key
LEFT JOIN delta.economic.dim_occupation o ON f.occupation_key=o.occupation_key
```

```text
[0,0]
```

</details>

<details><summary>Q month</summary>

```sql
SELECT month,total_jobs,mapped_jobs FROM delta.ml.ml_mapping_coverage WHERE run_id='bda67041274e41fcb9e2475ae058e516' ORDER BY 1
```

```text
["2025-01",4,4]
["2025-02",70,58]
["2025-03",133,104]
["2025-04",96,83]
["2025-05",111,92]
["2025-06",73,58]
["2025-07",118,90]
["2025-08",94,81]
["2025-09",105,86]
["2025-10",61,53]
["2025-11",52,41]
["2025-12",40,35]
```

</details>

<details><summary>Q sharedQuota</summary>

```sql
SELECT admission_year,count(*),sum(quota_total_contribution),count_if(quota_total_contribution>0) FROM delta.education.fact_admission WHERE quota_group_id IS NOT NULL GROUP BY 1
```

```text
[2026,12,150,1]
[2024,13,150,1]
```

</details>
## Câu hỏi phản biện và mức sẵn sàng

|Câu hỏi|Đã trả lời được chưa và bằng chứng nên dùng|
|---|---|
|Vì sao chọn Lakehouse khi dữ liệu chỉ có vài chục nghìn tin?|Một phần. Dẫn khả năng giữ văn bản và tệp cùng bảng có quản lý phiên bản, ghép ba nguồn bằng SQL. Chưa chứng minh rẻ hoặc nhanh hơn phương án khác.|
|Mỗi tầng Medallion làm thay đổi đơn vị dữ liệu thế nào?|Đủ ví dụ ở P2670 với 805 → 8.976. Bổ sung trường hợp 19.596 → 17.430 và phần lịch sử Jobs.|
|MinIO, Delta, HMS, Spark và Trino khác nhau ở đâu?|Khá đủ. Dùng P2755–2767 và đường dữ liệu đã kiểm, tránh gán nhiệm vụ tính toán cho metadata.|
|Nếu file mới đến hoặc task hỏng thì làm gì?|Một phần. Tracker có pending, complete, fail và snapshot. Chưa có kết quả tiêm lỗi hay kiểm chứng phục hồi trọn chuỗi.|
|Vì sao nói dữ liệu đã chuẩn hóa mà còn NULL?|Một phần. Dẫn 682 tin thiếu ngày và 4 đóng góp chưa biết năm 2026. Tách thiếu, không áp dụng, thương lượng và giá trị miễn.|
|Vì sao 17.430 tin Silver lại thành 17.508 ở Gold?|Thiếu trong phần kỹ thuật. Có 78 tin lịch sử theo đối chiếu H1–H2. Không giải thích bằng tăng số tin tuyển ngoài thị trường.|
|Làm sao phát hiện trùng tin và công ty?|Thiếu ở P2640–2641. Nêu hai mức khóa nguồn, quy tắc nghiệp vụ và giới hạn hợp nhất xuyên nguồn.|
|Tại sao cần nhiều fact thay vì một bảng chung?|Cơ bản đủ. Mỗi tin, cặp kỹ năng, dòng tuyển sinh và chỉ báo có mức chi tiết khác nhau. Minh họa bridge và lỗi nhân dòng.|
|Khi nào được nối địa phương, khi nào nối ngành?|Đủ ở 4.2. Dùng năm và location_key sau khi gom, hoặc mã nhóm ngành sau ánh xạ. Không dùng địa bàn trường để suy nơi làm việc.|
|Tại sao 93.165 chỉ tiêu lại chỉ đối sánh 92.925?|Đủ. Loại 240 sức khỏe ngoài tập nhóm chung, khác xử lý quota dùng chung.|
|Dữ liệu có đại diện cả nước, có lẫn dữ liệu thử không?|Một phần. Giới hạn 21 trường, hai nguồn và một nguồn trong năm đăng 2025. Cần giải trình 65 dòng trùng tệp mẫu, chưa kết luận thật hay giả.|
|Làm sao xác nhận tin có kỹ năng và chất lượng NER?|Thiếu thước đo đã lưu ở P2523. Đếm 17.204 tin là độ phủ. Dùng validation exact span F1 68,56% khi nói về mô hình, không gọi là test.|
|Tại sao RF không được chọn?|Bản hiện tại chưa trả lời đúng run. Q metrics cho mô hình trung bình ba tháng có MAE validation thấp nhất. Hai kỳ xa chưa có RF hợp lệ.|
|Có rò rỉ dữ liệu hay dự báo được nhu cầu việc làm thật không?|Một phần. Giữ hai gốc test cuối, dùng đích đã biết ở mốc, nhưng hạn chế ngày thu hồi và độ phủ. Không dự báo số người thực tuyển.|
|Đánh giá hệ thống bằng gì ngoài hình Dashboard?|Thiếu. Dùng Q counts, jobs, qc, educ, missing, ag cho chất lượng khóa, mức đầy đủ và liên kết. Không thay bằng điểm ML.|
|Đóng góp cụ thể nào được tái sử dụng?|Đủ ở P2847–2848. Dùng cùng fact và chiều cho ba mẫu 917, 785, 474. Làm rõ câu hỏi, điều kiện và mẫu số.|
|Đã chứng minh mở rộng, ACID, tốc độ và tự động hoàn toàn chưa?|Chưa. Có cấu hình và cơ chế từng phần. Chưa có đo tải, stress test, kiểm đồng thời hay lịch sử chạy master khớp.|

## Những điểm cần nhóm xác nhận và giới hạn

1. **A, O** — Nếu dự án có MLflow ngoài Compose, DAG ngoài thư mục dags hoặc lần chạy master thành công, cung cấp bằng chứng cùng phiên bản. Không tìm thấy MLflow trong cấu hình đã kiểm. Những dòng UNVERIFIED P0 cần làm rõ trước khi khẳng định tích hợp. Tình trạng một hệ thống độc lập bên ngoài vẫn UNVERIFIED.
2. **M, F, C** — Xác định run của mẫu 344 tin và sáu nhóm cũ. Nếu giữ để so sánh thì phải có đầu vào, phiên bản và tiêu chí của mẫu đó. Khi mô tả triển khai dùng ba run Q run ngày 19/12/2026. Chưa thực nghiệm lại hoặc xác minh hiệu năng ngoài mẫu mới.
3. **S, B, U** — Đối chiếu hồ sơ thu thập 11.461 dòng, tệp mẫu năm 2025, thông báo của trường và phạm vi địa giới lịch sử. Xác nhận kỳ trả lương nếu định dùng đơn vị theo tháng.
4. **N, J** — Cần tập được duyệt hoặc thống kê có phiên bản và kết quả test nếu muốn bảo vệ các số 791, 8.942, 66 hay chất lượng ngoài validation. Chưa xác nhận checkpoint thực dùng trong mỗi lô lịch sử.
5. **W, V, R** — Chốt tên đề tài theo quyết định, chủ ý trang trắng, quy ước trang đầu, nguồn hình và bản ZIP khớp số hiển thị khi bảo vệ. Chưa kiểm mọi trang in, toàn bộ nguồn bên ngoài hoặc giao diện Superset đang chạy.

## Bảo toàn tài liệu

SHA-256 trước đọc và sau kiểm tra Word giống nhau, `66209cabb6554c7213f2594d2e952a37d56de64a3eeb8cf7369e0fb0e7190b34`. Không ghi lại trường mục lục hay số trang. Tệp duy nhất tạo cho lần rà soát là report_full_review.md ở gốc.

## Thứ tự công việc khi nhóm chỉnh sửa

### P0 — Bắt buộc xử lý

- Chốt phiên bản số liệu trước. Đối chiếu P2719–2746, hai hình ML, P2861 và P2865 với run và mẫu thực tế. P2861 còn 44.048 cặp, 10.089 tin, 94,1%. Đối chứng 138.518 cặp, 17.204 tin và 98,26%. P2863 giữ 10 dimension và 4 fact, nêu thêm một bridge. P2865 đồng bộ một Dashboard, 4 KPI, 21 biểu đồ và năm thẻ.
- Khớp triển khai với P303,305,595,610,700,704,2866. Phân biệt lưu kết quả và MLflow. Không xác nhận vận hành xuyên suốt bằng master cho tới khi giải trình các ID DAG.
- Đồng bộ P712–758, T13, T15, T40–42 và P2579–2605 với dữ liệu và mã đang chạy. Sửa hai vị trí dẫn nguồn sai P459,519.

### P1 — Nên sửa hoặc bổ sung

- Ưu tiên giải thích dữ liệu đã qua các lớp ngay sau P2641 và phần Gold P2682–2685, thêm vai trò bridge, iso_year, đối chứng khóa và cách tránh nhân dòng. Đối soát nguồn tuyển sinh, năm đăng và ngày thu thập.
- Đồng bộ tên silver_process tại P629 và P637 với P2691. Đồng bộ ảnh DAG, bằng chứng triển khai 4.1 và kết quả NER tại P2525. Cập nhật giới hạn và nghiệm thu theo năm mục tiêu. Bổ sung các nguồn thực sự được dùng. Làm mới danh mục hình, bảng và mục lục sau khi chốt bản in.

### P2 — Cải thiện nếu cần

- Soát nhãn MSSV, dấu câu, thuật ngữ, dòng chữ thừa, cách trình bày công thức và chú thích tạm. Xem lại trang trắng, độ rõ hình và các bảng ngắt trang. Giảm lặp giữa lý thuyết đa nhãn và phần mô hình đã chọn. Giữ nguyên dàn ý, không tự đổi tên hoặc số tiêu đề.

### KEEP — Không cần chỉnh sửa

- Giữ nguyên mục 4.2 và 14 hình người dùng đã hoàn thiện, đặc biệt cách phân biệt nguồn, mẫu số, kỳ, đơn vị và giới hạn suy luận. Giữ khung bốn chương, nguyên lý phân tầng, 13 bảng Gold khớp hoàn toàn ở mức tên và kiểu, logic xử lý chỉ tiêu chung, ví dụ chuẩn hóa kinh tế, quy trình tracker, các giới hạn có bằng chứng và hướng phát triển ở P2881–2882.
