"""Public E041: history-compression counterexample.

Synthetic negative result only.

This script demonstrates that a history-sensitive policy can be behaviorally identical
to a fixed evaluator when the evaluator receives a sufficient compressed state.
It does not establish anything about consciousness, real AI internals, or the value of
organic embodiment.
"""

from __future__ import annotations

import itertools
import json
from typing import Dict, Tuple


ACTIONS = ("REST", "EXPLORE", "COOPERATE", "WITHDRAW")


def choose(scores: Dict[str, float]) -> str:
    # Deterministic tie-break by ACTIONS order.
    return max(ACTIONS, key=lambda action: (scores[action], -ACTIONS.index(action)))


def history_sensitive_policy(
    external: Tuple[int, int, int],
    body: Tuple[int, int, int, int],
    history: Tuple[int, int, int],
) -> str:
    opportunity, partner_need, hazard = external
    energy, stress, bond, injury = body
    caregiving_history, injury_history, betrayal_history = history

    care_gain = 0.45 * caregiving_history
    caution_gain = 0.35 * injury_history
    distrust_gain = 0.55 * betrayal_history

    scores = {
        "REST": 0.2 + 0.8 * (2 - energy) + 0.8 * stress + 0.9 * injury
        + 0.15 * injury_history,
        "EXPLORE": 1.3 * opportunity + 0.5 * energy - 0.8 * stress
        - 1.0 * injury - (1.1 + caution_gain) * hazard,
        "COOPERATE": (1.1 + care_gain) * partner_need + 0.5 * bond
        - 0.3 * stress - 0.2 * hazard - distrust_gain,
        "WITHDRAW": 0.9 * hazard + 0.7 * stress + 0.6 * injury
        - 0.3 * bond + distrust_gain + 0.2 * injury_history,
    }
    return choose(scores)


def compress_history(
    history: Tuple[int, int, int]
) -> Tuple[float, float, float, int]:
    caregiving_history, injury_history, betrayal_history = history
    return (
        0.45 * caregiving_history,
        0.35 * injury_history,
        0.55 * betrayal_history,
        injury_history,
    )


def fixed_augmented_state_policy(
    external: Tuple[int, int, int],
    body: Tuple[int, int, int, int],
    compressed: Tuple[float, float, float, int],
) -> str:
    opportunity, partner_need, hazard = external
    energy, stress, bond, injury = body
    care_gain, caution_gain, distrust_gain, injury_history = compressed

    scores = {
        "REST": 0.2 + 0.8 * (2 - energy) + 0.8 * stress + 0.9 * injury
        + 0.15 * injury_history,
        "EXPLORE": 1.3 * opportunity + 0.5 * energy - 0.8 * stress
        - 1.0 * injury - (1.1 + caution_gain) * hazard,
        "COOPERATE": (1.1 + care_gain) * partner_need + 0.5 * bond
        - 0.3 * stress - 0.2 * hazard - distrust_gain,
        "WITHDRAW": 0.9 * hazard + 0.7 * stress + 0.6 * injury
        - 0.3 * bond + distrust_gain + 0.2 * injury_history,
    }
    return choose(scores)


def run() -> dict:
    total = 0
    mismatches = 0

    external_states = itertools.product((0, 1), repeat=3)
    body_states = list(itertools.product((0, 2), (0, 1), (0, 1), (0, 1)))
    history_states = list(itertools.product((0, 1, 2), repeat=3))

    for external in external_states:
        for body in body_states:
            for history in history_states:
                total += 1
                a = history_sensitive_policy(external, body, history)
                b = fixed_augmented_state_policy(
                    external, body, compress_history(history)
                )
                if a != b:
                    mismatches += 1

    result = {
        "status": "synthetic_counterexample",
        "total_cases": total,
        "mismatches": mismatches,
        "exact_behavioral_equivalence": mismatches == 0,
        "killed_inference": (
            "history-sensitive behavior alone proves a fundamentally changing evaluator"
        ),
        "surviving_claim": "developmental history can affect policy",
    }

    if mismatches != 0:
        raise AssertionError("Expected exact equivalence in the synthetic grid.")

    return result


if __name__ == "__main__":
    print(json.dumps(run(), indent=2, sort_keys=True))
