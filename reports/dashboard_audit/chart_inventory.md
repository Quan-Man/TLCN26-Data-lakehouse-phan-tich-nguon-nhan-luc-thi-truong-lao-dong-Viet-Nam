# Danh mục biểu đồ và cách đọc số liệu

**Phân tích nguồn nhân lực và thị trường lao động Việt Nam | V7**  
34 biểu đồ · 7 nhóm · 13 virtual dataset · 3 bộ lọc tương tác

Nguồn duy nhất là `Labor_Market_Dashboard_V7.zip!/dashboard_export_v7/`. Đường dẫn dưới đây tính từ thư mục này. Dashboard `dashboards/labor_v3.yaml` có UUID `8b605872-2d67-44be-b2e9-25a05babc914`. SHA-256 của ZIP là `7beeaeb8f566f544fe06d624cc1eb093546d917ca0484240138df54a650ce21d`.

<a id="index"></a>

## Tra cứu theo bố cục

|Nhóm|Số biểu đồ|Mở từng biểu đồ theo thứ tự trên màn hình|
|---|---:|---|
|[1. Tổng quan](#nhom-1)|4|[01](#chart-1) · [02](#chart-2) · [03](#chart-3) · [04](#chart-4)|
|[2. Bối cảnh kinh tế và nguồn nhân lực](#nhom-2)|8|[05](#chart-5) · [06](#chart-6) · [07](#chart-7) · [08](#chart-8) · [09](#chart-9) · [10](#chart-10) · [11](#chart-11) · [33](#chart-33)|
|[3. Nhu cầu tuyển dụng](#nhom-3)|6|[12](#chart-12) · [13](#chart-13) · [14](#chart-14) · [15](#chart-15) · [16](#chart-16) · [17](#chart-17)|
|[4. Năng lực đào tạo](#nhom-4)|5|[18](#chart-18) · [19](#chart-19) · [20](#chart-20) · [21](#chart-21) · [22](#chart-22)|
|[5. Tương thích đào tạo và tuyển dụng](#nhom-5)|3|[23](#chart-23) · [24](#chart-24) · [25](#chart-25)|
|[6. Nhu cầu kỹ năng](#nhom-6)|5|[26](#chart-26) · [27](#chart-27) · [34](#chart-34) · [28](#chart-28) · [29](#chart-29)|
|[7. Dự báo và định hướng nghề nghiệp](#nhom-7)|3|[30](#chart-30) · [31](#chart-31) · [32](#chart-32)|

[SQL gốc của 13 dataset](#sql) · [Thông số YAML của 34 chart](#params)

## Cách đọc

- Thứ tự theo `position.GRID_ID.children` và từng tiêu đề MARKDOWN. Số biểu đồ là chartId trong gói. Vị trí tính từ 1, gồm cả hàng tiêu đề. Kích thước tính bằng đơn vị lưới, không phải pixel.
- Đã đọc toàn bộ YAML của chart, dataset và dashboard. Câu hỏi phân tích là cách diễn đạt từ phép tính, chiều dữ liệu và bộ lọc. Không có kết quả chạy Trino trong gói để kết luận về giá trị thực tế. Nhãn đơn vị và mô tả được phân biệt với quy đổi trong SQL.
- 34 trường `query_context` đều null. Không có truy vấn SQL cuối do Superset sinh. Mỗi mục liên kết tới SQL virtual dataset nguyên văn và cấu hình chart đầy đủ. Bộ lọc SQL áp dụng trước điều kiện của chart. Không dataset nào đặt main_dttm_col. Không chart nào khai báo time grain. Năm và tháng dưới đây là chiều dữ liệu khi có.
- “Không khai báo” nghĩa là không thấy khóa tương ứng trong params. Không suy ra giá trị mặc định. Cờ order_desc và x_axis_sort_asc mô tả chiều sắp xếp, không chứng minh cột ORDER BY cuối cùng. sort_series_type liên quan thứ tự chuỗi. ORDER BY trong truy vấn chọn run hoặc xếp hạng không sắp xếp toàn bộ kết quả.
- Định dạng `,.0f` và `,.2f` phân nhóm hàng nghìn với 0 và 2 chữ số thập phân. `.0%` hiển thị tỷ phần thành phần trăm nguyên. `SMART_NUMBER` là định dạng tự động. Dashboard dùng `d3Category20c`. Mỗi mục ghi cấu hình màu riêng của chart. Không kiểm tra giao diện khi chạy.

### Native Filter

Trong `metadata.native_filter_configuration`, cả ba là filter_select đa chọn, không có lựa chọn mặc định hoặc bộ lọc cha. Phạm vi dưới đây khớp ROOT_ID trừ scope.excluded. Đây là khả năng tác động khi chọn giá trị. Cross-filter đang tắt.

|Tên|Dataset và cột đích|chartId trong phạm vi|
|---|---|---|
|Nguồn tuyển dụng|v7_jobs.source_name|1, 2, 3, 12, 13, 14, 15, 16, 17|
|Địa phương tuyển dụng|v7_jobs.province|1, 2, 3, 13, 14, 15, 16, 17|
|Năm đăng tuyển|v7_jobs.job_year|1, 2, 3, 13, 14, 15, 16, 17|

Chart 12 có source_name nhưng thiếu province và job_year. Chart 33 và 34 có trong bố cục dù global_chart_configuration.chartsInScope chỉ liệt kê 1–32. Danh sách trên dùng cấu hình riêng của từng Native Filter.


<a id="nhom-1"></a>

## 1. Tổng quan

Ghi chú từ `MARKDOWN-1`

> KPI khác kỳ: Jobs toàn bộ, Education 2026. Lương chưa xác minh đồng nhất kỳ trả.


<a id="chart-1"></a>

### 01 · Tổng tin tuyển dụng

**Có bao nhiêu tin tuyển dụng khác nhau trong phạm vi đang chọn?**

Thẻ hiển thị số mã tin duy nhất trong dữ liệu tuyển dụng đã thu thập. Một job_id lặp nhiều dòng chỉ đóng góp một lần. Con số này không cho biết số vị trí còn mở.

`big_number_total` · UUID `e7241722-941b-41d6-96da-c16957094f14` · [Cấu hình `charts/chart_01.yaml`](#params-1)

|Thuộc tính|Giá trị|
|---|---|
|Nguồn Trino|[v7_jobs · SQL gốc](#v7_jobs) · `delta.jobs.fact_job_posting`, `delta.shared.dim_location`, `delta.jobs.dim_company`|
|Metric|Số tin = `COUNT(DISTINCT job_id)`|
|Chiều và cột|`groupby=[]`|
|Trục hiển thị|Không có trục X/Y|
|Lọc tại chart|Không có adhoc_filters|
|Native Filter|Nguồn tuyển dụng (`source_name`), Địa phương tuyển dụng (`province`), Năm đăng tuyển (`job_year`)|
|Thời gian|Không giới hạn thời gian trong SQL hoặc điều kiện cố định của chart. time_range = `không khai báo`. Không nhóm theo lịch, time grain không khai báo|
|Giới hạn|row_limit = 100, series_limit = không khai báo|
|Sắp xếp|Không khai báo|
|Đơn vị|Tin|
|Định dạng số|`y_axis_format=",.0f"`|
|Màu|`color_scheme="d3Category20c"`|
|Tooltip|Không khai báo|
|Chú giải|Không khai báo|
|Vị trí và kích thước|Hàng 2 (`ROW-1`), ô 1, cột 1–3 trên 12 · rộng × cao = 3 × 22 · `CHART-1`|
|query_context|`null`|

[↑ Tra cứu](#index)


<a id="chart-2"></a>

### 02 · Doanh nghiệp tuyển dụng

**Có bao nhiêu doanh nghiệp có tin trong phạm vi đang chọn?**

Thẻ đếm các company_id khác nhau trên tin tuyển dụng. Một doanh nghiệp có nhiều tin vẫn được tính một lần. Mã rỗng NULL không được đếm.

`big_number_total` · UUID `b76e4181-8c26-4fac-9b02-b058fd0661da` · [Cấu hình `charts/chart_02.yaml`](#params-2)

|Thuộc tính|Giá trị|
|---|---|
|Nguồn Trino|[v7_jobs · SQL gốc](#v7_jobs) · `delta.jobs.fact_job_posting`, `delta.shared.dim_location`, `delta.jobs.dim_company`|
|Metric|Doanh nghiệp = `COUNT(DISTINCT company_id)`|
|Chiều và cột|`groupby=[]`|
|Trục hiển thị|Không có trục X/Y|
|Lọc tại chart|Không có adhoc_filters|
|Native Filter|Nguồn tuyển dụng (`source_name`), Địa phương tuyển dụng (`province`), Năm đăng tuyển (`job_year`)|
|Thời gian|Không giới hạn thời gian trong SQL hoặc điều kiện cố định của chart. time_range = `không khai báo`. Không nhóm theo lịch, time grain không khai báo|
|Giới hạn|row_limit = 100, series_limit = không khai báo|
|Sắp xếp|Không khai báo|
|Đơn vị|Doanh nghiệp theo mã|
|Định dạng số|`y_axis_format=",.0f"`|
|Màu|`color_scheme="d3Category20b"`|
|Tooltip|Không khai báo|
|Chú giải|Không khai báo|
|Vị trí và kích thước|Hàng 2 (`ROW-1`), ô 2, cột 4–6 trên 12 · rộng × cao = 3 × 22 · `CHART-2`|
|query_context|`null`|

[↑ Tra cứu](#index)


<a id="chart-3"></a>

### 03 · Mức lương trung vị (triệu VNĐ)

**Mức lương ở giữa phân bố các tin có số liệu là bao nhiêu?**

SQL lấy điểm giữa mức lương bằng đồng, chia một triệu. Thẻ ước lượng phân vị 50% trên các giá trị có dữ liệu, tính theo dòng thay vì đếm mã tin duy nhất. Chưa xác minh kỳ trả lương đồng nhất.

`big_number_total` · UUID `72a439e2-79bc-46fe-8f88-f7bec8894e0e` · [Cấu hình `charts/chart_03.yaml`](#params-3)

|Thuộc tính|Giá trị|
|---|---|
|Nguồn Trino|[v7_jobs · SQL gốc](#v7_jobs) · `delta.jobs.fact_job_posting`, `delta.shared.dim_location`, `delta.jobs.dim_company`|
|Metric|Trung vị = `approx_percentile(salary_million,0.5)`|
|Chiều và cột|`groupby=[]`|
|Trục hiển thị|Không có trục X/Y|
|Lọc tại chart|Không có adhoc_filters|
|Native Filter|Nguồn tuyển dụng (`source_name`), Địa phương tuyển dụng (`province`), Năm đăng tuyển (`job_year`)|
|Thời gian|Không giới hạn thời gian trong SQL hoặc điều kiện cố định của chart. time_range = `không khai báo`. Không nhóm theo lịch, time grain không khai báo|
|Giới hạn|row_limit = 100, series_limit = không khai báo|
|Sắp xếp|Không khai báo|
|Đơn vị|Triệu VNĐ|
|Định dạng số|`y_axis_format=",.2f"`|
|Màu|`color_scheme="d3Category20c"`|
|Tooltip|Không khai báo|
|Chú giải|Không khai báo|
|Vị trí và kích thước|Hàng 2 (`ROW-1`), ô 3, cột 7–9 trên 12 · rộng × cao = 3 × 22 · `CHART-3`|
|query_context|`null`|

[↑ Tra cứu](#index)


<a id="chart-4"></a>

### 04 · Chỉ tiêu tuyển sinh 2026

**Tổng chỉ tiêu khảo sát trong năm 2026 là bao nhiêu?**

Thẻ cộng phần đóng góp chỉ tiêu của từng dòng tuyển sinh năm 2026. Ghi chú nêu 21 trường khảo sát, nhưng truy vấn không đếm hay giới hạn đúng 21 trường. Đây là chỉ tiêu dự kiến.

`big_number_total` · UUID `b988109d-e8cf-4d5f-8043-8f6d0428cf3c` · [Cấu hình `charts/chart_04.yaml`](#params-4)

|Thuộc tính|Giá trị|
|---|---|
|Nguồn Trino|[v7_education · SQL gốc](#v7_education) · `delta.education.fact_admission`, `delta.education.dim_major`, `delta.education.dim_university`|
|Metric|Chỉ tiêu = `SUM(quota)`|
|Chiều và cột|`groupby=[]`|
|Trục hiển thị|Không có trục X/Y|
|Lọc tại chart|`year_label == "2026"`|
|Native Filter|Không có|
|Thời gian|year_label = 2026. time_range = `không khai báo`. Không nhóm theo lịch, time grain không khai báo|
|Giới hạn|row_limit = 100, series_limit = không khai báo|
|Sắp xếp|Không khai báo|
|Đơn vị|Chỉ tiêu|
|Định dạng số|`y_axis_format=",.0f"`|
|Màu|`color_scheme="d3Category20b"`|
|Tooltip|Không khai báo|
|Chú giải|Không khai báo|
|Vị trí và kích thước|Hàng 2 (`ROW-1`), ô 4, cột 10–12 trên 12 · rộng × cao = 3 × 22 · `CHART-4`|
|query_context|`null`|

[↑ Tra cứu](#index)


<a id="nhom-2"></a>

## 2. Bối cảnh kinh tế và nguồn nhân lực

Ghi chú từ `MARKDOWN-5`

> 2015–2025, địa giới lịch sử 63 tỉnh. Đối chiếu đào tạo và thu nhập không chứng minh nhân quả.


<a id="chart-5"></a>

### 05 · Lực lượng lao động và việc làm (nghìn người)

**Hai chỉ báo việc làm và lực lượng lao động thay đổi thế nào qua các năm?**

Mỗi đường cộng giá trị của một chỉ báo theo năm trên các dòng có mã địa bàn khác VN. Phép cộng không kiểm tra các địa bàn có chồng lấn hay không.

`echarts_timeseries_line` · UUID `7abe1fdf-8e86-4355-85df-6bc82551651c` · [Cấu hình `charts/chart_05.yaml`](#params-5)

|Thuộc tính|Giá trị|
|---|---|
|Nguồn Trino|[v7_economic · SQL gốc](#v7_economic) · `delta.economic.fact_economic_statistics`, `delta.shared.dim_date`, `delta.shared.dim_location`, `delta.economic.dim_economic_indicator`, `delta.economic.dim_industry`|
|Metric|Giá trị = `SUM(val)`|
|Chiều và cột|`x_axis="year_label"`, `groupby=["indicator_name"]`|
|Trục hiển thị|X = `year_label`, Y = Giá trị. Đường, dùng trục phân loại|
|Lọc tại chart|`indicator_code IN ["employment", "labour_force"]` AND `location_code != "VN"`|
|Native Filter|Không có|
|Thời gian|Không giới hạn thời gian trong SQL hoặc điều kiện cố định của chart. time_range = `No filter`. Năm, time grain không khai báo|
|Giới hạn|row_limit = 100, series_limit = không khai báo|
|Sắp xếp|`order_desc=false`, `x_axis_sort_asc=true`, `sort_series_type="sum"`|
|Đơn vị|Nghìn người theo nhãn, SQL giữ nguyên giá trị nguồn|
|Định dạng số|`y_axis_format="SMART_NUMBER"`|
|Màu|`color_scheme="d3Category20c"`|
|Tooltip|`rich_tooltip=true`, `showTooltipTotal=false`, `showTooltipPercentage=false`, `tooltipSortByMetric=true`, `tooltipTimeFormat="smart_date"`|
|Chú giải|`show_legend=true`, `legendType="scroll"`, `legendOrientation="top"`|
|Hiển thị|`show_value=false`, `stack=null`|
|Vị trí và kích thước|Hàng 4 (`ROW-5`), ô 1, cột 1–6 trên 12 · rộng × cao = 6 × 50 · `CHART-5`|
|query_context|`null`|

[↑ Tra cứu](#index)


<a id="chart-6"></a>

### 06 · Cơ cấu lao động theo ngành (%)

**Tỷ trọng lao động của từng ngành thay đổi thế nào?**

Miền chồng biểu diễn tỷ trọng công bố của từng ngành ở cấp VN. Với mỗi năm và ngành, chart dùng giá trị lớn nhất sau khi loại ba mã tổng hợp hoặc không xác định. Không chuẩn hóa lại tổng về 100%.

`echarts_timeseries_line` · UUID `9a7ef7fd-55d4-433f-9efa-2c7482318ecf` · [Cấu hình `charts/chart_06.yaml`](#params-6)

|Thuộc tính|Giá trị|
|---|---|
|Nguồn Trino|[v7_economic · SQL gốc](#v7_economic) · `delta.economic.fact_economic_statistics`, `delta.shared.dim_date`, `delta.shared.dim_location`, `delta.economic.dim_economic_indicator`, `delta.economic.dim_industry`|
|Metric|Tỷ trọng lao động = `MAX(val)`|
|Chiều và cột|`x_axis="year_label"`, `groupby=["industry_name"]`|
|Trục hiển thị|X = `year_label`, Y = Tỷ trọng lao động. Miền chồng, dùng trục phân loại|
|Lọc tại chart|`indicator_code == "employment_share_by_industry"` AND `industry_code NOT IN ["ALL", "UNKNOWN", "NOT_APPLICABLE"]` AND `location_code == "VN"`|
|Native Filter|Không có|
|Thời gian|Không giới hạn thời gian trong SQL hoặc điều kiện cố định của chart. time_range = `No filter`. Năm, time grain không khai báo|
|Giới hạn|row_limit = 1000, series_limit = 0|
|Sắp xếp|`order_desc=false`, `x_axis_sort_asc=true`, `sort_series_type="sum"`|
|Đơn vị|% theo nhãn, không nhân 100|
|Định dạng số|`y_axis_format="SMART_NUMBER"`|
|Màu|`color_scheme="d3Category20b"`|
|Tooltip|`rich_tooltip=true`, `showTooltipTotal=false`, `showTooltipPercentage=false`, `tooltipSortByMetric=true`, `tooltipTimeFormat="smart_date"`|
|Chú giải|`show_legend=true`, `legendType="scroll"`, `legendOrientation="top"`|
|Hiển thị|`show_value=false`, `stack="Stack"`, `area=true`|
|Vị trí và kích thước|Hàng 4 (`ROW-5`), ô 2, cột 7–12 trên 12 · rộng × cao = 6 × 50 · `CHART-6`|
|query_context|`null`|

[↑ Tra cứu](#index)


<a id="chart-7"></a>

### 07 · Top 10 tỷ lệ thất nghiệp 2025 (%)

**Địa bàn nào có tỷ lệ thất nghiệp cao trong năm 2025?**

Mỗi cột lấy tỷ lệ thất nghiệp lớn nhất trong các dòng cùng tên địa bàn. Giới hạn 10 dòng. Không có điều kiện loại mã VN, nên chưa bảo đảm mọi dòng đều là tỉnh.

`echarts_timeseries_bar` · UUID `b406491f-bfac-4146-80d5-7efd94b45094` · [Cấu hình `charts/chart_07.yaml`](#params-7)

|Thuộc tính|Giá trị|
|---|---|
|Nguồn Trino|[v7_economic · SQL gốc](#v7_economic) · `delta.economic.fact_economic_statistics`, `delta.shared.dim_date`, `delta.shared.dim_location`, `delta.economic.dim_economic_indicator`, `delta.economic.dim_industry`|
|Metric|Thất nghiệp = `MAX(val)`|
|Chiều và cột|`x_axis="province"`, `groupby=[]`|
|Trục hiển thị|X = `province`, Y = Thất nghiệp. Cột đứng, dùng trục phân loại|
|Lọc tại chart|`year_label == "2025"` AND `indicator_code == "unemployment_rate"`|
|Native Filter|Không có|
|Thời gian|year_label = 2025. time_range = `No filter`. Không nhóm theo lịch, time grain không khai báo|
|Giới hạn|row_limit = 10, series_limit = không khai báo|
|Sắp xếp|`order_desc=true`, `x_axis_sort_asc=false`, `sort_series_type="sum"`|
|Đơn vị|% theo nhãn, giá trị nguồn|
|Định dạng số|`y_axis_format=",.2f"`|
|Màu|`color_scheme="d3Category20c"`|
|Tooltip|`rich_tooltip=true`, `showTooltipTotal=false`, `showTooltipPercentage=false`, `tooltipSortByMetric=false`, `tooltipTimeFormat="smart_date"`|
|Chú giải|`show_legend=false`, `legendType="scroll"`, `legendOrientation="top"`|
|Hiển thị|`show_value=true`, `stack=null`|
|Vị trí và kích thước|Hàng 5 (`ROW-7`), ô 1, cột 1–6 trên 12 · rộng × cao = 6 × 50 · `CHART-7`|
|query_context|`null`|

[↑ Tra cứu](#index)


<a id="chart-8"></a>

### 08 · Top 10 tỷ lệ lao động qua đào tạo 2025 (%)

**Địa bàn nào có tỷ lệ lao động qua đào tạo cao trong năm 2025?**

Mỗi thanh lấy giá trị lớn nhất của chỉ báo lao động qua đào tạo theo tên địa bàn. Giới hạn 10 dòng và không loại mã VN.

`echarts_timeseries_bar` · UUID `233827f4-32d7-46f6-83fe-37f15c98f675` · [Cấu hình `charts/chart_08.yaml`](#params-8)

|Thuộc tính|Giá trị|
|---|---|
|Nguồn Trino|[v7_economic · SQL gốc](#v7_economic) · `delta.economic.fact_economic_statistics`, `delta.shared.dim_date`, `delta.shared.dim_location`, `delta.economic.dim_economic_indicator`, `delta.economic.dim_industry`|
|Metric|Qua đào tạo = `MAX(val)`|
|Chiều và cột|`x_axis="province"`, `groupby=[]`|
|Trục hiển thị|X = Qua đào tạo, Y = `province`. Thanh ngang, dùng trục phân loại|
|Lọc tại chart|`year_label == "2025"` AND `indicator_code == "trained_labour_rate"`|
|Native Filter|Không có|
|Thời gian|year_label = 2025. time_range = `No filter`. Không nhóm theo lịch, time grain không khai báo|
|Giới hạn|row_limit = 10, series_limit = không khai báo|
|Sắp xếp|`order_desc=true`, `x_axis_sort_asc=false`, `sort_series_type="sum"`|
|Đơn vị|% theo nhãn, giá trị nguồn|
|Định dạng số|`y_axis_format=",.2f"`|
|Màu|`color_scheme="d3Category20b"`|
|Tooltip|`rich_tooltip=true`, `showTooltipTotal=false`, `showTooltipPercentage=false`, `tooltipSortByMetric=false`, `tooltipTimeFormat="smart_date"`|
|Chú giải|`show_legend=false`, `legendType="scroll"`, `legendOrientation="top"`|
|Hiển thị|`show_value=true`, `stack=null`|
|Vị trí và kích thước|Hàng 5 (`ROW-7`), ô 2, cột 7–12 trên 12 · rộng × cao = 6 × 50 · `CHART-8`|
|query_context|`null`|

[↑ Tra cứu](#index)


<a id="chart-9"></a>

### 09 · Top 10 thu nhập bình quân 2025 (nghìn đồng)

**Địa bàn nào có thu nhập bình quân tháng cao trong năm 2025?**

Mỗi cột dùng giá trị lớn nhất của chỉ báo thu nhập bình quân tháng đã được tính ở nguồn. Chart không tự tính trung bình. Giới hạn 10 dòng và không loại mã VN.

`echarts_timeseries_bar` · UUID `ede3f8a4-b455-4cca-92f0-be9db218e35c` · [Cấu hình `charts/chart_09.yaml`](#params-9)

|Thuộc tính|Giá trị|
|---|---|
|Nguồn Trino|[v7_economic · SQL gốc](#v7_economic) · `delta.economic.fact_economic_statistics`, `delta.shared.dim_date`, `delta.shared.dim_location`, `delta.economic.dim_economic_indicator`, `delta.economic.dim_industry`|
|Metric|Thu nhập = `MAX(val)`|
|Chiều và cột|`x_axis="province"`, `groupby=[]`|
|Trục hiển thị|X = `province`, Y = Thu nhập. Cột đứng, dùng trục phân loại|
|Lọc tại chart|`year_label == "2025"` AND `indicator_code == "average_monthly_income"`|
|Native Filter|Không có|
|Thời gian|year_label = 2025. time_range = `No filter`. Không nhóm theo lịch, time grain không khai báo|
|Giới hạn|row_limit = 10, series_limit = không khai báo|
|Sắp xếp|`order_desc=true`, `x_axis_sort_asc=false`, `sort_series_type="sum"`|
|Đơn vị|Nghìn đồng theo nhãn, SQL không đổi thang|
|Định dạng số|`y_axis_format=",.0f"`|
|Màu|`color_scheme="d3Category20c"`|
|Tooltip|`rich_tooltip=true`, `showTooltipTotal=false`, `showTooltipPercentage=false`, `tooltipSortByMetric=false`, `tooltipTimeFormat="smart_date"`|
|Chú giải|`show_legend=false`, `legendType="scroll"`, `legendOrientation="top"`|
|Hiển thị|`show_value=true`, `stack=null`|
|Vị trí và kích thước|Hàng 6 (`ROW-9`), ô 1, cột 1–6 trên 12 · rộng × cao = 6 × 50 · `CHART-9`|
|query_context|`null`|

[↑ Tra cứu](#index)


<a id="chart-10"></a>

### 10 · Chuyển dịch cơ cấu GDP 2015–2025 (%)

**Tỷ trọng các thành phần GDP dịch chuyển ra sao theo năm?**

Miền chồng dùng giá trị lớn nhất mỗi năm của bốn chỉ báo cấp VN gồm nông nghiệp, công nghiệp và xây dựng, dịch vụ và thuế sản phẩm. Tiêu đề nêu 2015–2025, mô tả nêu 2025, cả hai đều không phải điều kiện lọc năm.

`echarts_timeseries_line` · UUID `1adb07a3-8418-48a1-8459-42145bf7fccf` · [Cấu hình `charts/chart_10.yaml`](#params-10)

|Thuộc tính|Giá trị|
|---|---|
|Nguồn Trino|[v7_economic · SQL gốc](#v7_economic) · `delta.economic.fact_economic_statistics`, `delta.shared.dim_date`, `delta.shared.dim_location`, `delta.economic.dim_economic_indicator`, `delta.economic.dim_industry`|
|Metric|Tỷ trọng GDP = `MAX(val)`|
|Chiều và cột|`x_axis="year_label"`, `groupby=["indicator_name"]`|
|Trục hiển thị|X = `year_label`, Y = Tỷ trọng GDP. Miền chồng, dùng trục phân loại|
|Lọc tại chart|`indicator_code IN ["agriculture_share", "industry_construction_share", "service_share", "product_tax_share"]` AND `location_code == "VN"`|
|Native Filter|Không có|
|Thời gian|Không giới hạn thời gian trong SQL hoặc điều kiện cố định của chart. time_range = `No filter`. Năm, time grain không khai báo|
|Giới hạn|row_limit = 100, series_limit = 0|
|Sắp xếp|`order_desc=false`, `x_axis_sort_asc=true`, `sort_series_type="sum"`|
|Đơn vị|% theo nhãn, giá trị nguồn|
|Định dạng số|`y_axis_format="SMART_NUMBER"`|
|Màu|`color_scheme="d3Category20b"`|
|Tooltip|`rich_tooltip=true`, `showTooltipTotal=false`, `showTooltipPercentage=false`, `tooltipSortByMetric=true`, `tooltipTimeFormat="smart_date"`|
|Chú giải|`show_legend=true`, `legendType="scroll"`, `legendOrientation="top"`|
|Hiển thị|`show_value=false`, `stack="Stack"`, `area=true`|
|Vị trí và kích thước|Hàng 6 (`ROW-9`), ô 2, cột 7–12 trên 12 · rộng × cao = 6 × 50 · `CHART-10`|
|query_context|`null`|

[↑ Tra cứu](#index)


<a id="chart-11"></a>

### 11 · Năng suất lao động 2025 (triệu đồng/lao động)

**Năng suất công bố năm 2025 khác nhau thế nào giữa các ngành?**

Mỗi thanh dùng mức năng suất lớn nhất theo tên ngành sau khi loại ba mã ngành. Không lọc riêng cấp VN, vì vậy nếu có nhiều địa bàn, kết quả có thể là mức cao nhất trong số đó.

`echarts_timeseries_bar` · UUID `29f69a56-4b96-4c8c-82a5-54a1d2d5cead` · [Cấu hình `charts/chart_11.yaml`](#params-11)

|Thuộc tính|Giá trị|
|---|---|
|Nguồn Trino|[v7_economic · SQL gốc](#v7_economic) · `delta.economic.fact_economic_statistics`, `delta.shared.dim_date`, `delta.shared.dim_location`, `delta.economic.dim_economic_indicator`, `delta.economic.dim_industry`|
|Metric|Năng suất = `MAX(val)`|
|Chiều và cột|`x_axis="industry_name"`, `groupby=[]`|
|Trục hiển thị|X = Năng suất, Y = `industry_name`. Thanh ngang, dùng trục phân loại|
|Lọc tại chart|`year_label == "2025"` AND `indicator_code == "productivity"` AND `industry_code NOT IN ["ALL", "UNKNOWN", "NOT_APPLICABLE"]`|
|Native Filter|Không có|
|Thời gian|year_label = 2025. time_range = `No filter`. Không nhóm theo lịch, time grain không khai báo|
|Giới hạn|row_limit = 10, series_limit = không khai báo|
|Sắp xếp|`order_desc=true`, `x_axis_sort_asc=false`, `sort_series_type="sum"`|
|Đơn vị|Triệu đồng/lao động theo nhãn|
|Định dạng số|`y_axis_format=",.2f"`|
|Màu|`color_scheme="d3Category20c"`|
|Tooltip|`rich_tooltip=true`, `showTooltipTotal=false`, `showTooltipPercentage=false`, `tooltipSortByMetric=false`, `tooltipTimeFormat="smart_date"`|
|Chú giải|`show_legend=false`, `legendType="scroll"`, `legendOrientation="top"`|
|Hiển thị|`show_value=true`, `stack=null`|
|Vị trí và kích thước|Hàng 7 (`ROW-11`), ô 1, cột 1–12 trên 12 · rộng × cao = 12 × 50 · `CHART-11`|
|query_context|`null`|

[↑ Tra cứu](#index)


<a id="chart-33"></a>

### 33 · Đối chiếu đào tạo và thu nhập theo địa phương 2025

**Địa phương có tỷ lệ qua đào tạo và thu nhập năm 2025 ở mức nào?**

SQL loại VN, giữ tên tỉnh có đủ hai mã chỉ báo, lấy MAX từng chỉ báo và chia thu nhập cho 1.000. Bảng không tính tương quan. Mô tả ghi tối thiểu 10 mẫu lương nhưng SQL này không có điều kiện đó.

`table` · UUID `ebb7bece-e324-4be5-a468-722c674f46ff` · [Cấu hình `charts/chart_33.yaml`](#params-33)

|Thuộc tính|Giá trị|
|---|---|
|Nguồn Trino|[v7_training_income · SQL gốc](#v7_training_income) · `delta.economic.fact_economic_statistics`, `delta.shared.dim_date`, `delta.shared.dim_location`, `delta.economic.dim_economic_indicator`|
|Metric|Bảng raw, không tổng hợp thêm ở chart|
|Chiều và cột|`groupby=[]`, `all_columns=["province", "trained_pct", "income_million"]`, `query_mode="raw"`|
|Trục hiển thị|Không có trục X/Y|
|Lọc tại chart|Không có adhoc_filters|
|Native Filter|Không có|
|Thời gian|Năm 2025 trong SQL. time_range = `No filter`. Không nhóm theo lịch, time grain không khai báo|
|Giới hạn|row_limit = 100, series_limit = không khai báo|
|Sắp xếp|`order_by_cols=[]`|
|Đơn vị|Tỷ lệ gốc trained_pct và triệu VNĐ theo income_million|
|Định dạng số|Không khai báo|
|Màu|`color_scheme="d3Category20c"`|
|Tooltip|Không khai báo|
|Chú giải|`show_legend=true`|
|Hiển thị|`page_length=10`, `show_cell_bars=false`|
|Vị trí và kích thước|Hàng 8 (`ROW-33`), ô 1, cột 1–12 trên 12 · rộng × cao = 12 × 46 · `CHART-33`|
|query_context|`null`|

[↑ Tra cứu](#index)


<a id="nhom-3"></a>

## 3. Nhu cầu tuyển dụng

Ghi chú từ `MARKDOWN-12`

> Tin thu thập không đồng nghĩa vị trí đang tuyển. Nguồn thay đổi mạnh năm 2026; không suy ra tăng trưởng thị trường.


<a id="chart-12"></a>

### 12 · Tin tuyển dụng theo tháng và nguồn từ 2025

**Số tin thu thập từ mỗi nguồn biến động ra sao từ tháng 1/2025?**

SQL bỏ ngày đăng NULL và lấy bảy ký tự đầu của ngày làm tháng. Mỗi điểm đếm các mã tin riêng trong một tháng và nguồn. Mô tả cảnh báo thay đổi nguồn từ 2026 và tháng cuối chưa đủ dữ liệu.

`echarts_timeseries_line` · UUID `8dfa6cc7-94a5-4fa7-a104-5a06a6a9b1ef` · [Cấu hình `charts/chart_12.yaml`](#params-12)

|Thuộc tính|Giá trị|
|---|---|
|Nguồn Trino|[v7_monthly · SQL gốc](#v7_monthly) · `delta.jobs.fact_job_posting`|
|Metric|Số tin = `COUNT(DISTINCT job_id)`|
|Chiều và cột|`x_axis="month"`, `groupby=["source_name"]`|
|Trục hiển thị|X = `month`, Y = Số tin. Đường, dùng trục phân loại|
|Lọc tại chart|`month >= "2025-01"`|
|Native Filter|Nguồn tuyển dụng (`source_name`)|
|Thời gian|Tháng từ 2025-01, posted_date khác NULL. time_range = `No filter`. Tháng, time grain không khai báo|
|Giới hạn|row_limit = 1000, series_limit = không khai báo|
|Sắp xếp|`order_desc=false`, `x_axis_sort_asc=true`, `sort_series_type="sum"`|
|Đơn vị|Tin|
|Định dạng số|`y_axis_format="SMART_NUMBER"`|
|Màu|`color_scheme="d3Category20b"`|
|Tooltip|`rich_tooltip=true`, `showTooltipTotal=false`, `showTooltipPercentage=false`, `tooltipSortByMetric=true`, `tooltipTimeFormat="smart_date"`|
|Chú giải|`show_legend=true`, `legendType="scroll"`, `legendOrientation="top"`|
|Hiển thị|`show_value=false`, `stack=null`|
|Vị trí và kích thước|Hàng 10 (`ROW-12`), ô 1, cột 1–6 trên 12 · rộng × cao = 6 × 50 · `CHART-12`|
|query_context|`null`|

[↑ Tra cứu](#index)


<a id="chart-13"></a>

### 13 · Top 10 địa phương tuyển dụng

**Địa phương nào có nhiều tin nhất sau khi bỏ địa danh không rõ?**

SQL thay tên tỉnh thiếu bằng “Không xác định”. Chart loại nhãn này và NULL rồi đếm mã tin riêng theo tên tỉnh, giới hạn 10 dòng.

`echarts_timeseries_bar` · UUID `99ba53e8-b8df-4bbc-a816-0453de966ff5` · [Cấu hình `charts/chart_13.yaml`](#params-13)

|Thuộc tính|Giá trị|
|---|---|
|Nguồn Trino|[v7_jobs · SQL gốc](#v7_jobs) · `delta.jobs.fact_job_posting`, `delta.shared.dim_location`, `delta.jobs.dim_company`|
|Metric|Số tin = `COUNT(DISTINCT job_id)`|
|Chiều và cột|`x_axis="province"`, `groupby=[]`|
|Trục hiển thị|X = Số tin, Y = `province`. Thanh ngang, dùng trục phân loại|
|Lọc tại chart|`province IS NOT NULL` AND `province != "Không xác định"`|
|Native Filter|Nguồn tuyển dụng (`source_name`), Địa phương tuyển dụng (`province`), Năm đăng tuyển (`job_year`)|
|Thời gian|Không giới hạn thời gian trong SQL hoặc điều kiện cố định của chart. time_range = `No filter`. Không nhóm theo lịch, time grain không khai báo|
|Giới hạn|row_limit = 10, series_limit = không khai báo|
|Sắp xếp|`order_desc=true`, `x_axis_sort_asc=false`, `sort_series_type="sum"`|
|Đơn vị|Tin|
|Định dạng số|`y_axis_format="SMART_NUMBER"`|
|Màu|`color_scheme="d3Category20c"`|
|Tooltip|`rich_tooltip=true`, `showTooltipTotal=false`, `showTooltipPercentage=false`, `tooltipSortByMetric=false`, `tooltipTimeFormat="smart_date"`|
|Chú giải|`show_legend=false`, `legendType="scroll"`, `legendOrientation="top"`|
|Hiển thị|`show_value=true`, `stack=null`|
|Vị trí và kích thước|Hàng 10 (`ROW-12`), ô 2, cột 7–12 trên 12 · rộng × cao = 6 × 55 · `CHART-13`|
|query_context|`null`|

[↑ Tra cứu](#index)


<a id="chart-14"></a>

### 14 · Trình độ học vấn

**Các tin phân bổ thế nào theo trình độ học vấn?**

SQL chuyển mã học vấn thành nhãn, gom các mã còn lại vào “Không có thông tin”. Vành khuyên dựa trên số mã tin khác nhau theo nhãn và hiển thị tỷ lệ từng phần.

`pie` · UUID `8fca14b0-4b12-4abb-9a54-4d42c489e6df` · [Cấu hình `charts/chart_14.yaml`](#params-14)

|Thuộc tính|Giá trị|
|---|---|
|Nguồn Trino|[v7_jobs · SQL gốc](#v7_jobs) · `delta.jobs.fact_job_posting`, `delta.shared.dim_location`, `delta.jobs.dim_company`|
|Metric|Số tin = `COUNT(DISTINCT job_id)`|
|Chiều và cột|`groupby=["education"]`|
|Trục hiển thị|Không có trục X/Y|
|Lọc tại chart|Không có adhoc_filters|
|Native Filter|Nguồn tuyển dụng (`source_name`), Địa phương tuyển dụng (`province`), Năm đăng tuyển (`job_year`)|
|Thời gian|Không giới hạn thời gian trong SQL hoặc điều kiện cố định của chart. time_range = `không khai báo`. Không nhóm theo lịch, time grain không khai báo|
|Giới hạn|row_limit = 100, series_limit = không khai báo|
|Sắp xếp|Không khai báo|
|Đơn vị|Tin, nhãn %|
|Định dạng số|`label_type="key_percent"`|
|Màu|`color_scheme="d3Category20b"`|
|Tooltip|Không khai báo|
|Chú giải|`show_legend=true`|
|Hiển thị|`show_labels=true`, `donut=true`|
|Vị trí và kích thước|Hàng 11 (`ROW-14`), ô 1, cột 1–6 trên 12 · rộng × cao = 6 × 50 · `CHART-14`|
|query_context|`null`|

[↑ Tra cứu](#index)


<a id="chart-15"></a>

### 15 · Phân bố mức lương (triệu VNĐ)

**Mỗi khoảng lương có bao nhiêu tin?**

SQL chia lương giữa khoảng theo các ngưỡng 5, 10, 20, 30 và 50 triệu. Giá trị đúng ngưỡng thuộc khoảng phía trên. Chart bỏ nhóm NULL rồi đếm mã tin riêng theo khoảng. Chiều cao cột là số tin.

`echarts_timeseries_bar` · UUID `204604f0-0a06-44f8-9f06-eba97ecb1b09` · [Cấu hình `charts/chart_15.yaml`](#params-15)

|Thuộc tính|Giá trị|
|---|---|
|Nguồn Trino|[v7_jobs · SQL gốc](#v7_jobs) · `delta.jobs.fact_job_posting`, `delta.shared.dim_location`, `delta.jobs.dim_company`|
|Metric|Số tin = `COUNT(DISTINCT job_id)`|
|Chiều và cột|`x_axis="salary_band"`, `groupby=[]`|
|Trục hiển thị|X = `salary_band`, Y = Số tin. Cột đứng, dùng trục phân loại|
|Lọc tại chart|`salary_band IS NOT NULL`|
|Native Filter|Nguồn tuyển dụng (`source_name`), Địa phương tuyển dụng (`province`), Năm đăng tuyển (`job_year`)|
|Thời gian|Không giới hạn thời gian trong SQL hoặc điều kiện cố định của chart. time_range = `No filter`. Không nhóm theo lịch, time grain không khai báo|
|Giới hạn|row_limit = 100, series_limit = không khai báo|
|Sắp xếp|`order_desc=true`, `x_axis_sort_asc=false`, `sort_series_type="sum"`|
|Đơn vị|Tin theo khoảng triệu VNĐ|
|Định dạng số|`y_axis_format="SMART_NUMBER"`|
|Màu|`color_scheme="d3Category20c"`|
|Tooltip|`rich_tooltip=true`, `showTooltipTotal=false`, `showTooltipPercentage=false`, `tooltipSortByMetric=false`, `tooltipTimeFormat="smart_date"`|
|Chú giải|`show_legend=false`, `legendType="scroll"`, `legendOrientation="top"`|
|Hiển thị|`show_value=false`, `stack=null`|
|Vị trí và kích thước|Hàng 11 (`ROW-14`), ô 2, cột 7–12 trên 12 · rộng × cao = 6 × 50 · `CHART-15`|
|query_context|`null`|

[↑ Tra cứu](#index)


<a id="chart-16"></a>

### 16 · Lương phân bố theo trình độ (triệu VNĐ)

**Mức lương phân bố thế nào giữa các nhóm học vấn?**

Mỗi mẫu là trung bình lương đã đổi sang triệu đồng trong cùng mã tin và nhóm học vấn. Hộp mô tả phân bố các mẫu của nhóm. Không có điều kiện loại lương NULL riêng ở chart.

`box_plot` · UUID `b4636048-f99e-4abf-9095-5a2da108888e` · [Cấu hình `charts/chart_16.yaml`](#params-16)

|Thuộc tính|Giá trị|
|---|---|
|Nguồn Trino|[v7_jobs · SQL gốc](#v7_jobs) · `delta.jobs.fact_job_posting`, `delta.shared.dim_location`, `delta.jobs.dim_company`|
|Metric|Giá trị mẫu = `AVG(salary_million)`|
|Chiều và cột|`groupby=["education"]`, `columns=["job_id"]`|
|Trục hiển thị|Nhóm = education, phân bố = Giá trị mẫu. Không gán X/Y tường minh|
|Lọc tại chart|Không có adhoc_filters|
|Native Filter|Nguồn tuyển dụng (`source_name`), Địa phương tuyển dụng (`province`), Năm đăng tuyển (`job_year`)|
|Thời gian|Không giới hạn thời gian trong SQL hoặc điều kiện cố định của chart. time_range = `No filter`. Không nhóm theo lịch, time grain không khai báo|
|Giới hạn|row_limit = 50000, series_limit = không khai báo|
|Sắp xếp|Không khai báo|
|Đơn vị|Triệu VNĐ, kỳ trả chưa xác minh|
|Định dạng số|Không khai báo|
|Màu|`color_scheme="d3Category20b"`|
|Tooltip|Không khai báo|
|Chú giải|Không khai báo|
|Hiển thị|`whisker_options="Tukey"`|
|Vị trí và kích thước|Hàng 12 (`ROW-16`), ô 1, cột 1–6 trên 12 · rộng × cao = 6 × 55 · `CHART-16`|
|query_context|`null`|

[↑ Tra cứu](#index)


<a id="chart-17"></a>

### 17 · Top doanh nghiệp tuyển dụng

**Tên doanh nghiệp nào xuất hiện trên nhiều tin khác nhau?**

Mỗi thanh đếm mã tin riêng theo tên công ty. Các công ty trùng tên có thể gộp chung. SQL thay tên thiếu bằng “Không xác định” và chart giữ nhóm này.

`echarts_timeseries_bar` · UUID `13b1c5d3-e79c-4a0b-b097-59443750e618` · [Cấu hình `charts/chart_17.yaml`](#params-17)

|Thuộc tính|Giá trị|
|---|---|
|Nguồn Trino|[v7_jobs · SQL gốc](#v7_jobs) · `delta.jobs.fact_job_posting`, `delta.shared.dim_location`, `delta.jobs.dim_company`|
|Metric|Số tin = `COUNT(DISTINCT job_id)`|
|Chiều và cột|`x_axis="company"`, `groupby=[]`|
|Trục hiển thị|X = Số tin, Y = `company`. Thanh ngang, dùng trục phân loại|
|Lọc tại chart|Không có adhoc_filters|
|Native Filter|Nguồn tuyển dụng (`source_name`), Địa phương tuyển dụng (`province`), Năm đăng tuyển (`job_year`)|
|Thời gian|Không giới hạn thời gian trong SQL hoặc điều kiện cố định của chart. time_range = `No filter`. Không nhóm theo lịch, time grain không khai báo|
|Giới hạn|row_limit = 10, series_limit = không khai báo|
|Sắp xếp|`order_desc=true`, `x_axis_sort_asc=false`, `sort_series_type="sum"`|
|Đơn vị|Tin|
|Định dạng số|`y_axis_format="SMART_NUMBER"`|
|Màu|`color_scheme="d3Category20c"`|
|Tooltip|`rich_tooltip=true`, `showTooltipTotal=false`, `showTooltipPercentage=false`, `tooltipSortByMetric=false`, `tooltipTimeFormat="smart_date"`|
|Chú giải|`show_legend=true`, `legendType="scroll"`, `legendOrientation="top"`|
|Hiển thị|`show_value=false`, `stack=null`|
|Vị trí và kích thước|Hàng 12 (`ROW-16`), ô 2, cột 7–12 trên 12 · rộng × cao = 6 × 50 · `CHART-17`|
|query_context|`null`|

[↑ Tra cứu](#index)


<a id="nhom-4"></a>

## 4. Năng lực đào tạo

Ghi chú từ `MARKDOWN-18`

> 21 trường khảo sát; chỉ tiêu không phải số tốt nghiệp. Học phí chỉ so sánh đơn vị năm.


<a id="chart-18"></a>

### 18 · Xu hướng chỉ tiêu tuyển sinh

**Quy mô chỉ tiêu thay đổi thế nào theo năm tuyển sinh?**

Mỗi điểm cộng quota_total_contribution của tất cả dòng cùng năm, qua các trường và nhóm ngành. Số này không đo số nhập học thực tế.

`echarts_timeseries_line` · UUID `91982221-f05c-4949-add7-401c244eaee0` · [Cấu hình `charts/chart_18.yaml`](#params-18)

|Thuộc tính|Giá trị|
|---|---|
|Nguồn Trino|[v7_education · SQL gốc](#v7_education) · `delta.education.fact_admission`, `delta.education.dim_major`, `delta.education.dim_university`|
|Metric|Chỉ tiêu = `SUM(quota)`|
|Chiều và cột|`x_axis="year_label"`, `groupby=[]`|
|Trục hiển thị|X = `year_label`, Y = Chỉ tiêu. Đường, dùng trục phân loại|
|Lọc tại chart|Không có adhoc_filters|
|Native Filter|Không có|
|Thời gian|Không giới hạn thời gian trong SQL hoặc điều kiện cố định của chart. time_range = `No filter`. Năm, time grain không khai báo|
|Giới hạn|row_limit = 100, series_limit = không khai báo|
|Sắp xếp|`order_desc=false`, `x_axis_sort_asc=true`, `sort_series_type="sum"`|
|Đơn vị|Chỉ tiêu|
|Định dạng số|`y_axis_format="SMART_NUMBER"`|
|Màu|`color_scheme="d3Category20b"`|
|Tooltip|`rich_tooltip=true`, `showTooltipTotal=false`, `showTooltipPercentage=false`, `tooltipSortByMetric=true`, `tooltipTimeFormat="smart_date"`|
|Chú giải|`show_legend=true`, `legendType="scroll"`, `legendOrientation="top"`|
|Hiển thị|`show_value=false`, `stack=null`|
|Vị trí và kích thước|Hàng 14 (`ROW-18`), ô 1, cột 1–6 trên 12 · rộng × cao = 6 × 50 · `CHART-18`|
|query_context|`null`|

[↑ Tra cứu](#index)


<a id="chart-19"></a>

### 19 · Chỉ tiêu theo nhóm ngành 2026

**Nhóm ngành nào đóng góp nhiều chỉ tiêu năm 2026?**

Diện tích từng ô biểu diễn tổng phần đóng góp chỉ tiêu của các dòng cùng nhóm ngành sau khi chọn năm 2026. Nhãn hiển thị tên và giá trị.

`treemap_v2` · UUID `b8f087a2-9ed3-4524-a755-e0a993763499` · [Cấu hình `charts/chart_19.yaml`](#params-19)

|Thuộc tính|Giá trị|
|---|---|
|Nguồn Trino|[v7_education · SQL gốc](#v7_education) · `delta.education.fact_admission`, `delta.education.dim_major`, `delta.education.dim_university`|
|Metric|Chỉ tiêu = `SUM(quota)`|
|Chiều và cột|`groupby=["major_group"]`|
|Trục hiển thị|Không có trục X/Y|
|Lọc tại chart|`year_label == "2026"`|
|Native Filter|Không có|
|Thời gian|year_label = 2026. time_range = `No filter`. Không nhóm theo lịch, time grain không khai báo|
|Giới hạn|row_limit = 100, series_limit = không khai báo|
|Sắp xếp|Không khai báo|
|Đơn vị|Chỉ tiêu|
|Định dạng số|`number_format="SMART_NUMBER"`, `label_type="key_value"`|
|Màu|`color_scheme="d3Category20c"`|
|Tooltip|Không khai báo|
|Chú giải|Không khai báo|
|Hiển thị|`show_labels=true`|
|Vị trí và kích thước|Hàng 14 (`ROW-18`), ô 2, cột 7–12 trên 12 · rộng × cao = 6 × 55 · `CHART-19`|
|query_context|`null`|

[↑ Tra cứu](#index)


<a id="chart-20"></a>

### 20 · Chỉ tiêu theo nhóm ngành qua các năm

**Cơ cấu chỉ tiêu theo nhóm ngành biến động thế nào qua các năm?**

Miền chồng cộng chỉ tiêu theo từng cặp năm và nhóm ngành. Giá trị là số lượng tuyệt đối, không có phép chia cho tổng năm.

`echarts_timeseries_line` · UUID `0354c51f-f2b2-4096-a55d-c7439daa3988` · [Cấu hình `charts/chart_20.yaml`](#params-20)

|Thuộc tính|Giá trị|
|---|---|
|Nguồn Trino|[v7_education · SQL gốc](#v7_education) · `delta.education.fact_admission`, `delta.education.dim_major`, `delta.education.dim_university`|
|Metric|Chỉ tiêu = `SUM(quota)`|
|Chiều và cột|`x_axis="year_label"`, `groupby=["major_group"]`|
|Trục hiển thị|X = `year_label`, Y = Chỉ tiêu. Miền chồng, dùng trục phân loại|
|Lọc tại chart|Không có adhoc_filters|
|Native Filter|Không có|
|Thời gian|Không giới hạn thời gian trong SQL hoặc điều kiện cố định của chart. time_range = `No filter`. Năm, time grain không khai báo|
|Giới hạn|row_limit = 100, series_limit = không khai báo|
|Sắp xếp|`order_desc=false`, `x_axis_sort_asc=true`, `sort_series_type="sum"`|
|Đơn vị|Chỉ tiêu|
|Định dạng số|`y_axis_format="SMART_NUMBER"`|
|Màu|`color_scheme="d3Category20b"`|
|Tooltip|`rich_tooltip=true`, `showTooltipTotal=false`, `showTooltipPercentage=false`, `tooltipSortByMetric=true`, `tooltipTimeFormat="smart_date"`|
|Chú giải|`show_legend=true`, `legendType="scroll"`, `legendOrientation="top"`|
|Hiển thị|`show_value=false`, `stack="Stack"`, `area=true`|
|Vị trí và kích thước|Hàng 15 (`ROW-20`), ô 1, cột 1–6 trên 12 · rộng × cao = 6 × 50 · `CHART-20`|
|query_context|`null`|

[↑ Tra cứu](#index)


<a id="chart-21"></a>

### 21 · Học phí năm phân bố theo nhóm ngành 2026 (triệu VNĐ)

**Học phí năm 2026 phân tán thế nào trong từng nhóm ngành?**

SQL chỉ giữ học phí tính theo năm có số liệu và chia một triệu. Chart lấy trung bình theo admission_fact_key trong nhóm ngành rồi biểu diễn phân bố các mẫu bằng hộp. Mỗi mẫu gắn với bản ghi tuyển sinh, không nhất thiết là một trường.

`box_plot` · UUID `40ad620e-78db-4e80-9fc5-deadfc80713b` · [Cấu hình `charts/chart_21.yaml`](#params-21)

|Thuộc tính|Giá trị|
|---|---|
|Nguồn Trino|[v7_tuition · SQL gốc](#v7_tuition) · `delta.education.fact_admission`, `delta.education.dim_major`, `delta.education.dim_university`|
|Metric|Giá trị mẫu = `AVG(tuition_million)`|
|Chiều và cột|`groupby=["major_group"]`, `columns=["admission_fact_key"]`|
|Trục hiển thị|Nhóm = major_group, phân bố = Giá trị mẫu. Không gán X/Y tường minh|
|Lọc tại chart|`year_label == "2026"`|
|Native Filter|Không có|
|Thời gian|year_label = 2026. time_range = `No filter`. Không nhóm theo lịch, time grain không khai báo|
|Giới hạn|row_limit = 50000, series_limit = không khai báo|
|Sắp xếp|Không khai báo|
|Đơn vị|Triệu VNĐ/năm|
|Định dạng số|Không khai báo|
|Màu|`color_scheme="d3Category20c"`|
|Tooltip|Không khai báo|
|Chú giải|Không khai báo|
|Hiển thị|`whisker_options="Tukey"`|
|Vị trí và kích thước|Hàng 15 (`ROW-20`), ô 2, cột 7–12 trên 12 · rộng × cao = 6 × 55 · `CHART-21`|
|query_context|`null`|

[↑ Tra cứu](#index)


<a id="chart-22"></a>

### 22 · Top trường theo chỉ tiêu 2026

**Trường nào có tổng chỉ tiêu lớn trong năm 2026?**

Diện tích ô dựa trên tổng chỉ tiêu theo tên trường. Giới hạn 10 dòng nhưng không khai báo tiêu chí sắp xếp, nên chưa thể xác nhận đây là 10 tổng lớn nhất.

`treemap_v2` · UUID `6dcf1098-e44c-4e77-94bd-7ed8a0ac0784` · [Cấu hình `charts/chart_22.yaml`](#params-22)

|Thuộc tính|Giá trị|
|---|---|
|Nguồn Trino|[v7_education · SQL gốc](#v7_education) · `delta.education.fact_admission`, `delta.education.dim_major`, `delta.education.dim_university`|
|Metric|Chỉ tiêu = `SUM(quota)`|
|Chiều và cột|`groupby=["university"]`|
|Trục hiển thị|Không có trục X/Y|
|Lọc tại chart|`year_label == "2026"`|
|Native Filter|Không có|
|Thời gian|year_label = 2026. time_range = `No filter`. Không nhóm theo lịch, time grain không khai báo|
|Giới hạn|row_limit = 10, series_limit = không khai báo|
|Sắp xếp|Không khai báo|
|Đơn vị|Chỉ tiêu|
|Định dạng số|`number_format="SMART_NUMBER"`, `label_type="key_value"`|
|Màu|`color_scheme="d3Category20b"`|
|Tooltip|Không khai báo|
|Chú giải|Không khai báo|
|Hiển thị|`show_labels=true`|
|Vị trí và kích thước|Hàng 16 (`ROW-22`), ô 1, cột 1–12 trên 12 · rộng × cao = 12 × 55 · `CHART-22`|
|query_context|`null`|

[↑ Tra cứu](#index)


<a id="nhom-5"></a>

## 5. Tương thích đào tạo và tuyển dụng

Ghi chú từ `MARKDOWN-23`

> ML kỳ 2025. Chênh lệch tỷ trọng không phải thiếu hụt tuyệt đối. Lương đăng tuyển khác thu nhập thống kê.


<a id="chart-23"></a>

### 23 · Tỷ trọng tuyển dụng và đào tạo

**Tỷ trọng tuyển dụng và đào tạo trong cùng nhóm ngành khác nhau thế nào?**

Hai thanh dùng riêng giá trị lớn nhất của demand_share và training_share trong mỗi nhóm. Hai tỷ trọng đã có trong bảng ML, chart không tính lại mẫu số từ posting_count hoặc quota.

`echarts_timeseries_bar` · UUID `cbc99ce0-9419-4f45-a481-a56c83da5bff` · [Cấu hình `charts/chart_23.yaml`](#params-23)

|Thuộc tính|Giá trị|
|---|---|
|Nguồn Trino|[v7_gap · SQL gốc](#v7_gap) · `delta.ml.ml_training_gap`, `delta.ml.ml_runs`|
|Metric|Tuyển dụng = `MAX(demand_share)`<br>Đào tạo = `MAX(training_share)`|
|Chiều và cột|`x_axis="group_name"`, `groupby=[]`|
|Trục hiển thị|X = Tuyển dụng, Đào tạo, Y = `group_name`. Thanh ngang, dùng trục phân loại|
|Lọc tại chart|Không có adhoc_filters|
|Native Filter|Không có|
|Thời gian|SQL chọn run gap có status completed mới nhất theo created_at DESC, run_id DESC. Không cố định năm. time_range = `No filter`. Không nhóm theo lịch, time grain không khai báo|
|Giới hạn|row_limit = 100, series_limit = không khai báo|
|Sắp xếp|`order_desc=true`, `x_axis_sort_asc=false`, `sort_series_type="sum"`|
|Đơn vị|% hiển thị từ tỷ phần|
|Định dạng số|`y_axis_format=".0%"`|
|Màu|`color_scheme="d3Category20c"`|
|Tooltip|`rich_tooltip=true`, `showTooltipTotal=false`, `showTooltipPercentage=false`, `tooltipSortByMetric=false`, `tooltipTimeFormat="smart_date"`|
|Chú giải|`show_legend=true`, `legendType="scroll"`, `legendOrientation="top"`|
|Hiển thị|`show_value=false`, `stack=null`|
|Vị trí và kích thước|Hàng 18 (`ROW-23`), ô 1, cột 1–6 trên 12 · rộng × cao = 6 × 48 · `CHART-23`|
|query_context|`null`|

[↑ Tra cứu](#index)


<a id="chart-24"></a>

### 24 · Chênh lệch cơ cấu (điểm phần trăm)

**Mức chênh lệch cơ cấu được lưu cho mỗi nhóm là bao nhiêu?**

Chart lấy gap_pp lớn nhất trong từng nhóm. SQL đọc cột chênh lệch có sẵn, không cho biết chiều phép trừ. Không thể suy ra số lao động thiếu từ giá trị này.

`echarts_timeseries_bar` · UUID `d4733813-f8c3-4403-bab5-b7b30152d0ce` · [Cấu hình `charts/chart_24.yaml`](#params-24)

|Thuộc tính|Giá trị|
|---|---|
|Nguồn Trino|[v7_gap · SQL gốc](#v7_gap) · `delta.ml.ml_training_gap`, `delta.ml.ml_runs`|
|Metric|Chênh lệch = `MAX(gap_pp)`|
|Chiều và cột|`x_axis="group_name"`, `groupby=[]`|
|Trục hiển thị|X = Chênh lệch, Y = `group_name`. Thanh ngang, dùng trục phân loại|
|Lọc tại chart|Không có adhoc_filters|
|Native Filter|Không có|
|Thời gian|SQL chọn run gap có status completed mới nhất theo created_at DESC, run_id DESC. Không cố định năm. time_range = `No filter`. Không nhóm theo lịch, time grain không khai báo|
|Giới hạn|row_limit = 100, series_limit = không khai báo|
|Sắp xếp|`order_desc=true`, `x_axis_sort_asc=false`, `sort_series_type="sum"`|
|Đơn vị|Điểm phần trăm|
|Định dạng số|`y_axis_format=",.2f"`|
|Màu|`color_scheme="d3Category20b"`|
|Tooltip|`rich_tooltip=true`, `showTooltipTotal=false`, `showTooltipPercentage=false`, `tooltipSortByMetric=false`, `tooltipTimeFormat="smart_date"`|
|Chú giải|`show_legend=true`, `legendType="scroll"`, `legendOrientation="top"`|
|Hiển thị|`show_value=true`, `stack=null`|
|Vị trí và kích thước|Hàng 18 (`ROW-23`), ô 2, cột 7–12 trên 12 · rộng × cao = 6 × 48 · `CHART-24`|
|query_context|`null`|

[↑ Tra cứu](#index)


<a id="chart-25"></a>

### 25 · Đối chiếu lương đăng tuyển và thu nhập 2025

**Lương đăng tuyển và thu nhập thống kê năm 2025 khác nhau thế nào theo địa phương?**

Bảng ghép địa bàn có cả hai nguồn. SQL đếm dòng lương hợp lệ, giữ ít nhất 10 mẫu, lấy trung vị xấp xỉ chia một triệu. Thu nhập là mức lớn nhất của chỉ báo bình quân tháng chia 1.000. Cả hai làm tròn hai chữ số. Hai đại lượng có định nghĩa khác nhau.

`table` · UUID `da354ca9-4d42-4045-b980-6601c8718d17` · [Cấu hình `charts/chart_25.yaml`](#params-25)

|Thuộc tính|Giá trị|
|---|---|
|Nguồn Trino|[v7_regional · SQL gốc](#v7_regional) · `delta.jobs.fact_job_posting`, `delta.economic.fact_economic_statistics`, `delta.economic.dim_economic_indicator`, `delta.shared.dim_date`, `delta.shared.dim_location`|
|Metric|Bảng raw, không tổng hợp thêm ở chart|
|Chiều và cột|`groupby=[]`, `all_columns=["province", "salary_samples", "advertised", "income"]`, `query_mode="raw"`|
|Trục hiển thị|Không có trục X/Y|
|Lọc tại chart|Không có adhoc_filters|
|Native Filter|Không có|
|Thời gian|Năm 2025 trong SQL. time_range = `No filter`. Không nhóm theo lịch, time grain không khai báo|
|Giới hạn|row_limit = 100, series_limit = không khai báo|
|Sắp xếp|`order_by_cols=[]`|
|Đơn vị|Mẫu và triệu VNĐ|
|Định dạng số|Không khai báo|
|Màu|`color_scheme="d3Category20c"`|
|Tooltip|Không khai báo|
|Chú giải|`show_legend=true`|
|Hiển thị|`page_length=10`, `show_cell_bars=false`|
|Vị trí và kích thước|Hàng 19 (`ROW-25`), ô 1, cột 1–12 trên 12 · rộng × cao = 12 × 50 · `CHART-25`|
|query_context|`null`|

[↑ Tra cứu](#index)


<a id="nhom-6"></a>

## 6. Nhu cầu kỹ năng

Ghi chú từ `MARKDOWN-26`

> Kỹ năng được đề cập, không khẳng định bắt buộc. Heatmap dùng tỷ lệ trong từng nhóm.


<a id="chart-26"></a>

### 26 · Cơ cấu lượt ghi nhận kỹ năng

**Từng loại kỹ năng chiếm bao nhiêu trong các lượt ghi nhận?**

SQL ghép thông tin kỹ năng và chia thành chuyên môn, kỹ năng mềm, ngoại ngữ hoặc khác. Vành khuyên đếm mọi dòng sau ghép. Một tin có thể đóng góp nhiều lượt.

`pie` · UUID `586e66ae-4107-4d97-8f34-3f08b6723f3b` · [Cấu hình `charts/chart_26.yaml`](#params-26)

|Thuộc tính|Giá trị|
|---|---|
|Nguồn Trino|[v7_skills · SQL gốc](#v7_skills) · `delta.jobs.fact_job_skill`, `delta.jobs.dim_skill`|
|Metric|Lượt ghi nhận = `COUNT(*)`|
|Chiều và cột|`groupby=["skill_type"]`|
|Trục hiển thị|Không có trục X/Y|
|Lọc tại chart|Không có adhoc_filters|
|Native Filter|Không có|
|Thời gian|Không giới hạn thời gian trong SQL hoặc điều kiện cố định của chart. time_range = `không khai báo`. Không nhóm theo lịch, time grain không khai báo|
|Giới hạn|row_limit = 100, series_limit = không khai báo|
|Sắp xếp|Không khai báo|
|Đơn vị|Lượt ghi nhận, nhãn %|
|Định dạng số|`label_type="key_percent"`|
|Màu|`color_scheme="d3Category20b"`|
|Tooltip|Không khai báo|
|Chú giải|`show_legend=true`|
|Hiển thị|`show_labels=true`, `donut=true`|
|Vị trí và kích thước|Hàng 21 (`ROW-26`), ô 1, cột 1–6 trên 12 · rộng × cao = 6 × 50 · `CHART-26`|
|query_context|`null`|

[↑ Tra cứu](#index)


<a id="chart-27"></a>

### 27 · Kỹ năng phổ biến trong tin tuyển dụng

**Kỹ năng nào được nhiều tin khác nhau đề cập?**

Cỡ chữ phản ánh số mã tin riêng theo tên chuẩn của kỹ năng. Nếu thiếu tên, SQL dùng skill_id. Giới hạn 35 dòng, không chỉ định thứ tự chọn.

`word_cloud` · UUID `a69084f8-17f7-4fcf-8b62-244cceef64df` · [Cấu hình `charts/chart_27.yaml`](#params-27)

|Thuộc tính|Giá trị|
|---|---|
|Nguồn Trino|[v7_skills · SQL gốc](#v7_skills) · `delta.jobs.fact_job_skill`, `delta.jobs.dim_skill`|
|Metric|Số tin = `COUNT(DISTINCT job_id)`|
|Chiều và cột|`series="skill_name"`|
|Trục hiển thị|Không có trục X/Y|
|Lọc tại chart|Không có adhoc_filters|
|Native Filter|Không có|
|Thời gian|Không giới hạn thời gian trong SQL hoặc điều kiện cố định của chart. time_range = `No filter`. Không nhóm theo lịch, time grain không khai báo|
|Giới hạn|row_limit = 35, series_limit = không khai báo|
|Sắp xếp|Không khai báo|
|Đơn vị|Tin|
|Định dạng số|Không khai báo|
|Màu|`color_scheme="d3Category20c"`|
|Tooltip|Không khai báo|
|Chú giải|Không khai báo|
|Hiển thị|`size_from=12`, `size_to=48`, `rotation="flat"`|
|Vị trí và kích thước|Hàng 21 (`ROW-26`), ô 2, cột 7–12 trên 12 · rộng × cao = 6 × 55 · `CHART-27`|
|query_context|`null`|

[↑ Tra cứu](#index)


<a id="chart-34"></a>

### 34 · Top 10 kỹ năng theo số tin đề cập

**Kỹ năng nào có mặt trên nhiều tin khác nhau?**

Mỗi thanh đếm mã tin duy nhất theo tên chuẩn kỹ năng, dùng mã khi thiếu tên. Giới hạn 10 dòng. Cách đếm khác chart 26 vì nhiều lượt cùng kỹ năng trên một tin chỉ tính một lần.

`echarts_timeseries_bar` · UUID `5fe15489-e893-45c6-9c3a-486628d81eb8` · [Cấu hình `charts/chart_34.yaml`](#params-34)

|Thuộc tính|Giá trị|
|---|---|
|Nguồn Trino|[v7_skills · SQL gốc](#v7_skills) · `delta.jobs.fact_job_skill`, `delta.jobs.dim_skill`|
|Metric|Số tin đề cập = `COUNT(DISTINCT job_id)`|
|Chiều và cột|`x_axis="skill_name"`, `groupby=[]`|
|Trục hiển thị|X = Số tin đề cập, Y = `skill_name`. Thanh ngang, dùng trục phân loại|
|Lọc tại chart|Không có adhoc_filters|
|Native Filter|Không có|
|Thời gian|Không giới hạn thời gian trong SQL hoặc điều kiện cố định của chart. time_range = `No filter`. Không nhóm theo lịch, time grain không khai báo|
|Giới hạn|row_limit = 10, series_limit = không khai báo|
|Sắp xếp|`order_desc=true`, `x_axis_sort_asc=false`, `sort_series_type="sum"`|
|Đơn vị|Tin|
|Định dạng số|`y_axis_format="SMART_NUMBER"`|
|Màu|`color_scheme="d3Category20c"`|
|Tooltip|`rich_tooltip=true`, `showTooltipTotal=false`, `showTooltipPercentage=false`, `tooltipSortByMetric=false`, `tooltipTimeFormat="smart_date"`|
|Chú giải|`show_legend=false`, `legendType="scroll"`, `legendOrientation="top"`|
|Hiển thị|`show_value=true`, `stack=null`|
|Vị trí và kích thước|Hàng 22 (`ROW-34`), ô 1, cột 1–12 trên 12 · rộng × cao = 12 × 46 · `CHART-34`|
|query_context|`null`|

[↑ Tra cứu](#index)


<a id="chart-28"></a>

### 28 · Top 15 kỹ năng theo nhóm ngành (% tin đề cập)

**Kỹ năng phổ biến chung được đề cập với tỷ lệ nào trong từng nhóm?**

SQL cộng lượt nhắc theo kỹ năng trên mọi nhóm, xếp giảm dần, phá hòa theo tên và giữ hạng 1–15 qua bộ lọc chart. Mỗi ô lấy tỷ phần lớn nhất của cặp nhóm và kỹ năng nhân 100. Màu chuẩn hóa toàn ma trận. Ô trống không chứng minh tỷ lệ bằng 0.

`heatmap` · UUID `5303631d-5410-4114-a259-fad4396eb0f8` · [Cấu hình `charts/chart_28.yaml`](#params-28)

|Thuộc tính|Giá trị|
|---|---|
|Nguồn Trino|[v7_skillgap · SQL gốc](#v7_skillgap) · `delta.ml.ml_skill_gap`, `delta.ml.ml_runs`|
|Metric|Tỷ lệ tin đề cập (%) = `MAX(mentioned_posting_share)*100`|
|Chiều và cột|`all_columns_x="group_code"`, `all_columns_y="skill_name"`|
|Trục hiển thị|X = group_code, Y = skill_name, màu = Tỷ lệ tin đề cập (%)|
|Lọc tại chart|`skill_rank <= 15`|
|Native Filter|Không có|
|Thời gian|SQL chọn run gap có status completed mới nhất theo created_at DESC, run_id DESC. Không cố định năm. time_range = `No filter`. Không nhóm theo lịch, time grain không khai báo|
|Giới hạn|row_limit = 150, series_limit = không khai báo|
|Sắp xếp|`sort_x_axis="alpha_asc"`, `sort_y_axis="value_desc"`|
|Đơn vị|% tin đề cập|
|Định dạng số|Không khai báo|
|Màu|`color_scheme="d3Category20b"`, `linear_color_scheme="blue_white_yellow"`, `normalize_across="heatmap"`|
|Tooltip|Không khai báo|
|Chú giải|Không khai báo|
|Hiển thị|`show_values=false`|
|Vị trí và kích thước|Hàng 23 (`ROW-28`), ô 1, cột 1–12 trên 12 · rộng × cao = 12 × 65 · `CHART-28`|
|query_context|`null`|

[↑ Tra cứu](#index)


<a id="chart-29"></a>

### 29 · Kỹ năng và bằng chứng đào tạo

**Mỗi cặp nhóm ngành và kỹ năng có số tin, tỷ phần và bằng chứng đào tạo nào?**

Bảng hiển thị trực tiếp mã nhóm, tên kỹ năng, số tin nhắc đến, tỷ phần và bằng chứng chương trình. Dataset có tính hạng nhưng bảng không áp điều kiện top 15 của chart 28.

`table` · UUID `3ad8ccc6-f228-4507-b41d-0dee2e3516bc` · [Cấu hình `charts/chart_29.yaml`](#params-29)

|Thuộc tính|Giá trị|
|---|---|
|Nguồn Trino|[v7_skillgap · SQL gốc](#v7_skillgap) · `delta.ml.ml_skill_gap`, `delta.ml.ml_runs`|
|Metric|Bảng raw, không tổng hợp thêm ở chart|
|Chiều và cột|`groupby=[]`, `all_columns=["group_code", "skill_name", "mentioned_postings", "mentioned_posting_share", "curriculum_evidence"]`, `query_mode="raw"`|
|Trục hiển thị|Không có trục X/Y|
|Lọc tại chart|Không có adhoc_filters|
|Native Filter|Không có|
|Thời gian|SQL chọn run gap có status completed mới nhất theo created_at DESC, run_id DESC. Không cố định năm. time_range = `No filter`. Không nhóm theo lịch, time grain không khai báo|
|Giới hạn|row_limit = 1000, series_limit = không khai báo|
|Sắp xếp|`order_by_cols=[]`|
|Đơn vị|Số tin, tỷ phần gốc và nội dung bằng chứng|
|Định dạng số|Không khai báo|
|Màu|`color_scheme="d3Category20c"`|
|Tooltip|Không khai báo|
|Chú giải|`show_legend=true`|
|Hiển thị|`page_length=10`, `show_cell_bars=false`|
|Vị trí và kích thước|Hàng 24 (`ROW-29`), ô 1, cột 1–12 trên 12 · rộng × cao = 12 × 48 · `CHART-29`|
|query_context|`null`|

[↑ Tra cứu](#index)


<a id="nhom-7"></a>

## 7. Dự báo và định hướng nghề nghiệp

Ghi chú từ `MARKDOWN-30`

> Tháng gốc và dự báo quý I/2026 tại cuối 2025; điểm tiềm năng chỉ nhóm đủ dữ liệu. MAE validation thấp hơn là tốt hơn.


<a id="chart-30"></a>

### 30 · Tháng gốc 12/2025 và dự báo quý I/2026

**Số tin dự báo theo nhóm ngành thay đổi thế nào so với tháng gốc?**

SQL ghép các dòng dự báo với một điểm quan sát mỗi nhóm và tháng gốc lấy từ MAX(last_month_postings). Chart cộng theo tháng và nhóm, không tách period_type. Các mốc 12/2025 và quý I/2026 do nhãn nêu, không được cố định trong SQL.

`echarts_timeseries_line` · UUID `9050eb2f-4daf-423d-ac08-55327547bf3d` · [Cấu hình `charts/chart_30.yaml`](#params-30)

|Thuộc tính|Giá trị|
|---|---|
|Nguồn Trino|[v7_forecast · SQL gốc](#v7_forecast) · `delta.ml.ml_labor_demand_forecast`, `delta.ml.ml_runs`|
|Metric|Số tin = `SUM(forecast_postings)`|
|Chiều và cột|`x_axis="forecast_month"`, `groupby=["group_name"]`|
|Trục hiển thị|X = `forecast_month`, Y = Số tin. Đường, dùng trục phân loại|
|Lọc tại chart|Không có adhoc_filters|
|Native Filter|Không có|
|Thời gian|SQL chọn run forecast có status completed mới nhất theo created_at DESC, run_id DESC. Không cố định năm. time_range = `No filter`. Tháng, time grain không khai báo|
|Giới hạn|row_limit = 100, series_limit = không khai báo|
|Sắp xếp|`order_desc=false`, `x_axis_sort_asc=true`, `sort_series_type="sum"`|
|Đơn vị|Tin|
|Định dạng số|`y_axis_format="SMART_NUMBER"`|
|Màu|`color_scheme="d3Category20b"`|
|Tooltip|`rich_tooltip=true`, `showTooltipTotal=false`, `showTooltipPercentage=false`, `tooltipSortByMetric=true`, `tooltipTimeFormat="smart_date"`|
|Chú giải|`show_legend=true`, `legendType="scroll"`, `legendOrientation="top"`|
|Hiển thị|`show_value=false`, `stack=null`|
|Vị trí và kích thước|Hàng 26 (`ROW-30`), ô 1, cột 1–6 trên 12 · rộng × cao = 6 × 48 · `CHART-30`|
|query_context|`null`|

[↑ Tra cứu](#index)


<a id="chart-31"></a>

### 31 · Điểm tiềm năng nhóm ngành

**Các nhóm có điểm tiềm năng khác nhau ra sao?**

Mỗi thanh lấy điểm potential_score lớn nhất trong nhóm sau khi loại NULL. Dataset có potential_rank nhưng chart không dùng thứ hạng này. Công thức tạo điểm không nằm trong SQL.

`echarts_timeseries_bar` · UUID `ff5b9e9c-83ba-4a41-8878-c92f4ecaf48e` · [Cấu hình `charts/chart_31.yaml`](#params-31)

|Thuộc tính|Giá trị|
|---|---|
|Nguồn Trino|[v7_potential · SQL gốc](#v7_potential) · `delta.ml.ml_career_potential`, `delta.ml.ml_runs`|
|Metric|Điểm = `MAX(potential_score)`|
|Chiều và cột|`x_axis="group_name"`, `groupby=[]`|
|Trục hiển thị|X = Điểm, Y = `group_name`. Thanh ngang, dùng trục phân loại|
|Lọc tại chart|`potential_score IS NOT NULL`|
|Native Filter|Không có|
|Thời gian|SQL chọn run potential có status completed mới nhất theo created_at DESC, run_id DESC. Không cố định năm. time_range = `No filter`. Không nhóm theo lịch, time grain không khai báo|
|Giới hạn|row_limit = 100, series_limit = không khai báo|
|Sắp xếp|`order_desc=true`, `x_axis_sort_asc=false`, `sort_series_type="sum"`|
|Đơn vị|Điểm, thang điểm chưa khai báo|
|Định dạng số|`y_axis_format="SMART_NUMBER"`|
|Màu|`color_scheme="d3Category20c"`|
|Tooltip|`rich_tooltip=true`, `showTooltipTotal=false`, `showTooltipPercentage=false`, `tooltipSortByMetric=false`, `tooltipTimeFormat="smart_date"`|
|Chú giải|`show_legend=false`, `legendType="scroll"`, `legendOrientation="top"`|
|Hiển thị|`show_value=false`, `stack=null`|
|Vị trí và kích thước|Hàng 26 (`ROW-30`), ô 2, cột 7–12 trên 12 · rộng × cao = 6 × 50 · `CHART-31`|
|query_context|`null`|

[↑ Tra cứu](#index)


<a id="chart-32"></a>

### 32 · So sánh MAE validation theo horizon

**Sai số kiểm định của ba phương pháp khác nhau thế nào theo kỳ dự báo?**

Bảng lấy MAE validation lớn nhất riêng cho Random Forest, Naive và Moving average ở từng horizon. Không tính lại MAE từ dự báo gốc, không dùng selected_test_mae. Ghi chú dashboard nêu sai số thấp hơn là tốt hơn.

`table` · UUID `f4fe171f-52c7-4ad9-b5a3-9ab960168cd9` · [Cấu hình `charts/chart_32.yaml`](#params-32)

|Thuộc tính|Giá trị|
|---|---|
|Nguồn Trino|[v7_metrics · SQL gốc](#v7_metrics) · `delta.ml.ml_forecast_metrics`, `delta.ml.ml_runs`|
|Metric|Random Forest = `MAX(validation_rf_mae)`<br>Naive = `MAX(validation_naive_mae)`<br>Moving average = `MAX(validation_moving_average_mae)`|
|Chiều và cột|`groupby=["horizon"]`, `query_mode="aggregate"`|
|Trục hiển thị|Không có trục X/Y|
|Lọc tại chart|Không có adhoc_filters|
|Native Filter|Không có|
|Thời gian|SQL chọn run forecast có status completed mới nhất theo created_at DESC, run_id DESC. Không cố định năm. time_range = `No filter`. Không nhóm theo lịch, time grain không khai báo|
|Giới hạn|row_limit = 100, series_limit = không khai báo|
|Sắp xếp|`order_by_cols=[]`|
|Đơn vị|MAE, ZIP không ghi đơn vị gốc|
|Định dạng số|Không khai báo|
|Màu|`color_scheme="d3Category20b"`|
|Tooltip|Không khai báo|
|Chú giải|Không khai báo|
|Hiển thị|`page_length=10`, `show_cell_bars=true`|
|Vị trí và kích thước|Hàng 27 (`ROW-32`), ô 1, cột 1–12 trên 12 · rộng × cao = 12 × 50 · `CHART-32`|
|query_context|`null`|

[↑ Tra cứu](#index)

<a id="sql"></a>

## Phụ lục A · SQL nguyên văn theo dataset

<a id="v7_economic"></a>

### v7_economic

`datasets/Trino/v7_economic.yaml` · UUID `be616100-b1f6-4a87-a9bc-6826037decf1`  
Biểu đồ [05](#chart-5), [06](#chart-6), [07](#chart-7), [08](#chart-8), [09](#chart-9), [10](#chart-10), [11](#chart-11)

Cột khai báo gồm `year_label`, `location_code`, `province`, `indicator_code`, `indicator_name`, `industry_code`, `industry_name`, `val`.

```sql
SELECT CAST(d.year_number AS varchar) year_label,l.location_code,l.province_name AS province,i.indicator_code,i.indicator_name,ind.industry_code,ind.industry_name,CAST(f.indicator_value AS double) AS val FROM delta.economic.fact_economic_statistics f JOIN delta.shared.dim_date d ON f.date_key=d.date_key JOIN delta.shared.dim_location l ON f.location_key=l.location_key JOIN delta.economic.dim_economic_indicator i ON f.indicator_key=i.indicator_key LEFT JOIN delta.economic.dim_industry ind ON f.industry_key=ind.industry_key
```

<a id="v7_education"></a>

### v7_education

`datasets/Trino/v7_education.yaml` · UUID `3130511a-f8dc-4007-bd80-fcc751906833`  
Biểu đồ [04](#chart-4), [18](#chart-18), [19](#chart-19), [20](#chart-20), [22](#chart-22)

Cột khai báo gồm `year_label`, `major_group`, `university`, `tuition_unit`, `tuition_million`, `admission_year`, `quota`.

```sql
SELECT a.admission_year,CAST(a.admission_year AS varchar) AS year_label,m.field_group_name AS major_group,u.university_name AS university,a.quota_total_contribution AS quota,a.tuition_avg/1000000 AS tuition_million,a.tuition_unit FROM delta.education.fact_admission a LEFT JOIN delta.education.dim_major m ON a.major_key=m.major_key LEFT JOIN delta.education.dim_university u ON a.university_key=u.university_key
```

<a id="v7_forecast"></a>

### v7_forecast

`datasets/Trino/v7_forecast.yaml` · UUID `19757e53-ee2d-4e59-8c02-19bc708c8750`  
Biểu đồ [30](#chart-30)

Cột khai báo gồm `group_name`, `forecast_month`, `origin_month`, `forecast_postings`, `period_type`.

```sql
WITH b AS (SELECT group_name, forecast_month, origin_month, forecast_postings, last_month_postings FROM delta.ml.ml_labor_demand_forecast WHERE run_id=(SELECT run_id FROM delta.ml.ml_runs WHERE model_selection='forecast' AND status='completed' ORDER BY created_at DESC,run_id DESC LIMIT 1)) SELECT group_name, forecast_month, origin_month, forecast_postings, 'Dự báo' AS period_type FROM b UNION ALL SELECT group_name, origin_month AS forecast_month, origin_month, MAX(last_month_postings) AS forecast_postings, 'Quan sát tháng gốc' AS period_type FROM b GROUP BY group_name,origin_month
```

<a id="v7_gap"></a>

### v7_gap

`datasets/Trino/v7_gap.yaml` · UUID `801327a6-d10e-4b71-9685-6e5873fae3cb`  
Biểu đồ [23](#chart-23), [24](#chart-24)

Cột khai báo gồm `group_name`, `group_code`, `demand_share`, `training_share`, `gap_pp`, `posting_count`, `quota`.

```sql
SELECT group_name, group_code, demand_share, training_share, gap_pp, posting_count, quota FROM delta.ml.ml_training_gap WHERE run_id=(SELECT run_id FROM delta.ml.ml_runs WHERE model_selection='gap' AND status='completed' ORDER BY created_at DESC,run_id DESC LIMIT 1)
```

<a id="v7_jobs"></a>

### v7_jobs

`datasets/Trino/v7_jobs.yaml` · UUID `80dd84c4-9fd6-46eb-b0d4-df4e0e91eedf`  
Biểu đồ [01](#chart-1), [02](#chart-2), [03](#chart-3), [13](#chart-13), [14](#chart-14), [15](#chart-15), [16](#chart-16), [17](#chart-17)

Cột khai báo gồm `job_id`, `company_id`, `source_name`, `job_year`, `province`, `company`, `education`, `salary_band`, `salary_million`, `posted_date`.

```sql
SELECT j.job_id,j.company_id,j.source_name,j.posted_date,CAST(year(j.posted_date) AS varchar) AS job_year,coalesce(l.province_name,'Không xác định') province,coalesce(c.company_name,'Không xác định') company,CASE j.education_level WHEN 'UNIVERSITY' THEN 'Đại học' WHEN 'COLLEGE' THEN 'Cao đẳng' WHEN 'INTERMEDIATE' THEN 'Trung cấp' WHEN 'HIGH_SCHOOL' THEN 'THPT' WHEN 'NOT_REQUIRED' THEN 'Không yêu cầu' WHEN 'CERTIFICATE' THEN 'Chứng chỉ' WHEN 'POSTGRADUATE' THEN 'Sau đại học' WHEN 'MASTER' THEN 'Thạc sĩ' ELSE 'Không có thông tin' END education,CAST(j.salary_midpoint_vnd AS double)/1000000 salary_million,CASE WHEN j.salary_midpoint_vnd IS NULL THEN NULL WHEN j.salary_midpoint_vnd < 5000000 THEN '01. Dưới 5' WHEN j.salary_midpoint_vnd < 10000000 THEN '02. 5–10' WHEN j.salary_midpoint_vnd < 20000000 THEN '03. 10–20' WHEN j.salary_midpoint_vnd < 30000000 THEN '04. 20–30' WHEN j.salary_midpoint_vnd < 50000000 THEN '05. 30–50' ELSE '06. Từ 50' END salary_band FROM delta.jobs.fact_job_posting j LEFT JOIN delta.shared.dim_location l ON j.location_key=l.location_key LEFT JOIN delta.jobs.dim_company c ON j.company_key=c.company_key
```

<a id="v7_metrics"></a>

### v7_metrics

`datasets/Trino/v7_metrics.yaml` · UUID `083a7842-f163-43c1-ba34-9bfea680361d`  
Biểu đồ [32](#chart-32)

Cột khai báo gồm `selected_model`, `validation_rf_mae`, `validation_naive_mae`, `validation_moving_average_mae`, `selected_test_mae`, `horizon`.

```sql
SELECT selected_model, validation_rf_mae, validation_naive_mae, validation_moving_average_mae, selected_test_mae, horizon FROM delta.ml.ml_forecast_metrics WHERE run_id=(SELECT run_id FROM delta.ml.ml_runs WHERE model_selection='forecast' AND status='completed' ORDER BY created_at DESC,run_id DESC LIMIT 1)
```

<a id="v7_monthly"></a>

### v7_monthly

`datasets/Trino/v7_monthly.yaml` · UUID `c7647bcc-e6d1-42bf-81b5-8244dee4403d`  
Biểu đồ [12](#chart-12)

Cột khai báo gồm `job_id`, `source_name`, `month`.

```sql
SELECT job_id,source_name,substr(CAST(posted_date AS varchar),1,7) AS month FROM delta.jobs.fact_job_posting WHERE posted_date IS NOT NULL
```

<a id="v7_potential"></a>

### v7_potential

`datasets/Trino/v7_potential.yaml` · UUID `612e444f-bcee-436b-8463-aae82284cdc2`  
Biểu đồ [31](#chart-31)

Cột khai báo gồm `group_name`, `potential_score`, `potential_rank`.

```sql
SELECT group_name, potential_score, potential_rank FROM delta.ml.ml_career_potential WHERE run_id=(SELECT run_id FROM delta.ml.ml_runs WHERE model_selection='potential' AND status='completed' ORDER BY created_at DESC,run_id DESC LIMIT 1)
```

<a id="v7_regional"></a>

### v7_regional

`datasets/Trino/v7_regional.yaml` · UUID `ffeaf8ed-b5e9-4803-86f8-6f575f2b34cc`  
Biểu đồ [25](#chart-25)

Cột khai báo gồm `province`, `advertised`, `income`, `salary_samples`.

```sql
WITH j AS (SELECT location_key,COUNT(*) AS salary_samples,approx_percentile(CAST(salary_midpoint_vnd AS double),0.5)/1000000 AS advertised FROM delta.jobs.fact_job_posting WHERE year(posted_date)=2025 AND salary_midpoint_vnd IS NOT NULL GROUP BY 1 HAVING COUNT(*)>=10), e AS (SELECT f.location_key,MAX(CAST(f.indicator_value AS double))/1000 AS income FROM delta.economic.fact_economic_statistics f JOIN delta.economic.dim_economic_indicator i ON f.indicator_key=i.indicator_key JOIN delta.shared.dim_date d ON f.date_key=d.date_key WHERE i.indicator_code='average_monthly_income' AND d.year_number=2025 GROUP BY 1) SELECT l.province_name province,j.salary_samples,round(j.advertised,2) AS advertised,round(e.income,2) AS income FROM j JOIN e ON j.location_key=e.location_key JOIN delta.shared.dim_location l ON j.location_key=l.location_key
```

<a id="v7_skillgap"></a>

### v7_skillgap

`datasets/Trino/v7_skillgap.yaml` · UUID `a43f9ed6-335f-4dbd-851a-40832840c898`  
Biểu đồ [28](#chart-28), [29](#chart-29)

Cột khai báo gồm `group_code`, `skill_name`, `curriculum_evidence`, `mentioned_posting_share`, `mentioned_postings`, `skill_rank`.

```sql
WITH base AS (SELECT group_code, skill_name, curriculum_evidence, mentioned_posting_share, mentioned_postings FROM delta.ml.ml_skill_gap WHERE run_id=(SELECT run_id FROM delta.ml.ml_runs WHERE model_selection='gap' AND status='completed' ORDER BY created_at DESC,run_id DESC LIMIT 1)), totals AS (SELECT skill_name, SUM(mentioned_postings) AS total_mentions FROM base GROUP BY skill_name), ranked AS (SELECT skill_name, ROW_NUMBER() OVER (ORDER BY total_mentions DESC NULLS LAST, skill_name) AS skill_rank FROM totals) SELECT b.*, r.skill_rank FROM base b JOIN ranked r ON b.skill_name = r.skill_name
```

<a id="v7_skills"></a>

### v7_skills

`datasets/Trino/v7_skills.yaml` · UUID `2a0e5c3b-6bb5-4631-ab07-1c5b0a860140`  
Biểu đồ [26](#chart-26), [27](#chart-27), [34](#chart-34)

Cột khai báo gồm `job_id`, `skill_id`, `skill_name`, `skill_type`.

```sql
SELECT f.job_id,f.skill_id,coalesce(s.canonical_name,f.skill_id) skill_name,CASE upper(trim(s.skill_type)) WHEN 'HARD_SKILL' THEN 'Kỹ năng chuyên môn' WHEN 'SOFT_SKILL' THEN 'Kỹ năng mềm' WHEN 'LANGUAGE' THEN 'Ngoại ngữ' ELSE 'Khác' END skill_type FROM delta.jobs.fact_job_skill f LEFT JOIN delta.jobs.dim_skill s ON f.skill_key=s.skill_key
```

<a id="v7_training_income"></a>

### v7_training_income

`datasets/Trino/v7_training_income.yaml` · UUID `a43c2688-423d-4645-9734-d4535ab102ed`  
Biểu đồ [33](#chart-33)

Cột khai báo gồm `province`, `trained_pct`, `income_million`.

```sql
SELECT l.province_name AS province, MAX(CASE WHEN i.indicator_code='trained_labour_rate' THEN CAST(f.indicator_value AS double) END) AS trained_pct, MAX(CASE WHEN i.indicator_code='average_monthly_income' THEN CAST(f.indicator_value AS double)/1000 END) AS income_million FROM delta.economic.fact_economic_statistics f JOIN delta.shared.dim_date d ON f.date_key=d.date_key JOIN delta.shared.dim_location l ON f.location_key=l.location_key JOIN delta.economic.dim_economic_indicator i ON f.indicator_key=i.indicator_key WHERE d.year_number=2025 AND i.indicator_code IN ('trained_labour_rate','average_monthly_income') AND l.location_code <> 'VN' GROUP BY l.province_name HAVING COUNT(DISTINCT i.indicator_code)=2
```

<a id="v7_tuition"></a>

### v7_tuition

`datasets/Trino/v7_tuition.yaml` · UUID `1b692691-2cbc-40d7-bd9d-89058adc54cb`  
Biểu đồ [21](#chart-21)

Cột khai báo gồm `year_label`, `major_group`, `university`, `tuition_unit`, `tuition_million`, `admission_year`, `quota`, `admission_fact_key`.

```sql
SELECT * FROM (SELECT a.admission_fact_key,a.admission_year,CAST(a.admission_year AS varchar) AS year_label,m.field_group_name AS major_group,u.university_name AS university,a.quota_total_contribution AS quota,a.tuition_avg/1000000 AS tuition_million,a.tuition_unit FROM delta.education.fact_admission a LEFT JOIN delta.education.dim_major m ON a.major_key=m.major_key LEFT JOIN delta.education.dim_university u ON a.university_key=u.university_key) t WHERE tuition_unit='YEAR' AND tuition_million IS NOT NULL
```

<a id="params"></a>

## Phụ lục B · Cấu hình biểu đồ

Nội dung YAML gốc để đối chiếu từng tham số, kể cả các trường rỗng.

<a id="params-1"></a>

### [01 · Tổng tin tuyển dụng](#chart-1)

`charts/chart_01.yaml`

```yaml
slice_name: 01 · Tổng tin tuyển dụng
description: Toàn bộ tin thu thập
viz_type: big_number_total
params:
  datasource: 1000__table
  viz_type: big_number_total
  metric:
    expressionType: SQL
    sqlExpression: COUNT(DISTINCT job_id)
    label: Số tin
    optionName: metric_2bcd0270-4e56-4f4d-8aa0-ac9b5cccc04b
    hasCustomLabel: true
    column: null
    aggregate: null
  adhoc_filters: []
  header_font_size: 0.4
  subheader_font_size: 0.15
  y_axis_format: ',.0f'
  time_format: smart_date
  extra_form_data: {}
  dashboards:
  - 1
  row_limit: 100
  groupby: []
  subheader: Toàn bộ tin thu thập
  color_scheme: d3Category20c
query_context: null
cache_timeout: null
uuid: e7241722-941b-41d6-96da-c16957094f14
version: 1.0.0
dataset_uuid: 80dd84c4-9fd6-46eb-b0d4-df4e0e91eedf
certified_by: null
certification_details: null
```

<a id="params-2"></a>

### [02 · Doanh nghiệp tuyển dụng](#chart-2)

`charts/chart_02.yaml`

```yaml
slice_name: 02 · Doanh nghiệp tuyển dụng
description: ''
viz_type: big_number_total
params:
  datasource: 1000__table
  viz_type: big_number_total
  metric:
    expressionType: SQL
    sqlExpression: COUNT(DISTINCT company_id)
    label: Doanh nghiệp
    optionName: metric_eda64bf9-cb24-49aa-bf90-3c97ab307cc1
    hasCustomLabel: true
    column: null
    aggregate: null
  adhoc_filters: []
  header_font_size: 0.4
  subheader_font_size: 0.15
  y_axis_format: ',.0f'
  time_format: smart_date
  extra_form_data: {}
  dashboards:
  - 1
  row_limit: 100
  groupby: []
  subheader: ''
  color_scheme: d3Category20b
query_context: null
cache_timeout: null
uuid: b76e4181-8c26-4fac-9b02-b058fd0661da
version: 1.0.0
dataset_uuid: 80dd84c4-9fd6-46eb-b0d4-df4e0e91eedf
certified_by: null
certification_details: null
```

<a id="params-3"></a>

### [03 · Mức lương trung vị (triệu VNĐ)](#chart-3)

`charts/chart_03.yaml`

```yaml
slice_name: 03 · Mức lương trung vị (triệu VNĐ)
description: Chưa xác minh đồng nhất kỳ trả lương
viz_type: big_number_total
params:
  datasource: 1000__table
  viz_type: big_number_total
  metric:
    expressionType: SQL
    sqlExpression: approx_percentile(salary_million,0.5)
    label: Trung vị
    optionName: metric_a2817a66-e394-4b49-9a1c-db4a9dc3063b
    hasCustomLabel: true
    column: null
    aggregate: null
  adhoc_filters: []
  header_font_size: 0.4
  subheader_font_size: 0.15
  y_axis_format: ',.2f'
  time_format: smart_date
  extra_form_data: {}
  dashboards:
  - 1
  row_limit: 100
  groupby: []
  subheader: Chưa xác minh đồng nhất kỳ trả lương
  color_scheme: d3Category20c
query_context: null
cache_timeout: null
uuid: 72a439e2-79bc-46fe-8f88-f7bec8894e0e
version: 1.0.0
dataset_uuid: 80dd84c4-9fd6-46eb-b0d4-df4e0e91eedf
certified_by: null
certification_details: null
```

<a id="params-4"></a>

### [04 · Chỉ tiêu tuyển sinh 2026](#chart-4)

`charts/chart_04.yaml`

```yaml
slice_name: 04 · Chỉ tiêu tuyển sinh 2026
description: 21 trường khảo sát
viz_type: big_number_total
params:
  datasource: 1003__table
  viz_type: big_number_total
  metric:
    expressionType: SQL
    sqlExpression: SUM(quota)
    label: Chỉ tiêu
    optionName: metric_cd7c5f0a-73e5-4b65-8352-a7b7580ebda5
    hasCustomLabel: true
    column: null
    aggregate: null
  adhoc_filters:
  - clause: WHERE
    subject: year_label
    operator: ==
    comparator: '2026'
    expressionType: SIMPLE
  header_font_size: 0.4
  subheader_font_size: 0.15
  y_axis_format: ',.0f'
  time_format: smart_date
  extra_form_data: {}
  dashboards:
  - 1
  row_limit: 100
  groupby: []
  subheader: 21 trường khảo sát
  color_scheme: d3Category20b
query_context: null
cache_timeout: null
uuid: b988109d-e8cf-4d5f-8043-8f6d0428cf3c
version: 1.0.0
dataset_uuid: 3130511a-f8dc-4007-bd80-fcc751906833
certified_by: null
certification_details: null
```

<a id="params-5"></a>

### [05 · Lực lượng lao động và việc làm (nghìn người)](#chart-5)

`charts/chart_05.yaml`

```yaml
slice_name: 05 · Lực lượng lao động và việc làm (nghìn người)
description: ''
viz_type: echarts_timeseries_line
params:
  viz_type: echarts_timeseries_line
  xAxisForceCategorical: true
  x_axis_sort_asc: true
  order_desc: false
  row_limit: 100
  truncate_metric: false
  show_empty_columns: true
  comparison_type: values
  annotation_layers: []
  forecastPeriods: 10
  forecastInterval: 0.8
  x_axis_title_margin: 35
  y_axis_title_margin: 50
  y_axis_title_position: Left
  sort_series_type: sum
  color_scheme: d3Category20c
  seriesType: line
  show_value: false
  show_legend: true
  legendType: scroll
  legendOrientation: top
  x_axis_time_format: smart_date
  rich_tooltip: true
  showTooltipTotal: false
  showTooltipPercentage: false
  tooltipSortByMetric: true
  tooltipTimeFormat: smart_date
  y_axis_format: SMART_NUMBER
  truncateXAxis: true
  extra_form_data: {}
  adhoc_filters:
  - clause: WHERE
    subject: indicator_code
    operator: IN
    comparator:
    - employment
    - labour_force
    expressionType: SIMPLE
  - clause: WHERE
    subject: location_code
    operator: '!='
    comparator: VN
    expressionType: SIMPLE
  time_range: No filter
  metrics:
  - expressionType: SQL
    sqlExpression: SUM(val)
    label: Giá trị
    optionName: metric_c3a173c8-8c2e-44eb-971a-2bfc6e59a8d2
    hasCustomLabel: true
    column: null
    aggregate: null
  groupby:
  - indicator_name
  x_axis: year_label
  datasource: 1005__table
  dashboards:
  - 1
  stack: null
  orientation: vertical
  only_total: false
  xAxisLabelRotation: 45
query_context: null
cache_timeout: null
uuid: 7abe1fdf-8e86-4355-85df-6bc82551651c
version: 1.0.0
dataset_uuid: be616100-b1f6-4a87-a9bc-6826037decf1
certified_by: null
certification_details: null
```

<a id="params-6"></a>

### [06 · Cơ cấu lao động theo ngành (%)](#chart-6)

`charts/chart_06.yaml`

```yaml
slice_name: 06 · Cơ cấu lao động theo ngành (%)
description: Tỷ trọng công bố theo ngành; không tự chuẩn hóa về 100% nếu nguồn thiếu
  ngành.
viz_type: echarts_timeseries_line
params:
  viz_type: echarts_timeseries_line
  xAxisForceCategorical: true
  x_axis_sort_asc: true
  order_desc: false
  row_limit: 1000
  truncate_metric: false
  show_empty_columns: true
  comparison_type: values
  annotation_layers: []
  forecastPeriods: 10
  forecastInterval: 0.8
  x_axis_title_margin: 35
  y_axis_title_margin: 50
  y_axis_title_position: Left
  sort_series_type: sum
  color_scheme: d3Category20b
  seriesType: line
  show_value: false
  show_legend: true
  legendType: scroll
  legendOrientation: top
  x_axis_time_format: smart_date
  rich_tooltip: true
  showTooltipTotal: false
  showTooltipPercentage: false
  tooltipSortByMetric: true
  tooltipTimeFormat: smart_date
  y_axis_format: SMART_NUMBER
  truncateXAxis: true
  extra_form_data: {}
  adhoc_filters:
  - clause: WHERE
    subject: indicator_code
    operator: ==
    comparator: employment_share_by_industry
    expressionType: SIMPLE
  - clause: WHERE
    subject: industry_code
    operator: NOT IN
    comparator:
    - ALL
    - UNKNOWN
    - NOT_APPLICABLE
    expressionType: SIMPLE
  - clause: WHERE
    subject: location_code
    operator: ==
    comparator: VN
    expressionType: SIMPLE
  time_range: No filter
  metrics:
  - expressionType: SQL
    sqlExpression: MAX(val)
    label: Tỷ trọng lao động
    optionName: metric_d95dc271-34a3-48f7-a3f4-4e6e7eed41c8
    hasCustomLabel: true
    column: null
    aggregate: null
  groupby:
  - industry_name
  x_axis: year_label
  datasource: 1005__table
  dashboards:
  - 1
  stack: Stack
  orientation: vertical
  only_total: false
  area: true
  opacity: 0.65
  xAxisLabelRotation: 0
  series_limit: 0
query_context: null
cache_timeout: null
uuid: 9a7ef7fd-55d4-433f-9efa-2c7482318ecf
version: 1.0.0
dataset_uuid: be616100-b1f6-4a87-a9bc-6826037decf1
certified_by: null
certification_details: null
```

<a id="params-7"></a>

### [07 · Top 10 tỷ lệ thất nghiệp 2025 (%)](#chart-7)

`charts/chart_07.yaml`

```yaml
slice_name: 07 · Top 10 tỷ lệ thất nghiệp 2025 (%)
description: ''
viz_type: echarts_timeseries_bar
params:
  viz_type: echarts_timeseries_bar
  order_desc: true
  row_limit: 10
  truncate_metric: false
  show_empty_columns: true
  annotation_layers: []
  orientation: vertical
  x_axis_title_margin: 35
  y_axis_title_margin: 50
  y_axis_title_position: Left
  sort_series_type: sum
  color_scheme: d3Category20c
  show_value: true
  only_total: false
  minorTicks: false
  zoomable: false
  show_legend: false
  legendType: scroll
  legendOrientation: top
  x_axis_time_format: smart_date
  y_axis_format: ',.2f'
  truncateXAxis: true
  rich_tooltip: true
  showTooltipTotal: false
  showTooltipPercentage: false
  tooltipSortByMetric: false
  tooltipTimeFormat: smart_date
  extra_form_data: {}
  adhoc_filters:
  - clause: WHERE
    subject: year_label
    operator: ==
    comparator: '2025'
    expressionType: SIMPLE
  - clause: WHERE
    subject: indicator_code
    operator: ==
    comparator: unemployment_rate
    expressionType: SIMPLE
  time_range: No filter
  metrics:
  - expressionType: SQL
    sqlExpression: MAX(val)
    label: Thất nghiệp
    optionName: metric_7295cb51-469c-4cef-8fd1-dafffbe185ed
    hasCustomLabel: true
    column: null
    aggregate: null
  groupby: []
  x_axis: province
  x_axis_sort_asc: false
  datasource: 1005__table
  dashboards:
  - 1
  xAxisForceCategorical: true
  stack: null
  xAxisLabelRotation: 45
query_context: null
cache_timeout: null
uuid: b406491f-bfac-4146-80d5-7efd94b45094
version: 1.0.0
dataset_uuid: be616100-b1f6-4a87-a9bc-6826037decf1
certified_by: null
certification_details: null
```

<a id="params-8"></a>

### [08 · Top 10 tỷ lệ lao động qua đào tạo 2025 (%)](#chart-8)

`charts/chart_08.yaml`

```yaml
slice_name: 08 · Top 10 tỷ lệ lao động qua đào tạo 2025 (%)
description: ''
viz_type: echarts_timeseries_bar
params:
  viz_type: echarts_timeseries_bar
  order_desc: true
  row_limit: 10
  truncate_metric: false
  show_empty_columns: true
  annotation_layers: []
  orientation: horizontal
  x_axis_title_margin: 15
  y_axis_title_margin: 50
  y_axis_title_position: Left
  sort_series_type: sum
  color_scheme: d3Category20b
  show_value: true
  only_total: false
  minorTicks: false
  zoomable: false
  show_legend: false
  legendType: scroll
  legendOrientation: top
  x_axis_time_format: smart_date
  y_axis_format: ',.2f'
  truncateXAxis: true
  rich_tooltip: true
  showTooltipTotal: false
  showTooltipPercentage: false
  tooltipSortByMetric: false
  tooltipTimeFormat: smart_date
  extra_form_data: {}
  adhoc_filters:
  - clause: WHERE
    subject: year_label
    operator: ==
    comparator: '2025'
    expressionType: SIMPLE
  - clause: WHERE
    subject: indicator_code
    operator: ==
    comparator: trained_labour_rate
    expressionType: SIMPLE
  time_range: No filter
  metrics:
  - expressionType: SQL
    sqlExpression: MAX(val)
    label: Qua đào tạo
    optionName: metric_97689219-e63d-4147-bf02-c63fb7a7874b
    hasCustomLabel: true
    column: null
    aggregate: null
  groupby: []
  x_axis: province
  x_axis_sort_asc: false
  datasource: 1005__table
  dashboards:
  - 1
  xAxisForceCategorical: true
  stack: null
  xAxisLabelRotation: 0
query_context: null
cache_timeout: null
uuid: 233827f4-32d7-46f6-83fe-37f15c98f675
version: 1.0.0
dataset_uuid: be616100-b1f6-4a87-a9bc-6826037decf1
certified_by: null
certification_details: null
```

<a id="params-9"></a>

### [09 · Top 10 thu nhập bình quân 2025 (nghìn đồng)](#chart-9)

`charts/chart_09.yaml`

```yaml
slice_name: 09 · Top 10 thu nhập bình quân 2025 (nghìn đồng)
description: ''
viz_type: echarts_timeseries_bar
params:
  viz_type: echarts_timeseries_bar
  order_desc: true
  row_limit: 10
  truncate_metric: false
  show_empty_columns: true
  annotation_layers: []
  orientation: vertical
  x_axis_title_margin: 35
  y_axis_title_margin: 50
  y_axis_title_position: Left
  sort_series_type: sum
  color_scheme: d3Category20c
  show_value: true
  only_total: false
  minorTicks: false
  zoomable: false
  show_legend: false
  legendType: scroll
  legendOrientation: top
  x_axis_time_format: smart_date
  y_axis_format: ',.0f'
  truncateXAxis: true
  rich_tooltip: true
  showTooltipTotal: false
  showTooltipPercentage: false
  tooltipSortByMetric: false
  tooltipTimeFormat: smart_date
  extra_form_data: {}
  adhoc_filters:
  - clause: WHERE
    subject: year_label
    operator: ==
    comparator: '2025'
    expressionType: SIMPLE
  - clause: WHERE
    subject: indicator_code
    operator: ==
    comparator: average_monthly_income
    expressionType: SIMPLE
  time_range: No filter
  metrics:
  - expressionType: SQL
    sqlExpression: MAX(val)
    label: Thu nhập
    optionName: metric_5a12ef95-04b5-4cfb-98ac-3d35684bc35c
    hasCustomLabel: true
    column: null
    aggregate: null
  groupby: []
  x_axis: province
  x_axis_sort_asc: false
  datasource: 1005__table
  dashboards:
  - 1
  xAxisForceCategorical: true
  stack: null
  xAxisLabelRotation: 45
query_context: null
cache_timeout: null
uuid: ede3f8a4-b455-4cca-92f0-be9db218e35c
version: 1.0.0
dataset_uuid: be616100-b1f6-4a87-a9bc-6826037decf1
certified_by: null
certification_details: null
```

<a id="params-10"></a>

### [10 · Chuyển dịch cơ cấu GDP 2015–2025 (%)](#chart-10)

`charts/chart_10.yaml`

```yaml
slice_name: 10 · Chuyển dịch cơ cấu GDP 2015–2025 (%)
description: Cơ cấu GDP năm 2025, gồm thuế sản phẩm.
viz_type: echarts_timeseries_line
params:
  viz_type: echarts_timeseries_line
  xAxisForceCategorical: true
  x_axis_sort_asc: true
  order_desc: false
  row_limit: 100
  truncate_metric: false
  show_empty_columns: true
  comparison_type: values
  annotation_layers: []
  forecastPeriods: 10
  forecastInterval: 0.8
  x_axis_title_margin: 35
  y_axis_title_margin: 50
  y_axis_title_position: Left
  sort_series_type: sum
  color_scheme: d3Category20b
  seriesType: line
  show_value: false
  show_legend: true
  legendType: scroll
  legendOrientation: top
  x_axis_time_format: smart_date
  rich_tooltip: true
  showTooltipTotal: false
  showTooltipPercentage: false
  tooltipSortByMetric: true
  tooltipTimeFormat: smart_date
  y_axis_format: SMART_NUMBER
  truncateXAxis: true
  extra_form_data: {}
  adhoc_filters:
  - clause: WHERE
    subject: indicator_code
    operator: IN
    comparator:
    - agriculture_share
    - industry_construction_share
    - service_share
    - product_tax_share
    expressionType: SIMPLE
  - clause: WHERE
    subject: location_code
    operator: ==
    comparator: VN
    expressionType: SIMPLE
  time_range: No filter
  metrics:
  - expressionType: SQL
    sqlExpression: MAX(val)
    label: Tỷ trọng GDP
    optionName: metric_d95dc271-34a3-48f7-a3f4-4e6e7eed41c8
    hasCustomLabel: true
    column: null
    aggregate: null
  groupby:
  - indicator_name
  x_axis: year_label
  datasource: 1005__table
  dashboards:
  - 1
  stack: Stack
  orientation: vertical
  only_total: false
  area: true
  opacity: 0.65
  xAxisLabelRotation: 0
  series_limit: 0
query_context: null
cache_timeout: null
uuid: 1adb07a3-8418-48a1-8459-42145bf7fccf
version: 1.0.0
dataset_uuid: be616100-b1f6-4a87-a9bc-6826037decf1
certified_by: null
certification_details: null
```

<a id="params-11"></a>

### [11 · Năng suất lao động 2025 (triệu đồng/lao động)](#chart-11)

`charts/chart_11.yaml`

```yaml
slice_name: 11 · Năng suất lao động 2025 (triệu đồng/lao động)
description: ''
viz_type: echarts_timeseries_bar
params:
  viz_type: echarts_timeseries_bar
  order_desc: true
  row_limit: 10
  truncate_metric: false
  show_empty_columns: true
  annotation_layers: []
  orientation: horizontal
  x_axis_title_margin: 35
  y_axis_title_margin: 50
  y_axis_title_position: Left
  sort_series_type: sum
  color_scheme: d3Category20c
  show_value: true
  only_total: false
  minorTicks: false
  zoomable: false
  show_legend: false
  legendType: scroll
  legendOrientation: top
  x_axis_time_format: smart_date
  y_axis_format: ',.2f'
  truncateXAxis: true
  rich_tooltip: true
  showTooltipTotal: false
  showTooltipPercentage: false
  tooltipSortByMetric: false
  tooltipTimeFormat: smart_date
  extra_form_data: {}
  adhoc_filters:
  - clause: WHERE
    subject: year_label
    operator: ==
    comparator: '2025'
    expressionType: SIMPLE
  - clause: WHERE
    subject: indicator_code
    operator: ==
    comparator: productivity
    expressionType: SIMPLE
  - clause: WHERE
    subject: industry_code
    operator: NOT IN
    comparator:
    - ALL
    - UNKNOWN
    - NOT_APPLICABLE
    expressionType: SIMPLE
  time_range: No filter
  metrics:
  - expressionType: SQL
    sqlExpression: MAX(val)
    label: Năng suất
    optionName: metric_28d20b2a-4bb6-403a-92c0-55a62133604f
    hasCustomLabel: true
    column: null
    aggregate: null
  groupby: []
  x_axis: industry_name
  x_axis_sort_asc: false
  datasource: 1005__table
  dashboards:
  - 1
  xAxisForceCategorical: true
  stack: null
  xAxisLabelRotation: 0
query_context: null
cache_timeout: null
uuid: 29f69a56-4b96-4c8c-82a5-54a1d2d5cead
version: 1.0.0
dataset_uuid: be616100-b1f6-4a87-a9bc-6826037decf1
certified_by: null
certification_details: null
```

<a id="params-33"></a>

### [33 · Đối chiếu đào tạo và thu nhập theo địa phương 2025](#chart-33)

`charts/chart_33.yaml`

```yaml
slice_name: 33 · Đối chiếu đào tạo và thu nhập theo địa phương 2025
description: Triệu VNĐ; tối thiểu 10 mẫu lương; hai khái niệm không đồng nhất
viz_type: table
params:
  viz_type: table
  adhoc_filters: []
  row_limit: 100
  time_range: No filter
  color_scheme: d3Category20c
  show_legend: true
  metrics: []
  groupby: []
  query_mode: raw
  all_columns:
  - province
  - trained_pct
  - income_million
  order_by_cols: []
  table_timestamp_format: smart_date
  datasource: 1012__table
  dashboards:
  - 1
  extra_form_data: {}
  include_search: true
  page_length: 10
  server_pagination: false
  show_cell_bars: false
query_context: null
cache_timeout: null
uuid: ebb7bece-e324-4be5-a468-722c674f46ff
version: 1.0.0
dataset_uuid: a43c2688-423d-4645-9734-d4535ab102ed
certified_by: null
certification_details: null
```

<a id="params-12"></a>

### [12 · Tin tuyển dụng theo tháng và nguồn từ 2025](#chart-12)

`charts/chart_12.yaml`

```yaml
slice_name: 12 · Tin tuyển dụng theo tháng và nguồn từ 2025
description: Số tin thu thập; thay đổi nguồn từ 2026, tháng cuối chưa đủ
viz_type: echarts_timeseries_line
params:
  viz_type: echarts_timeseries_line
  xAxisForceCategorical: true
  x_axis_sort_asc: true
  order_desc: false
  row_limit: 1000
  truncate_metric: false
  show_empty_columns: true
  comparison_type: values
  annotation_layers: []
  forecastPeriods: 10
  forecastInterval: 0.8
  x_axis_title_margin: 35
  y_axis_title_margin: 50
  y_axis_title_position: Left
  sort_series_type: sum
  color_scheme: d3Category20b
  seriesType: line
  show_value: false
  show_legend: true
  legendType: scroll
  legendOrientation: top
  x_axis_time_format: smart_date
  rich_tooltip: true
  showTooltipTotal: false
  showTooltipPercentage: false
  tooltipSortByMetric: true
  tooltipTimeFormat: smart_date
  y_axis_format: SMART_NUMBER
  truncateXAxis: true
  extra_form_data: {}
  adhoc_filters:
  - clause: WHERE
    subject: month
    operator: '>='
    comparator: 2025-01
    expressionType: SIMPLE
  time_range: No filter
  metrics:
  - expressionType: SQL
    sqlExpression: COUNT(DISTINCT job_id)
    label: Số tin
    optionName: metric_89fbc09c-be5c-4a45-b797-0c195c36d0c8
    hasCustomLabel: true
    column: null
    aggregate: null
  groupby:
  - source_name
  x_axis: month
  datasource: 1001__table
  dashboards:
  - 1
  stack: null
  orientation: vertical
  only_total: false
  xAxisLabelRotation: 45
query_context: null
cache_timeout: null
uuid: 8dfa6cc7-94a5-4fa7-a104-5a06a6a9b1ef
version: 1.0.0
dataset_uuid: c7647bcc-e6d1-42bf-81b5-8244dee4403d
certified_by: null
certification_details: null
```

<a id="params-13"></a>

### [13 · Top 10 địa phương tuyển dụng](#chart-13)

`charts/chart_13.yaml`

```yaml
slice_name: 13 · Top 10 địa phương tuyển dụng
description: ''
viz_type: echarts_timeseries_bar
params:
  viz_type: echarts_timeseries_bar
  order_desc: true
  row_limit: 10
  truncate_metric: false
  show_empty_columns: true
  annotation_layers: []
  orientation: horizontal
  x_axis_title_margin: 15
  y_axis_title_margin: 50
  y_axis_title_position: Left
  sort_series_type: sum
  color_scheme: d3Category20c
  show_value: true
  only_total: false
  minorTicks: false
  zoomable: false
  show_legend: false
  legendType: scroll
  legendOrientation: top
  x_axis_time_format: smart_date
  y_axis_format: SMART_NUMBER
  truncateXAxis: true
  rich_tooltip: true
  showTooltipTotal: false
  showTooltipPercentage: false
  tooltipSortByMetric: false
  tooltipTimeFormat: smart_date
  extra_form_data: {}
  adhoc_filters:
  - clause: WHERE
    subject: province
    operator: IS NOT NULL
    comparator: null
    expressionType: SIMPLE
  - clause: WHERE
    subject: province
    operator: '!='
    comparator: Không xác định
    expressionType: SIMPLE
  time_range: No filter
  metrics:
  - expressionType: SQL
    sqlExpression: COUNT(DISTINCT job_id)
    label: Số tin
    optionName: metric_439a1bcc-40ec-4234-8071-d03db1ddad48
    hasCustomLabel: true
    column: null
    aggregate: null
  groupby: []
  x_axis: province
  x_axis_sort_asc: false
  datasource: 1000__table
  dashboards:
  - 1
  xAxisForceCategorical: true
  stack: null
  xAxisLabelRotation: 0
query_context: null
cache_timeout: null
uuid: 99ba53e8-b8df-4bbc-a816-0453de966ff5
version: 1.0.0
dataset_uuid: 80dd84c4-9fd6-46eb-b0d4-df4e0e91eedf
certified_by: null
certification_details: null
```

<a id="params-14"></a>

### [14 · Trình độ học vấn](#chart-14)

`charts/chart_14.yaml`

```yaml
slice_name: 14 · Trình độ học vấn
description: ''
viz_type: pie
params:
  datasource: 1000__table
  viz_type: pie
  groupby:
  - education
  metric:
    expressionType: SQL
    sqlExpression: COUNT(DISTINCT job_id)
    label: Số tin
    optionName: metric_f95a8896-411f-43d3-b04d-f00427529c2a
    hasCustomLabel: true
    column: null
    aggregate: null
  adhoc_filters: []
  row_limit: 100
  donut: true
  show_legend: true
  show_labels: true
  color_scheme: d3Category20b
  label_type: key_percent
  dashboards:
  - 1
  extra_form_data: {}
query_context: null
cache_timeout: null
uuid: 8fca14b0-4b12-4abb-9a54-4d42c489e6df
version: 1.0.0
dataset_uuid: 80dd84c4-9fd6-46eb-b0d4-df4e0e91eedf
certified_by: null
certification_details: null
```

<a id="params-15"></a>

### [15 · Phân bố mức lương (triệu VNĐ)](#chart-15)

`charts/chart_15.yaml`

```yaml
slice_name: 15 · Phân bố mức lương (triệu VNĐ)
description: ''
viz_type: echarts_timeseries_bar
params:
  viz_type: echarts_timeseries_bar
  order_desc: true
  row_limit: 100
  truncate_metric: false
  show_empty_columns: true
  annotation_layers: []
  orientation: vertical
  x_axis_title_margin: 35
  y_axis_title_margin: 50
  y_axis_title_position: Left
  sort_series_type: sum
  color_scheme: d3Category20c
  show_value: false
  only_total: false
  minorTicks: false
  zoomable: false
  show_legend: false
  legendType: scroll
  legendOrientation: top
  x_axis_time_format: smart_date
  y_axis_format: SMART_NUMBER
  truncateXAxis: true
  rich_tooltip: true
  showTooltipTotal: false
  showTooltipPercentage: false
  tooltipSortByMetric: false
  tooltipTimeFormat: smart_date
  extra_form_data: {}
  adhoc_filters:
  - clause: WHERE
    subject: salary_band
    operator: IS NOT NULL
    comparator: null
    expressionType: SIMPLE
  time_range: No filter
  metrics:
  - expressionType: SQL
    sqlExpression: COUNT(DISTINCT job_id)
    label: Số tin
    optionName: metric_89cb6c4b-3cc3-499b-a006-717aeb0967e0
    hasCustomLabel: true
    column: null
    aggregate: null
  groupby: []
  x_axis: salary_band
  x_axis_sort_asc: false
  datasource: 1000__table
  dashboards:
  - 1
  xAxisForceCategorical: true
  stack: null
  xAxisLabelRotation: 45
query_context: null
cache_timeout: null
uuid: 204604f0-0a06-44f8-9f06-eba97ecb1b09
version: 1.0.0
dataset_uuid: 80dd84c4-9fd6-46eb-b0d4-df4e0e91eedf
certified_by: null
certification_details: null
```

<a id="params-16"></a>

### [16 · Lương phân bố theo trình độ (triệu VNĐ)](#chart-16)

`charts/chart_16.yaml`

```yaml
slice_name: 16 · Lương phân bố theo trình độ (triệu VNĐ)
description: Phân bố theo từng bản ghi, không chỉ trung vị.
viz_type: box_plot
params:
  datasource: 1000__table
  dashboards:
  - 1
  adhoc_filters: []
  row_limit: 50000
  extra_form_data: {}
  time_range: No filter
  groupby:
  - education
  columns:
  - job_id
  metrics:
  - expressionType: SQL
    sqlExpression: AVG(salary_million)
    label: Giá trị mẫu
    optionName: metric_cf6f4ae8-6b65-4d3e-975f-8ea781b0b4bf
    hasCustomLabel: true
    column: null
    aggregate: null
  whisker_options: Tukey
  color_scheme: d3Category20b
  viz_type: box_plot
query_context: null
cache_timeout: null
uuid: b4636048-f99e-4abf-9095-5a2da108888e
version: 1.0.0
dataset_uuid: 80dd84c4-9fd6-46eb-b0d4-df4e0e91eedf
certified_by: null
certification_details: null
```

<a id="params-17"></a>

### [17 · Top doanh nghiệp tuyển dụng](#chart-17)

`charts/chart_17.yaml`

```yaml
slice_name: 17 · Top doanh nghiệp tuyển dụng
description: ''
viz_type: echarts_timeseries_bar
params:
  viz_type: echarts_timeseries_bar
  order_desc: true
  row_limit: 10
  truncate_metric: false
  show_empty_columns: true
  annotation_layers: []
  orientation: horizontal
  x_axis_title_margin: 15
  y_axis_title_margin: 50
  y_axis_title_position: Left
  sort_series_type: sum
  color_scheme: d3Category20c
  show_value: false
  only_total: false
  minorTicks: false
  zoomable: false
  show_legend: true
  legendType: scroll
  legendOrientation: top
  x_axis_time_format: smart_date
  y_axis_format: SMART_NUMBER
  truncateXAxis: true
  rich_tooltip: true
  showTooltipTotal: false
  showTooltipPercentage: false
  tooltipSortByMetric: false
  tooltipTimeFormat: smart_date
  extra_form_data: {}
  adhoc_filters: []
  time_range: No filter
  metrics:
  - expressionType: SQL
    sqlExpression: COUNT(DISTINCT job_id)
    label: Số tin
    optionName: metric_439a1bcc-40ec-4234-8071-d03db1ddad48
    hasCustomLabel: true
    column: null
    aggregate: null
  groupby: []
  x_axis: company
  x_axis_sort_asc: false
  datasource: 1000__table
  dashboards:
  - 1
  xAxisForceCategorical: true
  stack: null
query_context: null
cache_timeout: null
uuid: 13b1c5d3-e79c-4a0b-b097-59443750e618
version: 1.0.0
dataset_uuid: 80dd84c4-9fd6-46eb-b0d4-df4e0e91eedf
certified_by: null
certification_details: null
```

<a id="params-18"></a>

### [18 · Xu hướng chỉ tiêu tuyển sinh](#chart-18)

`charts/chart_18.yaml`

```yaml
slice_name: 18 · Xu hướng chỉ tiêu tuyển sinh
description: ''
viz_type: echarts_timeseries_line
params:
  viz_type: echarts_timeseries_line
  xAxisForceCategorical: true
  x_axis_sort_asc: true
  order_desc: false
  row_limit: 100
  truncate_metric: false
  show_empty_columns: true
  comparison_type: values
  annotation_layers: []
  forecastPeriods: 10
  forecastInterval: 0.8
  x_axis_title_margin: 35
  y_axis_title_margin: 50
  y_axis_title_position: Left
  sort_series_type: sum
  color_scheme: d3Category20b
  seriesType: line
  show_value: false
  show_legend: true
  legendType: scroll
  legendOrientation: top
  x_axis_time_format: smart_date
  rich_tooltip: true
  showTooltipTotal: false
  showTooltipPercentage: false
  tooltipSortByMetric: true
  tooltipTimeFormat: smart_date
  y_axis_format: SMART_NUMBER
  truncateXAxis: true
  extra_form_data: {}
  adhoc_filters: []
  time_range: No filter
  metrics:
  - expressionType: SQL
    sqlExpression: SUM(quota)
    label: Chỉ tiêu
    optionName: metric_5bf0d982-57eb-4086-88a3-ff1876362986
    hasCustomLabel: true
    column: null
    aggregate: null
  groupby: []
  x_axis: year_label
  datasource: 1003__table
  dashboards:
  - 1
  stack: null
  orientation: vertical
  only_total: false
  xAxisLabelRotation: 45
query_context: null
cache_timeout: null
uuid: 91982221-f05c-4949-add7-401c244eaee0
version: 1.0.0
dataset_uuid: 3130511a-f8dc-4007-bd80-fcc751906833
certified_by: null
certification_details: null
```

<a id="params-19"></a>

### [19 · Chỉ tiêu theo nhóm ngành 2026](#chart-19)

`charts/chart_19.yaml`

```yaml
slice_name: 19 · Chỉ tiêu theo nhóm ngành 2026
description: ''
viz_type: treemap_v2
params:
  datasource: 1003__table
  dashboards:
  - 1
  adhoc_filters:
  - clause: WHERE
    subject: year_label
    operator: ==
    comparator: '2026'
    expressionType: SIMPLE
  row_limit: 100
  extra_form_data: {}
  time_range: No filter
  groupby:
  - major_group
  metric:
    expressionType: SQL
    sqlExpression: SUM(quota)
    label: Chỉ tiêu
    optionName: metric_b99256d9-4ff6-4c79-82fb-55dc5dd61a75
    hasCustomLabel: true
    column: null
    aggregate: null
  color_scheme: d3Category20c
  show_labels: true
  label_type: key_value
  number_format: SMART_NUMBER
  viz_type: treemap_v2
query_context: null
cache_timeout: null
uuid: b8f087a2-9ed3-4524-a755-e0a993763499
version: 1.0.0
dataset_uuid: 3130511a-f8dc-4007-bd80-fcc751906833
certified_by: null
certification_details: null
```

<a id="params-20"></a>

### [20 · Chỉ tiêu theo nhóm ngành qua các năm](#chart-20)

`charts/chart_20.yaml`

```yaml
slice_name: 20 · Chỉ tiêu theo nhóm ngành qua các năm
description: ' | Biểu đồ miền xếp chồng.'
viz_type: echarts_timeseries_line
params:
  viz_type: echarts_timeseries_line
  xAxisForceCategorical: true
  x_axis_sort_asc: true
  order_desc: false
  row_limit: 100
  truncate_metric: false
  show_empty_columns: true
  comparison_type: values
  annotation_layers: []
  forecastPeriods: 10
  forecastInterval: 0.8
  x_axis_title_margin: 35
  y_axis_title_margin: 50
  y_axis_title_position: Left
  sort_series_type: sum
  color_scheme: d3Category20b
  seriesType: line
  show_value: false
  show_legend: true
  legendType: scroll
  legendOrientation: top
  x_axis_time_format: smart_date
  rich_tooltip: true
  showTooltipTotal: false
  showTooltipPercentage: false
  tooltipSortByMetric: true
  tooltipTimeFormat: smart_date
  y_axis_format: SMART_NUMBER
  truncateXAxis: true
  extra_form_data: {}
  adhoc_filters: []
  time_range: No filter
  metrics:
  - expressionType: SQL
    sqlExpression: SUM(quota)
    label: Chỉ tiêu
    optionName: metric_0af70cf7-d306-4cb6-b95b-b640a627b9f5
    hasCustomLabel: true
    column: null
    aggregate: null
  groupby:
  - major_group
  x_axis: year_label
  datasource: 1003__table
  dashboards:
  - 1
  stack: Stack
  orientation: vertical
  only_total: false
  area: true
  opacity: 0.65
  xAxisLabelRotation: 45
query_context: null
cache_timeout: null
uuid: 0354c51f-f2b2-4096-a55d-c7439daa3988
version: 1.0.0
dataset_uuid: 3130511a-f8dc-4007-bd80-fcc751906833
certified_by: null
certification_details: null
```

<a id="params-21"></a>

### [21 · Học phí năm phân bố theo nhóm ngành 2026 (triệu VNĐ)](#chart-21)

`charts/chart_21.yaml`

```yaml
slice_name: 21 · Học phí năm phân bố theo nhóm ngành 2026 (triệu VNĐ)
description: Phân bố theo từng bản ghi, không chỉ trung vị.
viz_type: box_plot
params:
  datasource: 1004__table
  dashboards:
  - 1
  adhoc_filters:
  - clause: WHERE
    subject: year_label
    operator: ==
    comparator: '2026'
    expressionType: SIMPLE
  row_limit: 50000
  extra_form_data: {}
  time_range: No filter
  groupby:
  - major_group
  columns:
  - admission_fact_key
  metrics:
  - expressionType: SQL
    sqlExpression: AVG(tuition_million)
    label: Giá trị mẫu
    optionName: metric_f7724d11-27be-4b0b-8346-b9c60215aa8d
    hasCustomLabel: true
    column: null
    aggregate: null
  whisker_options: Tukey
  color_scheme: d3Category20c
  viz_type: box_plot
query_context: null
cache_timeout: null
uuid: 40ad620e-78db-4e80-9fc5-deadfc80713b
version: 1.0.0
dataset_uuid: 1b692691-2cbc-40d7-bd9d-89058adc54cb
certified_by: null
certification_details: null
```

<a id="params-22"></a>

### [22 · Top trường theo chỉ tiêu 2026](#chart-22)

`charts/chart_22.yaml`

```yaml
slice_name: 22 · Top trường theo chỉ tiêu 2026
description: ''
viz_type: treemap_v2
params:
  datasource: 1003__table
  dashboards:
  - 1
  adhoc_filters:
  - clause: WHERE
    subject: year_label
    operator: ==
    comparator: '2026'
    expressionType: SIMPLE
  row_limit: 10
  extra_form_data: {}
  time_range: No filter
  groupby:
  - university
  metric:
    expressionType: SQL
    sqlExpression: SUM(quota)
    label: Chỉ tiêu
    optionName: metric_5d037317-f30b-44fc-bc57-ed0685f5b1d6
    hasCustomLabel: true
    column: null
    aggregate: null
  color_scheme: d3Category20b
  show_labels: true
  label_type: key_value
  number_format: SMART_NUMBER
  viz_type: treemap_v2
query_context: null
cache_timeout: null
uuid: 6dcf1098-e44c-4e77-94bd-7ed8a0ac0784
version: 1.0.0
dataset_uuid: 3130511a-f8dc-4007-bd80-fcc751906833
certified_by: null
certification_details: null
```

<a id="params-23"></a>

### [23 · Tỷ trọng tuyển dụng và đào tạo](#chart-23)

`charts/chart_23.yaml`

```yaml
slice_name: 23 · Tỷ trọng tuyển dụng và đào tạo
description: Kỳ phân tích ML 2025; không phải số lao động thiếu hụt
viz_type: echarts_timeseries_bar
params:
  viz_type: echarts_timeseries_bar
  order_desc: true
  row_limit: 100
  truncate_metric: false
  show_empty_columns: true
  annotation_layers: []
  orientation: horizontal
  x_axis_title_margin: 35
  y_axis_title_margin: 50
  y_axis_title_position: Left
  sort_series_type: sum
  color_scheme: d3Category20c
  show_value: false
  only_total: false
  minorTicks: false
  zoomable: false
  show_legend: true
  legendType: scroll
  legendOrientation: top
  x_axis_time_format: smart_date
  y_axis_format: .0%
  truncateXAxis: true
  rich_tooltip: true
  showTooltipTotal: false
  showTooltipPercentage: false
  tooltipSortByMetric: false
  tooltipTimeFormat: smart_date
  extra_form_data: {}
  adhoc_filters: []
  time_range: No filter
  metrics:
  - expressionType: SQL
    sqlExpression: MAX(demand_share)
    label: Tuyển dụng
    optionName: metric_01122aa0-f4d0-402f-ba70-d55e0233fe26
    hasCustomLabel: true
    column: null
    aggregate: null
  - expressionType: SQL
    sqlExpression: MAX(training_share)
    label: Đào tạo
    optionName: metric_31a342da-2442-4a0b-8f8f-04fb98925ad7
    hasCustomLabel: true
    column: null
    aggregate: null
  groupby: []
  x_axis: group_name
  x_axis_sort_asc: false
  datasource: 1007__table
  dashboards:
  - 1
  xAxisForceCategorical: true
  stack: null
  xAxisLabelRotation: 0
query_context: null
cache_timeout: null
uuid: cbc99ce0-9419-4f45-a481-a56c83da5bff
version: 1.0.0
dataset_uuid: 801327a6-d10e-4b71-9685-6e5873fae3cb
certified_by: null
certification_details: null
```

<a id="params-24"></a>

### [24 · Chênh lệch cơ cấu (điểm phần trăm)](#chart-24)

`charts/chart_24.yaml`

```yaml
slice_name: 24 · Chênh lệch cơ cấu (điểm phần trăm)
description: ''
viz_type: echarts_timeseries_bar
params:
  viz_type: echarts_timeseries_bar
  order_desc: true
  row_limit: 100
  truncate_metric: false
  show_empty_columns: true
  annotation_layers: []
  orientation: horizontal
  x_axis_title_margin: 15
  y_axis_title_margin: 50
  y_axis_title_position: Left
  sort_series_type: sum
  color_scheme: d3Category20b
  show_value: true
  only_total: false
  minorTicks: false
  zoomable: false
  show_legend: true
  legendType: scroll
  legendOrientation: top
  x_axis_time_format: smart_date
  y_axis_format: ',.2f'
  truncateXAxis: true
  rich_tooltip: true
  showTooltipTotal: false
  showTooltipPercentage: false
  tooltipSortByMetric: false
  tooltipTimeFormat: smart_date
  extra_form_data: {}
  adhoc_filters: []
  time_range: No filter
  metrics:
  - expressionType: SQL
    sqlExpression: MAX(gap_pp)
    label: Chênh lệch
    optionName: metric_4041872f-c0b3-4315-9197-18bd64170693
    hasCustomLabel: true
    column: null
    aggregate: null
  groupby: []
  x_axis: group_name
  x_axis_sort_asc: false
  datasource: 1007__table
  dashboards:
  - 1
  xAxisForceCategorical: true
  stack: null
  xAxisLabelRotation: 0
query_context: null
cache_timeout: null
uuid: d4733813-f8c3-4403-bab5-b7b30152d0ce
version: 1.0.0
dataset_uuid: 801327a6-d10e-4b71-9685-6e5873fae3cb
certified_by: null
certification_details: null
```

<a id="params-25"></a>

### [25 · Đối chiếu lương đăng tuyển và thu nhập 2025](#chart-25)

`charts/chart_25.yaml`

```yaml
slice_name: 25 · Đối chiếu lương đăng tuyển và thu nhập 2025
description: Triệu VNĐ; tối thiểu 10 mẫu lương; hai khái niệm không đồng nhất
viz_type: table
params:
  viz_type: table
  adhoc_filters: []
  row_limit: 100
  time_range: No filter
  color_scheme: d3Category20c
  show_legend: true
  metrics: []
  groupby: []
  query_mode: raw
  all_columns:
  - province
  - salary_samples
  - advertised
  - income
  order_by_cols: []
  table_timestamp_format: smart_date
  datasource: 1006__table
  dashboards:
  - 1
  extra_form_data: {}
  include_search: true
  page_length: 10
  server_pagination: false
  show_cell_bars: false
query_context: null
cache_timeout: null
uuid: da354ca9-4d42-4045-b980-6601c8718d17
version: 1.0.0
dataset_uuid: ffeaf8ed-b5e9-4803-86f8-6f575f2b34cc
certified_by: null
certification_details: null
```

<a id="params-26"></a>

### [26 · Cơ cấu lượt ghi nhận kỹ năng](#chart-26)

`charts/chart_26.yaml`

```yaml
slice_name: 26 · Cơ cấu lượt ghi nhận kỹ năng
description: ''
viz_type: pie
params:
  datasource: 1002__table
  viz_type: pie
  groupby:
  - skill_type
  metric:
    expressionType: SQL
    sqlExpression: COUNT(*)
    label: Lượt ghi nhận
    optionName: metric_337e2783-ac0f-43b5-8ae1-33958321ae59
    hasCustomLabel: true
    column: null
    aggregate: null
  adhoc_filters: []
  row_limit: 100
  donut: true
  show_legend: true
  show_labels: true
  color_scheme: d3Category20b
  label_type: key_percent
  dashboards:
  - 1
  extra_form_data: {}
query_context: null
cache_timeout: null
uuid: 586e66ae-4107-4d97-8f34-3f08b6723f3b
version: 1.0.0
dataset_uuid: 2a0e5c3b-6bb5-4631-ab07-1c5b0a860140
certified_by: null
certification_details: null
```

<a id="params-27"></a>

### [27 · Kỹ năng phổ biến trong tin tuyển dụng](#chart-27)

`charts/chart_27.yaml`

```yaml
slice_name: 27 · Kỹ năng phổ biến trong tin tuyển dụng
description: ''
viz_type: word_cloud
params:
  datasource: 1002__table
  dashboards:
  - 1
  adhoc_filters: []
  row_limit: 35
  extra_form_data: {}
  time_range: No filter
  series: skill_name
  metric:
    expressionType: SQL
    sqlExpression: COUNT(DISTINCT job_id)
    label: Số tin
    optionName: metric_00f0e438-0e79-45c7-9e54-07cfb82dd0a4
    hasCustomLabel: true
    column: null
    aggregate: null
  size_from: 12
  size_to: 48
  rotation: flat
  color_scheme: d3Category20c
  viz_type: word_cloud
query_context: null
cache_timeout: null
uuid: a69084f8-17f7-4fcf-8b62-244cceef64df
version: 1.0.0
dataset_uuid: 2a0e5c3b-6bb5-4631-ab07-1c5b0a860140
certified_by: null
certification_details: null
```

<a id="params-34"></a>

### [34 · Top 10 kỹ năng theo số tin đề cập](#chart-34)

`charts/chart_34.yaml`

```yaml
slice_name: 34 · Top 10 kỹ năng theo số tin đề cập
description: ''
viz_type: echarts_timeseries_bar
params:
  viz_type: echarts_timeseries_bar
  order_desc: true
  row_limit: 10
  truncate_metric: false
  show_empty_columns: true
  annotation_layers: []
  orientation: horizontal
  x_axis_title_margin: 15
  y_axis_title_margin: 50
  y_axis_title_position: Left
  sort_series_type: sum
  color_scheme: d3Category20c
  show_value: true
  only_total: false
  minorTicks: false
  zoomable: false
  show_legend: false
  legendType: scroll
  legendOrientation: top
  x_axis_time_format: smart_date
  y_axis_format: SMART_NUMBER
  truncateXAxis: true
  rich_tooltip: true
  showTooltipTotal: false
  showTooltipPercentage: false
  tooltipSortByMetric: false
  tooltipTimeFormat: smart_date
  extra_form_data: {}
  adhoc_filters: []
  time_range: No filter
  metrics:
  - expressionType: SQL
    sqlExpression: COUNT(DISTINCT job_id)
    label: Số tin đề cập
    optionName: metric_439a1bcc-40ec-4234-8071-d03db1ddad48
    hasCustomLabel: true
    column: null
    aggregate: null
  groupby: []
  x_axis: skill_name
  x_axis_sort_asc: false
  datasource: 1002__table
  dashboards:
  - 1
  xAxisForceCategorical: true
  stack: null
query_context: null
cache_timeout: null
uuid: 5fe15489-e893-45c6-9c3a-486628d81eb8
version: 1.0.0
dataset_uuid: 2a0e5c3b-6bb5-4631-ab07-1c5b0a860140
certified_by: null
certification_details: null
```

<a id="params-28"></a>

### [28 · Top 15 kỹ năng theo nhóm ngành (% tin đề cập)](#chart-28)

`charts/chart_28.yaml`

```yaml
slice_name: 28 · Top 15 kỹ năng theo nhóm ngành (% tin đề cập)
description: Top 15 kỹ năng theo tổng lượt ghi nhận giữa các nhóm ngành; ô trống không
  đồng nghĩa bằng 0.
viz_type: heatmap
params:
  datasource: 1008__table
  dashboards:
  - 1
  adhoc_filters:
  - clause: WHERE
    expressionType: SIMPLE
    subject: skill_rank
    operator: <=
    comparator: 15
  row_limit: 150
  extra_form_data: {}
  time_range: No filter
  all_columns_x: group_code
  all_columns_y: skill_name
  metric:
    expressionType: SQL
    sqlExpression: MAX(mentioned_posting_share)*100
    label: Tỷ lệ tin đề cập (%)
    optionName: metric_87593912-1ea5-4e12-a7f9-fc0884b20ef8
    hasCustomLabel: true
    column: null
    aggregate: null
  linear_color_scheme: blue_white_yellow
  normalize_across: heatmap
  show_values: false
  xscale_interval: '1'
  yscale_interval: '1'
  sort_x_axis: alpha_asc
  sort_y_axis: value_desc
  viz_type: heatmap
  color_scheme: d3Category20b
query_context: null
cache_timeout: null
uuid: 5303631d-5410-4114-a259-fad4396eb0f8
version: 1.0.0
dataset_uuid: a43f9ed6-335f-4dbd-851a-40832840c898
certified_by: null
certification_details: null
```

<a id="params-29"></a>

### [29 · Kỹ năng và bằng chứng đào tạo](#chart-29)

`charts/chart_29.yaml`

```yaml
slice_name: 29 · Kỹ năng và bằng chứng đào tạo
description: ''
viz_type: table
params:
  viz_type: table
  adhoc_filters: []
  row_limit: 1000
  time_range: No filter
  color_scheme: d3Category20c
  show_legend: true
  metrics: []
  groupby: []
  query_mode: raw
  all_columns:
  - group_code
  - skill_name
  - mentioned_postings
  - mentioned_posting_share
  - curriculum_evidence
  order_by_cols: []
  table_timestamp_format: smart_date
  datasource: 1008__table
  dashboards:
  - 1
  extra_form_data: {}
  include_search: true
  page_length: 10
  server_pagination: false
  show_cell_bars: false
query_context: null
cache_timeout: null
uuid: 3ad8ccc6-f228-4507-b41d-0dee2e3516bc
version: 1.0.0
dataset_uuid: a43f9ed6-335f-4dbd-851a-40832840c898
certified_by: null
certification_details: null
```

<a id="params-30"></a>

### [30 · Tháng gốc 12/2025 và dự báo quý I/2026](#chart-30)

`charts/chart_30.yaml`

```yaml
slice_name: 30 · Tháng gốc 12/2025 và dự báo quý I/2026
description: Điểm đầu là last_month_postings từ cùng run; ba điểm sau là dự báo. Không
  phải chuỗi lịch sử cả năm.
viz_type: echarts_timeseries_line
params:
  viz_type: echarts_timeseries_line
  xAxisForceCategorical: true
  x_axis_sort_asc: true
  order_desc: false
  row_limit: 100
  truncate_metric: false
  show_empty_columns: true
  comparison_type: values
  annotation_layers: []
  forecastPeriods: 10
  forecastInterval: 0.8
  x_axis_title_margin: 35
  y_axis_title_margin: 50
  y_axis_title_position: Left
  sort_series_type: sum
  color_scheme: d3Category20b
  seriesType: line
  show_value: false
  show_legend: true
  legendType: scroll
  legendOrientation: top
  x_axis_time_format: smart_date
  rich_tooltip: true
  showTooltipTotal: false
  showTooltipPercentage: false
  tooltipSortByMetric: true
  tooltipTimeFormat: smart_date
  y_axis_format: SMART_NUMBER
  truncateXAxis: true
  extra_form_data: {}
  adhoc_filters: []
  time_range: No filter
  metrics:
  - expressionType: SQL
    sqlExpression: SUM(forecast_postings)
    label: Số tin
    optionName: metric_b98ab3d3-3c14-47ee-a1b1-f1e1d7260f1b
    hasCustomLabel: true
    column: null
    aggregate: null
  groupby:
  - group_name
  x_axis: forecast_month
  datasource: 1009__table
  dashboards:
  - 1
  stack: null
  orientation: vertical
  only_total: false
  markerEnabled: true
  markerSize: 6
  xAxisLabelRotation: 45
query_context: null
cache_timeout: null
uuid: 9050eb2f-4daf-423d-ac08-55327547bf3d
version: 1.0.0
dataset_uuid: 19757e53-ee2d-4e59-8c02-19bc708c8750
certified_by: null
certification_details: null
```

<a id="params-31"></a>

### [31 · Điểm tiềm năng nhóm ngành](#chart-31)

`charts/chart_31.yaml`

```yaml
slice_name: 31 · Điểm tiềm năng nhóm ngành
description: Chỉ nhóm đủ dữ liệu; không thay NULL bằng 0
viz_type: echarts_timeseries_bar
params:
  viz_type: echarts_timeseries_bar
  order_desc: true
  row_limit: 100
  truncate_metric: false
  show_empty_columns: true
  annotation_layers: []
  orientation: horizontal
  x_axis_title_margin: 35
  y_axis_title_margin: 50
  y_axis_title_position: Left
  sort_series_type: sum
  color_scheme: d3Category20c
  show_value: false
  only_total: false
  minorTicks: false
  zoomable: false
  show_legend: false
  legendType: scroll
  legendOrientation: top
  x_axis_time_format: smart_date
  y_axis_format: SMART_NUMBER
  truncateXAxis: true
  rich_tooltip: true
  showTooltipTotal: false
  showTooltipPercentage: false
  tooltipSortByMetric: false
  tooltipTimeFormat: smart_date
  extra_form_data: {}
  adhoc_filters:
  - clause: WHERE
    subject: potential_score
    operator: IS NOT NULL
    comparator: null
    expressionType: SIMPLE
  time_range: No filter
  metrics:
  - expressionType: SQL
    sqlExpression: MAX(potential_score)
    label: Điểm
    optionName: metric_a774f5d8-c181-4831-b7e1-cad1c4421b9c
    hasCustomLabel: true
    column: null
    aggregate: null
  groupby: []
  x_axis: group_name
  x_axis_sort_asc: false
  datasource: 1010__table
  dashboards:
  - 1
  xAxisForceCategorical: true
  stack: null
  xAxisLabelRotation: 0
query_context: null
cache_timeout: null
uuid: ff5b9e9c-83ba-4a41-8878-c92f4ecaf48e
version: 1.0.0
dataset_uuid: 612e444f-bcee-436b-8463-aae82284cdc2
certified_by: null
certification_details: null
```

<a id="params-32"></a>

### [32 · So sánh MAE validation theo horizon](#chart-32)

`charts/chart_32.yaml`

```yaml
slice_name: 32 · So sánh MAE validation theo horizon
description: Sai số trên tập validation; NULL là không có kết quả
viz_type: table
params:
  datasource: 1011__table
  dashboards:
  - 1
  adhoc_filters: []
  row_limit: 100
  extra_form_data: {}
  time_range: No filter
  query_mode: aggregate
  groupby:
  - horizon
  metrics:
  - expressionType: SQL
    sqlExpression: MAX(validation_rf_mae)
    label: Random Forest
    optionName: metric_fda2aa6f-1699-4ccc-a05e-f94c1f91f24c
    hasCustomLabel: true
    column: null
    aggregate: null
  - expressionType: SQL
    sqlExpression: MAX(validation_naive_mae)
    label: Naive
    optionName: metric_4356abb2-eb31-4760-b36a-32d8c92025d4
    hasCustomLabel: true
    column: null
    aggregate: null
  - expressionType: SQL
    sqlExpression: MAX(validation_moving_average_mae)
    label: Moving average
    optionName: metric_7e8547d9-fa57-4635-b26b-a491094359bf
    hasCustomLabel: true
    column: null
    aggregate: null
  order_by_cols: []
  page_length: 10
  include_search: true
  show_cell_bars: true
  server_pagination: false
  table_timestamp_format: smart_date
  viz_type: table
  color_scheme: d3Category20b
query_context: null
cache_timeout: null
uuid: f4fe171f-52c7-4ad9-b5a3-9ab960168cd9
version: 1.0.0
dataset_uuid: 083a7842-f163-43c1-ba34-9bfea680361d
certified_by: null
certification_details: null
```
