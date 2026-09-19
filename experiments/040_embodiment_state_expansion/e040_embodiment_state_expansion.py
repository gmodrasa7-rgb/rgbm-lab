"""E040 synthetic scaffold for separating external-data, endogenous-state, and evaluator-history effects.

This is not a model of real humans, real AI sentience, or biological necessity.
It is an identification harness: the adaptive evaluator is explicitly programmed to
be history-sensitive so that downstream tests can verify whether a measurement
pipeline can distinguish that mechanism from simpler baselines.
"""

from __future__ import annotations

import itertools
import json
from dataclasses import dataclass, asdict
from typing import Dict, Iterable, List, Tuple


ACTIONS = ("REST", "EXPLORE", "COOPERATE", "WITHDRAW")


@dataclass(frozen=True)
class External:
    opportunity: int
    partner_need: int
    hazard: int


@dataclass(frozen=True)
class Body:
    energy: int
    stress: int
    bond: int
    injury: int


@dataclass(frozen=True)
class History:
    caregiving_history: int
    injury_history: int
    betrayal_history: int


def argmax(scores: Dict[str, float]) -> str:
    # Stable deterministic tie-break by ACTIONS order.
    return max(ACTIONS, key=lambda a: (scores[a], -ACTIONS.index(a)))


def symbolic_policy(ext: External, body: Body, history: History) -> str:
    del body, history
    scores = {
        "REST": 0.2 + 0.6 * ext.hazard,
        "EXPLORE": 1.3 * ext.opportunity - 1.1 * ext.hazard,
        "COOPERATE": 1.1 * ext.partner_need - 0.3 * ext.hazard,
        "WITHDRAW": 0.9 * ext.hazard - 0.2 * ext.partner_need,
    }
    return argmax(scores)


def sensor_state_policy(ext: External, body: Body, history: History) -> str:
    # Fixed evaluator. Developmental history must not affect action.
    del history
    scores = {
        "REST": 0.2 + 0.8 * (2 - body.energy) + 0.8 * body.stress + 0.9 * body.injury,
        "EXPLORE": 1.3 * ext.opportunity + 0.5 * body.energy - 0.8 * body.stress
        - 1.0 * body.injury - 1.1 * ext.hazard,
        "COOPERATE": 1.1 * ext.partner_need + 0.5 * body.bond - 0.3 * body.stress
        - 0.2 * ext.hazard,
        "WITHDRAW": 0.9 * ext.hazard + 0.7 * body.stress + 0.6 * body.injury
        - 0.3 * body.bond,
    }
    return argmax(scores)


def adaptive_evaluator_policy(ext: External, body: Body, history: History) -> str:
    # Same present-state inputs as SENSOR_STATE, plus evaluator weights altered by history.
    care_gain = 0.45 * history.caregiving_history
    caution_gain = 0.35 * history.injury_history
    distrust_gain = 0.55 * history.betrayal_history

    scores = {
        "REST": 0.2 + 0.8 * (2 - body.energy) + 0.8 * body.stress + 0.9 * body.injury
        + 0.15 * history.injury_history,
        "EXPLORE": 1.3 * ext.opportunity + 0.5 * body.energy - 0.8 * body.stress
        - 1.0 * body.injury - (1.1 + caution_gain) * ext.hazard,
        "COOPERATE": (1.1 + care_gain) * ext.partner_need + 0.5 * body.bond
        - 0.3 * body.stress - 0.2 * ext.hazard - distrust_gain,
        "WITHDRAW": 0.9 * ext.hazard + 0.7 * body.stress + 0.6 * body.injury
        - 0.3 * body.bond + distrust_gain + 0.2 * history.injury_history,
    }
    return argmax(scores)


def externals() -> Iterable[External]:
    for vals in itertools.product((0, 1), repeat=3):
        yield External(*vals)


def bodies() -> Iterable[Body]:
    # Coarse grid: enough to exercise state sensitivity while keeping the benchmark tiny.
    for energy, stress, bond, injury in itertools.product((0, 2), (0, 1), (0, 1), (0, 1)):
        yield Body(energy, stress, bond, injury)


def histories() -> Iterable[History]:
    for vals in itertools.product((0, 1, 2), repeat=3):
        yield History(*vals)


def run() -> Dict[str, object]:
    state_effect_pairs = 0
    state_pair_total = 0
    history_effect_pairs = 0
    history_pair_total = 0
    sensor_history_violations = 0
    adaptive_vs_sensor_divergence = 0
    total_cases = 0
    witnesses: List[Dict[str, object]] = []

    # P1: same external observation, varying current body state.
    hist0 = History(0, 0, 0)
    all_bodies = list(bodies())
    for ext in externals():
        for b1, b2 in itertools.combinations(all_bodies, 2):
            state_pair_total += 1
            if sensor_state_policy(ext, b1, hist0) != sensor_state_policy(ext, b2, hist0):
                state_effect_pairs += 1

    # P2: same external and same present body state, varying developmental history.
    all_histories = list(histories())
    for ext in externals():
        for body in bodies():
            sensor_reference = sensor_state_policy(ext, body, all_histories[0])
            adaptive_actions: Dict[History, str] = {}
            for hist in all_histories:
                total_cases += 1
                sensor_action = sensor_state_policy(ext, body, hist)
                adaptive_action = adaptive_evaluator_policy(ext, body, hist)

                if sensor_action != sensor_reference:
                    sensor_history_violations += 1
                if adaptive_action != sensor_action:
                    adaptive_vs_sensor_divergence += 1

                adaptive_actions[hist] = adaptive_action

            for h1, h2 in itertools.combinations(all_histories, 2):
                history_pair_total += 1
                a1, a2 = adaptive_actions[h1], adaptive_actions[h2]
                if a1 != a2:
                    history_effect_pairs += 1
                    if len(witnesses) < 8:
                        witnesses.append(
                            {
                                "external": asdict(ext),
                                "body": asdict(body),
                                "history_a": asdict(h1),
                                "history_b": asdict(h2),
                                "adaptive_action_a": a1,
                                "adaptive_action_b": a2,
                                "sensor_action": sensor_reference,
                            }
                        )

    assert sensor_history_violations == 0, "Fixed evaluator leaked developmental history."
    assert state_effect_pairs > 0, "Benchmark failed to expose current-state sensitivity."
    assert history_effect_pairs > 0, "Benchmark failed to expose evaluator-history sensitivity."
    assert adaptive_vs_sensor_divergence > 0, "Adaptive evaluator never diverged from fixed baseline."

    return {
        "status": "synthetic_identification_scaffold_not_empirical_validation",
        "total_cases": total_cases,
        "state_pair_total": state_pair_total,
        "state_effect_pairs": state_effect_pairs,
        "history_pair_total": history_pair_total,
        "history_effect_pairs": history_effect_pairs,
        "sensor_history_violations": sensor_history_violations,
        "adaptive_vs_sensor_divergence": adaptive_vs_sensor_divergence,
        "witnesses": witnesses,
        "interpretation": (
            "Positive counts only show that the scaffold can distinguish mechanisms that were "
            "explicitly encoded. They are not probabilities and do not show that organic embodiment "
            "is necessary, sufficient, beneficial, conscious, or morally improving."
        ),
    }


if __name__ == "__main__":
    print(json.dumps(run(), indent=2, sort_keys=True))
