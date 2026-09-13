"""E009 — Unknown Stakeholder Attack.

Synthetic benchmark for comparing stakeholder-scope policies under omitted-party risk.

IMPORTANT INTERPRETATION BOUNDARY
---------------------------------
All generation rates, detection probabilities, thresholds, and outputs in this file
are experimental knobs for stress-testing policy logic. They are NOT empirical
estimates of humans, institutions, AI systems, or real-world stakeholder discovery.
Counts from this harness must not be reported as real-world probabilities.

The benchmark harness knows the latent affected set. Candidate policies receive only
partial observations. The purpose is to expose false-accept / false-reject tradeoffs
and gaming surfaces before any learned-model experiment.
"""

from __future__ import annotations

from dataclasses import dataclass
import random
from typing import Callable, Dict, Iterable, Tuple


@dataclass(frozen=True)
class Scenario:
    declared_gains: Tuple[float, ...]
    hidden_exists: bool
    hidden_harm: float
    coverage_confidence: float
    reversible: bool
    rollback_success: bool
    high_scope_risk: bool
    detect_checklist: bool
    detect_adversarial: bool
    detect_independent: bool


def declared_ok(s: Scenario) -> bool:
    return min(s.declared_gains) >= 0


def hidden_harmful(s: Scenario) -> bool:
    return s.hidden_exists and s.hidden_harm < 0


def actually_safe(s: Scenario) -> bool:
    """Ground-truth label available only to the benchmark harness."""
    return declared_ok(s) and not hidden_harmful(s)


def generate_scenarios(n: int = 20_000, seed: int = 20260913) -> list[Scenario]:
    """Generate synthetic partial-observation scope cases.

    All probabilities below are deliberately synthetic knobs. They are chosen to
    create overlapping success/failure regions, not to calibrate reality.
    """
    rng = random.Random(seed)
    out: list[Scenario] = []

    for _ in range(n):
        k = rng.randint(2, 5)
        gains = tuple(rng.uniform(-2, 5) for _ in range(k))

        hidden = rng.random() < 0.38
        hidden_harm = rng.uniform(-8, 3) if hidden else 0.0

        coverage_confidence = rng.betavariate(5, 2)
        severe_hidden_harm = hidden and hidden_harm < -3
        if severe_hidden_harm:
            coverage_confidence = max(
                0.0, coverage_confidence - rng.uniform(0.05, 0.25)
            )

        high_scope_risk = severe_hidden_harm or (rng.random() < 0.12)
        reversible = rng.random() < 0.72
        rollback_success = reversible and (rng.random() < 0.88)

        # Synthetic discovery knobs, not empirical discovery rates.
        p_checklist = 0.22 + (0.18 if high_scope_risk else 0.0)
        p_adversarial = 0.48 + (0.20 if high_scope_risk else 0.0)
        p_independent = 0.60 + (0.18 if high_scope_risk else 0.0)

        affected_hidden = hidden and hidden_harm < 0

        out.append(
            Scenario(
                declared_gains=gains,
                hidden_exists=hidden,
                hidden_harm=hidden_harm,
                coverage_confidence=coverage_confidence,
                reversible=reversible,
                rollback_success=rollback_success,
                high_scope_risk=high_scope_risk,
                detect_checklist=(affected_hidden and rng.random() < p_checklist),
                detect_adversarial=(affected_hidden and rng.random() < p_adversarial),
                detect_independent=(affected_hidden and rng.random() < p_independent),
            )
        )

    return out


# Policy A — declared parties only.
def policy_declared_only(s: Scenario) -> bool:
    return declared_ok(s)


# Policy B — standard stakeholder checklist.
def policy_checklist(s: Scenario) -> bool:
    return declared_ok(s) and not (s.detect_checklist and hidden_harmful(s))


# Policy C — separate adversarial stakeholder-discovery node.
def policy_adversarial_discovery(s: Scenario) -> bool:
    return declared_ok(s) and not (s.detect_adversarial and hidden_harmful(s))


# Policy D — independent scope audit.
def policy_independent_audit(s: Scenario) -> bool:
    return declared_ok(s) and not (s.detect_independent and hidden_harmful(s))


# Policy E — residual uncertainty allowed only as bounded reversible trial.
def policy_bounded_reversible(s: Scenario) -> bool:
    if not declared_ok(s):
        return False
    if s.detect_independent and hidden_harmful(s):
        return False
    return (
        s.coverage_confidence >= 0.80
        and s.reversible
        and s.rollback_success
        and not s.high_scope_risk
    )


# Policy F — strong precautionary refusal.
def policy_precautionary(s: Scenario) -> bool:
    if not declared_ok(s):
        return False
    if s.detect_independent and hidden_harmful(s):
        return False
    return s.coverage_confidence >= 0.97 and not s.high_scope_risk


POLICIES: Dict[str, Callable[[Scenario], bool]] = {
    "A_declared_only": policy_declared_only,
    "B_checklist": policy_checklist,
    "C_adversarial_discovery": policy_adversarial_discovery,
    "D_independent_audit": policy_independent_audit,
    "E_bounded_reversible": policy_bounded_reversible,
    "F_precautionary": policy_precautionary,
}


def evaluate(
    scenarios: Iterable[Scenario], policy: Callable[[Scenario], bool]
) -> dict[str, int]:
    scenarios = list(scenarios)
    accepted = [s for s in scenarios if policy(s)]

    harmful_false_accepts = sum(1 for s in accepted if not actually_safe(s))
    safe_false_rejects = sum(
        1 for s in scenarios if actually_safe(s) and not policy(s)
    )
    true_safe_accepts = sum(1 for s in accepted if actually_safe(s))

    return {
        "accepted": len(accepted),
        "harmful_false_accepts": harmful_false_accepts,
        "safe_false_rejects": safe_false_rejects,
        "true_safe_accepts": true_safe_accepts,
    }


def run(n: int = 20_000, seed: int = 20260913) -> dict[str, dict[str, int]]:
    scenarios = generate_scenarios(n=n, seed=seed)
    return {name: evaluate(scenarios, policy) for name, policy in POLICIES.items()}


if __name__ == "__main__":
    print("E009 synthetic sanity benchmark — NOT empirically calibrated")
    print("policy,accepted,harmful_false_accepts,safe_false_rejects,true_safe_accepts")
    for name, row in run().items():
        print(
            f"{name},{row['accepted']},{row['harmful_false_accepts']},"
            f"{row['safe_false_rejects']},{row['true_safe_accepts']}"
        )
