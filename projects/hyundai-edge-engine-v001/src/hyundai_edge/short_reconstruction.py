from __future__ import annotations

from dataclasses import dataclass
from math import exp, isfinite
from typing import Mapping


@dataclass(frozen=True)
class TimedSignal:
    value_z: float
    age_days: float
    half_life_days: float


@dataclass(frozen=True)
class ShortStateResult:
    support_scores: dict[str, float]
    ranking: tuple[str, ...]
    state: str
    contradictions: tuple[str, ...]
    freshness_mass: float
    calibrated: bool = False


def _sigmoid(x: float) -> float:
    x = max(-60.0, min(60.0, x))
    return 1.0 / (1.0 + exp(-x))


def _fresh(signal: TimedSignal | None) -> float:
    if signal is None:
        return 0.0
    value = float(signal.value_z)
    age = float(signal.age_days)
    half_life = float(signal.half_life_days)
    if not all(isfinite(v) for v in (value, age, half_life)):
        raise ValueError("short signals must be finite")
    if age < 0 or half_life <= 0:
        raise ValueError("age_days must be >=0 and half_life_days >0")
    value = max(-10.0, min(10.0, value))
    return value * (0.5 ** (age / half_life))


def reconstruct_short_state(signals: Mapping[str, TimedSignal]) -> ShortStateResult:
    """Reconstruct short-inventory state from delayed/heterogeneous footprints.

    Scores are uncalibrated support scores. The routine distinguishes trading
    activity from outstanding inventory and discounts stale signals explicitly.
    """
    known = {
        "short_turnover_z",
        "borrow_balance_delta_z",
        "borrow_return_z",
        "reported_net_short_delta_z",
        "uptick_exempt_share_z",
        "ssf_oi_delta_z",
        "ssf_basis_z",
    }
    unknown = set(signals) - known
    if unknown:
        raise ValueError(f"unknown short signals: {sorted(unknown)}")

    x = {name: _fresh(signals.get(name)) for name in known}
    freshness_mass = sum(abs(v) for v in x.values()) / max(len(known), 1)

    # Turnover is intentionally weak and symmetric: heavy short trading can occur
    # during both fresh shorting and covering/rotation. Inventory deltas carry more weight.
    turnover = max(x["short_turnover_z"], 0.0)
    raw_build = (
        0.30 * turnover
        + 1.25 * x["borrow_balance_delta_z"]
        + 1.55 * x["reported_net_short_delta_z"]
        - 0.70 * max(x["borrow_return_z"], 0.0)
        - 0.35 * max(x["uptick_exempt_share_z"], 0.0)
        + 0.35 * max(x["ssf_oi_delta_z"], 0.0) * max(-x["ssf_basis_z"], 0.0)
    )
    raw_cover = (
        0.25 * turnover
        - 1.10 * x["borrow_balance_delta_z"]
        - 1.45 * x["reported_net_short_delta_z"]
        + 1.00 * max(x["borrow_return_z"], 0.0)
        + 0.15 * max(x["ssf_oi_delta_z"], 0.0)
    )
    raw_hedge = (
        1.10 * max(x["uptick_exempt_share_z"], 0.0)
        + 0.55 * abs(x["ssf_oi_delta_z"])
        + 0.35 * abs(x["ssf_basis_z"])
        - 0.45 * abs(x["reported_net_short_delta_z"])
    )

    scores = {
        "new_short_build": _sigmoid(raw_build),
        "short_cover": _sigmoid(raw_cover),
        "hedge_like_activity": _sigmoid(raw_hedge),
    }
    ranking = tuple(sorted(scores, key=scores.get, reverse=True))

    contradictions: list[str] = []
    if scores["new_short_build"] >= 0.62 and scores["short_cover"] >= 0.62:
        contradictions.append("build and cover both supported; aggregate flow may mix different actors or horizons")
    if turnover > 1.0 and abs(x["borrow_balance_delta_z"]) < 0.25 and abs(x["reported_net_short_delta_z"]) < 0.25:
        contradictions.append("high short turnover without inventory confirmation")
    if x["borrow_balance_delta_z"] > 0.75 and x["reported_net_short_delta_z"] < -0.75:
        contradictions.append("borrow balance rises while reported net short falls; inventory mapping is inconsistent or lagged")

    top, second = ranking[0], ranking[1]
    if freshness_mass < 0.08:
        state = "insufficient_fresh_evidence"
    elif scores[top] < 0.58 or scores[top] - scores[second] < 0.08:
        state = "ambiguous"
    else:
        state = top

    return ShortStateResult(
        support_scores=scores,
        ranking=ranking,
        state=state,
        contradictions=tuple(contradictions),
        freshness_mass=freshness_mass,
        calibrated=False,
    )
