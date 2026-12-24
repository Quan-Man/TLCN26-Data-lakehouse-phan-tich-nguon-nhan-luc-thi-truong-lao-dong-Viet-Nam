from html import escape
import os
import pandas as pd
import streamlit as st
import trino
import plotly.express as px

st.set_page_config(page_title="Vietnam Career Explorer", layout="wide", initial_sidebar_state="collapsed")
st.markdown("""<style>
@import url('https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;500;600;700;800&display=swap');
html, body, [data-testid="stAppViewContainer"], [data-testid="stMarkdownContainer"], button, input, [data-baseweb="select"] {font-family:'Be Vietnam Pro',Arial,sans-serif;}
[data-testid="stAppViewContainer"] {background:#F4F7FB;color:#122B43;}
[data-testid="stSidebar"], [data-testid="stSidebarCollapsedControl"], [data-testid="collapsedControl"] {display:none;}
[data-testid="stHeader"] {background:transparent;}
[data-testid="stDeployButton"] {display:none;}
.block-container {padding-top:2.5rem;max-width:1500px;padding-bottom:4rem;}
h1,h2,h3 {font-family:'Be Vietnam Pro',Arial,sans-serif !important;letter-spacing:-.035em;}
[data-testid="stMarkdownContainer"] p, [data-testid="stWidgetLabel"] p, button p {font-size:16px;line-height:1.6;}
[data-testid="stCaptionContainer"] p {font-size:14px;line-height:1.6;color:#526579;}
[data-testid="stMetric"] {background:white;border:1px solid #DCE5ED;border-radius:18px;padding:20px;box-shadow:0 4px 16px #122B4308;}
[data-testid="stMetricValue"] {color:#087F78;font-size:2rem;font-weight:700;}
[data-testid="stMetricLabel"] p {font-size:15px;font-weight:500;}
[data-testid="stVerticalBlockBorderWrapper"], [data-testid="stPlotlyChart"] {border-radius:18px;background:white;}
[data-testid="stPlotlyChart"] {padding:12px;}
[data-testid="stRadio"] [role="radiogroup"] {gap:8px;flex-wrap:wrap;}
[data-testid="stRadio"] label {background:white;border:1px solid #DCE5ED;border-radius:12px;padding:10px 16px;}
[data-testid="stRadio"] label:has(input:checked) {background:#DDF3EF;border-color:#0D9488;}
[data-testid="stRadio"] label p {font-size:16px;font-weight:600;}
.stButton button {border-radius:10px;min-height:44px;font-weight:600;border-color:#B8DCD6;color:#087F78;background:white;}
.stButton button:hover {background:#DDF3EF;color:#075E58;border-color:#0D9488;}
.hero {background:linear-gradient(115deg,#102E46,#164B60);color:white;padding:36px 40px;border-radius:24px;margin:12px 0 22px;}
.hero h1 {color:white;font-size:clamp(28px,3vw,44px);line-height:1.2;margin:12px 0;}
.hero p {color:#D7E9F0;font-size:17px;margin:10px 0;max-width:780px;}
.eyebrow {color:#8CE2D3;font-size:13px;font-weight:700;letter-spacing:.12em;}
.brand {font-size:23px;font-weight:800;color:#102E46;margin:0 0 12px;}

.field-name {font-size:16px;font-weight:700;min-height:30px;color:#122B43;}
[data-baseweb="tab"] {font-size:17px;font-weight:600;}

.compare-wrap {overflow-x:auto;border:1px solid #DCE5ED;border-radius:16px;background:white;margin:12px 0 20px;}
.compare-table {width:100%;border-collapse:collapse;font-size:17px;min-width:440px;}
.compare-table th,.compare-table td {padding:20px 24px;border:0;border-bottom:1px solid #E4EBF1;text-align:left;}
.compare-table thead th {background:#102E46;color:white;font-weight:600;width:33%;}
.compare-table thead th:nth-child(2) {background:#087F78;}
.compare-table thead th:nth-child(3) {background:#315E91;}
.compare-table tbody th {font-weight:500;color:#334155;}
.compare-table tbody td {font-size:23px;font-weight:700;color:#087F78;}
.compare-table tbody td:last-child {color:#315E91;}
.compare-table tbody tr:nth-child(even) {background:#F4F7FB;}

[data-testid="stSelectbox"] [data-baseweb="select"] > div {border:1px solid #B8C9D5 !important;border-radius:12px !important;background:#FFFFFF;min-height:48px;}
[data-testid="stSelectbox"] [data-baseweb="select"] > div:hover {border-color:#0D9488 !important;}
[data-testid="stSelectbox"] [data-baseweb="select"]:focus-within > div {border-color:#0D9488 !important;box-shadow:0 0 0 2px #0D948822;}
[data-testid="stSelectbox"] [data-testid="stWidgetLabel"] p {font-weight:600;}
</style>""",unsafe_allow_html=True)
GROUPS = {"IT":"Công nghệ thông tin","ECO":"Kinh tế - Quản trị","ENG":"Kỹ thuật - Công nghệ","EDU":"Giáo dục","SOC":"Khoa học xã hội","AGR":"Nông nghiệp","ART":"Nghệ thuật","SCI":"Khoa học tự nhiên"}

@st.cache_data(ttl=300, show_spinner=False)
def query(sql, params=()):
    conn = trino.dbapi.connect(host=os.getenv("TRINO_HOST","localhost"), port=int(os.getenv("TRINO_PORT","8085")), user=os.getenv("TRINO_USER","career_explorer"), catalog="delta", schema="jobs")
    try:
        cur = conn.cursor()
        cur.execute(sql, list(params)) if params else cur.execute(sql)
        rows = cur.fetchall()
        return pd.DataFrame(rows, columns=[c[0] for c in cur.description])
    finally:
        conn.close()

BASE = """SELECT j.*, o.occupation_id, o.occupation_name, o.group_code,
 c.company_name
 FROM delta.jobs.fact_job_posting j
 JOIN delta.jobs.bridge_job_occupation b ON j.job_fact_key=b.job_fact_key AND j.job_id=b.job_id
 JOIN delta.jobs.dim_occupation o ON b.occupation_id=o.occupation_id
 LEFT JOIN delta.jobs.dim_company c ON j.company_key=c.company_key
 WHERE j.seen_in_silver=true AND b.occupation_status='PROPOSED'"""

def jobs_for(occ):
    return query(BASE+" AND o.occupation_id=?", (occ,))

def skills_for(occ):
    return query("""WITH selected AS ("""+BASE+""" AND o.occupation_id=?)
 SELECT s.canonical_name AS skill, s.skill_type, count(DISTINCT f.job_id) AS jobs
 FROM selected j JOIN delta.jobs.fact_job_skill f ON j.job_fact_key=f.job_fact_key
 JOIN delta.jobs.dim_skill s ON f.skill_key=s.skill_key
 WHERE s.is_current=true GROUP BY 1,2 ORDER BY jobs DESC, skill""", (occ,))

def metrics(df, skills):
    return [df.job_id.nunique(), df.company_id.replace("",None).nunique(), skills.loc[skills.skill_type=="HARD_SKILL","skill"].nunique(), skills.loc[skills.skill_type=="SOFT_SKILL","skill"].nunique()]

LABELS = ["Tin tuyển dụng", "Doanh nghiệp", "Kỹ năng chuyên môn", "Kỹ năng mềm"]

def comparison_table(a,b,va,vb):
    rows = ''.join(f'<tr><th>{escape(label)}</th><td>{int(x):,}</td><td>{int(y):,}</td></tr>' for label,x,y in zip(LABELS,va,vb))
    st.markdown(f'<div class="compare-wrap"><table class="compare-table"><thead><tr><th>Tiêu chí so sánh</th><th>{escape(a)}</th><th>{escape(b)}</th></tr></thead><tbody>{rows}</tbody></table></div>',unsafe_allow_html=True)

def polish(fig,height=330):
    return fig.update_layout(height=height,margin=dict(l=18,r=28,t=25,b=35),font=dict(size=16,color="#122B43",family="Be Vietnam Pro, Arial, sans-serif"),legend_title_text="",paper_bgcolor="rgba(0,0,0,0)",plot_bgcolor="rgba(0,0,0,0)")

def main():
    st.markdown('<div class="brand">Vietnam Career Explorer</div>',unsafe_allow_html=True)
    page = st.session_state.get("page", "Trang chủ")
    if page == "Trang chủ":
        st.markdown('<div class="hero"><div class="eyebrow">VIETNAM LABOR MARKET</div><h1>Hiểu thị trường. Định hướng tương lai.</h1><p>Khám phá nghề nghiệp và kỹ năng doanh nghiệp đang tìm kiếm qua dữ liệu tuyển dụng thực tế.</p></div>',unsafe_allow_html=True)
    else:
        st.markdown('<div class="hero"><div class="eyebrow">CAREER EXPLORER</div><h1>'+page+'</h1><p>Khám phá thông tin nghề nghiệp dựa trên dữ liệu tuyển dụng.</p></div>',unsafe_allow_html=True)
    nav, refresh = st.columns([5, 1], vertical_alignment="center")
    with nav:
        page = st.radio("Điều hướng", ["Trang chủ", "Tra cứu nghề nghiệp", "So sánh nghề nghiệp"], key="page", horizontal=True, label_visibility="collapsed")
    with refresh:
        if st.button("Làm mới dữ liệu", use_container_width=True):
            st.cache_data.clear()
            st.rerun()
    catalog=query("SELECT occupation_id,occupation_name,group_code FROM delta.jobs.dim_occupation ORDER BY occupation_name")
    available=query("SELECT DISTINCT occupation_id FROM ("+BASE+") t")
    catalog=catalog[catalog.occupation_id.isin(available.occupation_id)]
    total=query("SELECT count(DISTINCT job_id) AS n FROM delta.jobs.fact_job_posting WHERE seen_in_silver=true").iloc[0,0]
    mapped=query("SELECT count(DISTINCT job_id) AS n FROM ("+BASE+") t").iloc[0,0]
    if page=="Trang chủ":
        companies=query("SELECT count(DISTINCT company_id) AS n FROM delta.jobs.fact_job_posting WHERE seen_in_silver=true").iloc[0,0]
        skill_total=query("SELECT count(DISTINCT skill_id) AS n FROM delta.jobs.dim_skill WHERE is_current=true").iloc[0,0]
        for c,l,v in zip(st.columns(4),["Tin tuyển dụng thu thập","Nghề có dữ liệu","Doanh nghiệp","Kỹ năng hiện hành"],[total,len(catalog),companies,skill_total]):
            c.metric(l,f"{v:,}")
        st.subheader("Bạn quan tâm lĩnh vực nào?")
        st.caption("Chọn một lĩnh vực để khám phá các nghề nghiệp có dữ liệu.")
        summary=query("SELECT group_code,count(DISTINCT job_id) AS jobs,count(DISTINCT occupation_id) AS occupations FROM ("+BASE+") t GROUP BY 1")
        summary["Lĩnh vực"]=summary.group_code.map(GROUPS)
        def explore(g):
            st.session_state["ag"]=g
            st.session_state.pop("ao",None)
            st.session_state["page"]="Tra cứu nghề nghiệp"
        for i,g in enumerate(GROUPS):
            if i%4==0:
                cards=st.columns(4)
            r=summary[summary.group_code==g]
            with cards[i%4]:
                with st.container(border=True):
                    st.markdown(f'<div class="field-name">{GROUPS[g]}</div>',unsafe_allow_html=True)
                    st.metric("Tin tuyển dụng",f"{int(r.jobs.iloc[0]) if len(r) else 0:,}",help=f"{int(r.occupations.iloc[0]) if len(r) else 0} nghề có dữ liệu")
                    st.button("Khám phá",key="explore_"+g,on_click=explore,args=(g,),use_container_width=True)
        st.subheader("Bức tranh thị trường tuyển dụng")
        left,right=st.columns([1,1.5])
        with left:
            st.markdown("**Cơ cấu tin theo lĩnh vực**")
            if mapped and not summary.empty:
                fig=px.pie(summary,names="Lĩnh vực",values="jobs",hole=.64,color_discrete_sequence=["#0D9488","#2563EB","#E5AA50","#8055BE","#C35D83","#428345","#D56B42","#168AA3"])
                fig.update_traces(textinfo="percent",textposition="inside")
                fig.add_annotation(text=f"{mapped:,}<br>Tin phân loại",x=.5,y=.5,showarrow=False,font=dict(size=16))
                fig.update_layout(legend=dict(orientation="h",y=-.15,font=dict(size=13)))
                st.plotly_chart(polish(fig,480),use_container_width=True)
        with right:
            st.markdown("**Top 10 nghề có nhiều tin tuyển dụng**")
            top=query("SELECT occupation_name AS name,count(DISTINCT job_id) AS jobs FROM ("+BASE+") t GROUP BY 1 ORDER BY 2 DESC,1 LIMIT 10")
            if not top.empty:
                fig=px.bar(top,x="jobs",y="name",orientation="h",text="jobs",labels={"jobs":"Số tin","name":""},color_discrete_sequence=["#0D9488"])
                fig.update_yaxes(categoryorder="total ascending",automargin=True,tickfont=dict(size=13))
                fig.update_traces(textposition="auto")
                st.plotly_chart(polish(fig,480),use_container_width=True)
        return
    if catalog.empty: st.info("Chưa có nghề được phân loại."); return
    names=dict(zip(catalog.occupation_id,catalog.occupation_name))
    def choose(key):
        with st.container(border=True):
            group=st.selectbox("Lĩnh vực",list(GROUPS),format_func=GROUPS.get,key=key+"g")
            ids=catalog.loc[catalog.group_code==group,"occupation_id"].tolist()
            return st.selectbox("Nghề nghiệp",ids,format_func=names.get,key=key+"o") if ids else None
    if page=="Tra cứu nghề nghiệp":
        occ=choose("a")
        if not occ: st.info("Lĩnh vực chưa có dữ liệu."); return
        df=jobs_for(occ)
        st.header(names[occ])
        s=skills_for(occ)
        for c,l,v in zip(st.columns(4),LABELS,metrics(df,s)): c.metric(l,f"{v:,}")
        t2,t3=st.tabs(["Kỹ năng","Việc làm"])
        with t2:
            for typ,title in [("HARD_SKILL","Kỹ năng chuyên môn"),("SOFT_SKILL","Kỹ năng mềm")]:
                st.subheader(title)
                top=s[s.skill_type==typ].head(10).copy()
                if top.empty: st.info("Chưa có dữ liệu."); continue
                top["Tỷ lệ (%)"]=top.jobs/max(1,df.job_id.nunique())*100
                st.plotly_chart(polish(px.bar(top,x="Tỷ lệ (%)",y="skill",orientation="h",text="Tỷ lệ (%)",hover_data=["jobs"],color_discrete_sequence=["#0D9488"],labels={"skill":""}).update_layout(yaxis={"categoryorder":"total ascending"}).update_traces(texttemplate="%{x:.1f}%",textposition="auto",cliponaxis=False).update_xaxes(range=[0,110],tickvals=[0,20,40,60,80,100],ticksuffix="%"),420),use_container_width=True)
        with t3:
            st.dataframe(df.sort_values("posted_date",ascending=False)[["job_title","company_name","posted_date","source_url"]],column_config={"job_title":"Vị trí tuyển dụng","company_name":"Doanh nghiệp","posted_date":"Ngày đăng","source_url":st.column_config.LinkColumn("Tin gốc")},hide_index=True,use_container_width=True)
    else:
        c1,c2=st.columns(2)
        with c1: x=choose("x")
        with c2: y=choose("y")
        if not x or not y: return
        if x==y: st.info("Chọn hai nghề khác nhau để so sánh."); return
        d1,d2=jobs_for(x),jobs_for(y)
        sx,sy=skills_for(x),skills_for(y)
        st.subheader("Tổng quan so sánh")
        comparison_table(names[x],names[y],metrics(d1,sx),metrics(d2,sy))
        for typ,title in [("HARD_SKILL","Kỹ năng chuyên môn"),("SOFT_SKILL","Kỹ năng mềm")]:
            frames=[]
            for occ,d,label in [(x,d1,names[x]),(y,d2,names[y])]:
                s=(sx if occ==x else sy); s=s[s.skill_type==typ].copy(); s["Nghề"]=label; s["Tỷ lệ (%)"]=s.jobs/max(1,d.job_id.nunique())*100; frames.append(s)
            st.subheader(title)
            combined=pd.concat(frames)
            if combined.empty: st.info("Chưa có dữ liệu kỹ năng."); continue
            selected=combined.groupby("skill")["Tỷ lệ (%)"].max().nlargest(10).index
            combined=combined[combined.skill.isin(selected)]
            fig=px.bar(combined,x="Tỷ lệ (%)",y="skill",color="Nghề",barmode="group",orientation="h",text="Tỷ lệ (%)",color_discrete_sequence=["#0D9488","#4978A8"],labels={"skill":""})
            fig.update_traces(texttemplate="%{x:.1f}%",textposition="auto",cliponaxis=False)
            fig.update_xaxes(range=[0,110],tickvals=[0,20,40,60,80,100],ticksuffix="%"); fig.update_yaxes(type="category",categoryorder="total ascending")
            st.plotly_chart(polish(fig,460),use_container_width=True)

try:
    main()
except Exception as exc:
    st.error("Không thể tải dữ liệu. Kiểm tra Trino và schema Gold.")
    st.code(str(exc))
