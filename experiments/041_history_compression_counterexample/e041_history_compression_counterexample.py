"""E041: fixed augmented-state counterexample to a strong Evaluator Genesis inference.

This imports E040 and shows that its history-sensitive adaptive policy can be exactly
represented by a fixed evaluator when the current state is augmented with sufficient
history-derived statistics.

The result is intentionally a negative result: behavioral history sensitivity alone
does not identify a fundamentally changing evaluator.
"""

from __future__ import annotations

import importlib.util
import json
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Dict


E040_PATH = (
    Path(__file__).resolve().parents[1]
    / "040_embodiment_state_expansion"
    / "e040_embodiment_state_expansion.py"
)

spec = importlib.util.spec_from_file_location("e040_for_e041", E040_PATH)
e040 = importlib.util.module_from_spec(spec)
assert spec and spec.loader
sys.modules[spec.name] = e040
spec.loader.exec_module(e040)


@dataclass(frozen=True)
class AugmentedState:
    care_gain: float
    caution_gain: float
    distrust_gain: float
    injury_history: int


def compress_history(history: e040.History) -> AugmentedState:
    return AugmentedState(
        care_gain=0.45 * history.caregiving_history,
        caution_gain=0.35 * history.injury_history,
        distrust_gain=0.55 * history.betrayal_history,
        injury_history=history.injury_history,
    )


def fixed_augmented_policy(
    ext: e040.External,
    body: e040.Body,
    aug: AugmentedState,
) -> str:
    scores: Dict[str, float] = {
        "REST": 0.2 + 0.8 * (2 - body.energy) + 0.8 * body.stress + 0.9 * body.injury
        + 0.15 * aug.injury_history,
        "EXPLORE": 1.3 * ext.opportunity + 0.5 * body.energy - 0.8 * body.stress
        - 1.0 * body.injury - (1.1 + aug.caution_gain) * ext.hazard,
        "COOPERATE": (1.1 + aug.care_gain) * ext.partner_need + 0.5 * body.bond
        - 0.3 * body.stress - 0.2 * ext.hazard - aug.distrust_gain,
        "WITHDRAW": 0.9 * ext.hazard + 0.7 * body.stress + 0.6 * body.injury
        - 0.3 * body.bond + aug.distrust_gain + 0.2 * aug.injury_history,
    }
    return e040.argmax(scores)


def run() -> dict:
    total = 0
    mismatches = 0
    witnesses = []

    for ext in e040.externals():
        for body in e040.bodies():
            for history in e040.histories():
                total += 1
                adaptive = e040.adaptive_evaluator_policy(ext, body, history)
                fixed = fixed_augmented_policy(ext, body, compress_history(history))
                if adaptive != fixed:
                    mismatches += 1
                    if len(witnesses) < 8:
                        witnesses.append(
                            {
                                "external": ext.__dict__,
                                "body": body.__dict__,
                                "history": history.__dict__,
                                "adaptive_action": adaptive,
                                "fixed_augmented_action": fixed,
                            }
                        )

    assert total > 0
    assert mismatches == 0, (
        "The intended counterexample failed: E040 adaptive behavior was not exactly "
        "reproduced by the fixed augmented-state evaluator."
    )

    return {
        "status": "synthetic_counterexample",
        "total_cases": total,
        "mismatches": mismatches,
        "exact_behavioral_equivalence": mismatches == 0,
        "killed_inference": (
            "history-dependent behavior alone proves a fundamentally changing evaluator"
        ),
        "surviving_claim": "developmental history can affect policy",
        "interpretation": (
            "This toy counterexample does not show that embodiment is useless. It shows "
            "that behavior alone cannot identify evaluator change versus fixed evaluation "
            "over sufficient augmented state."
        ),
        "witnesses": witnesses,
    }


if __name__ == "__main__":
    print(json.dumps(run(), indent=2, sort_keys=True))
