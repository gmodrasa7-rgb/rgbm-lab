from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone
from math import exp
from typing import Iterable

CLUSTERS = (
    "fundamentals",
    "demand_production",
    "ai_robotics",
    "autonomy_software",
    "macro_policy",
    "flows_microstructure",
    "governance_capital_allocation",
    "competition_supply_chain",
    "positioning_expectations",
)

HORIZON_WEIGHTS: dict[int, dict[str, float]] = {
    1: {
        "fundamentals": 0.08,
        "demand_production": 0.08,
        "ai_robotics": 0.07,
        "autonomy_software": 0.05,
        "macro_policy": 0.18,
        "flows_microstructure": 0.30,
        "governance_capital_allocation": 0.05,
        "competition_supply_chain": 0.05,
        "positioning_expectations": 0.14,
    },
    5: {
        "fundamentals": 0.11,
        "demand_production": 0.12,
        "ai_robotics": 0.10,
        "autonomy_software": 0.06,
        "macro_policy": 0.15,
        "flows_microstructure": 0.20,
        "governance_capital_allocation": 0.06,
        "competition_supply_chain": 0.07,
        "positioning_expectations": 0.13,
    },
    21: {
        "fundamentals": 0.18,
        "demand_production": 0.16,
        "ai_robotics": 0.13,
        "autonomy_software": 0.09,
        "macro_policy": 0.12,
        "flows_microstructure": 0.10,
        "governance_capital_allocation": 0.08,
        "competition_supply_chain": 0.08,
        "positioning_expectations": 0.06,
    },
    63: {
        "fundamentals": 0.20,
        "demand_production": 0.14,
        "ai_robotics": 0.18,
        "autonomy_software": 0.13,
        "macro_policy": 0.08,
        "flows_microstructure": 0.05,
        "governance_capital_allocation": 0.10,
        "competition_supply_chain": 0.08,
        "positioning_expectations": 0.04,
    },
}

DEFAULT_HALF_LIFE_DAYS: dict[str, float] = {
    "fundamentals": 45.0,
    "demand_production": 21.0,
    "ai_robotics": 60.0,
    "autonomy_software": 60.0,
    "macro_policy": 7.0,
    "flows_microstructure": 2.0,
    "governance_capital_allocation": 90.0,
    "competition_supply_chain": 30.0,
    "positioning_expectations": 5.0,
}


@dataclass(frozen=True)
class Evidence:
    """One timestamped observation. Scores are normalized to [-1,1] or [0,1]."""

    evidence_id: str
    cluster: str
    signal: float
    confidence: float
    observed_at: datetime
    independence_key: str
    priced_in: float = 0.0
    surprise: float = 1.0
    source_quality: float = 1.0
    causal_distance: float = 0.0
    half_life_days: float | None = None
    note: str = ""

    def __post_init__(self) -> None:
        if self.cluster not in CLUSTERS:
            raise ValueError(f"unknown cluster: {self.cluster}")
        if not -1.0 <= self.signal <= 1.0:
            raise ValueError("signal must be in [-1,1]")
        for name in (
            "confidence",
            "priced_in",
            "surprise",
            "source_quality",
            "causal_distance",
        ):
            value = getattr(self, name)
            if not 0.0 <= value <= 1.0:
                raise ValueError(f"{name} must be in [0,1]")
        if self.observed_at.tzinfo is None:
            raise ValueError("observed_at must be timezone-aware")


@dataclass
class ClusterState:
    score: float = 0.0
    confidence: float = 0.0
    evidence_count: int = 0
    independent_count: int = 0


@dataclass
class StateResult:
    horizon_days: int
    aggregate_score: float
    confidence: float
    clusters: dict[str, ClusterState] = field(default_factory=dict)
    unresolved_clusters: list[str] = field(default_factory=list)


def _nearest_horizon(horizon_days: int) -> int:
    if horizon_days <= 0:
        raise ValueError("horizon_days must be positive")
    return min(HORIZON_WEIGHTS, key=lambda x: abs(x - horizon_days))


def _age_days(observed_at: datetime, as_of: datetime) -> float:
    if as_of.tzinfo is None:
        raise ValueError("as_of must be timezone-aware")
    return max(0.0, (as_of - observed_at).total_seconds() / 86400.0)


def evidence_strength(e: Evidence, as_of: datetime) -> float:
    """Effective signed evidence after freshness, surprise, priced-in and causal penalties."""
    half_life = e.half_life_days or DEFAULT_HALF_LIFE_DAYS[e.cluster]
    freshness = exp(-0.6931471805599453 * _age_days(e.observed_at, as_of) / half_life)
    return (
        e.signal
        * e.confidence
        * e.source_quality
        * e.surprise
        * (1.0 - e.priced_in)
        * (1.0 - 0.50 * e.causal_distance)
        * freshness
    )


def build_state(
    evidence: Iterable[Evidence],
    horizon_days: int,
    as_of: datetime | None = None,
    independence_cap: float = 1.25,
) -> StateResult:
    """Compress observations into factor states without double-counting one source lineage."""
    if independence_cap <= 0:
        raise ValueError("independence_cap must be positive")
    as_of = as_of or datetime.now(timezone.utc)
    selected_horizon = _nearest_horizon(horizon_days)
    weights = HORIZON_WEIGHTS[selected_horizon]

    grouped: dict[str, dict[str, list[Evidence]]] = {cluster: {} for cluster in CLUSTERS}
    total_count: dict[str, int] = {cluster: 0 for cluster in CLUSTERS}

    for item in evidence:
        total_count[item.cluster] += 1
        grouped[item.cluster].setdefault(item.independence_key, []).append(item)

    states: dict[str, ClusterState] = {}
    weighted_numerator = 0.0
    confidence_mass = 0.0

    for cluster in CLUSTERS:
        independent_scores: list[float] = []
        independent_conf: list[float] = []
        for items in grouped[cluster].values():
            strengths = [(evidence_strength(item, as_of), item) for item in items]
            strength, chosen = max(strengths, key=lambda x: abs(x[0]))
            independent_scores.append(strength)
            independent_conf.append(
                chosen.confidence * chosen.source_quality * (1.0 - chosen.priced_in)
            )

        if independent_scores:
            # Cap same-cluster evidence so dozens of correlated observations cannot dominate.
            signed_sum = sum(independent_scores)
            denom = min(float(len(independent_scores)), independence_cap)
            raw = signed_sum / max(denom, 1.0)
            score = max(-1.0, min(1.0, raw))
            conf = min(1.0, sum(independent_conf) / len(independent_conf))
        else:
            score = 0.0
            conf = 0.0

        state = ClusterState(
            score=score,
            confidence=conf,
            evidence_count=total_count[cluster],
            independent_count=len(independent_scores),
        )
        states[cluster] = state
        weight = weights[cluster]
        weighted_numerator += weight * score
        confidence_mass += weight * conf

    unresolved = [c for c, s in states.items() if s.independent_count == 0]
    return StateResult(
        horizon_days=horizon_days,
        aggregate_score=max(-1.0, min(1.0, weighted_numerator)),
        confidence=max(0.0, min(1.0, confidence_mass)),
        clusters=states,
        unresolved_clusters=unresolved,
    )


def bayes_update(prior: float, likelihood_ratio: float) -> float:
    """Update a binary hypothesis using odds; input quality limits output precision."""
    if not 0.0 < prior < 1.0:
        raise ValueError("prior must be in (0,1)")
    if likelihood_ratio <= 0:
        raise ValueError("likelihood_ratio must be > 0")
    odds = prior / (1.0 - prior)
    posterior_odds = odds * likelihood_ratio
    return posterior_odds / (1.0 + posterior_odds)


def brier_score(probabilities: Iterable[float], outcomes: Iterable[int]) -> float:
    probs = list(probabilities)
    obs = list(outcomes)
    if len(probs) != len(obs) or not probs:
        raise ValueError("probabilities and outcomes must be same nonzero length")
    if any(not 0.0 <= p <= 1.0 for p in probs):
        raise ValueError("probabilities must be in [0,1]")
    if any(o not in (0, 1) for o in obs):
        raise ValueError("outcomes must be 0/1")
    return sum((p - o) ** 2 for p, o in zip(probs, obs)) / len(probs)


def horizon_weight(cluster: str, horizon_days: int) -> float:
    if cluster not in CLUSTERS:
        raise ValueError(f"unknown cluster: {cluster}")
    return HORIZON_WEIGHTS[_nearest_horizon(horizon_days)][cluster]
