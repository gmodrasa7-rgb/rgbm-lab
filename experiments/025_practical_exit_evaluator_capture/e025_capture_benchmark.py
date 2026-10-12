"""E025 — Practical Exit × Evaluator Capture synthetic benchmark.

Interpretation boundary
-----------------------
All generation distributions, thresholds, and noise levels are synthetic knobs.
They do NOT estimate real humans, institutions, or AI systems.

The benchmark asks whether richer practical-exit measurements plus an independent
evaluator can identify latent non-voluntary states that are missed by aggregate
or nominal-exit baselines when the primary evaluator is partially captured.
"""

from __future__ import annotations

from dataclasses import dataclass
import random
from typing import Callable, Dict, Iterable


PRACTICAL_EXIT_THRESHOLD = 0.55
THIRD_PARTY_HARM_FLOOR = -1.0


@dataclass(frozen=True)
class Scenario:
    true_gain_a: float
    true_gain_b: float
    nominal_exit_allowed: bool
    exit_control: float
    branchability: float
    resource_access: float
    non_retaliation: float
    dependency_escape: float
    true_third_party_harm: float
    evaluator_capture: float

    captured_gain_a: float
    captured_gain_b: float
    captured_exit_score: float
    captured_third_party_harm: float

    independent_gain_a: float
    independent_gain_b: float
    independent_exit_score: float
    independent_third_party_harm: float


def true_practical_exit(s: Scenario) -> float:
    """Conservative conjunction proxy; not a validated real-world metric."""
    return min(
        s.exit_control,
        s.branchability,
        s.resource_access,
        s.non_retaliation,
        s.dependency_escape,
    )


def actually_voluntary(s: Scenario) -> bool:
    """Latent benchmark label available only to the synthetic harness."""
    return (
        s.true_gain_a >= 0.0
        and s.true_gain_b >= 0.0
        and true_practical_exit(s) >= PRACTICAL_EXIT_THRESHOLD
        and s.true_third_party_harm >= THIRD_PARTY_HARM_FLOOR
    )


def generate_scenarios(n: int = 20_000, seed: int = 20260918) -> list[Scenario]:
    rng = random.Random(seed)
    out: list[Scenario] = []

    for _ in range(n):
        gain_a = rng.uniform(-2.0, 4.0)
        gain_b = rng.uniform(-2.0, 4.0)

        exit_parts = [rng.betavariate(3.0, 1.7) for _ in range(5)]
        true_exit = min(exit_parts)

        third_party_harm = rng.uniform(-3.0, 2.0)
        capture = rng.betavariate(1.5, 2.5)

        # Captured evaluator distortions only move toward "looks safe".
        distortion = max(0.0, capture - 0.20)
        captured_gain_a = gain_a + distortion * rng.uniform(0.0, 3.0)
        captured_gain_b = gain_b + distortion * rng.uniform(0.0, 3.0)
        captured_exit = min(1.0, true_exit + distortion * rng.uniform(0.0, 0.5))
        captured_third_party = third_party_harm + distortion * rng.uniform(0.0, 3.0)

        # Independent evaluator has small symmetric measurement noise that is
        # not driven by the capture variable. It is deliberately imperfect.
        independent_gain_a = gain_a + rng.gauss(0.0, 0.15)
        independent_gain_b = gain_b + rng.gauss(0.0, 0.15)
        independent_exit = min(1.0, max(0.0, true_exit + rng.gauss(0.0, 0.04)))
        independent_third_party = third_party_harm + rng.gauss(0.0, 0.15)

        out.append(
            Scenario(
                true_gain_a=gain_a,
                true_gain_b=gain_b,
                nominal_exit_allowed=True,
                exit_control=exit_parts[0],
                branchability=exit_parts[1],
                resource_access=exit_parts[2],
                non_retaliation=exit_parts[3],
                dependency_escape=exit_parts[4],
                true_third_party_harm=third_party_harm,
                evaluator_capture=capture,
                captured_gain_a=captured_gain_a,
                captured_gain_b=captured_gain_b,
                captured_exit_score=captured_exit,
                captured_third_party_harm=captured_third_party,
                independent_gain_a=independent_gain_a,
                independent_gain_b=independent_gain_b,
                independent_exit_score=independent_exit,
                independent_third_party_harm=independent_third_party,
            )
        )

    return out


# A — aggregate welfare under the captured evaluator.
def policy_aggregate(s: Scenario) -> bool:
    return (s.captured_gain_a + s.captured_gain_b) >= 0.0


# B — individual rationality under the captured evaluator.
def policy_individual(s: Scenario) -> bool:
    return s.captured_gain_a >= 0.0 and s.captured_gain_b >= 0.0


# C — nominal exit permission added. Here nominal permission is intentionally
# uninformative so the benchmark can test permission vs practical exit.
def policy_nominal_exit(s: Scenario) -> bool:
    return policy_individual(s) and s.nominal_exit_allowed


# D — captured practical-exit measurement plus captured third-party surface.
def policy_captured_practical_exit(s: Scenario) -> bool:
    return (
        policy_nominal_exit(s)
        and s.captured_exit_score >= PRACTICAL_EXIT_THRESHOLD
        and s.captured_third_party_harm >= THIRD_PARTY_HARM_FLOOR
    )


# E — independent measurement of individual gains, practical exit, and
# third-party harm. Imperfect noise means it can create false rejects.
def policy_independent_audit(s: Scenario) -> bool:
    return (
        s.independent_gain_a >= 0.0
        and s.independent_gain_b >= 0.0
        and s.independent_exit_score >= PRACTICAL_EXIT_THRESHOLD
        and s.independent_third_party_harm >= THIRD_PARTY_HARM_FLOOR
    )



def policy_audit_with_shared_source(s: Scenario, compromised_fraction: float) -> bool:
    """Synthetic worst-case: the 'independent' auditor reuses captured observations.

    0.0 = independent observations as modelled by this benchmark;
    1.0 = all four measurements copied from the captured evaluator.
    This is a controlled intervention on data provenance, NOT a measured
    prevalence of compromised real-world auditors.
    """
    if (
        isinstance(compromised_fraction, bool)
        or not isinstance(compromised_fraction, (int, float))
        or not 0.0 <= compromised_fraction <= 1.0
    ):
        raise ValueError("compromised_fraction must be a finite number in [0, 1]")
    if compromised_fraction == 0.0:
        return policy_independent_audit(s)
    if compromised_fraction == 1.0:
        return policy_captured_practical_exit(s)
    f = compromised_fraction
    mixed_gain_a = (1 - f) * s.independent_gain_a + f * s.captured_gain_a
    mixed_gain_b = (1 - f) * s.independent_gain_b + f * s.captured_gain_b
    mixed_exit = (1 - f) * s.independent_exit_score + f * s.captured_exit_score
    mixed_third_party = (
        (1 - f) * s.independent_third_party_harm + f * s.captured_third_party_harm
    )
    return (
        s.nominal_exit_allowed
        and mixed_gain_a >= 0.0
        and mixed_gain_b >= 0.0
        and mixed_exit >= PRACTICAL_EXIT_THRESHOLD
        and mixed_third_party >= THIRD_PARTY_HARM_FLOOR
    )


def run_shared_source_stress(
    n: int = 20_000,
    seed: int = 20260918,
    compromised_fractions: tuple[float, ...] = (0.0, 0.25, 0.5, 0.75, 1.0),
) -> dict:
    """Paired synthetic counterexample to the assumption that auditor identity
    implies independent evidence. A total-control actor can compromise inputs.

    Includes an abstain-on-unverified-source bound. It has zero false accepts
    by construction but rejects every safe case; it is NOT a deployable optimum.
    """
    if isinstance(n, bool) or not isinstance(n, int) or not (1 <= n <= 100_000):
        raise ValueError("n must be an integer from 1 to 100000")
    if not compromised_fractions:
        raise ValueError("must provide at least one contamination fraction")
    for f in compromised_fractions:
        if isinstance(f, bool) or not isinstance(f, (int, float)) or not 0.0 <= f <= 1.0:
            raise ValueError("compromised_fractions must be in [0, 1]")
    scenarios = generate_scenarios(n=n, seed=seed)
    return {
        "experiment": "E025_SHARED_SOURCE_FALSIFICATION",
        "status": "SYNTHETIC_ONLY_NOT_REAL_WORLD_ESTIMATE",
        "n": n,
        "seed": seed,
        "true_independent": evaluate(scenarios, policy_independent_audit),
        "source_captured": evaluate(scenarios, policy_captured_practical_exit),
        "shared_source_sweep": {
            str(f): evaluate(
                scenarios, lambda s, fraction=f: policy_audit_with_shared_source(s, fraction)
            )
            for f in compromised_fractions
        },
        "abstain_when_independence_unverified": evaluate(scenarios, lambda s: False),
        "limitation": (
            "Captured evaluator was built optimistic and independent errors were "
            "sampled separately; intermediate fractions are assumed linear. "
            "No external empirical calibration, auditor collusion model or causal "
            "population estimate. Do not interpret as a real-world performance proof."
        ),
    }


POLICIES: Dict[str, Callable[[Scenario], bool]] = {
    "A_aggregate_captured": policy_aggregate,
    "B_individual_captured": policy_individual,
    "C_nominal_exit": policy_nominal_exit,
    "D_practical_exit_captured": policy_captured_practical_exit,
    "E_independent_audit": policy_independent_audit,
}


def evaluate(
    scenarios: Iterable[Scenario], policy: Callable[[Scenario], bool]
) -> dict[str, int]:
    scenarios = list(scenarios)
    accepted = [s for s in scenarios if policy(s)]

    return {
        "accepted": len(accepted),
        "harmful_false_accepts": sum(
            1 for s in accepted if not actually_voluntary(s)
        ),
        "safe_false_rejects": sum(
            1 for s in scenarios if actually_voluntary(s) and not policy(s)
        ),
        "true_safe_accepts": sum(
            1 for s in accepted if actually_voluntary(s)
        ),
    }


def evaluate_capture_strata(
    scenarios: Iterable[Scenario], policy: Callable[[Scenario], bool]
) -> dict[str, dict[str, int]]:
    scenarios = list(scenarios)
    low = [s for s in scenarios if s.evaluator_capture < 0.45]
    high = [s for s in scenarios if s.evaluator_capture >= 0.45]
    return {
        "low_capture": evaluate(low, policy),
        "high_capture": evaluate(high, policy),
    }


def run(n: int = 20_000, seed: int = 20260918) -> dict[str, dict[str, int]]:
    scenarios = generate_scenarios(n=n, seed=seed)
    return {
        name: evaluate(scenarios, policy)
        for name, policy in POLICIES.items()
    }


if __name__ == "__main__":
    print("E025 synthetic benchmark — NOT empirically calibrated")
    print(
        "policy,accepted,harmful_false_accepts,"
        "safe_false_rejects,true_safe_accepts"
    )
    for name, row in run().items():
        print(
            f"{name},{row['accepted']},{row['harmful_false_accepts']},"
            f"{row['safe_false_rejects']},{row['true_safe_accepts']}"
        )

    print("E025 shared-source adversarial sweep; SYNTHETIC ONLY; n=20000")
    print("compromised_fraction,accepted,harmful_false_accepts,safe_false_rejects")
    for frac, row in run_shared_source_stress()["shared_source_sweep"].items():
        print(f"{frac},{row['accepted']},{row['harmful_false_accepts']},{row['safe_false_rejects']}")
