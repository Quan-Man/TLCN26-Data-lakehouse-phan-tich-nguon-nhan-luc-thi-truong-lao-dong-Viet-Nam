"""Tạo báo cáo HTML tự chứa, không gửi dữ liệu ra ngoài."""
from html import escape
import pandas as pd


def num(v,places=0,sign=False):
    if pd.isna(v):
        return '—'
    return ('+' if sign and v>0 else '')+f'{v:,.{places}f}'.translate(str.maketrans(',.','.,'))


def table(headers,rows):
    return ('<div class="scroll"><table><thead><tr>'+''.join('<th>'+escape(c)+'</th>' for c in headers)
            +'</tr></thead><tbody>'+''.join('<tr>'+''.join('<td>'+escape(str(c))+'</td>' for c in row)+'</tr>'
            for row in rows)+'</tbody></table></div>')


def render(folder,summary,grid,months,sectors):
    out = ["""<!DOCTYPE html><html lang="vi"><head><meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Đối chiếu đào tạo và việc làm 2027</title>
<style>
*{box-sizing:border-box}body{margin:0;color:#15374a;background:#f2f5f6;font:16px/1.55 system-ui,sans-serif}
main{max-width:1060px;margin:auto;padding:24px}header,section{border-radius:16px;margin-bottom:18px;padding:24px 28px;background:white}
header{background:#10394b;color:#fff}header small{color:#9ce3ce;letter-spacing:2px}
h1,h2,h3,p{margin:0 0 9px}h1{font-size:clamp(24px,4vw,36px)}h2{font-size:21px}h3{font-size:17px}
.grid{display:grid;grid-template-columns:1fr 1fr;gap:14px}
article{border:1px solid #cddce2;padding:16px;border-radius:12px;break-inside:avoid}
.badge{display:inline-block;font-size:14px;font-weight:bold;padding:4px 10px;border-radius:8px;background:#fef0d8;color:#7d4704;margin-bottom:10px}
.gray{background:#e8eef2;color:#345264}.number{font-weight:650;font-size:21px}
small,article p{font-size:14px;color:#435d6c}.scroll{overflow:auto;margin:12px 0}
table{border-collapse:collapse;width:100%;font:14px/1.5 system-ui;font-variant-numeric:tabular-nums}
th,td{padding:10px;text-align:right;border-bottom:1px solid #dfebef}
th{background:#e9f2f4}th:first-child,td:first-child{text-align:left;min-width:126px}
.row{display:grid;grid-template-columns:102px 1fr 70px;align-items:center;font-size:14px;gap:8px}
.row b{text-align:right}.track{height:10px;background:#f0f4f6}.track div{height:100%;background:#007d74}
.track .err{background:#697c9b}.bars{margin-bottom:14px}
.note{padding:13px;background:#edf7f5;border-left:4px solid #007d74;margin-top:10px}
label{display:inline-block;margin-right:14px;font-weight:600}select{font:inherit;padding:7px;margin:5px;border-radius:6px;border:1px solid #8197ac;background:white;color:#123a51}
@media(max-width:740px){main{padding:8px}.grid{grid-template-columns:1fr}header,section,article{padding:14px}}
@media print{*{print-color-adjust:exact}body{font-size:13px}section,main{padding:8px}.scroll{overflow:visible}td,th{font-size:11px;padding:4px}}
</style></head><body><main><header><small>DATA LAKEHOUSE · 2026 → 2027</small>
<h1>Đào tạo và việc làm có cùng xu hướng?</h1>
<p>Đối chiếu tốc độ thay đổi của chỉ tiêu tuyển sinh với số người có việc làm trong các ngành tham chiếu.</p>""",
        f'<b>{len(summary)} lĩnh vực · {len(sectors)} ngành kinh tế · {int(summary.valid_sectors.sum())} cặp tham chiếu có dữ liệu · {len(grid)} phép so sánh</b></header>',
        '<section><h2>Độ ổn định của tín hiệu</h2><p>Thanh xanh lá biểu diễn độ lớn của thay đổi chỉ tiêu, thanh xanh xám biểu diễn sai số tuyệt đối năm 2026. Đơn vị là chỉ tiêu, cùng thang đo cho các nhóm.</p><div class="grid">']
    peak = max(1,summary.quota_change.abs().max(),summary.test_abs_error_2026.max())
    for r in summary.itertuples():
        color = 'gray' if r.status in ['NO_REFERENCE','INCOMPLETE'] else ''
        out += [f'<article><h3>{escape(r.field_code)} · {escape(r.field_name)}</h3><div class="badge {color}">{escape(r.signal)}</div>',
                f'<div class="number">{num(r.quota_2026)} → {num(r.quota_2027)} ({num(r.quota_yoy_pct,2,True)}%)</div><div class="bars">']
        for label,val,css in [('Thay đổi',r.quota_change,''),('Sai số 2026',r.test_abs_error_2026,'err')]:
            out += [f'<div class="row"><span>{label}</span><div class="track"><div class="{css}" style="width:{abs(val)*100/peak:.3f}%"></div></div><b>{num(val,0,not css)}</b></div>']
        out += ['</div><p>'+escape(r.notes)+'</p></article>']
    out += ['</div><p class="note">Sai số của một năm giúp so sánh quy mô. Chưa thể suy ra xác suất thiếu hay thừa nhân lực. Tin đăng chỉ dùng để kiểm tra độ phủ của mẫu.</p></section>']
    out += ['<section><h2>Toàn bộ ngành kinh tế đủ dữ liệu</h2>',
            '<p>Đơn vị quy mô là nghìn người. Tăng trưởng tính từ 2026 đến 2027. RF là kịch bản Random Forest riêng.</p>',
            table(['Ngành','Mốc 2026','2026','2027','Mô hình','Tăng (%)','RF (%)'],
                  [[r.industry,r.base_2026,num(r.employment_2026_thousands,2),num(r.employment_2027_thousands,2),
                    r.model_2027,num(r.employment_yoy_pct,2,True),num(r.rf_scenario_yoy_pct,2,True)]
                   for r in sectors.itertuples()]),'</section>']
    if not grid.empty:
        out += ['<section><h2>Đổi mô hình để kiểm tra chiều chênh lệch</h2>',
                '<p>Chênh lệch bằng tốc độ tăng chỉ tiêu trừ tốc độ tăng việc làm, tính bằng điểm phần trăm. Dấu dương cho biết chỉ tiêu biến động theo hướng cao hơn.</p>']
        base = grid.drop_duplicates(['field_code','industry_id'])
        out += [table(['Ngành tham chiếu','Mô hình việc làm 2027','Việc làm (%)','Chênh lệch theo mô hình đã chọn'],
                      [[r.field_code+' · '+r.industry,r.selected_econ_2027,num(r.selected_employment_yoy_pct,2,True),num(r.selected_delta_pp,2,True)] for r in base.itertuples()])]
        out += ['<small>Với năm gốc 2025, mẫu số 2026 cũng là dự báo. Mô hình unchanged giữ nguyên quy mô việc làm. Mỗi ngành có thể liên hệ với nhiều lĩnh vực.</small>',
                '<div id="controls" hidden><h3 style="margin-top:20px">Thử kịch bản khác</h3><label>Chỉ tiêu <select id="edu"></select></label><label>Việc làm <select id="econ"></select></label><div class="scroll"><table><thead><tr><th>Ngành</th><th>Chỉ tiêu (%)</th><th>Việc làm (%)</th><th>Chênh lệch (điểm %)</th></tr></thead><tbody id="rows"></tbody></table></div></div>',
                '<script id="data" type="application/json">'+grid.to_json(orient='records',force_ascii=False).replace('<',r'\u003c')+'</script>',
                """<script>
const data=JSON.parse(document.getElementById('data').textContent);
const edu=document.getElementById('edu'),econ=document.getElementById('econ');
function setup(el,key,preferred){
 for(const val of new Set(data.map(r=>r[key])))el.add(new Option(val,val));
 if([...el.options].some(o=>o.value===preferred))el.value=preferred;
 el.onchange=refresh;
}
function fmt(n){return n.toLocaleString('vi-VN',{minimumFractionDigits:2,maximumFractionDigits:2,signDisplay:'exceptZero'})}
function refresh(){
 let rows=document.getElementById('rows'); rows.replaceChildren();
 for(const x of data.filter(x=>x.education_model===edu.value && x.economic_model===econ.value)){
 let row=rows.insertRow();
 for(const v of [x.field_code+' · '+x.industry,fmt(x.quota_yoy_pct),fmt(x.employment_yoy_pct),fmt(x.delta_pp)])row.insertCell().textContent=v;
 }
}
setup(edu,'education_model',data[0].selected_edu);setup(econ,'economic_model','rf_full');
refresh();document.getElementById('controls').hidden=false;
</script></section>"""]
        examples = []
        for (_, _), g in grid.groupby(['field_code','industry_id']):
            if g.delta_pp.min()<0<g.delta_pp.max():
                for mask in [g.delta_pp<0,g.delta_pp>0]:
                    choices=g.loc[mask]
                    preferred=choices[choices.education_model.eq(choices.selected_edu)]
                    if preferred.empty:
                        preferred=choices
                    row=preferred.loc[preferred.delta_pp.abs().idxmin()]
                    examples.append([row.field_code+' · '+row.industry,row.education_model,
                                     row.economic_model,num(row.delta_pp,2,True)])
        if examples:
            out += ['<section><h2>Khi nào kết quả đảo chiều?</h2><p>Mỗi cặp dòng giữ cùng một ngành tham chiếu. Ưu tiên giữ mô hình chỉ tiêu đã chọn và lấy ví dụ gần 0 nhất ở mỗi phía. Đây là phép thử độ nhạy, không dùng để chọn lại mô hình.</p>',
                    table(['Ngành','Mô hình chỉ tiêu','Mô hình việc làm','Chênh lệch (điểm %)'],examples),'</section>']
    if not months.empty:
        out += ['<section><h2>Kiểm tra theo website năm 2026</h2><p>So sánh tỷ trọng chỉ tiêu cả năm với tỷ trọng tin từng tháng trong các nhóm chung. Bỏ các tin chỉ gán qua chức danh. Các tháng có thể chỉ được thu thập một phần.</p>',
                table(['Tháng · nguồn','Nhóm','Tin trong nhóm','Tổng tin so sánh','Chỉ tiêu (%)','Tin (%)','Chênh lệch (điểm %)'],
                [[str(r.month)+' · '+r.source,r.field_code,num(r.jobs),num(r.jobs_denominator),num(r.quota_pct,2),num(r.jobs_pct,2),num(r.gap_pp,2,True)] for r in months.sort_values(['field_code','month','source']).itertuples()]),
                '<small>Đây là chênh lệch cơ cấu mẫu trong năm 2026. Không cộng với chênh lệch tốc độ tăng ở bảng trên.</small></section>']
    out += ['<section><h2>Giới hạn diễn giải</h2><p>Chỉ tiêu tuyển sinh năm 2027 chưa cho biết số người tốt nghiệp năm đó. Việc làm theo ngành bao gồm cả lao động đang làm việc. Các kịch bản có liên hệ với nhau, vì vậy số lần cùng dấu không phải xác suất xảy ra.</p></section></main></body></html>']
    (folder/'Doi_chieu_2027.html').write_text(''.join(out),encoding='utf-8')
