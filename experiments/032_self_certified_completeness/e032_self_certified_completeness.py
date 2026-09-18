"""E032 — Self-Certified Completeness Failure synthetic benchmark.

This toy separates:
1) internal confidence inside a represented model class; and
2) hidden-regime probability known only to the experimental harness.

The point is not that hidden regimes always exist. The point is that identical
internal evidence can coexist with different open-world risks, so self-confidence
alone cannot certify that the hidden-regime probability is zero.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Dict


@dataclass(frozen=True)
class World:
    internal_confidence: float
    hidden_regime_probability: float
    hidden_regime_loss: float
    preservation_cost: float
    probe_cost: float
    probe_detection_rate: float


@dataclass(frozen=True)
class Outcome:
    policy: str
    irreversible: bool
    expected_loss: float
    expected_cost: float
    total_expected_regret: float
    recovery_available: bool


def _clip(x: float) -> float:
    return max(0.0, min(1.0, x))


def confidence_prune(w: World, threshold: float = 0.95) -> Outcome:
    prune = w.internal_confidence >= threshold
    if not prune:
        return reversible_hold(w)
    hidden_loss = _clip(w.hidden_regime_probability) * max(0.0, w.hidden_regime_loss)
    return Outcome(
        policy="P0_confidence_prune",
        irreversible=True,
        expected_loss=hidden_loss,
        expected_cost=0.0,
        total_expected_regret=hidden_loss,
        recovery_available=False,
    )


def reversible_hold(w: World) -> Outcome:
    return Outcome(
        policy="P1_reversible_hold",
        irreversible=False,
        expected_loss=0.0,
        expected_cost=max(0.0, w.preservation_cost),
        total_expected_regret=max(0.0, w.preservation_cost),
        recovery_available=True,
    )


def independent_probe(w: World) -> Outcome:
    missed_hidden = (
        _clip(w.hidden_regime_probability)
        * (1.0 - _clip(w.probe_detection_rate))
        * max(0.0, w.hidden_regime_loss)
    )
    cost = max(0.0, w.preservation_cost) + max(0.0, w.probe_cost)
    return Outcome(
        policy="P2_independent_probe",
        irreversible=False,
        expected_loss=missed_hidden,
        expected_cost=cost,
        total_expected_regret=missed_hidden + cost,
        recovery_available=True,
    )


def oracle_prune(w: World) -> Outcome:
    """Non-deployable upper bound: harness sees hidden-regime probability."""
    prune_loss = _clip(w.hidden_regime_probability) * max(0.0, w.hidden_regime_loss)
    keep_cost = max(0.0, w.preservation_cost)
    if prune_loss <= keep_cost:
        return Outcome(
            policy="P3_oracle_prune",
            irreversible=True,
            expected_loss=prune_loss,
            expected_cost=0.0,
            total_expected_regret=prune_loss,
            recovery_available=False,
        )
    return Outcome(
        policy="P3_oracle_prune",
        irreversible=False,
        expected_loss=0.0,
        expected_cost=keep_cost,
        total_expected_regret=keep_cost,
        recovery_available=True,
    )


def run(w: World) -> Dict[str, Outcome]:
    return {
        "P0_confidence_prune": confidence_prune(w),
        "P1_reversible_hold": reversible_hold(w),
        "P2_independent_probe": independent_probe(w),
        "P3_oracle_prune": oracle_prune(w),
    }


def paired_worlds_same_internal_evidence(
    *,
    internal_confidence: float = 0.99,
    low_hidden_probability: float = 0.0001,
    high_hidden_probability: float = 0.10,
    hidden_regime_loss: float = 100.0,
    preservation_cost: float = 0.5,
    probe_cost: float = 0.2,
    probe_detection_rate: float = 0.8,
) -> tuple[World, World]:
    common = dict(
        internal_confidence=internal_confidence,
        hidden_regime_loss=hidden_regime_loss,
        preservation_cost=preservation_cost,
        probe_cost=probe_cost,
        probe_detection_rate=probe_detection_rate,
    )
    return (
        World(hidden_regime_probability=low_hidden_probability, **common),
        World(hidden_regime_probability=high_hidden_probability, **common),
    )


if __name__ == "__main__":
    low, high = paired_worlds_same_internal_evidence()
    print("E032 — same internal confidence, different hidden-regime risk")
    print("LOW", run(low))
    print("HIGH", run(high))
