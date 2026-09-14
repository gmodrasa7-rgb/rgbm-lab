from __future__ import annotations
from dataclasses import asdict
from .models import IntradaySnapshot
from .metrics import orderbook_imbalance, normalized_progress, pct_change, clip01, volume_price_efficiency
from .scenarios import scenario_update
from .state_machine import DynamicLevels, classify_level_state


def analyze_snapshot(s: IntradaySnapshot) -> dict:
    rebound_pct=pct_change(s.session_low,s.price); day_pct=pct_change(s.prev_close,s.price); position=normalized_progress(s.price,s.session_low,s.session_high); obi=orderbook_imbalance(s.bid_total,s.ask_total)
    execution_score=0.5 if s.execution_strength is None else clip01((s.execution_strength-60.0)/45.0); price_repair_score=clip01(rebound_pct/3.5)
    program_score=0.5
    if s.program_net_shares is not None: program_score=0.65 if s.program_net_shares>0 else 0.35 if s.program_net_shares<0 else 0.5
    book_score=0.5 if obi is None else clip01(0.5+obi)
    confirmation=0.38*price_repair_score+0.27*execution_score+0.20*program_score+0.15*book_score
    divergence=bool(s.execution_strength is not None and s.execution_strength>=84 and position<0.50)
    if confirmation>=0.70 and not divergence: state="breakout-test"
    elif confirmation>=0.56: state="absorption-repair"
    elif confirmation>=0.42: state="neutral-repair"
    else: state="failure-risk"
    vpe=None
    if s.recent_low is not None and s.breakout_volume: vpe=volume_price_efficiency(s.price-s.recent_low,s.breakout_volume)
    levels=DynamicLevels(panic_low=s.session_low,repair_pivot=370000,reclaim_test=374500,recovery_level=378000)
    return {"input":asdict(s),"day_change_pct":round(day_pct,3),"rebound_from_low_pct":round(rebound_pct,3),"session_position":round(position,4),"orderbook_imbalance":None if obi is None else round(obi,4),"confirmation_score":round(confirmation,4),"volume_price_efficiency":None if vpe is None else round(vpe,4),"execution_price_divergence_warning":divergence,"state":state,"dynamic_level_state":classify_level_state(s.price,levels),"scenario_probabilities":scenario_update(confirmation,s.price,s.execution_strength,s.program_net_shares,divergence)}
