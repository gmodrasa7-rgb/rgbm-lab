from __future__ import annotations

from dataclasses import dataclass, field
from math import exp, isfinite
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

FEATURE_NAMES = (
    "program_sell_accel", "price_down_efficiency", "absorption",
    "short_ratio_z", "borrow_balance_delta_z", "uptick_exempt_share_z",
    "institution_sell_z", "foreign_sell_z", "sector_relative_weakness_z",
    "forced_flow_known", "forced_flow_completion", "news_event_alignment",
    "wall_cancel_before_touch", "failed_breakout", "short_balance_delta_z",
)


@dataclass
class EvidenceVector:
    values: dict[str, float] = field(default_factory=dict)
    notes: list[str] = field(default_factory=list)


@dataclass(frozen=True)
class InferenceResult:
    scores: dict[str, float]
    ranking: tuple[str, ...]
    contradictions: tuple[str, ...]
    evidence_mass: float
    status: str
    calibrated: bool = False


def _sigmoid(x: float) -> float:
    x = max(-60.0, min(60.0, x))
    return 1.0 / (1.0 + exp(-x))


def infer(v: Mapping[str, float], *, support_threshold: float = 0.55) -> InferenceResult:
    """Rule-based hidden-state inference for v0.01-r2.

    Scores are explicitly **uncalibrated support scores**. Neutral/missing evidence
    cannot create an arbitrary winner. Extreme features are clipped and non-finite
    inputs are rejected rather than silently poisoning the ranking.
    """
    if not 0.5 < support_threshold < 1.0:
        raise ValueError("support_threshold must be in (0.5, 1.0)")

    x: dict[str, float] = {}
    for k in FEATURE_NAMES:
        value = float(v.get(k, 0.0))
        if not isfinite(value):
            raise ValueError(f"feature {k} must be finite")
        x[k] = max(-20.0, min(20.0, value))

    observed = [abs(x[k]) for k in FEATURE_NAMES if k in v]
    evidence_mass = sum(min(a, 3.0) for a in observed) / max(len(FEATURE_NAMES), 1)

    known = max(0.0, min(x["forced_flow_known"], 1.0))
    completion = max(0.0, min(x["forced_flow_completion"], 1.0))
    active_forced = known * (1.0 - completion)

    raw = {
        "forced_flow": 3.0*active_forced + 0.8*x["institution_sell_z"]*known - 1.5*completion*known,
        "new_short_build": 1.4*x["short_ratio_z"] + 1.8*x["borrow_balance_delta_z"] + 1.5*x["short_balance_delta_z"] - 0.7*x["uptick_exempt_share_z"],
        "short_cover": -1.2*x["short_balance_delta_z"] - 1.2*x["borrow_balance_delta_z"] + 0.3*x["short_ratio_z"],
        "absorption": 2.2*x["absorption"] - 1.0*x["price_down_efficiency"],
        "liquidity_withdrawal": 1.8*x["price_down_efficiency"] - 0.8*x["program_sell_accel"] + 0.9*x["wall_cancel_before_touch"],
        "long_liquidation": 1.3*x["failed_breakout"] + 0.8*x["price_down_efficiency"] - 0.5*x["short_ratio_z"],
        "sector_risk_off": 1.4*x["sector_relative_weakness_z"] + 0.8*x["foreign_sell_z"],
        "news_causal": 2.0*x["news_event_alignment"] - 0.8*known,
    }
    scores = {k: _sigmoid(z) for k, z in raw.items()}
    ranking = tuple(sorted((k for k, score in scores.items() if score >= support_threshold), key=scores.get, reverse=True))

    contradictions: list[str] = []
    if scores["new_short_build"] > 0.65 and x["borrow_balance_delta_z"] < 0:
        contradictions.append("new_short_build high despite falling borrow balance")
    if scores["new_short_build"] >= support_threshold and scores["short_cover"] >= support_threshold:
        contradictions.append("simultaneous short-build and short-cover signals; aggregate inventory is ambiguous")
    if scores["news_causal"] > 0.65 and x["news_event_alignment"] <= 0:
        contradictions.append("news_causal high without immediate event alignment")
    if scores["forced_flow"] > 0.65 and known <= 0:
        contradictions.append("forced_flow high without an identified mechanical source")

    status = "insufficient_evidence" if not observed or evidence_mass < 0.05 else "ok"
    return InferenceResult(
        scores=scores,
        ranking=ranking,
        contradictions=tuple(contradictions),
        evidence_mass=evidence_mass,
        status=status,
        calibrated=False,
    )
