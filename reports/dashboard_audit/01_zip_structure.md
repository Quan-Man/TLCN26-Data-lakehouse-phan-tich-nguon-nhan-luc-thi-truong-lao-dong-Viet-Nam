# Audit c?u tr?c Labor Market Dashboard V7

Ng?y 22/12/2026 ? Apache Superset 4.1.2 ? Ki?m tra t?nh, ch? ??c

**?? x?c minh** ? 1 dashboard, 1 database, 13 virtual dataset, 0 dataset v?t l? ??ng g?i, 34 chart ???c d?ng v? 3 Native Filter. Kh?ng ph?t hi?n li?n k?t UUID b? ??t. Ph?m vi to?n c?c thi?u hai ID so v?i b? c?c. Dashboard ?ang c? `published: false`.

**Ch?a th? ki?m ch?ng** ? Kh? n?ng import, hi?n th? v? s? li?u th?c t?. Kh?ng import, kh?ng ch?y SQL hay truy c?p database. ?Nghi ng?? ch? r?i ro suy ra t? c?u h?nh. ??? x?c minh? ?p d?ng cho n?i dung t?p v? m? ngu?n ???c d?n.

## 1. G?i v? ??nh d?ng

M?i ???ng d?n YAML d??i ??y t?nh t? `Labor_Market_Dashboard_V7.zip!/dashboard_export_v7/`. S? chart tr? t?i t?ng ???ng d?n ? m?c 5. K? hi?u D l? `dashboards/labor_v3.yaml`.

|Tr?ng th?i|B?ng ch?ng v? k?t qu?|
|---|---|
|?? x?c minh|? g?c repository, `Labor_Market_Dashboard_V7.zip` c? 47,904 byte, SHA-256 `7beeaeb8f566f544fe06d624cc1eb093546d917ca0484240138df54a650ce21d`. 50 m?c, 100.304 byte sau gi?i n?n. Ki?m tra CRC to?n b? b?ng ZipFile.testzip v? ??i chi?u byte t?ng b?n gi?i n?n ??u ??t. Kh?ng c? t?n tr?ng k? c? kh?c hoa th??ng, ???ng d?n tho?t th? m?c, li?n k?t t??ng tr?ng hay m?c m? h?a.|
|?? x?c minh|`metadata.yaml` c? type Dashboard, timestamp `2026-12-19T08:40:15.143809+00:00`, version 1.0.0 kh?p [v1/utils.py L32](https://github.com/apache/superset/blob/4.1.2/superset/commands/importers/v1/utils.py#L32). To?n b? 49 t?i s?n c?ng version. T?n th? m?c v? version ??nh d?ng ??c l?p v?i phi?n b?n ?ng d?ng.|
|?? x?c minh|50/50 YAML ??c b?ng PyYAML SafeLoader 6.0.3 c? ki?m tra kh?a tr?ng. Kh?ng c? file JSON ri?ng hay chu?i ??i t??ng/m?ng JSON c?n gi?i m?. To?n b? c?u tr?c qua JSON serialize r?i parse v?i ki?m tra kh?a tr?ng v? c?m NaN. Trong D, `position` v? `metadata` l? mapping t??ng ?ng v?i `position_json` v? `json_metadata` theo [v1/utils.py L30](https://github.com/apache/superset/blob/4.1.2/superset/commands/dashboard/importers/v1/utils.py#L30).|
|?? x?c minh|So t?n tr??ng, kh?a b?t bu?c v? null v?i khai b?o ImportV1 c?a [databases/schemas.py L834](https://github.com/apache/superset/blob/4.1.2/superset/databases/schemas.py#L834), [datasets/schemas.py L180](https://github.com/apache/superset/blob/4.1.2/superset/datasets/schemas.py#L180), [charts/schemas.py L1539](https://github.com/apache/superset/blob/4.1.2/superset/charts/schemas.py#L1539), [dashboards/schemas.py L458](https://github.com/apache/superset/blob/4.1.2/superset/dashboards/schemas.py#L458) tr?n to?n b? t?i s?n, k? c? 74 khai b?o c?t, 13 metric dataset v? extra database. Kh?ng ph?t hi?n l?ch ? c?c ki?m tra n?y. ?? t?nh b??c ??i allow_file_upload c?a schema. ??y l? ??i chi?u t?nh, ch?a ch?y Marshmallow.|
|?? x?c minh|`databases/Trino.yaml` c? UUID `ee187832-ef15-48ed-89e0-faf43496fc69`. C? 13 database_uuid tr? v? ??y. M?i dataset c? SQL v? ???c ?t nh?t m?t chart tham chi?u. 34 dataset_uuid ph?n gi?i ???c. 49 UUID t?i s?n h?p l? v? kh?c nhau. Kh?ng c? chart m? c?i, UUID chart l?p trong layout hay hai params gi?ng h?t nhau. Xem m?c 5?6.|
|?? x?c minh|`docker/superset/Dockerfile:1` d?ng apache/superset:4.1.2 v? `docker-compose.yml:208` ch? ??nh image t?y bi?n tag 4.1.2. Kh?ng t?m th?y c?y m? ngu?n Superset trong repository qua MainPreset v? importers/v1. ??i chi?u tr?c ti?p tag c?ng khai 4.1.2 theo t?ng li?n k?t trong b?o c?o.|
|Ch?a th? ki?m ch?ng|Docker Desktop kh?ng c? pipe Linux Engine khi g?i docker ps -a. Kh?ng x?c nh?n ???c m? ngu?n, plugin, c?u h?nh hay phi?n b?n th?c ch?y c?a container t? `docker-compose.yml:207?208`.|

## 2. B? c?c v? b? l?c

**?? x?c minh** ? D c? ti?u ?? ?Phân tích nguồn nhân lực và thị trường lao động Việt Nam | V7?, slug `labor-market-v7`, UUID `8b605872-2d67-44be-b2e9-25a05babc914`. T?n t?p labor_v3.yaml kh?c nh?n V7. Trong D, `position.DASHBOARD_VERSION_KEY=v2`. Duy?t t? ROOT_ID qua GRID_ID ??n 27 ROW, 34 CHART v? 7 MARKDOWN, kh?ng chu tr?nh, kh?ng thi?u con ho?c sai parents. HEADER_ID ri?ng. T?t c? h?ng r?ng 12 ??n v?, chi?u cao v? chi?u r?ng th?nh ph?n d??ng. T?ng CHART-1?34 kh?p chartId, uuid v? sliceName ? m?c 5.

**?? x?c minh** ? D ? `css` c? 2 quy t?c. tinycss2 ??c ???c c?c selector v? khai b?o c?a `.dashboard-content` (n?n) v? `.dashboard-component-chart-holder` (bo g?c, b?ng). Kh?ng th?y URL ngo?i ho?c @import. **Ch?a th? ki?m ch?ng** ? selector c? kh?p DOM v? hi?u ?ng ? m?i k?ch th??c m?n h?nh hay kh?ng.

**?? x?c minh** ? D ? `metadata.native_filter_configuration`, ch? s? t? 0. Ba ID ri?ng, filter_select ?a ch?n, kh?ng cascade, target ph?n gi?i qua datasetUuid, c?t filterable. V?i m?i filter, ROOT_ID tr? excluded b?ng ??ng chartsInScope. M?i dataset trong ph?m vi ??u khai b?o c?t c?n l?c.

|Index v? t?n|Target|ID trong ph?m vi|ID lo?i tr?|
|---|---|---|---|
|0 ? Nguồn tuyển dụng|v7_jobs.source_name|1, 2, 3, 12, 13, 14, 15, 16, 17|4, 5, 6, 7, 8, 9, 10, 11, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34|
|1 ? Địa phương tuyển dụng|v7_jobs.province|1, 2, 3, 13, 14, 15, 16, 17|4, 5, 6, 7, 8, 9, 10, 11, 12, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34|
|2 ? Năm đăng tuyển|v7_jobs.job_year|1, 2, 3, 13, 14, 15, 16, 17|4, 5, 6, 7, 8, 9, 10, 11, 12, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34|

**?? x?c minh** ? Chart 12 d?ng `datasets/Trino/v7_monthly.yaml` c? source_name, month v? job_id. Ch? b? l?c ngu?n ?p d?ng cho chart n?y. Hai c?t province v? job_year kh?ng c? trong dataset ??.

**?? x?c minh** ? D ? `metadata.global_chart_configuration.scope` b?t ??u ? ROOT_ID, excluded r?ng, nh?ng chartsInScope ch? ch?a 1?32. `position.ROW-33` v? `ROW-34` ch?a chart 33 v? 34. `cross_filters_enabled=false`, chart_configuration r?ng. **Nghi ng?** ? Danh s?ch to?n c?c c? th? ?? c?. Kh?ng suy ra hai chart b? m?t ho?c Native Filter b? l?i.

**Nghi ng?** ? N?u ID ??i ? m?i tr??ng ??ch, c?c danh s?ch chartsInScope c? th? gi? ID c?. [v1/utils.py L115](https://github.com/apache/superset/blob/4.1.2/superset/commands/dashboard/importers/v1/utils.py#L115) c?p nh?t chartId, datasetUuid th?nh datasetId v? scope.excluded, kh?ng th?y c?p nh?t chartsInScope trong h?m n?y. Ch?a x?c minh c?ch frontend t?nh l?i ph?m vi. C?c `params.dashboards=[1]` v? datasource 1000__table?1012__table trong m?c 5 ch? l? ID trong g?i. [v1/__init__.py L69](https://github.com/apache/superset/blob/4.1.2/superset/commands/dashboard/importers/v1/__init__.py#L69) v? [v1/__init__.py L115](https://github.com/apache/superset/blob/4.1.2/superset/commands/dashboard/importers/v1/__init__.py#L115) t?m ph? thu?c theo UUID r?i c?p nh?t dataset c?a chart.

## 3. ??i chi?u plugin v? tham s?

**?? x?c minh** ? 34/34 viz_type tr?ng params.viz_type v? c? kh?a ??ng k?. row_limit d??ng. C?c c?t nh?m, tr?c, b?ng, tr??ng trong bi?u th?c metric v? 26 ?i?u ki?n adhoc_filters ??u c? trong metadata c?t t??ng ?ng. T?t c? query_context null, ???c ph?p ? [charts/schemas.py L1546](https://github.com/apache/superset/blob/4.1.2/superset/charts/schemas.py#L1546). S? chart trong b?ng d?n t?i YAML ? m?c 5.

|viz_type v? ??ng k?|S? l??ng|Chart|Tham s? ch?nh ?? ??i chi?u|
|---|---:|---|---|
|big_number_total ? [presets/MainPreset.js L105](https://github.com/apache/superset/blob/4.1.2/superset-frontend/src/visualizations/presets/MainPreset.js#L105)|4|1, 2, 3, 4|metric SQL ??n, subheader, y_axis_format. [BigNumberTotal/buildQuery.ts L20](https://github.com/apache/superset/blob/4.1.2/superset-frontend/plugins/plugin-chart-echarts/src/BigNumber/BigNumberTotal/buildQuery.ts#L20)|
|echarts_timeseries_bar ? [presets/MainPreset.js L148](https://github.com/apache/superset/blob/4.1.2/superset-frontend/src/visualizations/presets/MainPreset.js#L148)|11|7, 8, 9, 11, 13, 15, 17, 23, 24, 31, 34|x_axis, metrics, groupby, orientation ngang/d?c. [Timeseries/buildQuery.ts L76](https://github.com/apache/superset/blob/4.1.2/superset-frontend/plugins/plugin-chart-echarts/src/Timeseries/buildQuery.ts#L76)|
|echarts_timeseries_line ? [presets/MainPreset.js L151](https://github.com/apache/superset/blob/4.1.2/superset-frontend/src/visualizations/presets/MainPreset.js#L151)|7|5, 6, 10, 12, 18, 20, 30|x_axis, metrics, groupby, xAxisForceCategorical. 06, 10, 20 d?ng area v? stack. [Timeseries/buildQuery.ts L76](https://github.com/apache/superset/blob/4.1.2/superset-frontend/plugins/plugin-chart-echarts/src/Timeseries/buildQuery.ts#L76)|
|table ? [presets/MainPreset.js L136](https://github.com/apache/superset/blob/4.1.2/superset-frontend/src/visualizations/presets/MainPreset.js#L136)|4|25, 29, 32, 33|25, 29, 33 raw c? all_columns. 32 aggregate nh?m horizon, 3 metrics. [src/buildQuery.ts L43](https://github.com/apache/superset/blob/4.1.2/superset-frontend/plugins/plugin-chart-table/src/buildQuery.ts#L43)|
|pie ? [presets/MainPreset.js L132](https://github.com/apache/superset/blob/4.1.2/superset-frontend/src/visualizations/presets/MainPreset.js#L132)|2|14, 26|groupby, metric, donut, label_type=key_percent. [Pie/buildQuery.ts L22](https://github.com/apache/superset/blob/4.1.2/superset-frontend/plugins/plugin-chart-echarts/src/Pie/buildQuery.ts#L22)|
|treemap_v2 ? [presets/MainPreset.js L117](https://github.com/apache/superset/blob/4.1.2/superset-frontend/src/visualizations/presets/MainPreset.js#L117)|2|19, 22|groupby, metric, label_type=key_value. [Treemap/controlPanel.tsx L40](https://github.com/apache/superset/blob/4.1.2/superset-frontend/plugins/plugin-chart-echarts/src/Treemap/controlPanel.tsx#L40)|
|box_plot ? [presets/MainPreset.js L106](https://github.com/apache/superset/blob/4.1.2/superset-frontend/src/visualizations/presets/MainPreset.js#L106)|2|16, 21|columns ??nh danh m?u, groupby ph?n nh?m, metrics AVG. [BoxPlot/buildQuery.ts L32](https://github.com/apache/superset/blob/4.1.2/superset-frontend/plugins/plugin-chart-echarts/src/BoxPlot/buildQuery.ts#L32)|
|word_cloud ? [presets/MainPreset.js L139](https://github.com/apache/superset/blob/4.1.2/superset-frontend/src/visualizations/presets/MainPreset.js#L139)|1|27|series=skill_name, metric ??m job_id ph?n bi?t, k?ch th??c 12?48. [plugin/buildQuery.ts L24](https://github.com/apache/superset/blob/4.1.2/superset-frontend/plugins/plugin-chart-word-cloud/src/plugin/buildQuery.ts#L24)|
|heatmap ? [presets/MainPreset.js L124](https://github.com/apache/superset/blob/4.1.2/superset-frontend/src/visualizations/presets/MainPreset.js#L124)|1|28|Plugin legacy, kh?c heatmap_v2. all_columns_x/y, metric, normalize_across=heatmap kh?p HeatmapViz. [superset/viz.py L1600](https://github.com/apache/superset/blob/4.1.2/superset/viz.py#L1600)|

## 4. ?i?m c?n l?u ? khi di?n gi?i

|Tr?ng th?i|B?ng ch?ng|?nh h??ng c? th? c?|
|---|---|---|
|Nghi ng?|`charts/chart_16.yaml` v? `charts/chart_21.yaml` ??t whisker_options=Tukey. [BoxPlot/controlPanel.ts L83](https://github.com/apache/superset/blob/4.1.2/superset-frontend/plugins/plugin-chart-echarts/src/BoxPlot/controlPanel.ts#L83) khai b?o whiskerOptions, m?c ??nh Tukey. C? hai gi?i h?n 50.000 d?ng.|Kh?a c? th? b? b? qua, gi? tr? hi?n tr?ng m?c ??nh. N?u v??t gi?i h?n, ph?n b? c? th? ch? ph?n ?nh m?t ph?n m?u.|
|Nghi ng?|`charts/chart_07.yaml`, `charts/chart_08.yaml`, `charts/chart_09.yaml` nh?m province, l?c n?m v? ch? b?o. SQL `datasets/Trino/v7_economic.yaml` kh?ng gi?i h?n c?p ??a l?. Chart 05 c? ?i?u ki?n location_code != VN.|N?u c? b?n ghi to?n qu?c cho c?c ch? b?o n?y, top 10 c? th? l?n c?p ??a l?.|
|Nghi ng?|`charts/chart_10.yaml` ghi 2015?2025 nh?ng ch? l?c indicator_code v? location_code. SQL `datasets/Trino/v7_economic.yaml` kh?ng gi?i h?n n?m.|D? li?u n?m m?i c? th? v??t kho?ng ghi tr?n ti?u ??.|
|Nghi ng?|`charts/chart_28.yaml` l?c skill_rank ? 15, row_limit=150. `datasets/Trino/v7_skillgap.yaml` x?p h?ng theo t?ng l??t nh?c tr?n to?n b? nh?m.|Top 15 chung, kh?ng ??m b?o 15 k? n?ng ri?ng m?i nh?m. N?u c? h?n 150 c?p nh?m v? k? n?ng th? c? th? thi?u ?.|
|Nghi ng?|`charts/chart_30.yaml` nh?m group_name theo forecast_month, SUM(forecast_postings), kh?ng t?ch period_type. `datasets/Trino/v7_forecast.yaml` UNION ALL th?ng quan s?t v? th?ng d? b?o.|Hai lo?i ?i?m n?m tr?n c?ng chu?i. D ? MARKDOWN-30 c? gi?i th?ch, nh?ng khi xem ri?ng chart c? th? nh?m th?ng g?c v?i d? b?o.|
|Ch?a th? ki?m ch?ng|C?c YAML m?c 5?6 v? D. [v1/utils.py L71](https://github.com/apache/superset/blob/4.1.2/superset/commands/chart/importers/v1/utils.py#L71) c?n g?i migrate_chart khi import.|Ch?a x?c nh?n chuy?n ??i plugin legacy, m?i t?y ch?n tr?nh b?y, quy?n truy c?p, schema Trino, d? li?u, s? d?ng, UUID ?? t?n t?i ? ??ch ho?c k?t qu? render.|

## 5. Danh m?c chart

**?? x?c minh** ? STT c?ng l? chartId trong D. C?t dataset l?y theo dataset_uuid, ??i chi?u UUID ? m?c 6.

|STT|T?n|UUID|viz_type|Dataset|YAML|
|---:|---|---|---|---|---|
|1|01 · Tổng tin tuyển dụng|`e7241722-941b-41d6-96da-c16957094f14`|big_number_total|v7_jobs|`charts/chart_01.yaml`|
|2|02 · Doanh nghiệp tuyển dụng|`b76e4181-8c26-4fac-9b02-b058fd0661da`|big_number_total|v7_jobs|`charts/chart_02.yaml`|
|3|03 · Mức lương trung vị (triệu VNĐ)|`72a439e2-79bc-46fe-8f88-f7bec8894e0e`|big_number_total|v7_jobs|`charts/chart_03.yaml`|
|4|04 · Chỉ tiêu tuyển sinh 2026|`b988109d-e8cf-4d5f-8043-8f6d0428cf3c`|big_number_total|v7_education|`charts/chart_04.yaml`|
|5|05 · Lực lượng lao động và việc làm (nghìn người)|`7abe1fdf-8e86-4355-85df-6bc82551651c`|echarts_timeseries_line|v7_economic|`charts/chart_05.yaml`|
|6|06 · Cơ cấu lao động theo ngành (%)|`9a7ef7fd-55d4-433f-9efa-2c7482318ecf`|echarts_timeseries_line|v7_economic|`charts/chart_06.yaml`|
|7|07 · Top 10 tỷ lệ thất nghiệp 2025 (%)|`b406491f-bfac-4146-80d5-7efd94b45094`|echarts_timeseries_bar|v7_economic|`charts/chart_07.yaml`|
|8|08 · Top 10 tỷ lệ lao động qua đào tạo 2025 (%)|`233827f4-32d7-46f6-83fe-37f15c98f675`|echarts_timeseries_bar|v7_economic|`charts/chart_08.yaml`|
|9|09 · Top 10 thu nhập bình quân 2025 (nghìn đồng)|`ede3f8a4-b455-4cca-92f0-be9db218e35c`|echarts_timeseries_bar|v7_economic|`charts/chart_09.yaml`|
|10|10 · Chuyển dịch cơ cấu GDP 2015–2025 (%)|`1adb07a3-8418-48a1-8459-42145bf7fccf`|echarts_timeseries_line|v7_economic|`charts/chart_10.yaml`|
|11|11 · Năng suất lao động 2025 (triệu đồng/lao động)|`29f69a56-4b96-4c8c-82a5-54a1d2d5cead`|echarts_timeseries_bar|v7_economic|`charts/chart_11.yaml`|
|12|12 · Tin tuyển dụng theo tháng và nguồn từ 2025|`8dfa6cc7-94a5-4fa7-a104-5a06a6a9b1ef`|echarts_timeseries_line|v7_monthly|`charts/chart_12.yaml`|
|13|13 · Top 10 địa phương tuyển dụng|`99ba53e8-b8df-4bbc-a816-0453de966ff5`|echarts_timeseries_bar|v7_jobs|`charts/chart_13.yaml`|
|14|14 · Trình độ học vấn|`8fca14b0-4b12-4abb-9a54-4d42c489e6df`|pie|v7_jobs|`charts/chart_14.yaml`|
|15|15 · Phân bố mức lương (triệu VNĐ)|`204604f0-0a06-44f8-9f06-eba97ecb1b09`|echarts_timeseries_bar|v7_jobs|`charts/chart_15.yaml`|
|16|16 · Lương phân bố theo trình độ (triệu VNĐ)|`b4636048-f99e-4abf-9095-5a2da108888e`|box_plot|v7_jobs|`charts/chart_16.yaml`|
|17|17 · Top doanh nghiệp tuyển dụng|`13b1c5d3-e79c-4a0b-b097-59443750e618`|echarts_timeseries_bar|v7_jobs|`charts/chart_17.yaml`|
|18|18 · Xu hướng chỉ tiêu tuyển sinh|`91982221-f05c-4949-add7-401c244eaee0`|echarts_timeseries_line|v7_education|`charts/chart_18.yaml`|
|19|19 · Chỉ tiêu theo nhóm ngành 2026|`b8f087a2-9ed3-4524-a755-e0a993763499`|treemap_v2|v7_education|`charts/chart_19.yaml`|
|20|20 · Chỉ tiêu theo nhóm ngành qua các năm|`0354c51f-f2b2-4096-a55d-c7439daa3988`|echarts_timeseries_line|v7_education|`charts/chart_20.yaml`|
|21|21 · Học phí năm phân bố theo nhóm ngành 2026 (triệu VNĐ)|`40ad620e-78db-4e80-9fc5-deadfc80713b`|box_plot|v7_tuition|`charts/chart_21.yaml`|
|22|22 · Top trường theo chỉ tiêu 2026|`6dcf1098-e44c-4e77-94bd-7ed8a0ac0784`|treemap_v2|v7_education|`charts/chart_22.yaml`|
|23|23 · Tỷ trọng tuyển dụng và đào tạo|`cbc99ce0-9419-4f45-a481-a56c83da5bff`|echarts_timeseries_bar|v7_gap|`charts/chart_23.yaml`|
|24|24 · Chênh lệch cơ cấu (điểm phần trăm)|`d4733813-f8c3-4403-bab5-b7b30152d0ce`|echarts_timeseries_bar|v7_gap|`charts/chart_24.yaml`|
|25|25 · Đối chiếu lương đăng tuyển và thu nhập 2025|`da354ca9-4d42-4045-b980-6601c8718d17`|table|v7_regional|`charts/chart_25.yaml`|
|26|26 · Cơ cấu lượt ghi nhận kỹ năng|`586e66ae-4107-4d97-8f34-3f08b6723f3b`|pie|v7_skills|`charts/chart_26.yaml`|
|27|27 · Kỹ năng phổ biến trong tin tuyển dụng|`a69084f8-17f7-4fcf-8b62-244cceef64df`|word_cloud|v7_skills|`charts/chart_27.yaml`|
|28|28 · Top 15 kỹ năng theo nhóm ngành (% tin đề cập)|`5303631d-5410-4114-a259-fad4396eb0f8`|heatmap|v7_skillgap|`charts/chart_28.yaml`|
|29|29 · Kỹ năng và bằng chứng đào tạo|`3ad8ccc6-f228-4507-b41d-0dee2e3516bc`|table|v7_skillgap|`charts/chart_29.yaml`|
|30|30 · Tháng gốc 12/2025 và dự báo quý I/2026|`9050eb2f-4daf-423d-ac08-55327547bf3d`|echarts_timeseries_line|v7_forecast|`charts/chart_30.yaml`|
|31|31 · Điểm tiềm năng nhóm ngành|`ff5b9e9c-83ba-4a41-8878-c92f4ecaf48e`|echarts_timeseries_bar|v7_potential|`charts/chart_31.yaml`|
|32|32 · So sánh MAE validation theo horizon|`f4fe171f-52c7-4ad9-b5a3-9ab960168cd9`|table|v7_metrics|`charts/chart_32.yaml`|
|33|33 · Đối chiếu đào tạo và thu nhập theo địa phương 2025|`ebb7bece-e324-4be5-a468-722c674f46ff`|table|v7_training_income|`charts/chart_33.yaml`|
|34|34 · Top 10 kỹ năng theo số tin đề cập|`5fe15489-e893-45c6-9c3a-486628d81eb8`|echarts_timeseries_bar|v7_skills|`charts/chart_34.yaml`|

## 6. Dataset v? b?ng ngu?n

**?? x?c minh** ? 13 SQL ?o, 18 t?n b?ng ngu?n ph?n bi?t theo FROM v? JOIN, bao g?m truy v?n con. ?? lo?i t?n CTE b, j, e, base, totals v? ranked. B?ng d??i ph?n ?nh SQL trong g?i. Vi?c b?ng t?n t?i tr?n Trino **Ch?a th? ki?m ch?ng**.

|Dataset|UUID|Datasource trong params|Chart|B?ng ngu?n|YAML|
|---|---|---|---|---|---|
|v7_economic|`be616100-b1f6-4a87-a9bc-6826037decf1`|`1005__table`|5, 6, 7, 8, 9, 10, 11|`delta.economic.fact_economic_statistics`<br>`delta.shared.dim_date`<br>`delta.shared.dim_location`<br>`delta.economic.dim_economic_indicator`<br>`delta.economic.dim_industry`|`datasets/Trino/v7_economic.yaml`|
|v7_education|`3130511a-f8dc-4007-bd80-fcc751906833`|`1003__table`|4, 18, 19, 20, 22|`delta.education.fact_admission`<br>`delta.education.dim_major`<br>`delta.education.dim_university`|`datasets/Trino/v7_education.yaml`|
|v7_forecast|`19757e53-ee2d-4e59-8c02-19bc708c8750`|`1009__table`|30|`delta.ml.ml_labor_demand_forecast`<br>`delta.ml.ml_runs`|`datasets/Trino/v7_forecast.yaml`|
|v7_gap|`801327a6-d10e-4b71-9685-6e5873fae3cb`|`1007__table`|23, 24|`delta.ml.ml_training_gap`<br>`delta.ml.ml_runs`|`datasets/Trino/v7_gap.yaml`|
|v7_jobs|`80dd84c4-9fd6-46eb-b0d4-df4e0e91eedf`|`1000__table`|1, 2, 3, 13, 14, 15, 16, 17|`delta.jobs.fact_job_posting`<br>`delta.shared.dim_location`<br>`delta.jobs.dim_company`|`datasets/Trino/v7_jobs.yaml`|
|v7_metrics|`083a7842-f163-43c1-ba34-9bfea680361d`|`1011__table`|32|`delta.ml.ml_forecast_metrics`<br>`delta.ml.ml_runs`|`datasets/Trino/v7_metrics.yaml`|
|v7_monthly|`c7647bcc-e6d1-42bf-81b5-8244dee4403d`|`1001__table`|12|`delta.jobs.fact_job_posting`|`datasets/Trino/v7_monthly.yaml`|
|v7_potential|`612e444f-bcee-436b-8463-aae82284cdc2`|`1010__table`|31|`delta.ml.ml_career_potential`<br>`delta.ml.ml_runs`|`datasets/Trino/v7_potential.yaml`|
|v7_regional|`ffeaf8ed-b5e9-4803-86f8-6f575f2b34cc`|`1006__table`|25|`delta.jobs.fact_job_posting`<br>`delta.economic.fact_economic_statistics`<br>`delta.economic.dim_economic_indicator`<br>`delta.shared.dim_date`<br>`delta.shared.dim_location`|`datasets/Trino/v7_regional.yaml`|
|v7_skillgap|`a43f9ed6-335f-4dbd-851a-40832840c898`|`1008__table`|28, 29|`delta.ml.ml_skill_gap`<br>`delta.ml.ml_runs`|`datasets/Trino/v7_skillgap.yaml`|
|v7_skills|`2a0e5c3b-6bb5-4631-ab07-1c5b0a860140`|`1002__table`|26, 27, 34|`delta.jobs.fact_job_skill`<br>`delta.jobs.dim_skill`|`datasets/Trino/v7_skills.yaml`|
|v7_training_income|`a43c2688-423d-4645-9734-d4535ab102ed`|`1012__table`|33|`delta.economic.fact_economic_statistics`<br>`delta.shared.dim_date`<br>`delta.shared.dim_location`<br>`delta.economic.dim_economic_indicator`|`datasets/Trino/v7_training_income.yaml`|
|v7_tuition|`1b692691-2cbc-40d7-bd9d-89058adc54cb`|`1004__table`|21|`delta.education.fact_admission`<br>`delta.education.dim_major`<br>`delta.education.dim_university`|`datasets/Trino/v7_tuition.yaml`|
