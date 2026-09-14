from __future__ import annotations
import numpy as np
import pandas as pd
from .cohorts import validate_daily


def _proximity_weight(cohort_price: pd.Series,current_price: float,scale: float=50000.0)->pd.Series:
    distance=(cohort_price-current_price).clip(lower=0); return np.exp(-distance/scale)


def effective_supply_map(df: pd.DataFrame,current_price: float,bin_width: float=10000.0,half_life_days: float=35.0)->pd.DataFrame:
    x=validate_daily(df); latest=x["date"].max(); age=(latest-x["date"]).dt.days.astype(float); age_w=np.power(0.5,age/half_life_days)
    future_vol=x["volume"][::-1].cumsum()[::-1]-x["volume"]; total_vol=max(float(x["volume"].sum()),1.0); turnover_w=np.exp(-1.6*future_vol/total_vol)
    typical=(x["high"]+x["low"]+x["close"])/3.0; prox_w=_proximity_weight(typical,current_price)
    flow_adj=np.ones(len(x))
    if "individual_net_shares" in x.columns:
        indiv=pd.to_numeric(x["individual_net_shares"],errors="coerce").fillna(0).to_numpy(); scale=max(np.nanpercentile(np.abs(indiv),90),1.0); flow_adj*=1.0+0.35*np.tanh(indiv/scale)
    if "foreign_net_shares" in x.columns and "institution_net_shares" in x.columns:
        pro=(pd.to_numeric(x["foreign_net_shares"],errors="coerce").fillna(0)+pd.to_numeric(x["institution_net_shares"],errors="coerce").fillna(0)).to_numpy(); scale=max(np.nanpercentile(np.abs(pro),90),1.0); flow_adj*=1.0-0.15*np.tanh(pro/scale)
    live=x["volume"].to_numpy()*age_w*turnover_w*prox_w.to_numpy()*flow_adj; mask=typical>current_price; z=pd.DataFrame({"price":typical[mask],"effective_supply":live[mask]})
    if z.empty: return pd.DataFrame(columns=["bin_low","bin_high","effective_supply","share"])
    lo=np.floor(current_price/bin_width)*bin_width; hi=np.ceil(z["price"].max()/bin_width)*bin_width+bin_width; bins=np.arange(lo,hi+bin_width,bin_width); cats=pd.cut(z["price"],bins=bins,right=False)
    g=z.groupby(cats,observed=True)["effective_supply"].sum().reset_index(); g["bin_low"]=g["price"].apply(lambda v:float(v.left)); g["bin_high"]=g["price"].apply(lambda v:float(v.right)); total=float(g["effective_supply"].sum()); g["share"]=g["effective_supply"]/total if total else 0.0
    return g[["bin_low","bin_high","effective_supply","share"]].sort_values("bin_low")
