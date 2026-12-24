# Kịch bản bảo vệ V4

20 slide · 15 phút 10 giây dự kiến, chưa tính hỏi đáp. Mốc thời gian tính từ lúc bắt đầu. Dành một nhịp dừng cho hình ở slide 04, 11 và 17. Nội dung lời nói trùng với phần ghi chú trong PowerPoint.

## 01 · Xây dựng Data Lakehouse phân tích nguồn nhân lực và thị trường lao động tại Việt Nam

**00:00 – 00:30** · 30 giây

Kính thưa Hội đồng, nhóm em xin trình bày đề tài xây dựng Data Lakehouse phân tích nguồn nhân lực và thị trường lao động tại Việt Nam. Sản phẩm chính của nhóm là một hệ thống đưa dữ liệu từ nhiều nguồn về cùng một nơi, đồng thời cho phép lần ngược từ một con số trên biểu đồ về các bản ghi tạo ra nó. Em xin bắt đầu bằng một câu hỏi thực tế.

## 02 · Đối chiếu đào tạo với tuyển dụng

**00:30 – 01:10** · 40 giây

Giả sử một doanh nghiệp đăng một tin để tuyển cả đội kỹ thuật. Nếu đem số tin trừ cho số chỉ tiêu tuyển sinh, ta sẽ bỏ qua việc một tin có thể tuyển nhiều người, còn chỉ tiêu chỉ là kế hoạch tiếp nhận. Vì thế, nhóm thu hẹp câu hỏi. Trong cùng một năm, tỷ trọng của từng ngành trong mẫu tin đăng có giống tỷ trọng ngành đó trong kế hoạch tuyển sinh hay không? Để trả lời, trước hết cần xác định phạm vi từng nguồn.

## 03 · Ba nguồn dữ liệu, ba cách ghi nhận

**01:10 – 01:50** · 40 giây

Nhóm thu thập tin từ CareerViet và Timviec365 trong năm 2026. Trong số đó có những tin đăng từ năm trước. Ở phía giáo dục, nhóm tổng hợp thông tin tuyển sinh của 21 trường trong tám năm. Dữ liệu từ Cục Thống kê cung cấp thêm bối cảnh kinh tế và lao động. Chúng em giữ riêng ngày thu thập, ngày đăng và kỳ thống kê. Bước tiếp theo là thiết kế một nơi lưu được cả dữ liệu gốc lẫn bảng đã chuẩn hóa.

## 04 · Kiến trúc Data Lakehouse

**01:50 – 02:50** · 60 giây

Lakehouse kết hợp lưu trữ tệp với cách quản lý và truy vấn theo bảng. Ở đây MinIO lưu đối tượng, còn Delta Lake quản lý phiên bản cho các bảng Delta. Nhóm tổ chức dữ liệu theo kiến trúc Medallion gồm ba tầng. Bronze giữ dữ liệu nguồn, Silver chuẩn hóa và Gold phục vụ phân tích. Python xử lý tin và văn bản, Spark xử lý các phép biến đổi bảng. Khi người dùng mở Superset, Trino tra thông tin bảng qua Hive Metastore rồi đọc dữ liệu trên MinIO. PostgreSQL lưu siêu dữ liệu cho Metastore. Airflow điều phối tác vụ. Em sẽ đi theo một lô tin để minh họa phần ghi.

## 05 · Bronze lưu dấu vết từng lô dữ liệu

**02:50 – 03:30** · 40 giây

Đây là ảnh MinIO trong báo cáo. Ở nhánh tuyển dụng, trình thu thập ghi dữ liệu theo từng phần Parquet, tức định dạng tệp tổ chức theo cột. Bộ theo dõi tệp giúp nhận biết phần nào đã được xử lý. Hai nhánh còn lại nạp dữ liệu CSV vào bảng Delta. Tuy nhiên, một tệp mới có thể chứa tin đã gặp trước đây. Vậy làm sao để số tin không tăng giả qua mỗi lần nạp?

## 06 · Từ 19.596 quan sát đến 17.508 tin

**03:30 – 04:18** · 48 giây

Nhóm tạo định danh từ nguồn và mã gốc hoặc đường dẫn. Khi thiếu mã tuyển dụng, chương trình xét thêm chức danh, nội dung và khoảng thời gian. Trong đợt đối soát tháng 12, 19.596 quan sát tích lũy được hợp nhất còn 17.430 tin tại Silver. Snapshot là ảnh chụp trạng thái dữ liệu ở một thời điểm. Khi đối chiếu snapshot cũ, nhóm tìm được 78 tin lịch sử còn lưu ở Gold. Vì vậy hai tầng khác nhau đúng 78 tin. Với thống kê, sự thay đổi số dòng lại có nguyên nhân khác.

## 07 · Chuẩn hóa bảng thống kê theo năm

**04:18 – 05:00** · 42 giây

Trong bảng nguồn, lực lượng lao động Hà Nội của nhiều năm nằm trên cùng một hàng. Nhóm đưa năm xuống thành một cột và gắn từng giá trị với mã chỉ tiêu, đơn vị và địa phương. Một dòng ví dụ trở thành 11 quan sát, ở đây em chỉ trích ba năm. Cách chuyển này giải thích vì sao 805 dòng đầu vào tạo ra gần chín nghìn quan sát. Với tỷ lệ, nhóm giữ quy tắc không cộng trực tiếp. Còn khi cộng chỉ tiêu tuyển sinh, phải xử lý một dạng trùng khác.

## 08 · Một nhóm 12 dòng chỉ đóng góp 150 chỉ tiêu

**05:00 – 05:42** · 42 giây

Trong hồ sơ 2026 có một nhóm 12 dòng cùng sử dụng 150 chỉ tiêu. Nếu lặp con số này trên từng dòng rồi cộng thì kết quả sẽ bị thổi phồng. Ở Gold, chỉ dòng đại diện đóng góp phần chung. Cộng với 101.658 chỉ tiêu riêng, nhóm xác định được 101.808 chỉ tiêu. Bốn dòng chưa biết phần đóng góp vẫn được giữ là thiếu. Sau khi xử lý các con số có cấu trúc, chúng em quay lại phần khó hơn của tin đăng, đó là văn bản.

## 09 · Trích xuất kỹ năng từ văn bản tuyển dụng

**05:42 – 06:32** · 50 giây

Nhận diện thực thể, viết tắt là NER, giúp tìm chính xác đoạn nào đang nói về kỹ năng. Nhóm dùng XLM-RoBERTa Large với nhãn đánh dấu đầu cụm, phần tiếp theo và phần bên ngoài. Ví dụ Python là kỹ năng chuyên môn, còn làm việc nhóm là kỹ năng mềm. Sau nhận diện, chương trình biểu diễn tên bằng vector và so độ tương đồng trong cùng loại để chọn tên đại diện. Các cặp tin và kỹ năng trùng được loại trước khi thống kê. Để biết mô hình nhận diện tốt đến đâu, nhóm chấm cả vị trí lẫn loại kỹ năng.

## 10 · NER đạt F1 68,56% trên tập xác thực

**06:32 – 07:18** · 46 giây

Nhóm dùng 500 văn bản để huấn luyện và 84 văn bản để xác thực. Dự đoán chỉ đúng nếu khớp cả ranh giới và loại. Trong 1.112 dự đoán, 664 khớp nhãn chuẩn. Đó là cách tính độ chính xác của các dự đoán. So với 825 thực thể chuẩn, mô hình tìm lại được hơn 80 phần trăm. F1 là trung bình điều hòa của hai tỷ lệ này. Trong 448 dự đoán dư, 376 thuộc kỹ năng chuyên môn. Đây là nơi cần ưu tiên rà nhãn. Kết quả nhận diện được lưu thế nào để có thể đếm lại?

## 11 · Mô hình Gold giữ đúng đơn vị từng bảng

**07:18 – 08:20** · 62 giây

Gold dùng mô hình chòm sao sự kiện, nghĩa là nhiều bảng ghi nhận nghiệp vụ có thể dùng chung các bảng chiều mô tả thời gian và địa phương. Mức chi tiết của một dòng gọi là grain. Bảng tin giữ một dòng cho mỗi tin. Bảng kỹ năng cho phép một tin có nhiều dòng, mỗi dòng ứng với một kỹ năng. Tương tự, bảng nối địa điểm lưu quan hệ với nơi làm việc. Nếu nối cả hai nhánh rồi đếm dòng, số tin có thể bị nhân lên. Vì vậy nhóm chọn bảng theo câu hỏi và tổng hợp từng nguồn trước khi ghép. Quy tắc này cần được bảo vệ khi các tác vụ chạy lại.

## 12 · Điều phối và kiểm tra từng bước bằng Airflow

**08:20 – 09:11** · 51 giây

Airflow biểu diễn phụ thuộc giữa các tác vụ bằng đồ thị có hướng, gọi là DAG. Ảnh này ghi lại hai tác vụ đầu của Silver. Mỗi nhánh đều có bước xây dựng rồi kiểm tra. Ở Gold, trong một tác vụ xử lý tin, chương trình kiểm tra con trỏ snapshot trước từng bước. Nếu Silver thay đổi giữa chừng, tác vụ dừng để tránh trộn dữ liệu. Khi các bước gồm cả kiểm tra nhánh nghề nghiệp hoàn tất, chương trình mới xác nhận phiên bản đầu vào. Vậy một lần kiểm tra thành công có nghĩa dữ liệu đã đầy đủ chưa?

## 13 · Khóa hợp lệ vẫn có thể trỏ đến dữ liệu thiếu

**09:11 – 09:55** · 44 giây

Báo cáo kiểm tra Silver ngày 23 tháng 12 ghi nhận không có lỗi chặn, nhưng vẫn còn hơn hai nghìn cảnh báo. Ở Gold, nhóm kiểm tra lại hơn 137 nghìn cặp tin và kỹ năng. Mỗi cặp đều có khóa tham chiếu tương ứng. Tuy nhiên một khóa có thể dẫn đến dòng địa phương chưa xác định. Vì vậy, 1.792 tin vẫn thiếu địa phương chính. Mỗi phép phân tích phải xác định tập tin dùng được. Trên Dashboard, điều này thể hiện rõ nhất ở chỉ số lương.

## 14 · Dashboard truy vấn Gold qua Trino

**09:55 – 10:38** · 43 giây

Trong Superset, nhóm định nghĩa tập dữ liệu ảo bằng câu truy vấn để nhiều biểu đồ dùng lại. Tổng số tin dựa trên mã tin phân biệt. Mã doanh nghiệp phụ thuộc nguồn nên cùng một doanh nghiệp có thể có nhiều mã. Với lương, chỉ hơn một nửa số tin xác định được trung điểm. Trung vị xấp xỉ 16,93 triệu đồng chỉ mô tả phần này. Nhóm chưa xác minh kỳ trả thống nhất nên không gắn đơn vị theo tháng. Với kỹ năng, đơn vị đếm lại thay đổi.

## 15 · Giao tiếp xuất hiện trong 7.426 tin

**10:38 – 11:22** · 44 giây

Một tin nhắc Excel nhiều lần vẫn chỉ đóng góp một lần cho Excel. Khi đếm theo cách này trên dữ liệu Gold hiện tại, giao tiếp xuất hiện trong 7.426 tin, tiếp theo là Excel. Kết quả này giúp người xem chọn kỹ năng cần khảo sát sâu hơn. Một lần đề cập chưa chắc là yêu cầu bắt buộc. Gần 98,3 phần trăm số tin có liên kết kỹ năng, nhưng tỷ lệ ấy chỉ đo độ phủ. Để so sánh nhóm ngành, chúng em dùng một bước phân loại riêng.

## 16 · Xác định phạm vi đối chiếu năm 2025

**11:22 – 12:11** · 49 giây

Trở lại câu hỏi mở đầu. Trong năm đăng 2025 có 957 tin và cả 957 đều từ Timviec365. Quy tắc dựa trên tiêu đề gán được 785 tin vào nhóm ngành. Đây là quy tắc khác với nhận diện kỹ năng. Bên đào tạo, nhóm lấy chỉ tiêu trực tiếp của tám nhóm chung, loại 240 chỉ tiêu sức khỏe ngoài phạm vi. Mỗi bên chia cho tổng của chính mình. Kết quả được lưu theo mã lần chạy để có thể đối chiếu lại. Vậy hai tỷ trọng khác nhau bao nhiêu?

## 17 · Kỹ thuật và công nghệ chiếm tỷ trọng lớn hơn trong mẫu tin

**12:11 – 13:04** · 53 giây

Cứ 100 tin đã phân nhóm thì khoảng 56 tin thuộc kỹ thuật và công nghệ. Trong 100 chỉ tiêu đối chiếu, nhóm ngành này chiếm khoảng 34. Chênh lệch là 22,18 điểm phần trăm. Với khoa học xã hội, tỷ trọng tin lại thấp hơn tỷ trọng chỉ tiêu. Kết quả giúp chọn nhóm ngành cần tìm hiểu thêm. Chúng em không thể suy ra số kỹ sư còn thiếu vì một bên là tin đăng, bên kia là kế hoạch tuyển sinh. Nếu tiếp tục dùng dữ liệu này để dự báo, cần kiểm tra độ ổn định thế nào?

## 18 · Giữ số tin tháng cuối cho sai số kiểm thử thấp nhất

**13:04 – 13:51** · 47 giây

Nhóm thử dự báo số tin theo nhóm ngành trước một tháng. MAE là sai số tuyệt đối trung bình, càng thấp càng tốt. Trên tập xác thực, trung bình ba tháng có sai số nhỏ nhất nên được chọn. Nhưng ở 16 quan sát kiểm thử được giữ riêng theo thời gian, cách dùng lại số tin tháng cuối lại tốt hơn. Mẫu còn ngắn và tin được thu thập muộn. Do đó, nhóm chỉ xem đây là thử nghiệm dự báo số tin trong mẫu. Những giới hạn này quyết định việc cần làm tiếp theo.

## 19 · Ba việc cần kiểm chứng tiếp

**13:51 – 14:34** · 43 giây

Ưu tiên đầu tiên là thu thập đều từ nhiều nguồn và kiểm tra lại hồ sơ trường, rồi đo xem chênh lệch theo ngành có ổn định không. Thứ hai, nhóm cần tập nhãn độc lập để đánh giá NER trên nguồn mới. Thứ ba, các mã DAG đích trong bộ điều phối tổng chưa khớp với các DAG thành phần trong dự án. Chúng em cần đồng bộ mã và chạy thử toàn chuỗi trước khi xác nhận lịch tự động. Em xin khép lại bằng phần đã làm được.

## 20 · Từ dữ liệu gốc đến kết quả có thể đối soát

**14:34 – 15:10** · 36 giây

Đóng góp của nhóm là xây dựng được một luồng dữ liệu có thể kiểm tra từ đầu đến cuối cho từng phép phân tích. Chúng em có thể giải thích vì sao Gold giữ thêm 78 tin, cách một kỹ năng được đếm và mẫu số nào tạo ra chênh lệch 22,18 điểm phần trăm. Nhờ vậy, người dùng có thể kiểm tra cả con số lẫn phạm vi sử dụng. Nhóm em xin cảm ơn Hội đồng và sẵn sàng trả lời câu hỏi.
