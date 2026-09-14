from __future__ import annotations
import pandas as pd

FLOW_COLS=["foreign_net_shares","institution_net_shares","individual_net_shares","program_net_shares"]

def flow_regime(df: pd.DataFrame, window: int = 5) -> dict:
    x=df.tail(window).copy(); sums={}
    for c in FLOW_COLS:
        if c in x.columns:
            sums[c]=float(pd.to_numeric(x[c],errors="coerce").fillna(0).sum())
    f=sums.get("foreign_net_shares",0.0); i=sums.get("institution_net_shares",0.0); p=sums.get("individual_net_shares",0.0); prog=sums.get("program_net_shares",0.0)
    if p>0 and (f+i)<0: label="professional_to_individual"
    elif p<0 and (f+i)>0: label="individual_to_professional"
    elif prog>0 and (f+i)>=0: label="broad_absorption"
    else: label="mixed"
    return {"window":window,"label":label,"net_shares":sums}
