# Kịch bản bảo vệ · 25 slide

Thời lượng dự kiến 19:37, chưa tính hỏi đáp. Lời thoại và câu chuyển đã nằm trong phần Notes của mỗi slide.

## 01 · Xây dựng Data Lakehouse phân tích nguồn nhân lực và thị trường lao động tại Việt Nam

**00:00 – 00:30** · 30 giây

Kính thưa Hội đồng, nhóm em xin trình bày đề tài xây dựng Data Lakehouse phân tích nguồn nhân lực và thị trường lao động tại Việt Nam. Sản phẩm chính của nhóm là một hệ thống đưa dữ liệu từ nhiều nguồn về cùng một nơi, đồng thời cho phép lần ngược từ một con số trên biểu đồ về các bản ghi tạo ra nó. Em xin bắt đầu bằng một câu hỏi thực tế.

## 02 · Dữ liệu phân tán khiến việc đối chiếu dễ sai

**00:30 – 01:11** · 41 giây

Một tin tuyển dụng có thể tuyển cả một đội. Còn một trường có thể ghi cùng một chỉ tiêu trên nhiều dòng chương trình. Nếu chỉ ghép hai bảng rồi đếm, ngay cả phép cộng đơn giản cũng có thể cho kết quả sai. Khó khăn còn nằm ở chỗ tên địa phương, thời gian và đơn vị đo được ghi khác nhau giữa các nguồn. Vì vậy, trước khi làm biểu đồ, nhóm phải xác định mục tiêu của hệ thống và phạm vi so sánh.

## 03 · Mục tiêu và phạm vi nghiên cứu

**01:11 – 01:51** · 40 giây

Nhóm đặt ra ba câu hỏi. Làm sao để nạp thêm một lô dữ liệu mà vẫn biết tin nào đã xuất hiện? Làm sao để biến yêu cầu kỹ năng trong văn bản thành dữ liệu có thể thống kê? Và khi đặt đào tạo cạnh tuyển dụng, hai tỷ trọng phải tính trên tập nào? Để giải quyết, nhóm xây dựng một kho xử lý theo lô và kiểm tra kết quả bằng những phép phân tích cụ thể. Trước hết, em xin giới thiệu ba nguồn đầu vào.

## 04 · Ba nguồn dữ liệu, ba cách ghi nhận

**01:51 – 02:31** · 40 giây

Nhóm thu thập tin từ CareerViet và Timviec365 trong năm 2026. Trong số đó có những tin đăng từ năm trước. Ở phía giáo dục, nhóm tổng hợp thông tin tuyển sinh của 21 trường trong tám năm. Dữ liệu từ Cục Thống kê cung cấp thêm bối cảnh kinh tế và lao động. Chúng em giữ riêng ngày thu thập, ngày đăng và kỳ thống kê. Bước tiếp theo là thiết kế một nơi lưu được cả dữ liệu gốc lẫn bảng đã chuẩn hóa.

## 05 · Kiến trúc Data Lakehouse

**02:31 – 03:31** · 60 giây

Lakehouse kết hợp lưu trữ tệp với cách quản lý và truy vấn theo bảng. Ở đây MinIO lưu đối tượng, còn Delta Lake quản lý phiên bản cho các bảng Delta. Nhóm tổ chức dữ liệu theo kiến trúc Medallion gồm ba tầng. Bronze giữ dữ liệu nguồn, Silver chuẩn hóa và Gold phục vụ phân tích. Python xử lý tin và văn bản, Spark xử lý các phép biến đổi bảng. Khi người dùng mở Superset, Trino tra thông tin bảng qua Hive Metastore rồi đọc dữ liệu trên MinIO. PostgreSQL lưu siêu dữ liệu cho Metastore. Airflow điều phối tác vụ. Các thành phần ấy được bố trí và vận hành như thế nào trên máy triển khai?

## 06 · Môi trường triển khai và vai trò công nghệ

**03:31 – 04:14** · 43 giây

Nhóm dùng Docker Compose để tổ chức các dịch vụ trên máy cục bộ. Khi đối soát, có tám dịch vụ đang chạy, trong đó Airflow tách bộ lập lịch và giao diện. Python xử lý văn bản tin tuyển dụng. Spark đọc và biến đổi bảng qua kết nối S3A tới MinIO. Spark dùng chung môi trường thực thi với Airflow nên không cần suy ra có một cụm Spark độc lập. Streamlit cũng đang chạy, còn phần phân tích trong bài này theo cấu hình Superset. Em xin minh họa cách các tầng phối hợp bằng một trường lương.

## 07 · Một trường lương đi qua ba tầng Medallion

**04:14 – 04:56** · 42 giây

Ở Bronze, nhóm giữ chuỗi lương như nguồn đăng. Sang Silver, chương trình tách hai cận, kiểm tra đơn vị và tính trung điểm khi đủ thông tin. Lương thỏa thuận được giữ ở trạng thái chưa xác định, vì nếu thay bằng số không thì phân bố lương sẽ lệch. Gold giữ trung điểm theo từng tin. Khi truy vấn, Superset mới yêu cầu Trino tính trung vị cho tập đang xét. Muốn kiểm tra một giá trị bất thường, chúng em có thể quay về lô đầu vào.

## 08 · Bronze lưu dấu vết từng lô dữ liệu

**04:56 – 05:35** · 39 giây

Đây là ảnh MinIO trong báo cáo. Ở nhánh tuyển dụng, trình thu thập ghi dữ liệu theo từng phần Parquet, tức định dạng tệp tổ chức theo cột. Bộ theo dõi tệp giúp nhận biết phần nào đã được xử lý. Hai nhánh còn lại nạp dữ liệu CSV vào bảng Delta. Tuy nhiên, một tệp mới có thể chứa tin đã gặp trước đây. Vậy làm sao để số tin không tăng giả qua mỗi lần nạp?

## 09 · Từ 19.596 quan sát đến 17.508 tin

**05:35 – 06:24** · 49 giây

Nhóm tạo định danh từ nguồn và mã gốc hoặc đường dẫn. Nhóm làm sạch tên doanh nghiệp, địa điểm và trường lương. Khi thiếu mã tuyển dụng, chương trình xét thêm chức danh, nội dung và khoảng thời gian. Trong đợt đối soát tháng 12, 19.596 quan sát tích lũy được hợp nhất còn 17.430 tin tại Silver. Snapshot là ảnh chụp trạng thái dữ liệu ở một thời điểm. Khi đối chiếu snapshot cũ, nhóm tìm được 78 tin lịch sử còn lưu ở Gold. Vì vậy hai tầng khác nhau đúng 78 tin. Với thống kê, sự thay đổi số dòng lại có nguyên nhân khác.

## 10 · Chuẩn hóa đơn vị trước khi tổng hợp

**06:24 – 07:20** · 56 giây

Từ 805 dòng dữ liệu gốc, nhóm tách được 8.976 quan sát. Em lấy ví dụ lực lượng lao động Hà Nội. Một hàng có nhiều cột năm được tách thành từng quan sát. Mỗi quan sát giữ mã địa phương, năm, chỉ tiêu và đơn vị. Nhờ đó, nhóm có thể phân biệt nghìn người với tỷ lệ phần trăm, tránh cộng tỷ lệ giữa các tỉnh. Bên tuyển sinh, rủi ro lại là đếm trùng. Năm 2026 có 12 dòng cùng dùng 150 chỉ tiêu. Chỉ dòng đại diện được cộng phần chung. Tổng xác định được là 101.808, còn bốn dòng chưa biết giá trị. Sau hai ví dụ với bảng, em xin chuyển sang dữ liệu văn bản.

## 11 · Trích xuất kỹ năng từ văn bản tuyển dụng

**07:20 – 08:14** · 54 giây

Từ mô tả và yêu cầu công việc, nhóm cần tìm các cụm kỹ năng. Nhận diện thực thể, viết tắt là NER, giúp tìm chính xác đoạn nào đang nói về kỹ năng. Nhóm dùng XLM-RoBERTa Large với nhãn BIO. B đánh dấu đầu cụm, I là phần tiếp theo và O là phần bên ngoài. Ví dụ Python là kỹ năng chuyên môn, còn làm việc nhóm là kỹ năng mềm. Sau nhận diện, chương trình biểu diễn tên bằng vector và so độ tương đồng trong cùng loại để chọn tên đại diện. Các cặp tin và kỹ năng trùng được loại trước khi thống kê. Để biết mô hình nhận diện tốt đến đâu, nhóm chấm cả vị trí lẫn loại kỹ năng.

## 12 · NER đạt F1 68,56% trên tập xác thực

**08:14 – 09:01** · 47 giây

Nhóm tinh chỉnh XLM-RoBERTa Large, dùng 500 văn bản để huấn luyện và 84 văn bản để xác thực. Dự đoán chỉ đúng nếu khớp cả ranh giới và loại. Trong 1.112 dự đoán, 664 khớp nhãn chuẩn. Đó là cách tính độ chính xác của các dự đoán. So với 825 thực thể chuẩn, mô hình tìm lại được hơn 80 phần trăm. F1 là trung bình điều hòa của hai tỷ lệ này. Trong 448 dự đoán dư, 376 thuộc kỹ năng chuyên môn. Đây là nơi cần ưu tiên rà nhãn. Kết quả nhận diện được lưu thế nào để có thể đếm lại?

## 13 · Mô hình Gold giữ riêng từng loại sự kiện

**09:01 – 10:03** · 62 giây

Gold dùng mô hình chòm sao sự kiện, nghĩa là nhiều bảng ghi nhận nghiệp vụ có thể dùng chung các bảng chiều mô tả thời gian và địa phương. Mức chi tiết của một dòng gọi là grain. Bảng tin giữ một dòng cho mỗi tin. Bảng kỹ năng cho phép một tin có nhiều dòng, mỗi dòng ứng với một kỹ năng. Tương tự, bảng nối địa điểm lưu quan hệ với nơi làm việc. Nếu nối cả hai nhánh rồi đếm dòng, số tin có thể bị nhân lên. Vì vậy nhóm chọn bảng theo câu hỏi và tổng hợp từng nguồn trước khi ghép. Quy tắc này cần được bảo vệ khi các tác vụ chạy lại.

## 14 · Điều phối và kiểm tra từng bước bằng Airflow

**10:03 – 10:56** · 53 giây

Airflow biểu diễn phụ thuộc giữa các tác vụ bằng đồ thị có hướng, gọi là DAG. Ảnh này ghi lại hai tác vụ đầu của Silver. Hai ô xanh cho thấy hai tác vụ đã thành công trong lần chạy này. Mỗi nhánh đều có bước xây dựng rồi kiểm tra. Đoạn nhật ký bên dưới là bước kiểm tra thống kê riêng, ghi nhận 8.976 quan sát. Ở Gold, trong một tác vụ xử lý tin, chương trình kiểm tra con trỏ snapshot trước từng bước. Nếu Silver thay đổi giữa chừng, tác vụ dừng để tránh trộn dữ liệu. Khi các bước gồm cả kiểm tra nhánh nghề nghiệp hoàn tất, chương trình mới xác nhận phiên bản đầu vào. Vậy một lần kiểm tra thành công có nghĩa dữ liệu đã đầy đủ chưa?

## 15 · Khóa hợp lệ vẫn có thể trỏ đến dữ liệu thiếu

**10:56 – 11:40** · 44 giây

Báo cáo kiểm tra Silver ngày 23 tháng 12 ghi nhận không có lỗi chặn, nhưng vẫn còn hơn hai nghìn cảnh báo. Ở Gold, nhóm kiểm tra lại hơn 137 nghìn cặp tin và kỹ năng. Số cặp phân biệt bằng số dòng. Mỗi cặp đều có khóa tham chiếu tương ứng. Tuy nhiên một khóa có thể dẫn đến dòng địa phương chưa xác định. Vì vậy, 1.792 tin vẫn thiếu địa phương chính. Mỗi phép phân tích phải xác định tập tin dùng được. Trên Dashboard, điều này thể hiện rõ nhất ở chỉ số lương.

## 16 · Dashboard truy vấn Gold qua Trino

**11:40 – 12:25** · 45 giây

Cấu hình V7.2 có bốn KPI và sáu phần phân tích. Trong Superset, nhóm định nghĩa tập dữ liệu ảo bằng câu truy vấn để nhiều biểu đồ dùng lại. Tổng số tin dựa trên mã tin phân biệt. Mã doanh nghiệp phụ thuộc nguồn nên cùng một doanh nghiệp có thể có nhiều mã. Với lương, chỉ hơn một nửa số tin xác định được trung điểm. Trung vị xấp xỉ 16,93 triệu đồng chỉ mô tả phần này. Nhóm chưa xác minh kỳ trả thống nhất nên không gắn đơn vị theo tháng. Trước khi đọc các tin đăng, em xin đặt chúng trong bối cảnh lao động cả nước.

## 17 · Cơ cấu lao động thay đổi rõ trong mười năm

**12:25 – 13:10** · 45 giây

Năm 2025, có khoảng 52,47 triệu người có việc làm, tăng 3,40 triệu so với năm 2021. Với quy mô, nhóm cộng các địa phương và bỏ dòng tổng cả nước. Còn với cơ cấu, chúng em lấy trực tiếp tỷ trọng toàn quốc. Trong mười năm, nông, lâm nghiệp và thủy sản giảm tỷ trọng, còn chế biến, chế tạo tăng. Khoảng cách giữa hai ngành thu hẹp còn 1,91 điểm phần trăm. Đây là người đang làm việc. Tiếp theo, ta xem mẫu tin trực tuyến tập trung ở đâu.

## 18 · Hai đô thị chiếm 59,47% số tin thu thập

**13:10 – 13:58** · 48 giây

TP.HCM và Hà Nội có tổng cộng 10.412 tin. Mẫu số ở đây là toàn bộ 17.508 tin, kể cả tin chưa rõ địa phương. Nếu chỉ giữ tin xác định được địa phương, tỷ trọng tăng lên 66,25%. Ở góc độ nghề, nhóm chỉ xét 10.046 tin có nhãn đề xuất. Chuyên viên khách hàng cá nhân xuất hiện nhiều nhất trong phần dữ liệu này. Đây là kết quả phân loại thử nghiệm, còn chịu ảnh hưởng của nguồn và doanh nghiệp đăng nhiều tin. Khi phân tích lương, điều kiện chọn mẫu còn chặt hơn.

## 19 · Cùng mức lương đăng tuyển, thu nhập vẫn khác

**13:58 – 14:45** · 47 giây

Trong 957 tin đăng năm 2025, có 588 tin xác định được trung điểm lương. Nhóm giữ địa phương có ít nhất mười quan sát lương rồi ghép với thống kê thu nhập cùng năm. Còn lại 474 tin ở năm địa phương. TP.HCM, Bình Dương và Bắc Ninh có cùng trung vị đăng tuyển 15 triệu đồng nhưng thu nhập bình quân tháng khác nhau. Hai cột đo hai nhóm đối tượng, kỳ trả lương trên tin cũng chưa đồng nhất. Do đó không thể lấy hiệu làm phần chênh thực nhận. Ngoài lương, người tìm việc còn quan tâm đến kỹ năng.

## 20 · Giao tiếp xuất hiện trong 7.426 tin

**14:45 – 15:37** · 52 giây

Kỹ năng chuyên môn chiếm hơn 72 phần trăm số liên kết. Nhưng nếu xét từng kỹ năng, nhóm cần đếm số tin. Một tin nhắc Excel nhiều lần vẫn chỉ đóng góp một lần cho Excel. Khi đếm theo cách này trên dữ liệu Gold hiện tại, giao tiếp xuất hiện trong 7.426 tin, tiếp theo là Excel. Người tìm việc có thể dùng danh sách này để chọn kỹ năng cần rèn luyện, rồi đọc kỹ yêu cầu của từng vị trí. Một lần đề cập chưa chắc là yêu cầu bắt buộc. Gần 98,3 phần trăm số tin có liên kết kỹ năng, nhưng tỷ lệ ấy chỉ đo độ phủ. Từ phía tuyển dụng, em xin chuyển sang quy mô đào tạo của các trường.

## 21 · Chỉ tiêu tăng 36,07% trong giai đoạn 2019–2026

**15:37 – 16:20** · 43 giây

Tại 21 trường khảo sát, tổng chỉ tiêu xác định được tăng gần 27 nghìn trong giai đoạn này. Đường biểu diễn cho thấy mức tăng không đều. Năm 2023 chỉ tăng 21 chỉ tiêu so với năm trước. Đến năm 2026, ba nhóm ngành đứng đầu chiếm 73,49% tổng chỉ tiêu. Riêng kỹ thuật và công nghệ dẫn đầu về số lượng, dù tỷ trọng đã giảm từ 36,84% xuống 33,46%. Vậy nếu chọn cùng năm 2025, cơ cấu đào tạo khác cơ cấu tin đăng như thế nào?

## 22 · Kỹ thuật và công nghệ chiếm tỷ trọng lớn hơn trong mẫu tin

**16:20 – 17:25** · 65 giây

Cả 957 tin đăng năm 2025 đều từ Timviec365. Quy tắc dựa trên tiêu đề gán được 785 tin vào nhóm ngành. Quy tắc này độc lập với nhãn nghề đề xuất và nhận diện kỹ năng. Phía tuyển sinh có 92.925 chỉ tiêu trực tiếp trong tám nhóm chung, sau khi loại 240 chỉ tiêu sức khỏe. Mỗi bên được chia cho tổng riêng. Kỹ thuật và công nghệ chiếm khoảng 56 phần trăm số tin và 34 phần trăm chỉ tiêu. Chênh lệch là 22,18 điểm phần trăm. Với khoa học xã hội, tỷ trọng tin lại thấp hơn tỷ trọng chỉ tiêu. Kết quả giúp chọn nhóm ngành cần tìm hiểu thêm. Chúng em không thể suy ra số kỹ sư còn thiếu vì một bên là tin đăng, bên kia là kế hoạch tuyển sinh. Nếu tiếp tục dùng dữ liệu này để dự báo, cần kiểm tra độ ổn định thế nào?

## 23 · Giữ số tin tháng cuối cho sai số kiểm thử thấp nhất

**17:25 – 18:16** · 51 giây

Nhóm thử dự báo số tin theo nhóm ngành trước một tháng trên dữ liệu năm 2025. Dữ liệu đầu vào của Random Forest gồm số tin các tháng trước, thống kê trượt, mùa vụ và thông tin tuyển sinh có độ trễ. MAE là sai số tuyệt đối trung bình, càng thấp càng tốt. Trên tập xác thực, trung bình ba tháng có sai số nhỏ nhất nên được chọn. Nhưng ở 16 quan sát kiểm thử được giữ riêng theo thời gian, cách dùng lại số tin tháng cuối lại tốt hơn. Mẫu còn ngắn và tin được thu thập muộn. Do đó, nhóm chỉ xem đây là thử nghiệm dự báo số tin trong mẫu. Những giới hạn này quyết định việc cần làm tiếp theo.

## 24 · Đóng góp và những việc cần kiểm chứng tiếp

**18:16 – 19:02** · 46 giây

Nhóm đã tích hợp ba nguồn, đưa kỹ năng từ văn bản thành bảng liên kết và xây dựng phép đối chiếu có thể kiểm tra lại. Ưu tiên đầu tiên là thu thập đều từ nhiều nguồn và kiểm tra lại hồ sơ trường, rồi đo xem chênh lệch theo ngành có ổn định không. Thứ hai, nhóm cần tập nhãn độc lập để đánh giá NER trên nguồn mới. Thứ ba, các mã DAG đích trong bộ điều phối tổng chưa khớp với các DAG thành phần trong dự án. Chúng em cần đồng bộ mã và chạy thử toàn chuỗi trước khi xác nhận lịch tự động. Em xin khép lại bằng phần đã làm được.

## 25 · Từ dữ liệu gốc đến kết quả có thể đối soát

**19:02 – 19:37** · 35 giây

Đóng góp của nhóm là xây dựng được một luồng dữ liệu có thể kiểm tra từ đầu đến cuối cho từng phép phân tích. Chúng em có thể giải thích vì sao Gold giữ thêm 78 tin, cách một kỹ năng được đếm và mẫu số nào tạo ra chênh lệch 22,18 điểm phần trăm. Nhờ vậy, người dùng có thể kiểm tra cả con số lẫn phạm vi sử dụng. Nhóm em xin cảm ơn Hội đồng và sẵn sàng trả lời câu hỏi.
