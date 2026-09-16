from __future__ import annotations

from dataclasses import dataclass, field
from math import exp
from typing import Mapping


HYPOTHESES = {
    "forced_flow": "Mechanical/mandated supply such as ETF rebalance or index flow",
    "new_short_build": "New directional short inventory is being built",
    "short_cover": "Existing short inventory is being reduced",
    "absorption": "Passive/hidden demand absorbs aggressive supply",
    "liquidity_withdrawal": "Bid liquidity retreats, amplifying small sell flow",
    "long_liquidation": "Existing longs reduce exposure after failed continuation",
    "sector_risk_off": "Automotive/group basket is being reduced",
    "news_causal": "A new information event is the primary immediate catalyst",
}


@dataclass
class EvidenceVector:
    values: dict[str, float] = field(default_factory=dict)
    notes: list[str] = field(default_factory=list)


@dataclass(frozen=True)
class InferenceResult:
    scores: dict[str, float]
    ranking: tuple[str, ...]
    contradictions: tuple[str, ...]


def _sigmoid(x: float) -> float:
    return 1.0 / (1.0 + exp(-x))


def infer(v: Mapping[str, float]) -> InferenceResult:
    """Rule-based hidden-state inference for v0.01.

    Inputs are normalized features. Scores rank hypotheses, never actor identity.
    """
    x = {k: float(v.get(k, 0.0)) for k in (
        "program_sell_accel", "price_down_efficiency", "absorption",
        "short_ratio_z", "borrow_balance_delta_z", "uptick_exempt_share_z",
        "institution_sell_z", "foreign_sell_z", "sector_relative_weakness_z",
        "forced_flow_known", "forced_flow_completion", "news_event_alignment",
        "wall_cancel_before_touch", "failed_breakout", "short_balance_delta_z",
    )}

    raw = {
        "forced_flow": 2.4*x["forced_flow_known"] + 1.2*x["institution_sell_z"] - 1.4*x["forced_flow_completion"],
        "new_short_build": 1.4*x["short_ratio_z"] + 1.8*x["borrow_balance_delta_z"] + 0.8*x["short_balance_delta_z"] - 0.7*x["uptick_exempt_share_z"],
        "short_cover": -1.2*x["short_balance_delta_z"] - 1.0*x["borrow_balance_delta_z"] + 0.6*x["short_ratio_z"],
        "absorption": 2.2*x["absorption"] - 1.0*x["price_down_efficiency"],
        "liquidity_withdrawal": 1.8*x["price_down_efficiency"] - 0.8*x["program_sell_accel"] + 0.9*x["wall_cancel_before_touch"],
        "long_liquidation": 1.3*x["failed_breakout"] + 0.8*x["price_down_efficiency"] - 0.5*x["short_ratio_z"],
        "sector_risk_off": 1.4*x["sector_relative_weakness_z"] + 0.8*x["foreign_sell_z"],
        "news_causal": 2.0*x["news_event_alignment"] - 0.8*x["forced_flow_known"],
    }
    scores = {k: _sigmoid(z) for k, z in raw.items()}
    ranking = tuple(sorted(scores, key=scores.get, reverse=True))

    contradictions: list[str] = []
    if scores["new_short_build"] > 0.65 and x["borrow_balance_delta_z"] < 0:
        contradictions.append("new_short_build high despite falling borrow balance")
    if scores["news_causal"] > 0.65 and x["news_event_alignment"] <= 0:
        contradictions.append("news_causal high without immediate event alignment")
    if scores["forced_flow"] > 0.65 and x["forced_flow_known"] <= 0:
        contradictions.append("forced_flow high without an identified mechanical source")

    return InferenceResult(scores=scores, ranking=ranking, contradictions=tuple(contradictions))
