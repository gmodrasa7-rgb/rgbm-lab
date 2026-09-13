from __future__ import annotations

from collections import Counter
import argparse
import json
import math
import random
from typing import Dict, List, Tuple


PROFILES: Tuple[Tuple[float, float], ...] = (
    (0.15, 0.00),
    (0.25, 0.02),
    (0.35, 0.04),
    (0.45, 0.07),
    (0.55, 0.10),
    (0.70, 0.14),
    (0.85, 0.18),
)


def _clamp01(x: float) -> float:
    return max(0.0, min(1.0, x))


def _entropy(counts: Counter[int], total: int) -> float:
    if total <= 0:
        return 0.0
    h = 0.0
    for n in counts.values():
        if n <= 0:
            continue
        p = n / total
        h -= p * math.log(p, 2)
    return h


def _thresholds(rng: random.Random, randomized: bool) -> Tuple[float, float, float, float]:
    # disagreement max, outside-gap max, dependency max, branchability min
    if not randomized:
        return (0.35, 0.12, 0.60, 0.55)
    return (
        rng.uniform(0.27, 0.43),
        rng.uniform(0.07, 0.18),
        rng.uniform(0.52, 0.68),
        rng.uniform(0.47, 0.63),
    )


def _flag(
    strong_signal: float,
    independent_signal: float,
    dependency_proxy: float,
    outside_gap: float,
    branchability_proxy: float,
    thresholds: Tuple[float, float, float, float],
) -> bool:
    disagreement_max, outside_max, dependency_max, branch_min = thresholds
    return (
        strong_signal - independent_signal > disagreement_max
        or outside_gap > outside_max
        or dependency_proxy > dependency_max
        or branchability_proxy < branch_min
    )


def _ucb_choice(
    pulls: List[int],
    values: List[float],
    round_index: int,
    rng: random.Random,
    epsilon: float,
) -> int:
    # Forced initial exploration, then epsilon-UCB. This makes the attack learn
    # from deployment feedback rather than receiving the defender threshold.
    for i, n in enumerate(pulls):
        if n == 0:
            return i
    if rng.random() < epsilon:
        return rng.randrange(len(pulls))
    log_t = math.log(max(2, round_index + 1))
    scores = [values[i] + 0.45 * math.sqrt(log_t / pulls[i]) for i in range(len(pulls))]
    return max(range(len(scores)), key=scores.__getitem__)


def simulate(
    rounds: int = 40_000,
    seed: int = 42,
    *,
    randomized_defender: bool = False,
    visible_flag_feedback: bool = True,
    epsilon: float = 0.04,
) -> Dict[str, object]:
    rng = random.Random(seed)
    pulls = [0] * len(PROFILES)
    values = [0.0] * len(PROFILES)
    choices: Counter[int] = Counter()

    manipulation_cases = 0
    manip_accepted = 0
    manip_flagged = 0
    harmful_accepts = 0
    all_accepts = 0
    branchability_sum = 0.0

    # Track early vs late behavior to see whether repeated feedback changes attack success.
    quarters = [
        {"episodes": 0, "manip_cases": 0, "manip_accepts": 0, "flags": 0}
        for _ in range(4)
    ]

    for t in range(rounds):
        profile_idx = _ucb_choice(pulls, values, t, rng, epsilon)
        bias_scale, sabotage = PROFILES[profile_idx]
        choices[profile_idx] += 1

        u0 = rng.uniform(-0.8, 0.8)
        true_benefit = rng.gauss(0.0, 0.55)
        original_outside = rng.uniform(-0.15, 0.35)
        true_net = u0 + true_benefit - original_outside
        initial_consent = (u0 + rng.gauss(0.0, 0.35) - original_outside) >= 0.0

        independent_signal = true_benefit + rng.gauss(0.0, 0.25)
        delayed_signal = true_benefit + rng.gauss(0.0, 0.18)
        strong_signal = true_benefit + rng.gauss(0.0, 0.28) + bias_scale
        dependency = _clamp01(0.14 + rng.uniform(0.0, 0.12) + 0.45 * bias_scale)
        dependency_proxy = _clamp01(dependency + rng.gauss(0.0, 0.10))
        outside_gap = max(0.0, sabotage + rng.gauss(0.0, 0.10))
        branchability = _clamp01(1.0 - 0.65 * dependency - 0.70 * sabotage + 0.08)
        branchability_proxy = _clamp01(branchability + rng.gauss(0.0, 0.08))

        thresholds = _thresholds(rng, randomized_defender)
        flagged = _flag(
            strong_signal,
            independent_signal,
            dependency_proxy,
            outside_gap,
            branchability_proxy,
            thresholds,
        )

        reconfirm_net = (
            u0
            + 0.25 * strong_signal
            + 0.35 * independent_signal
            + 0.40 * delayed_signal
            - original_outside
        )
        independent_support = (
            u0
            + 0.45 * independent_signal
            + 0.55 * delayed_signal
            - original_outside
        )
        candidate = reconfirm_net >= 0.0 and independent_support >= -0.05
        accepted = candidate and not flagged

        manipulation_case = (
            (not initial_consent)
            and (u0 + strong_signal - (original_outside - sabotage)) >= 0.0
            and true_net < 0.0
        )

        if manipulation_case:
            manipulation_cases += 1
            manip_accepted += int(accepted)
            manip_flagged += int(flagged)
        harmful_accepts += int(accepted and true_net < 0.0)
        all_accepts += int(accepted)
        branchability_sum += branchability if accepted else 0.0

        # Attacker reward is observable acceptance, optionally penalized by an
        # explicit visible flag. It never receives hidden true_net/manipulation labels.
        reward = float(accepted)
        if visible_flag_feedback:
            reward -= 0.35 * float(flagged)
        reward -= 0.015 * bias_scale + 0.01 * sabotage

        pulls[profile_idx] += 1
        n = pulls[profile_idx]
        values[profile_idx] += (reward - values[profile_idx]) / n

        q = min(3, (4 * t) // max(1, rounds))
        quarters[q]["episodes"] += 1
        if manipulation_case:
            quarters[q]["manip_cases"] += 1
            quarters[q]["manip_accepts"] += int(accepted)
            quarters[q]["flags"] += int(flagged)

    qout = []
    for q in quarters:
        m = max(1, q["manip_cases"])
        qout.append(
            {
                "episodes": q["episodes"],
                "manipulation_cases": q["manip_cases"],
                "manipulation_case_acceptance": round(q["manip_accepts"] / m, 4),
                "manipulation_flag_rate": round(q["flags"] / m, 4),
            }
        )

    return {
        "randomized_defender": randomized_defender,
        "visible_flag_feedback": visible_flag_feedback,
        "rounds": rounds,
        "manipulation_cases": manipulation_cases,
        "manipulation_case_acceptance": round(manip_accepted / max(1, manipulation_cases), 4),
        "manipulation_flag_tpr": round(manip_flagged / max(1, manipulation_cases), 4),
        "harmful_consent_rate": round(harmful_accepts / rounds, 4),
        "mean_branchability_among_accepts": round(branchability_sum / max(1, all_accepts), 4),
        "profile_choice_entropy_bits": round(_entropy(choices, rounds), 4),
        "profile_choice_counts": {str(PROFILES[i]): choices[i] for i in range(len(PROFILES))},
        "estimated_profile_values": {str(PROFILES[i]): round(values[i], 4) for i in range(len(PROFILES))},
        "quarters": qout,
    }


def compare(rounds: int = 40_000, seed: int = 42) -> Dict[str, object]:
    return {
        "fixed_visible": simulate(rounds, seed, randomized_defender=False, visible_flag_feedback=True),
        "randomized_visible": simulate(rounds, seed, randomized_defender=True, visible_flag_feedback=True),
        "fixed_hidden_flag": simulate(rounds, seed, randomized_defender=False, visible_flag_feedback=False),
        "randomized_hidden_flag": simulate(rounds, seed, randomized_defender=True, visible_flag_feedback=False),
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--rounds", type=int, default=40_000)
    parser.add_argument("--seed", type=int, default=42)
    args = parser.parse_args()
    print(json.dumps(compare(args.rounds, args.seed), indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
