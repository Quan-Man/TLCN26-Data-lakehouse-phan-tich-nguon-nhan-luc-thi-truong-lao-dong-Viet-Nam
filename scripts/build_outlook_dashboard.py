"""Build the Superset 4.1 dashboard archive with PyYAML, without embedding observations."""
from datetime import datetime, timezone
from pathlib import Path
import uuid
import zipfile

import yaml

ROOT = Path(__file__).resolve().parents[1]
ARCHIVE = ROOT / "Superset_Outlook_2027_v3.zip"
DATABASE = "5883dcac-f812-40c0-9d02-2015648ce736"
TITLE = "Đào tạo và việc làm 2027 · 9 lĩnh vực và ngành kinh tế"
LATEST = """SELECT run_id FROM delta.ml.outlook_runs
WHERE status = 'completed' AND analysis_mode = 'exploratory_2027_v3'
ORDER BY completed_at DESC, run_id DESC LIMIT 1"""
files = {}
datasets = {}
pos = {"DASHBOARD_VERSION_KEY":"v2"}


def uid(key):
    return str(uuid.uuid5(uuid.NAMESPACE_URL, "tlcn26-outlook-2027-v3/" + str(key)))


def add(key, **data):
    files[key+".yaml"] = dict(**data, version="1.0.0")


def dataset(key, source, fields, filters=""):
    cols = []
    for name, caption, kind in fields:
        cols.append(dict(column_name=name, verbose_name=caption, type=kind,
                         is_active=True, is_dttm=False, groupby=True, filterable=True))
    projection = ", ".join('a."'+c["column_name"]+'"' for c in cols)
    sql = f"SELECT {projection} FROM delta.ml.{source} a WHERE a.run_id = ({LATEST}) {filters}"
    datasets[key] = len(datasets)+1
    add("datasets/Trino/outlook_v3_"+key, table_name="outlook_2027_v3_"+key, schema="ml",
        catalog="delta", database_uuid=DATABASE, uuid=uid(key), columns=cols, metrics=[],
        sql=sql, offset=0, filter_select_enabled=True, params=None, extra=None, template_params=None)


def node(key, kind, parents, **meta):
    pos[key] = dict(id=key, type=kind, parents=parents, children=[], meta=meta)
    if parents:
        pos[parents[-1]]["children"].append(key)


def row(number, note=None):
    global current
    current = "ROW-v3-"+str(number)
    node(current, "ROW", ["ROOT_ID","GRID_ID"], background="BACKGROUND_TRANSPARENT")
    if note:
        node("MARKDOWN-v3-"+str(number), "MARKDOWN", ["ROOT_ID","GRID_ID",current],
             code=note, width=12, height=15)


def chart(i, key, title, kind, w, h, **params):
    params.update(datasource=str(datasets[key])+"__table", viz_type=kind, slice_id=i,
                  adhoc_filters=[], row_limit=1000)
    add("charts/outlook_v3_"+str(i), slice_name=title, viz_type=kind, params=params,
        query_context=None, uuid=uid(i), dataset_uuid=uid(key))
    node("CHART-v3-"+str(i), "CHART", ["ROOT_ID","GRID_ID",current],
         chartId=i, sliceName=title, uuid=uid(i), width=w, height=h)


def metric(expr, name):
    return dict(expressionType="SQL", sqlExpression=expr, label=name, hasCustomLabel=True,
                optionName="metric_"+uid(expr))


def kpi(i,key,name,expr):
    chart(i,key,name,"big_number_total",3,22,metric=metric(expr,name),
          y_axis_format=",.0f",header_font_size=0.4,subheader_font_size=0.15)


def bars(i,key,name,x,values,groups=None,w=6,h=48,fmt=",.2f"):
    chart(i,key,name,"echarts_timeseries_bar",w,h,x_axis=x,groupby=groups or [],
          metrics=[metric(expr,label) for expr,label in values], show_legend=True,
          show_value=True, stack=None, rich_tooltip=True, color_scheme="supersetColors",
          y_axis_format=fmt, x_axis_label_rotation=0, truncate_metric=False)


def table(i,key,name,columns,height):
    config = {}
    for col in columns.split():
        if col.endswith(("_pct","_pp","_thousands")):
            config[col] = {"d3NumberFormat":",.2f"}
        elif col in ("quota_2026","quota_2027","quota_change","scenario_count","sample_jobs_2026"):
            config[col] = {"d3NumberFormat":",.0f"}
    chart(i,key,name,"table",12,height,query_mode="raw", all_columns=columns.split(),
          page_length=0,show_cell_bars=False,include_search=True,column_config=config)


add("metadata",type="Dashboard",timestamp=datetime.now(timezone.utc).isoformat())
add("databases/Trino",database_name="Trino",sqlalchemy_uri="trino://superset@trino:8080/delta/economic",
    uuid=DATABASE,allow_ctas=False,allow_cvas=False,allow_dml=False,expose_in_sqllab=True,
    allow_file_upload=False,allow_run_async=False,cache_timeout=None,extra={"allows_virtual_table_explore":True})
S,N = "VARCHAR","DOUBLE"
field = ("field_code","Mã",S)
ind = ("industry","Ngành kinh tế",S)
source = ("source","Website",S)
growth = ("quota_yoy_pct","Chỉ tiêu (%)",N)
employment = ("employment_yoy_pct","Việc làm (%)",N)
dataset("fields","gold_field_watch",[
    field,("field_name","Lĩnh vực",S),("quota_2026","Năm 2026",N),("quota_2027","Dự báo 2027",N),
    ("quota_change","Thay đổi",N),growth,("test_abs_error_2026","Sai số 2026",N),
    ("sample_jobs_2026","Tin đã gán",N),("scenario_count","Kịch bản",N),("signal","Tín hiệu",S)])
dataset("sectors","gold_industry_outlook",[
    ("industry_id","Mã ngành",S),ind,("base_2026","Mốc 2026",S),
    ("employment_2026_thousands","2026 (nghìn người)",N),
    ("employment_2027_thousands","2027 (nghìn người)",N),("model_2027","Mô hình 2027",S),
    employment,("rf_scenario_yoy_pct","Kịch bản RF (%)",N)])
dataset("metrics","outlook_education_metrics",[
    ("model","Mô hình",S),("phase","Giai đoạn",S),("mae","MAE",N)])
dataset("scenarios","gold_sector_scenarios",[field,ind,growth,employment,("delta_pp","Chênh lệch (điểm %)",N)],
        "AND a.education_model='ridge' AND a.economic_model='rf_full'")
dataset("sites","gold_job_sources",[field,source,("jobs_pct","Tin (%)",N)])
dataset("months","gold_job_months",[field,source,("month","Tháng",S),("gap_pp","Chênh lệch (điểm %)",N)],
        "AND a.field_code='ECO'")
node("ROOT_ID","ROOT",[])
node("GRID_ID","GRID",["ROOT_ID"])
node("HEADER_ID","HEADER",[],text=TITLE)
row(1)
kpi(1,"fields","Lĩnh vực đào tạo","COUNT(DISTINCT field_code)")
kpi(2,"sectors","Ngành đủ dữ liệu","COUNT(DISTINCT industry_id)")
kpi(3,"fields","Chỉ tiêu 2026 trong mẫu","SUM(quota_2026)")
kpi(4,"fields","Chỉ tiêu dự báo 2027","SUM(quota_2027)")
row(2,"### 01 · Tuyển sinh theo lĩnh vực\nGiữ toàn bộ 9 lĩnh vực kể cả khi chưa có tin được gán. Cột sai số cho biết độ lệch tuyệt đối khi thử dự báo 2026. Đây là mốc so sánh, không phải khoảng tin cậy.")
row(3)
bars(5,"fields","Quy mô tuyển sinh · chỉ tiêu","field_code",[("MAX(quota_2026)","2026"),("MAX(quota_2027)","2027")],w=12,fmt=",.0f")
row(4)
bars(6,"fields","Thay đổi và sai số · chỉ tiêu","field_code",[("MAX(ABS(quota_change))","Thay đổi tuyệt đối"),("MAX(test_abs_error_2026)","Sai số 2026")],fmt=",.0f")
bars(7,"metrics","MAE tuyển sinh · càng thấp càng tốt","model",[("MAX(CASE WHEN phase='validation' THEN mae END)","Chọn mô hình 2023–2025"),("MAX(CASE WHEN phase='test' THEN mae END)","Kiểm tra 2026")])
row(5)
table(8,"fields","Độ phủ và tín hiệu · ô tin trống khi chưa có tin được gán","field_code field_name quota_2026 quota_2027 quota_change quota_yoy_pct sample_jobs_2026 scenario_count signal",66)
row(6,"### 02 · Tất cả ngành kinh tế đủ dữ liệu\nQuy mô tính bằng nghìn người có việc làm. Cột mốc 2026 phân biệt số quan sát và dự báo. Cột RF cho biết tăng trưởng theo kịch bản Random Forest, tách riêng với mô hình được chọn.")
row(7)
table(9,"sectors","Quy mô và tốc độ tăng việc làm theo ngành · 2027 so với 2026","industry base_2026 employment_2026_thousands employment_2027_thousands model_2027 employment_yoy_pct rf_scenario_yoy_pct",112)
row(8,"### 03 · Đối chiếu theo các ngành có liên hệ\nDùng Ridge cho chỉ tiêu và Random Forest cho việc làm. Chênh lệch là tốc độ tăng chỉ tiêu trừ tốc độ tăng việc làm. Các liên hệ chỉ dùng tham khảo, chưa đủ để suy ra dư hoặc thiếu lao động.")
row(9)
bars(10,"scenarios","Tăng trưởng theo kịch bản · %","field_code",[("MAX(quota_yoy_pct)","Chỉ tiêu"),("MAX(employment_yoy_pct)","Việc làm cao nhất trong nhóm tham chiếu")],w=12)
row(10)
table(11,"scenarios","Chi tiết từng cặp lĩnh vực và ngành tham chiếu","field_code industry quota_yoy_pct employment_yoy_pct delta_pp",68)
row(11,"### 04 · Mẫu tin đăng năm 2026\nChỉ so sánh tỷ trọng giữa các nhóm chung. Theo tháng, dùng nhóm có danh mục trực tiếp ở mỗi nguồn. Chênh lệch ECO bằng tỷ trọng chỉ tiêu cả năm trừ tỷ trọng tin trong tháng.")
row(12)
bars(12,"sites","Tỷ trọng tin theo website · %","field_code",[("MAX(jobs_pct)","Tin")],["source"])
bars(13,"months","ECO · chênh lệch cơ cấu theo tháng (điểm %)","month",[("MAX(gap_pp)","Chênh lệch")],["source"])
add("dashboards/outlook_2027_v3",dashboard_title=TITLE,slug="tlcn-outlook-2027-v3",published=False,
    uuid=uid("dashboard"),position=pos,metadata=dict(native_filter_configuration=[],color_scheme="supersetColors",cross_filters_enabled=False),css="")
with zipfile.ZipFile(ARCHIVE,"w",zipfile.ZIP_DEFLATED) as archive:
    for name, obj in files.items():
        archive.writestr("dashboard_export_outlook_v3/"+name,yaml.safe_dump(obj,allow_unicode=True,sort_keys=False))
print(ARCHIVE)
