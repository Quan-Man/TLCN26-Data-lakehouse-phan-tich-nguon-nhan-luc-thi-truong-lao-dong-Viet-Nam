# Kịch bản bảo vệ · 15 phút

Thời lượng dự kiến gồm demo ngắn với bốn màn hình mở sẵn. Hỏi đáp tính riêng.

## 01 · Xây dựng Data Lakehouse phân tích nguồn nhân lực và thị trường lao động tại Việt Nam

**00:00 – 00:24** · 24 giây

Kính thưa quý thầy cô, nhóm em xin trình bày đề tài xây dựng Data Lakehouse phân tích nguồn nhân lực và thị trường lao động tại Việt Nam. Nhóm muốn trả lời một câu hỏi thực tế. Khi nhìn vào một con số trên Dashboard, chúng ta có thể kiểm tra nó được tính từ những dữ liệu nào không?

## 02 · Nội dung trình bày

**00:24 – 00:40** · 16 giây

Nhóm sẽ đi từ vấn đề và cơ sở lý thuyết đến thiết kế hệ thống. Sau phần kiểm chứng dữ liệu và mô hình, chúng em trình bày các phát hiện, minh họa cách truy vấn rồi kết luận. Trước hết, vì sao cần một nền tảng chung?

## 03 · Ba nguồn dữ liệu khó đối chiếu trực tiếp

**00:40 – 01:11** · 31 giây

Nhu cầu tuyển dụng thay đổi theo từng đợt đăng tin. Trong khi đó, trường công bố kế hoạch theo năm và cơ quan thống kê công bố theo từng chỉ tiêu. Cùng một địa phương có thể được ghi theo nhiều cách. Nếu ghép thủ công, ta dễ cộng lặp hoặc so nhầm thời kỳ. Nhóm chọn tập trung dữ liệu và giữ lại cách tính để mỗi lần cập nhật đều có thể kiểm tra. Vậy sản phẩm cần làm được những gì?

## 04 · Mục tiêu, phạm vi và sản phẩm đầu ra

**01:11 – 01:39** · 28 giây

Nhóm xây dựng kho dữ liệu theo lô cho ba miền. Trên nền đó, chúng em trích xuất kỹ năng, tổ chức các bảng phân tích và thử dự báo lượng tin đăng. Câu hỏi xuyên suốt là ngành nào chiếm tỷ trọng khác nhau giữa tin đăng và chỉ tiêu tuyển sinh. Mẫu khảo sát có giới hạn nên cần giữ nguyên dấu vết từng nguồn. Đó là lý do nhóm lựa chọn kiến trúc sau.

## 05 · Vì sao nhóm chọn Data Lakehouse?

**01:39 – 02:12** · 33 giây

Kho dữ liệu truyền thống tổ chức bảng theo cấu trúc được thiết kế trước, rất thuận tiện cho báo cáo. Hồ dữ liệu linh hoạt hơn khi tiếp nhận tệp và văn bản. Nhóm cần cả hai khả năng. Lakehouse cho phép giữ tệp trên kho đối tượng và quản lý các bảng phân tích bằng Delta Lake. Nhờ đó, từ kết quả truy vấn chúng em có thể quay lại dữ liệu nguồn. Bên trong kho, nhóm chia công việc thành ba tầng.

## 06 · Ba tầng Medallion qua ví dụ về lương

**02:12 – 02:44** · 32 giây

Ở Bronze, nhóm giữ chuỗi lương như nguồn đăng. Silver tách hai cận và chuẩn hóa đơn vị. Nếu tin chỉ ghi thỏa thuận, chương trình giữ trạng thái chưa xác định. Thay bằng số không sẽ kéo lệch phân bố. Gold lưu trung điểm theo từng tin đủ điều kiện. Khi người dùng chọn một nhóm, Trino mới tính trung vị trên nhóm đó. Các công nghệ nào đảm nhiệm từng bước?

## 07 · Công nghệ và trách nhiệm trong hệ thống

**02:44 – 03:16** · 32 giây

Docker Compose tổ chức các dịch vụ trên máy triển khai. Python đảm nhận thu thập tin và xử lý văn bản, còn Spark xử lý các phép biến đổi bảng. MinIO lưu dữ liệu, Delta Lake quản lý phiên bản bảng. Trino tra cứu siêu dữ liệu qua Hive Metastore trước khi đọc bảng cho Superset. Airflow quản lý tiến trình chạy. Em xin đi sâu vào phần biến văn bản tự do thành dữ liệu có cấu trúc.

## 08 · Từ ngữ cảnh đến thực thể kỹ năng

**03:16 – 03:53** · 37 giây

Xử lý ngôn ngữ tự nhiên, gọi tắt là NLP, giúp máy khai thác văn bản. Ở đây, nhận diện thực thể hay NER cần tìm đúng cụm từ và loại kỹ năng. XLM-RoBERTa dùng bộ mã hóa Transformer để xét ngữ cảnh. Với nhãn BIO, B mở đầu một cụm, I tiếp nối và O nằm ngoài. Sau khi biết ranh giới, nhóm dùng độ tương đồng cosin giữa các vector để đối chiếu các tên cùng loại. Bây giờ em đặt bước này vào luồng chung.

## 09 · Kiến trúc tổng thể Data Lakehouse

**03:53 – 04:40** · 47 giây

Trên hình, hàng giữa cho thấy đường đi của dữ liệu. Trình thu thập và tác vụ nạp đưa dữ liệu vào Bronze. Python và Spark xử lý để tạo Silver, rồi xây dựng các bảng Gold. Trino đọc Gold để trả kết quả cho Superset. Chiều yêu cầu truy vấn đi ngược lại, bắt đầu ở Superset. Khi cần vị trí và cấu trúc bảng, Trino hỏi Hive Metastore, còn PostgreSQL lưu siêu dữ liệu cho Metastore. Airflow điều phối các tác vụ, không vận chuyển dữ liệu qua từng nút. Đầu vào cụ thể của luồng này gồm những gì?

## 10 · Nguồn, thời gian và cách thu thập

**04:40 – 05:12** · 32 giây

Hai trang tuyển dụng được thu thập năm 2026 nhưng có những tin đăng từ năm 2025. Vì vậy, nhóm tách ngày thu thập và ngày đăng. Ở phía đào tạo, chúng em tổng hợp hồ sơ của 21 trường. Dữ liệu thống kê lấy từ PX-Web, trong đó mỗi chỉ tiêu có đơn vị và kỳ riêng. Từ ba dạng đầu vào này, bước đầu tiên là lưu lại dữ liệu gốc.

## 11 · Bronze giữ dấu vết của từng lô

**05:12 – 05:41** · 29 giây

Đây là hình MinIO của dự án. Ở nhánh tin đăng, trình thu thập ghi từng phần Parquet, một định dạng lưu theo cột. File Tracker đánh dấu tệp đã xử lý. Hai nhánh CSV đi vào bảng Delta. Một tệp mới vẫn có thể chứa tin cũ. Vì vậy bước tiếp theo phải hợp nhất với snapshot, tức trạng thái dữ liệu đã lưu ở lần trước.

## 12 · Silver chuẩn hóa trước khi hợp nhất

**05:41 – 06:21** · 40 giây

Nhóm chuẩn hóa tên doanh nghiệp, mã địa phương, ngày đăng và khoảng lương. Nếu thiếu mã tuyển dụng, quy tắc đối sánh còn xét chức danh, nội dung và thời gian. Từ 19.596 quan sát còn 17.430 tin tại Silver. Với thống kê, một hàng có nhiều cột năm được tách thành từng quan sát có đơn vị. Với tuyển sinh, nhóm xác định các dòng chung chỉ tiêu để Gold chỉ cộng một lần. Còn kỹ năng thì phần lớn nằm trong mô tả và yêu cầu công việc.

## 13 · Quy trình trích xuất và chuẩn hóa kỹ năng

**06:21 – 07:05** · 44 giây

Văn bản được tách thành token, tức các đơn vị nhỏ mà mô hình xử lý. Hai cửa sổ liền kề chồng 64 token để hạn chế cắt cụm từ. Từ nhãn BIO và vị trí ký tự, nhóm khôi phục đoạn gốc rồi so tên cùng loại. Chuyên môn là năng lực như dùng Python, còn kỹ năng mềm ví dụ như làm việc nhóm. Ngoại ngữ là loại riêng trong Gold, ngoài hai loại NER học. Sau khi loại cặp trùng, nhóm lưu các liên kết thế nào?

## 14 · Gold tổ chức dữ liệu theo mức chi tiết

**07:05 – 07:51** · 46 giây

Nhóm dùng mô hình chòm sao sự kiện, trong đó nhiều bảng sự kiện có thể dùng chung chiều thời gian và địa phương. Mức chi tiết, hay grain, là ý nghĩa của một dòng. Một tin có thể tạo nhiều cặp tin và kỹ năng, đồng thời gắn nhiều nơi làm việc. Nối cả hai nhánh rồi đếm dòng sẽ nhân số tin. Nhóm chọn đúng bảng theo câu hỏi và đếm mã tin phân biệt. Khi so lương với thu nhập, từng nguồn được tổng hợp riêng trước khi ghép. Việc xây dựng các bảng này cần chạy theo thứ tự.

## 15 · Điều phối tác vụ và xác nhận phiên bản

**07:51 – 08:31** · 40 giây

Airflow mô tả quan hệ phụ thuộc bằng đồ thị tác vụ, gọi là DAG. Hai nút xanh trong ảnh là bước xây dựng và kiểm tra Silver của tin đăng. Nhật ký bên dưới thuộc bước kiểm tra thống kê. Tại Gold, trong tác vụ xử lý tin, chương trình so lại con trỏ snapshot trước từng bước và dừng nếu phiên bản đầu vào đổi. Chỉ sau khi các kiểm tra hoàn tất mới xác nhận phiên bản. Từ các lần chạy này, nhóm đánh giá chất lượng dữ liệu ra sao?

## 16 · Đối soát số tin và chất lượng khóa

**08:31 – 09:13** · 42 giây

Sau khi hợp nhất 2.166 quan sát trùng, Silver còn 17.430 tin. Khi cập nhật theo định danh bằng MERGE, Gold giữ thêm 78 tin lịch sử đã đối soát nên có 17.508 tin. Kiểm tra lại cho thấy 137.143 cặp tin và kỹ năng đều phân biệt và khớp tham chiếu. Tuy nhiên, một khóa có thể dẫn đến dòng chưa xác định. Vì thế khi phân tích địa phương hoặc thời gian, mẫu hợp lệ vẫn nhỏ hơn. Với mô hình trích xuất, nhóm kiểm tra bằng một phép đo khác.

## 17 · NER đạt F1 68,56% trên tập xác thực

**09:13 – 09:54** · 41 giây

Trong 1.112 dự đoán có 664 thực thể đúng cả ranh giới lẫn loại. Đó là cách tính Precision. Chia 664 cho 825 thực thể chuẩn cho ta Recall. F1 là trung bình điều hòa của hai chỉ số. Kỹ năng chuyên môn có 376 trong 448 dự đoán dư, nên nhóm cần ưu tiên kiểm tra thuật ngữ và ranh giới cụm từ. Đây là kết quả xác thực, chưa có điểm kiểm thử độc lập. Sau phần đánh giá, em xin chuyển sang khai thác dữ liệu.

## 18 · Dashboard và phạm vi của bốn KPI

**09:54 – 10:29** · 35 giây

Đây là ảnh V7.2 từ phiên Superset tạm kết nối Trino. Số tin được đếm theo mã phân biệt. Mã nhà tuyển dụng phụ thuộc tên đã chuẩn hóa và nguồn nên cùng một đơn vị có thể có nhiều mã. Chỉ 9.498 tin có trung điểm lương, tức khoảng 54 phần trăm toàn mẫu. Trung vị xấp xỉ 16,93 triệu đồng mô tả phần này. Nhóm chưa xác minh được kỳ trả thống nhất. Trước khi đọc tin đăng, chúng em dùng thống kê cả nước làm bối cảnh.

## 19 · Hai ngành tiến gần nhau về tỷ trọng lao động

**10:29 – 11:01** · 32 giây

Nhóm lấy tỷ trọng công bố cho cả nước, tránh cộng tỷ lệ địa phương. Trong mười năm, tỷ trọng nông nghiệp, lâm nghiệp và thủy sản giảm, còn chế biến, chế tạo tăng. Khoảng cách từ gần 28 điểm phần trăm thu hẹp còn dưới hai điểm. Điều này cho thấy vai trò tương đối của hai ngành thay đổi, nhưng không xác định được từng người đã chuyển nghề ra sao. Mẫu tin trực tuyến có phạm vi khác.

## 20 · Hai đô thị chiếm 59,47% số tin trong kho

**11:01 – 11:38** · 37 giây

TP.HCM và Hà Nội có 10.412 trong 17.508 tin toàn kỳ. Theo nhãn nghề đề xuất, chuyên viên khách hàng cá nhân đứng đầu với 951 tin, trong 10.046 tin đã có đề xuất. Với lương năm 2025, nhóm chỉ giữ nơi có ít nhất mười mẫu và ghép được thống kê. Ba địa phương cùng trung vị 15 triệu có thu nhập khác nhau. Kỳ trả chưa thống nhất nên không thể lấy hiệu. Vậy kỹ năng nào phổ biến?

## 21 · Giao tiếp dẫn đầu với 7.426 tin đề cập

**11:38 – 12:14** · 36 giây

Chuyên môn chiếm hơn 72 phần trăm số liên kết. Nhưng khi xét từng tên kỹ năng, giao tiếp lại xuất hiện trong nhiều tin nhất. Mỗi tin chỉ tính một lần cho mỗi tên. Có 17.204 tin có kỹ năng, tương đương độ phủ 98,26%. Đây không phải độ chính xác của NER. Người học và nhà trường có thể dùng kết quả để rà soát kỹ năng cần thực hành, rồi kiểm tra yêu cầu cụ thể theo nghề. Một lần đề cập chưa chắc là bắt buộc. Bây giờ ta đối chiếu hai nguồn theo ngành.

## 22 · Đào tạo, cơ cấu tin đăng và giới hạn dự báo

**12:14 – 13:09** · 55 giây

Trong 21 trường, tổng chỉ tiêu tăng hơn 36%. Năm 2025 có 957 tin từ một nguồn, trong đó 785 tin gán được nhóm ngành. Trên tám nhóm chung, tỷ trọng kỹ thuật và công nghệ trong tin đăng cao hơn tỷ trọng chỉ tiêu 22,18 điểm phần trăm. Đây chưa phải mức thiếu nhân lực. Bên phải là dự báo của nhóm ngành này từ 21 tin tháng gốc lên khoảng 22 tin tháng một. Khi đánh giá chung, sai số tuyệt đối trung bình của phương pháp trung bình ba tháng cao hơn cách giữ nguyên tháng cuối. Lịch sử còn ngắn. Em xin demo cách kiểm tra số tin.

## 23 · Demo trực tiếp · Kiểm tra tổng số tin

**13:09 – 14:04** · 55 giây

Em mở vùng Bronze trên MinIO, kiểm tra lần chạy Silver trong Airflow, rồi dùng Trino đếm mã tin phân biệt tại Gold. Cuối cùng, em đối chiếu KPI tổng tin trên Superset khi đã bỏ bộ lọc. Ảnh V7.2 trước đó được chụp từ phiên riêng. Nếu con số trên màn hình khác 17.508, em sẽ kiểm tra phiên bản và phạm vi dữ liệu trước khi kết luận. Em xin tổng kết kết quả của nhóm.

## 24 · Kết quả, hạn chế và hướng phát triển

**14:04 – 14:40** · 36 giây

Nhóm đã kết nối ba nguồn, đưa kỹ năng về dạng có thể truy vấn và xây dựng Dashboard. Để tăng tính đại diện, cần thu thập đều ở nhiều nguồn hơn. Mô hình NER cần tập kiểm thử độc lập, còn dự báo cần thêm lịch sử. Về vận hành, mã đích trong DAG tổng chưa khớp các DAG thành phần. Nhóm cần đồng bộ và kiểm thử toàn chuỗi trước khi xác nhận lịch tự động. Em xin kết lại bằng giá trị chính của hệ thống.

## 25 · Từ dữ liệu phân tán đến kết quả có thể đối soát

**14:40 – 15:00** · 20 giây

Giá trị của nền tảng là đưa dữ liệu phân tán về cùng một nơi mà vẫn giải thích được nguồn, đơn vị và phạm vi của từng kết quả. Xin chân thành cảm ơn quý thầy cô đã theo dõi và lắng nghe. Nhóm em xin đón nhận câu hỏi của Hội đồng.
