from __future__ import annotations
import numpy as np
import pandas as pd

REQUIRED=["date","open","high","low","close","volume"]

def validate_daily(df: pd.DataFrame) -> pd.DataFrame:
    missing=[c for c in REQUIRED if c not in df.columns]
    if missing: raise ValueError(f"missing required columns: {missing}")
    out=df.copy(); out["date"]=pd.to_datetime(out["date"]); return out.sort_values("date").reset_index(drop=True)

def _price_bins(df: pd.DataFrame,width: float)->np.ndarray:
    lo=np.floor(df["low"].min()/width)*width; hi=np.ceil(df["high"].max()/width)*width
    return np.arange(lo,hi+width,width)

def volume_profile(df: pd.DataFrame,bin_width: float=5000.0)->pd.DataFrame:
    df=validate_daily(df); bins=_price_bins(df,bin_width); acc=np.zeros(len(bins)-1)
    for _,r in df.iterrows():
        low,high,vol=float(r.low),float(r.high),float(r.volume)
        if high<=low:
            idx=np.clip(np.searchsorted(bins,r.close)-1,0,len(acc)-1); acc[idx]+=vol; continue
        overlaps=np.maximum(0,np.minimum(bins[1:],high)-np.maximum(bins[:-1],low))
        if overlaps.sum()>0: acc+=vol*overlaps/overlaps.sum()
    prof=pd.DataFrame({"bin_low":bins[:-1],"bin_high":bins[1:],"estimated_volume":acc}); prof["share"]=prof["estimated_volume"]/prof["estimated_volume"].sum(); return prof

def investor_transfer_summary(df: pd.DataFrame)->dict:
    df=validate_daily(df); result={}
    for c in ["foreign_net_shares","institution_net_shares","individual_net_shares","program_net_shares"]:
        if c in df.columns: result[c]=float(pd.to_numeric(df[c],errors="coerce").fillna(0).sum())
    return result

def cohort_survival_weights(df: pd.DataFrame,half_life_days: float=25.0)->pd.DataFrame:
    df=validate_daily(df); total_vol=df["volume"].sum()
    if total_vol<=0: raise ValueError("volume must be positive")
    latest=df["date"].max(); cum_future=df["volume"][::-1].cumsum()[::-1]-df["volume"]
    turnover_discount=np.exp(-2.0*cum_future/total_vol); age_days=(latest-df["date"]).dt.days.astype(float); age_discount=np.power(0.5,age_days/half_life_days)
    typical=(df["high"]+df["low"]+df["close"])/3.0
    out=pd.DataFrame({"date":df["date"],"cohort_price":typical,"volume":df["volume"],"survival_weight":age_discount*turnover_discount}); out["effective_live_volume"]=out["volume"]*out["survival_weight"]; return out

def effective_overhang(df: pd.DataFrame,current_price: float,bin_width: float=10000.0)->pd.DataFrame:
    c=cohort_survival_weights(df); c=c[c["cohort_price"]>current_price].copy()
    if c.empty: return pd.DataFrame(columns=["bin_low","bin_high","effective_live_volume","share"])
    lo=np.floor(current_price/bin_width)*bin_width; hi=np.ceil(c["cohort_price"].max()/bin_width)*bin_width+bin_width; bins=np.arange(lo,hi+bin_width,bin_width)
    labels=pd.cut(c["cohort_price"],bins=bins,right=False); g=c.groupby(labels,observed=True)["effective_live_volume"].sum().reset_index(); g["bin_low"]=g["cohort_price"].apply(lambda x:float(x.left)); g["bin_high"]=g["cohort_price"].apply(lambda x:float(x.right)); g=g.drop(columns=["cohort_price"]); total=g["effective_live_volume"].sum(); g["share"]=g["effective_live_volume"]/total if total else 0; return g[["bin_low","bin_high","effective_live_volume","share"]]

def short_cover_potential(df: pd.DataFrame)->dict:
    df=validate_daily(df)
    if "short_balance_shares" not in df.columns: return {"available":False}
    s=pd.to_numeric(df["short_balance_shares"],errors="coerce").dropna()
    if len(s)<2: return {"available":False}
    latest=float(s.iloc[-1]); first=float(s.iloc[0]); avg_vol=float(df["volume"].tail(20).mean())
    return {"available":True,"latest_short_balance_shares":latest,"change_shares":latest-first,"short_balance_to_20d_avg_volume":latest/avg_vol if avg_vol else None}
