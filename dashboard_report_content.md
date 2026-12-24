4.2. XÂY DỰNG HỆ THỐNG TRỰC QUAN HÓA PHÂN TÍCH NGUỒN NHÂN LỰC VÀ THỊ TRƯỜNG LAO ĐỘNG.

Sau khi dữ liệu được xử lý, chuẩn hóa và tổng hợp tại tầng Gold của kiến trúc Data Lakehouse, nhóm sử dụng Apache Superset để xây dựng hệ thống Dashboard phục vụ trực quan hóa và phân tích nguồn nhân lực, thị trường lao động Việt Nam. Apache Superset được kết nối với Trino để truy vấn dữ liệu, xây dựng các biểu đồ và cung cấp giao diện tương tác cho người dùng.

Nhóm tổ chức 13 tập dữ liệu ảo (Virtual Dataset) trên Superset để khai thác ba miền dữ liệu kinh tế (Economic), tuyển dụng (Jobs) và đào tạo (Education). Chẳng hạn, từ cùng bảng dữ liệu tin tuyển dụng, nhóm có thể đếm số tin theo địa phương, xác định mức lương trung vị hoặc đối chiếu số tin với số doanh nghiệp đang hoạt động. Trong từng trường hợp, phạm vi bản ghi và đơn vị tính được xác định theo câu hỏi phân tích.

Dashboard gồm bốn chỉ số tổng quan và 21 biểu đồ, bảng đối chiếu trên năm thẻ phân tích. Trên giao diện ở Hình 4.5, bốn chỉ số vẫn được hiển thị khi người dùng chuyển thẻ.

Hình 4.5. Các chỉ số tổng quan và năm thẻ phân tích trên Dashboard.

Trong phạm vi dữ liệu thu thập, nhóm ghi nhận 17.508 mã tin tuyển dụng và 4.117 mã doanh nghiệp phân biệt. Mã doanh nghiệp được xác định theo nguồn và tên đã chuẩn hóa nên một doanh nghiệp đăng tin trên nhiều nguồn có thể có nhiều mã. Tương tự, một tin có thể tuyển nhiều người hoặc được đăng lại. Hai chỉ số này phản ánh quy mô mẫu tin tuyển dụng và phạm vi các đơn vị đăng tin mà hệ thống ghi nhận.

Trong số 17.508 tin, có 9.498 tin (54,25%) xác định được giá trị giữa khoảng lương. Trung vị của các giá trị này xấp xỉ 16,93 triệu đồng. Như vậy, gần một nửa số tin không tham gia vào phép tính. Do chưa xác định được kỳ trả lương thống nhất giữa các nguồn, nhóm chỉ trình bày mức lương đăng tuyển theo đơn vị triệu đồng. Đối với dữ liệu đào tạo, mỗi trường có mã hợp lệ và có dữ liệu tuyển sinh được tính một lần trong toàn kỳ, kết quả ghi nhận 21 trường.

Người dùng có thể lọc theo nguồn, địa phương và năm đăng tin để xem lại ba chỉ số tuyển dụng cùng các biểu đồ trên thẻ Tuyển dụng. Số trường khảo sát được giữ nguyên khi thay đổi các điều kiện này. Việc giới hạn phạm vi bộ lọc cho phép người dùng phân biệt sự thay đổi của mẫu tin với sự thay đổi của phạm vi khảo sát đào tạo.

Để xem xét bối cảnh của thị trường lao động, nhóm đối chiếu biến động quy mô lao động với sự thay đổi cơ cấu ngành trong giai đoạn 2015–2025 ở Hình 4.6.

Hình 4.6. Quy mô lực lượng lao động, việc làm và cơ cấu lao động theo ngành.

Khi tổng hợp số liệu của 63 địa phương theo hệ thống mã trong kho và loại dòng tổng cả nước, quy mô lực lượng lao động giảm từ 55,77 triệu người năm 2019 xuống 50,56 triệu người năm 2021. Trong cùng khoảng thời gian, số người có việc làm giảm từ 54,66 triệu xuống 49,07 triệu. Đến năm 2025, hai chỉ tiêu lần lượt đạt 53,56 triệu và 52,47 triệu người. So với năm 2021, số người có việc làm tăng khoảng 3,40 triệu, trong khi lực lượng lao động tăng khoảng 3,00 triệu. Cả hai chỉ tiêu vẫn thấp hơn mức năm 2019.

Đối với cơ cấu lao động, nhóm sử dụng trực tiếp tỷ trọng từng ngành ở phạm vi cả nước. Từ năm 2015 đến năm 2025, tỷ trọng lao động trong nông nghiệp, lâm nghiệp và thủy sản giảm từ 43,60% xuống 25,76%, trong khi công nghiệp chế biến, chế tạo tăng từ 15,90% lên 23,85%. Khoảng cách giữa hai ngành thu hẹp từ 27,70 xuống 1,91 điểm phần trăm. Sự thay đổi này thể hiện rõ hơn khi xét cơ cấu, do hai đường biểu diễn tổng số lao động không cho biết lao động phân bố vào ngành nào.

Ở phạm vi địa phương, Hình 4.7 trình bày riêng mười địa phương có giá trị cao nhất của từng chỉ tiêu trong năm 2025.

Hình 4.7. Tỷ lệ thất nghiệp và tỷ lệ lao động qua đào tạo theo địa phương năm 2025.

Tỷ lệ thất nghiệp của Lạng Sơn đạt 4,05%, cao hơn 0,08 điểm phần trăm so với Cần Thơ, Hà Tĩnh và Tiền Giang (cùng đạt 3,97%). Mức chênh lệch giữa hai đầu nhóm mười địa phương là 0,56 điểm phần trăm. Trong khi đó, tỷ lệ lao động qua đào tạo của Hà Nội đạt 54,89%, Đà Nẵng đạt 52,36% và Quảng Ninh đạt 44,02%. Riêng khoảng cách giữa Đà Nẵng và Quảng Ninh đã là 8,34 điểm phần trăm. Hai nhóm được xếp riêng theo từng tỷ lệ, do đó không thể dựa vào vị trí trên hai biểu đồ để kết luận về quan hệ giữa đào tạo và thất nghiệp.

Để phân tích thu nhập, nhóm sử dụng thông tin vùng kinh tế từ bảng chiều địa phương. Mỗi quan sát trong biểu đồ hộp ở Hình 4.8 là mức thu nhập bình quân tháng của một tỉnh, thành phố.

Hình 4.8. Phân bố thu nhập bình quân tháng của các địa phương theo vùng năm 2025.

Trung vị của sáu địa phương thuộc Đông Nam Bộ đạt 9,74 triệu đồng/tháng, gần với mức 9,43 triệu đồng/tháng của 11 địa phương thuộc Đồng bằng sông Hồng. Đối với 14 địa phương thuộc Trung du và miền núi phía Bắc, trung vị đạt 6,47 triệu đồng/tháng, trong khi các giá trị quan sát trải từ 3,14 đến 8,06 triệu đồng/tháng. Khoảng biến thiên trong vùng này lớn hơn chênh lệch trung vị giữa vùng này và Đông Nam Bộ. Do mỗi địa phương có cùng trọng số trong phân bố, các trung vị trên không đại diện cho thu nhập bình quân chính thức của vùng.

Khác với số liệu thống kê theo địa phương, phạm vi dữ liệu tuyển dụng phụ thuộc vào nguồn thu thập. Hình 4.9 trình bày phân bố tin theo địa phương chính và theo trình độ học vấn được ghi nhận trong tin.

Hình 4.9. Phân bố tin tuyển dụng theo địa phương và trình độ học vấn.

Thành phố Hồ Chí Minh có 5.996 tin, Hà Nội có 4.416 tin, tiếp đến là Bình Dương với 664 tin và Đồng Nai với 657 tin. Hai thành phố đầu tiên chiếm 59,47% tổng số tin. Nếu chỉ xét các tin xác định được địa phương, sau khi loại 1.792 tin thiếu thông tin này, tỷ trọng tăng lên 66,25%. Chênh lệch giữa hai kết quả xuất phát từ việc thay đổi mẫu số. Đây cũng là điểm cần lưu ý khi đối chiếu dữ liệu tin đăng với các chỉ tiêu kinh tế theo địa phương.

Xét theo trình độ, có 9.104 tin ghi nhận trình độ đại học (52,00%) và 4.773 tin ghi nhận trình độ cao đẳng (27,26%). Nhóm tách riêng 1.603 tin thiếu thông tin học vấn với 314 tin nêu rõ không yêu cầu trình độ. Nếu gộp hai trường hợp, số tin được hiểu là không yêu cầu bằng cấp sẽ cao hơn đáng kể so với nội dung thực tế thu thập được.

Hình 4.10 cho thấy phân bố lương theo trình độ và mức độ tập trung tin đăng ở các doanh nghiệp.

Hình 4.10. Phân bố lương đăng tuyển theo trình độ và các doanh nghiệp có nhiều tin.

Trong nhóm có dữ liệu lương, trung vị của 4.627 tin yêu cầu trình độ đại học là 20 triệu đồng, cao hơn 3,5 triệu đồng so với 2.776 tin yêu cầu trình độ cao đẳng. Nhóm trung học phổ thông có 304 quan sát với trung vị 12 triệu đồng. Riêng trình độ thạc sĩ chỉ có một quan sát ở mức 60 triệu đồng nên chưa đủ cơ sở so sánh phân bố. Những khác biệt về ngành nghề, kinh nghiệm và tỷ lệ công bố lương chưa được kiểm soát trong phép so sánh này.

Theo tên hiển thị, NH Quân Đội có 1.863 tin, chiếm 10,64% toàn mẫu và gấp khoảng 4,8 lần GD Đại Dương (388 tin). VPBank đứng tiếp theo với 313 tin. Mức độ tập trung này cho thấy cơ cấu ngành nghề và kỹ năng của một số đơn vị đăng nhiều tin có thể ảnh hưởng đáng kể đến kết quả tổng hợp.

Đối với dữ liệu đào tạo, Hình 4.11 thể hiện quy mô chỉ tiêu của 21 trường khảo sát qua từng năm và cơ cấu chỉ tiêu theo nhóm ngành ở năm cuối.

Hình 4.11. Chỉ tiêu tuyển sinh giai đoạn 2019–2026 và phân bố theo nhóm ngành năm 2026.

Nhóm tổng hợp phần chỉ tiêu đóng góp của từng dòng dữ liệu tuyển sinh (quota_total_contribution). Chẳng hạn, năm 2026 có một nhóm gồm 12 dòng dùng chung 150 chỉ tiêu. Hệ thống chỉ ghi nhận 150 chỉ tiêu tại dòng đại diện. Cộng với 101.658 chỉ tiêu riêng, tổng chỉ tiêu xác định được là 101.808. Cách tính này tránh cộng lặp chỉ tiêu dùng chung khi tổng hợp từ chương trình lên trường và nhóm ngành.

So với 74.822 chỉ tiêu năm 2019, quy mô năm 2026 tăng 26.986 chỉ tiêu, tương ứng 36,07%. Mức tăng không đều giữa các năm. Từ năm 2022 đến năm 2023, mức tăng chỉ là 21 chỉ tiêu, trong khi từ năm 2025 đến năm 2026 tăng 8.643. Năm 2026, ba nhóm kỹ thuật và công nghệ, kinh doanh và quản lý, khoa học xã hội lần lượt có 34.067, 23.578 và 17.170 chỉ tiêu, chiếm tổng cộng 73,49% quy mô khảo sát.

Để phân biệt tăng quy mô với thay đổi cơ cấu, nhóm tính tỷ trọng từng nhóm ngành trên tổng chỉ tiêu của cùng năm. Hình 4.12 trình bày kết quả cùng với phân bố học phí theo chương trình.

Hình 4.12. Cơ cấu chỉ tiêu giai đoạn 2019–2026 và học phí theo nhóm ngành năm 2026.

Từ năm 2019 đến năm 2026, tỷ trọng kỹ thuật và công nghệ giảm từ 36,84% xuống 33,46%, mặc dù số chỉ tiêu tăng từ khoảng 27,6 nghìn lên hơn 34 nghìn. Như vậy, số chỉ tiêu của nhóm này tăng chậm hơn tổng chỉ tiêu của các trường khảo sát. Trong cùng giai đoạn, tỷ trọng khoa học giáo dục tăng từ 4,03% lên 6,41%.

Đối với học phí, nhóm chỉ sử dụng các mức đã xác định được đơn vị theo năm và lấy trung điểm của khoảng học phí ở từng chương trình. Năm 2026, trung vị của nhóm máy tính và công nghệ thông tin đạt 42,75 triệu đồng/năm, cao hơn nhóm kỹ thuật và công nghệ 8,75 triệu đồng/năm và nhóm khoa học giáo dục 15,90 triệu đồng/năm. Ba nhóm lần lượt có 93, 329 và 45 quan sát. Các chương trình công bố học phí theo tín chỉ, tháng hoặc toàn khóa không được đưa vào phân bố này.

Từ kết quả phân tích từng miền dữ liệu, nhóm tiếp tục xem xét những câu hỏi cần đối chiếu nhiều nguồn.

Trước hết, các địa phương có mức lương đăng tuyển tương đương nhau có cùng mức thu nhập bình quân hay không? Hình 4.13 trình bày kết quả đối chiếu năm 2025.

Hình 4.13. Lương đăng tuyển và thu nhập thống kê theo địa phương năm 2025.

Từ bảng fact_job_posting, nhóm chọn tin có năm đăng là 2025, tính trung vị xấp xỉ của giá trị giữa khoảng lương theo khóa địa phương và chỉ giữ những địa phương có ít nhất 10 quan sát hợp lệ. Từ bảng fact_economic_statistics, nhóm xác định thu nhập bình quân tháng của từng địa phương trong cùng năm và quy đổi từ nghìn đồng sang triệu đồng. Hai kết quả được ghép theo khóa địa phương (location_key) và tra cứu tên trong bảng chiều dùng chung dim_location. Việc tổng hợp riêng từng nguồn bảo đảm mỗi địa phương chỉ xuất hiện một lần trong bảng đối chiếu.

Trong 957 tin có năm đăng là 2025, có 588 tin xác định được mức lương. Sau khi áp dụng điều kiện về số mẫu và đối chiếu địa phương, còn 474 quan sát thuộc năm địa phương. Hà Nội có 274 quan sát với mức lương đăng tuyển trung vị 17,67 triệu đồng và thu nhập bình quân 12,13 triệu đồng/tháng. Thành phố Hồ Chí Minh, Bình Dương và Bắc Ninh cùng có mức lương đăng tuyển trung vị 15 triệu đồng, trong khi thu nhập bình quân lần lượt là 10,68, 10,24 và 9,59 triệu đồng/tháng.

Như vậy, cùng một mức trung vị trên các tin đăng có thể xuất hiện ở những địa phương có mức thu nhập thống kê khác nhau. Riêng Hà Nội và Thành phố Hồ Chí Minh chiếm 432 trong số 474 quan sát. Số mẫu và phạm vi đối tượng của từng chỉ tiêu cần được xem xét cùng với giá trị tiền tệ. Việc quy đổi về cùng bậc đơn vị tiền tệ chưa đủ để lấy hiệu hai cột làm mức chênh lệch giữa lương đề nghị và thu nhập thực nhận.

Đối với kinh tế và đào tạo, nhóm xem xét liệu chỉ tiêu tuyển sinh tại các trường khảo sát có biến động cùng chiều với tỷ lệ lao động qua đào tạo trên cùng địa bàn hay không. Hình 4.14 thể hiện hai chuỗi theo năm trên hai trục tung riêng.

Hình 4.14. Chỉ tiêu tuyển sinh khảo sát và tỷ lệ lao động qua đào tạo giai đoạn 2019–2025.

Nhóm tổng hợp phần chỉ tiêu đóng góp trong bảng fact_admission theo năm tuyển sinh và khóa địa phương của trường. Ở miền kinh tế, năm thống kê được xác định từ bảng chiều thời gian dim_date. Mỗi cặp địa phương và năm được giữ lại khi có một giá trị tỷ lệ lao động qua đào tạo hợp lệ. Hai tập kết quả được liên kết theo cả năm và khóa địa phương, tạo thành 63 cặp quan sát của chín địa phương trong bảy năm có dữ liệu chung.

Trong chín địa phương, có bảy địa phương chỉ có một trường khảo sát, Hà Nội có năm trường và Thành phố Hồ Chí Minh có chín trường. Vì vậy, nhóm sử dụng bộ lọc từng địa phương để theo dõi sự biến động theo thời gian trên cùng tập trường. Cột biểu diễn số chỉ tiêu theo trục trái, đường biểu diễn tỷ lệ lao động qua đào tạo theo trục phải. Chiều biến động của mỗi chuỗi được xác định theo thang đo tương ứng.

Khi truy vấn riêng Thành phố Hồ Chí Minh theo lựa chọn mặc định, nhóm ghi nhận chỉ tiêu của chín trường tăng từ 29.879 năm 2020 lên 32.899 năm 2021, trong khi tỷ lệ lao động qua đào tạo giảm từ 38,71% xuống 35,55%. Từ năm 2024 đến năm 2025, chỉ tiêu giảm 298, từ 36.396 xuống 36.098, còn tỷ lệ lao động qua đào tạo tăng 1,93 điểm phần trăm, từ 37,46% lên 39,39%.

Hai khoảng thời gian trên cho thấy các chỉ tiêu có thể biến động ngược chiều ngay cả khi tập trường khảo sát ổn định. Chỉ tiêu tuyển sinh thể hiện kế hoạch tiếp nhận của các trường trong năm, còn tỷ lệ lao động qua đào tạo phản ánh nhiều thế hệ lao động tại địa phương. Quá trình đào tạo có độ trễ và người học có thể làm việc ở địa phương khác sau khi tốt nghiệp. Do đó, biến động chỉ tiêu tuyển sinh trong năm chưa thể giải thích trực tiếp sự thay đổi của tỷ lệ lao động qua đào tạo.

Khi chuyển từ địa phương sang nhóm ngành, câu hỏi đặt ra là những ngành chiếm tỷ trọng lớn trong mẫu tin có chiếm tỷ trọng tương ứng trong kế hoạch tuyển sinh hay không. Hình 4.15 đối chiếu hai cơ cấu trong năm 2025.

Hình 4.15. Tỷ trọng tin tuyển dụng và chỉ tiêu tuyển sinh của tám nhóm ngành năm 2025.

Để so sánh, nhóm sử dụng mã nhóm ngành làm căn cứ quy chiếu giữa tiêu đề tin tuyển dụng và ngành đào tạo trong bảng dim_major. Mỗi tin đủ điều kiện chỉ được gán vào một nhóm. Số tin và số chỉ tiêu trực tiếp được tổng hợp riêng theo năm và mã nhóm ngành trước khi tính tỷ trọng trên tổng của từng miền. Dashboard sử dụng kết quả tổng hợp từ bảng ml_training_gap của lần xử lý hoàn thành gần nhất. Phép đối chiếu này không yêu cầu ghép từng tin với từng chương trình đào tạo.

Trong 957 tin của năm 2025, có 785 tin được xác định nhóm ngành, tương ứng 82,03%. Về phía đào tạo, tám nhóm chung có 92.925 chỉ tiêu trên tổng số 93.165 chỉ tiêu. Phần chênh lệch 240 chỉ tiêu thuộc nhóm sức khỏe nằm ngoài phạm vi đối chiếu. Các giá trị này phản ánh dữ liệu trong kho tại thời điểm truy vấn, trong đó một phần hồ sơ tuyển sinh năm 2025 còn cần đối chiếu với thông báo gốc của các trường. Như vậy, cả hai tỷ trọng đều được tính trên phần dữ liệu có thể so sánh, với mẫu số riêng là 785 tin và 92.925 chỉ tiêu.

Kỹ thuật và công nghệ chiếm 442 trong số 785 tin (56,31%) và 31.714 trong số 92.925 chỉ tiêu (34,13%). Tỷ trọng tin tuyển dụng cao hơn tỷ trọng chỉ tiêu 22,18 điểm phần trăm. Theo chiều ngược lại, khoa học xã hội chiếm 10,45% số tin và 16,67% số chỉ tiêu. Đáng lưu ý, khoa học tự nhiên có 4.108 chỉ tiêu nhưng không có tin nào được gán vào nhóm này theo quy tắc đang sử dụng.

Kết quả xác định được những nhóm có mức độ tập trung khác nhau giữa hai nguồn. Riêng trường hợp khoa học tự nhiên cần xem xét đồng thời phạm vi thu thập và khả năng nhận diện ngành từ tiêu đề tin. Một tin có thể tương ứng với nhiều vị trí, trong khi chỉ tiêu tuyển sinh chưa phải số sinh viên nhập học hay tốt nghiệp. Vì vậy, chênh lệch tỷ trọng không cho biết số lao động thiếu hoặc thừa của từng ngành.

Ngoài cơ cấu ngành, nhóm sử dụng lại dữ liệu tin đăng năm 2025 để xem xét mức độ bao phủ theo địa phương. Hình 4.16 đặt số tin thu thập trong tương quan với số doanh nghiệp đang hoạt động.

Hình 4.16. Doanh nghiệp đang hoạt động và số tin thu thập theo địa phương năm 2025.

Ở miền tuyển dụng, nhóm đếm riêng mã tin và mã doanh nghiệp đăng tin phân biệt theo năm và địa phương. Ở miền kinh tế, nhóm lấy số doanh nghiệp đang hoạt động của từng địa phương trong cùng năm. Hai kết quả được ghép theo năm và location_key. Bảng dim_location cung cấp tên địa phương và vùng kinh tế. Mỗi điểm biểu diễn một địa phương, màu sắc phân biệt vùng, kích thước điểm thể hiện số mã doanh nghiệp đăng tin. Hai trục sử dụng thang logarit để các địa phương có quy mô nhỏ vẫn phân biệt được khi xuất hiện cùng các thành phố lớn. Khoảng cách bằng nhau trên cùng một trục biểu thị cùng một tỷ số giữa các giá trị.

Sau khi loại 40 tin không xác định được địa phương, có 917 tin tại 43 địa phương. Thành phố Hồ Chí Minh có 241.425 doanh nghiệp hoạt động và 277 tin từ 259 mã doanh nghiệp. Hà Nội có ít doanh nghiệp hoạt động hơn (164.783) nhưng ghi nhận 371 tin từ 330 mã doanh nghiệp. Thứ tự của hai thành phố đảo chiều khi chuyển từ quy mô doanh nghiệp hoạt động sang số tin thu thập. Hai thành phố chiếm 70,67% số tin xác định được địa phương, trong khi 24 trong số 43 địa phương có dưới năm tin.

Kết quả này cũng giải thích vì sao cần xem xét phạm vi dữ liệu khi đọc bảng lương và biểu đồ cơ cấu ngành. Trong toàn bộ kho, CareerViet đóng góp 15.779 tin và Timviec365 đóng góp 1.729 tin. Tuy nhiên, cả 957 tin có năm đăng là 2025 đều thuộc Timviec365. Các tin này được thu thập trong hai đợt vào tháng 11 và tháng 12 năm 2026 nên không thể xem đây là kết quả theo dõi liên tục trong năm 2025. Số tin ghi nhận tại từng địa phương vì thế phụ thuộc vào phạm vi của nguồn trong kỳ phân tích. Không thể sử dụng trực tiếp số tin này để ước lượng tổng nhu cầu lao động của địa phương.

Bên cạnh các trường thông tin đã có cấu trúc, nhóm khai thác nội dung văn bản của tin tuyển dụng để xác định kỹ năng được đề cập. Hình 4.17 trình bày cơ cấu liên kết tin và kỹ năng cùng những kỹ năng xuất hiện trong nhiều tin.

Hình 4.17. Cơ cấu liên kết tin và kỹ năng cùng 15 kỹ năng được nhiều tin đề cập nhất.

Trong quá trình xử lý văn bản, mô hình nhận diện thực thể (NER) xác định đoạn văn bản biểu thị kỹ năng và loại kỹ năng. Ở các bước tiếp theo, nhóm chuẩn hóa tên gần nghĩa trong cùng loại, chọn tên đại diện và loại liên kết trùng. Tại tầng Gold, bảng fact_job_skill lưu liên kết giữa tin và kỹ năng, còn bảng dim_skill cung cấp tên và loại kỹ năng. Từ hai bảng này, nhóm xác định được 3.717 mã kỹ năng phân biệt và 138.518 cặp tin – kỹ năng trong 17.204 tin. Tỷ lệ 98,26% số tin có ít nhất một liên kết phản ánh độ bao phủ của dữ liệu kỹ năng.

Trong tổng số liên kết, kỹ năng cứng chiếm 99.854 liên kết (72,09%), kỹ năng mềm chiếm 38.662 liên kết (27,91%) và còn hai liên kết thuộc loại ngoại ngữ. Khi đếm số tin phân biệt theo từng kỹ năng, giao tiếp lại đứng đầu với 5.362 tin, nhiều hơn Excel 1.548 tin. Một nhóm có nhiều liên kết có thể bao gồm nhiều kỹ năng khác nhau, trong khi một kỹ năng thuộc nhóm có ít liên kết hơn vẫn có thể xuất hiện phổ biến nhất.

Để làm rõ sự khác biệt này, nhóm tiếp tục so sánh các kỹ năng được đề cập nhiều nhất trong từng loại ở Hình 4.18.

Hình 4.18. Các kỹ năng cứng và kỹ năng mềm được đề cập nhiều nhất theo số tin.

Trong nhóm kỹ năng cứng, Excel xuất hiện trong 3.814 tin, tiếp đến là bán hàng với 3.035 tin và tiếng Anh với 2.846 tin theo cách phân loại đang lưu. Trong nhóm kỹ năng mềm, số tin đề cập giao tiếp gấp hơn hai lần số tin đề cập đàm phán (2.633 tin). Làm việc nhóm và làm việc độc lập lần lượt xuất hiện trong 2.385 và 1.981 tin. Một tin có thể đề cập nhiều kỹ năng và mỗi kỹ năng chỉ được tính một lần trong tin đó. Các nhãn gần nghĩa như “bán” và “bán hàng” cần được đối chiếu theo mã tin trước khi gộp để tránh đếm lặp. Việc một kỹ năng được đề cập cũng chưa đủ để xác định đó là yêu cầu bắt buộc.

Qua kết quả triển khai, nhóm đã khai thác cùng một tập dữ liệu tin tuyển dụng theo nhiều cách, từ thống kê số tin, phân tích mức lương đến đối chiếu với cơ cấu đào tạo và quy mô doanh nghiệp. Các bảng chiều dùng chung cho phép giữ nhất quán địa phương và kỳ thống kê, trong khi mã nhóm ngành tạo cơ sở so sánh hai nguồn có đơn vị ghi nhận khác nhau. Việc lưu liên kết tin và kỹ năng tại tầng Gold còn cho phép chuyển từ phân tích từng văn bản sang thống kê theo kỹ năng mà không phải xử lý lại nội dung tin cho từng biểu đồ.

Giá trị của việc tích hợp thể hiện rõ ở khả năng xác định phạm vi của từng kết quả. Từ cùng 957 tin năm 2025, nhóm sử dụng được 917 tin khi xét địa phương, 785 tin khi đối chiếu nhóm ngành và 474 tin khi so sánh mức lương tại các địa phương đủ mẫu. Sự khác nhau giữa ba tập quan sát cho thấy khi khai thác dữ liệu trên Data Lakehouse, cần xem xét đồng thời điều kiện liên kết, mức độ đầy đủ của thông tin và phạm vi khảo sát trước khi diễn giải kết quả về thị trường lao động.
