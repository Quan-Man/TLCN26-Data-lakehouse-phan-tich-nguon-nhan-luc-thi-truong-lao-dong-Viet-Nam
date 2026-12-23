"""Dự báo thay đổi việc làm theo ngành trên dữ liệu Gold đến 2027."""
from pathlib import Path
import joblib
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.linear_model import Ridge
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

ROOT = Path(__file__).resolve().parent

UNITS = {"employment_by_industry":"Nghìn người", "employment_share_by_industry":"%",
         "productivity":"Triệu đồng/lao động", "investment":"Tỷ đồng"}
X = list(UNITS) + ["change","prior_change","growth"]
BASE = X[:1] + X[-3:]
Y = "employment_by_industry"
IDX = ["industry_id","year"]
METHODS = ["unchanged","last_change","ridge","rf_history","rf_full","rf_rate"]


def save(frame,name,output):
    frame.to_csv(output / (name+".csv"),index=False,encoding="utf-8-sig",float_format="%.8f")


def prepare(path,output):
    e = pd.read_csv(path)
    names = pd.read_csv(ROOT/"configs/industries.csv")
    occupations = {"employment_by_industry":"ALL", "employment_share_by_industry":"ALL",
                   "productivity":"NOT_APPLICABLE", "investment":"NOT_APPLICABLE"}
    e = e[e.occupation_id.eq(e.indicator_code.map(occupations)) & e.indicator_code.isin(UNITS) & e.location_id.eq("COUNTRY_VN") &
          e.value_status.eq("ACTUAL") & e.year.between(2015,2026)].copy()
    if e.duplicated(IDX+["indicator_code"]).any() or not e.unit.eq(e.indicator_code.map(UNITS)).all():
        raise ValueError("Trùng khóa hoặc sai đơn vị tính")
    w = e.pivot(index=IDX,columns="indicator_code",values="value")[list(UNITS)].reset_index()
    w[list(UNITS)] = w[list(UNITS)].apply(pd.to_numeric,errors="coerce").replace([np.inf,-np.inf],np.nan)
    for col in UNITS:
        w.loc[w[col]<0,col]=np.nan
    w.loc[w[Y]==0,Y]=np.nan
    w.loc[w[X[1]]>100,X[1]]=np.nan
    coverage = w[w.year<=2025].groupby("industry_id")[list(UNITS)].count().reset_index().merge(
        names,on="industry_id",how="left",validate="1:1")
    coverage["included"] = coverage[list(UNITS)].eq(11).all(axis=1)
    current=w[w.year==2026].set_index("industry_id")
    for col in UNITS:
        coverage["ok_2026_"+col]=coverage.industry_id.map(current[col]).notna()
    coverage["complete_2026"]=coverage.filter(regex="^ok_2026_").all(axis=1)
    eligible=coverage.loc[coverage.included]
    if eligible.empty:
        raise ValueError("Cần lịch sử 2015–2025 trong cùng tệp.")
    origin=2026 if eligible.complete_2026.all() else 2025
    print(f"Dữ liệu 2026 đủ {eligible.complete_2026.sum()}/{len(eligible)} ngành. Năm gốc {origin}.")
    save(coverage,"coverage",output)
    w=w[w.year<=origin]
    d = w[w.industry_id.isin(coverage.loc[coverage.included,"industry_id"])].copy()
    d = d.sort_values(IDX).merge(names,on="industry_id",how="left",validate="m:1")
    # A newly eligible sector may predate the local label dictionary. Keep its stable ID.
    d["industry"] = d.industry.fillna(d.industry_id)
    if d.empty or (d[Y]<=0).any() or not np.isfinite(d[list(UNITS)]).all().all():
        raise ValueError("Kiểm tra tên ngành và dữ liệu chỉ tiêu")
    g = d.groupby("industry_id")[Y]
    d["change"] = g.diff()
    d["prior_change"] = d.groupby("industry_id").change.shift()
    d["growth"] = g.pct_change(fill_method=None)
    return d,origin


def predict(train,test):
    if train.target_year.max()>test.year.min():
        raise ValueError("Phát hiện rò rỉ dữ liệu tương lai")
    result = test[["industry_id","industry","year","target_year",Y]].copy()
    result["actual"] = test[Y]+test.target
    result["unchanged"] = test[Y]
    result["last_change"] = (test[Y]+(test.target_year-test.year)*test.change).clip(lower=0)
    fitted = {}
    for key in METHODS[2:]:
        cols = BASE if key=="rf_history" else X
        m = (make_pipeline(StandardScaler(),Ridge(alpha=10)) if key=="ridge" else
             RandomForestRegressor(n_estimators=200,min_samples_leaf=3,random_state=42,n_jobs=1))
        # rf_rate learns the cumulative percentage change for this horizon.
        response = train.target/train[Y] if key=="rf_rate" else train.target
        m.fit(train[cols],response)
        change = m.predict(test[cols])
        if key=="rf_rate":
            change = change*test[Y]
        result[key] = (test[Y]+change).clip(lower=0)
        fitted[key] = m
    return result,fitted


def evaluate(df,phase):
    rows=[]
    for key in METHODS:
        obs = df.actual-df[Y]
        pred = df[key]-df[Y]
        rows.append(dict(phase=phase,method=key,n=len(df),
                         mae_thousands=mean_absolute_error(obs,pred),
                         rmse_thousands=np.sqrt(mean_squared_error(obs,pred)),
                         r2_change=r2_score(obs,pred),
                         actual_up_pct=100*(obs>0).mean(),predicted_up_pct=100*(pred>0).mean(),
                         direction_pct=100*(np.sign(obs)==np.sign(pred)).mean()))
    return pd.DataFrame(rows)


def run_horizon(data,origin,h):
    d=data.copy()
    d["target_year"]=d.year+h
    d["target"]=d.groupby("industry_id")[Y].shift(-h)-d[Y]
    df=d.dropna(subset=X)
    labeled=df.dropna(subset=["target"])
    def fold(y):
        tr=labeled[labeled.target_year<=y-h]
        return predict(tr,labeled[labeled.target_year==y])[0]
    # At the test origin, the latest observable validation target is origin-h.
    end_valid=origin-h
    folds={y:fold(y) for y in range(end_valid-1,origin+1)}
    valid=pd.concat([folds[end_valid-1],folds[end_valid]])
    scores=evaluate(valid,f"validation_{end_valid-1}_{end_valid}")
    selected=scores.loc[scores.mae_thousands.idxmin(),"method"]
    test=folds[origin]
    back=pd.concat(folds.values())
    back["role"]=np.where(back.target_year==origin,"test",
                          np.where(back.target_year<=end_valid,"validation","diagnostic_only"))
    recent=back[back.target_year>=origin-2]
    metrics=pd.concat([scores,evaluate(test,f"test_{origin}"),
                       evaluate(recent,f"rolling_{origin-2}_{origin}")])
    metrics["selected_on_validation"]=metrics.method.eq(selected)
    metrics["selection_cutoff"]=end_valid
    back["selected_prediction"]=back[selected]
    f,models=predict(labeled,df[df.year==origin])
    f=f.drop(columns="actual")
    f["model"]=selected
    f["forecast_thousands"]=f[selected]
    f["change_thousands"]=f[selected]-f[Y]
    f["growth_pct"]=100*f.change_thousands/f[Y]
    f["rf_rate_growth_pct"]=100*(f.rf_rate/f[Y]-1)
    f["rf_change_thousands"]=f.rf_full-f[Y]
    f["rf_growth_pct"]=100*f.rf_change_thousands/f[Y]
    f["rf_cagr_pct"]=100*((f.rf_full/f[Y])**(1/h)-1)
    f["last_change_growth_pct"]=100*(f.last_change-f[Y])/f[Y]
    f["direction_agreement"]=np.sign(f.rf_change_thousands)==np.sign(f.last_change_growth_pct)
    tables={"features":d,"backtest":back,"ml_forecast_metrics":metrics,
            "ml_employment_forecast":f.sort_values("rf_change_thousands",ascending=False)}
    for table in tables.values():
        table["horizon_years"]=h
    print(f"{origin} -> {origin+h} | {len(labeled)} mẫu | {selected}")
    return tables,dict(models=models,selected=selected,features=X,history_features=BASE,
                       target="change_thousands",relative_target_models=["rf_rate"],selection_cutoff=end_valid,train_through=origin,horizon=h)


def run(path, output):
    output.mkdir(exist_ok=True,parents=True)
    data,origin=prepare(path,output)
    frames,models={},{}
    for year in range(origin+1,2028):
        tables,models[year]=run_horizon(data,origin,year-origin)
        for name,table in tables.items():
            frames.setdefault(name,[]).append(table)
    for name,parts in frames.items():
        save(pd.concat(parts,ignore_index=True),name,output)
    joblib.dump(models,output/"models.joblib",compress=3)
