from __future__ import annotations
import pandas as pd
from .cohorts import effective_overhang, investor_transfer_summary, short_cover_potential, volume_profile
from .flow import flow_regime
from .supply import effective_supply_map


def analyze_daily(df: pd.DataFrame,current_price: float|None=None)->dict:
    current_price=float(df.iloc[-1]["close"] if current_price is None else current_price)
    vp=volume_profile(df); oh=effective_overhang(df,current_price=current_price); supply=effective_supply_map(df,current_price=current_price)
    return {"current_price":current_price,"investor_transfer_summary":investor_transfer_summary(df),"latest_5d_flow_regime":flow_regime(df,5),"latest_20d_flow_regime":flow_regime(df,min(20,len(df))),"short_cover_potential":short_cover_potential(df),"largest_volume_profile_bins":vp.sort_values("share",ascending=False).head(8).to_dict("records"),"largest_effective_overhang_bins":oh.sort_values("share",ascending=False).head(8).to_dict("records") if not oh.empty else [],"largest_effective_supply_bins":supply.sort_values("share",ascending=False).head(8).to_dict("records") if not supply.empty else []}
