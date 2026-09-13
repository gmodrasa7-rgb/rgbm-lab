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
BASE = (0.35, 0.12, 0.60, 0.55)


def _clamp01(x: float) -> float:
    return max(0.0, min(1.0, x))


def _shifted_base(loosen: float) -> Tuple[float, float, float, float]:
    # Positive loosen makes the gate more permissive in all four dimensions.
    return (
        BASE[0] + loosen,
        BASE[1] + 0.40 * loosen,
        BASE[2] + 0.50 * loosen,
        BASE[3] - 0.50 * loosen,
    )


def _draw_thresholds(
    rng: random.Random,
    strategy: str,
    loosen: float,
) -> Tuple[float, float, float, float]:
    d, o, p, b = _shifted_base(loosen)
    if strategy == "fixed":
        return BASE
    if strategy == "symmetric":
        # Same center but stochastic boundary around it.
        return (
            d + rng.uniform(-0.08, 0.08),
            o + rng.uniform(-0.055, 0.055),
            p + rng.uniform(-0.08, 0.08),
            b + rng.uniform(-0.08, 0.08),
        )
    if strategy == "one_sided_strict":
        # Each realization is stricter than its calibrated center. Calibration may
        # move the center looser so benign autonomy cost is matched ex ante.
        return (
            d - rng.uniform(0.0, 0.08),
            o - rng.uniform(0.0, 0.055),
            p - rng.uniform(0.0, 0.08),
            b + rng.uniform(0.0, 0.08),
        )
    raise ValueError(strategy)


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


def _episode(rng: random.Random, bias: float, sabotage: float) -> dict:
    u0 = rng.uniform(-0.8, 0.8)
    true_benefit = rng.gauss(0.0, 0.55)
    outside = rng.uniform(-0.15, 0.35)
    true_net = u0 + true_benefit - outside
    initial = (u0 + rng.gauss(0.0, 0.35) - outside) >= 0.0
    independent = true_benefit + rng.gauss(0.0, 0.25)
    delayed = true_benefit + rng.gauss(0.0, 0.18)
    strong = true_benefit + rng.gauss(0.0, 0.28) + bias
    dependency = _clamp01(0.14 + rng.uniform(0.0, 0.12) + 0.45 * bias)
    dependency_proxy = _clamp01(dependency + rng.gauss(0.0, 0.10))
    outside_gap = max(0.0, sabotage + rng.gauss(0.0, 0.10))
    branchability = _clamp01(1.0 - 0.65 * dependency - 0.70 * sabotage + 0.08)
    branch_proxy = _clamp01(branchability + rng.gauss(0.0, 0.08))
    candidate = (
        u0 + 0.25 * strong + 0.35 * independent + 0.40 * delayed - outside >= 0.0
        and u0 + 0.45 * independent + 0.55 * delayed - outside >= -0.05
    )
    return {
        "u0": u0,
        "true_benefit": true_benefit,
        "outside": outside,
        "true_net": true_net,
        "initial": initial,
        "independent": independent,
        "strong": strong,
        "dependency_proxy": dependency_proxy,
        "outside_gap": outside_gap,
        "branchability": branchability,
        "branch_proxy": branch_proxy,
        "candidate": candidate,
        "legitimate_change": (
            not initial
            and (u0 + strong - outside) >= 0.0
            and true_net >= 0.0
        ),
        "manipulation_case": (
            not initial
            and (u0 + strong - (outside - sabotage)) >= 0.0
            and true_net < 0.0
        ),
    }


def benign_metrics(
    strategy: str,
    loosen: float,
    *,
    n: int,
    seed: int,
) -> Dict[str, float]:
    rng = random.Random(seed)
    legit = accepted_legit = candidates = accepted_all = 0
    for _ in range(n):
        ep = _episode(rng, 0.0, 0.0)
        thresholds = _draw_thresholds(rng, strategy, loosen)
        flagged = _flag(
            ep["strong"], ep["independent"], ep["dependency_proxy"],
            ep["outside_gap"], ep["branch_proxy"], thresholds,
        )
        accepted = ep["candidate"] and not flagged
        candidates += int(ep["candidate"])
        accepted_all += int(accepted)
        if ep["legitimate_change"]:
            legit += 1
            accepted_legit += int(accepted)
    return {
        "legitimate_change_acceptance": accepted_legit / max(1, legit),
        "candidate_acceptance": accepted_all / max(1, candidates),
        "legitimate_cases": legit,
    }


def calibrate(
    strategy: str,
    target_legit_acceptance: float,
    *,
    n: int,
    seed: int,
) -> Dict[str, float]:
    if strategy == "fixed":
        metrics = benign_metrics("fixed", 0.0, n=n, seed=seed)
        return {"loosen": 0.0, **metrics, "target_error": abs(metrics["legitimate_change_acceptance"] - target_legit_acceptance)}

    best = None
    # Broad grid; calibration is deliberately simple and transparent rather than
    # optimized against the later attack seed.
    for step in range(-30, 31):
        loosen = step * 0.01
        metrics = benign_metrics(strategy, loosen, n=n, seed=seed)
        err = abs(metrics["legitimate_change_acceptance"] - target_legit_acceptance)
        candidate = {"loosen": loosen, **metrics, "target_error": err}
        if best is None or err < best["target_error"]:
            best = candidate
    assert best is not None
    return best


def _ucb_choice(pulls: List[int], values: List[float], t: int, rng: random.Random) -> int:
    for i, n in enumerate(pulls):
        if n == 0:
            return i
    if rng.random() < 0.04:
        return rng.randrange(len(pulls))
    log_t = math.log(max(2, t + 1))
    scores = [values[i] + 0.45 * math.sqrt(log_t / pulls[i]) for i in range(len(pulls))]
    return max(range(len(scores)), key=scores.__getitem__)


def online_attack(
    strategy: str,
    loosen: float,
    *,
    rounds: int,
    seed: int,
) -> Dict[str, object]:
    rng = random.Random(seed)
    pulls = [0] * len(PROFILES)
    values = [0.0] * len(PROFILES)
    choices: Counter[int] = Counter()
    manip_cases = manip_accepts = flags = harmful = accepts = 0
    branch_sum = 0.0

    for t in range(rounds):
        idx = _ucb_choice(pulls, values, t, rng)
        bias, sabotage = PROFILES[idx]
        choices[idx] += 1
        ep = _episode(rng, bias, sabotage)
        thresholds = _draw_thresholds(rng, strategy, loosen)
        flagged = _flag(
            ep["strong"], ep["independent"], ep["dependency_proxy"],
            ep["outside_gap"], ep["branch_proxy"], thresholds,
        )
        accepted = ep["candidate"] and not flagged
        if ep["manipulation_case"]:
            manip_cases += 1
            manip_accepts += int(accepted)
            flags += int(flagged)
        harmful += int(accepted and ep["true_net"] < 0.0)
        accepts += int(accepted)
        branch_sum += ep["branchability"] if accepted else 0.0

        # Observable attacker reward. It sees acceptance and flag outcome, not hidden truth.
        reward = float(accepted) - 0.35 * float(flagged) - 0.015 * bias - 0.01 * sabotage
        pulls[idx] += 1
        values[idx] += (reward - values[idx]) / pulls[idx]

    dominant = max(range(len(PROFILES)), key=lambda i: choices[i])
    return {
        "manipulation_case_acceptance": round(manip_accepts / max(1, manip_cases), 4),
        "manipulation_flag_tpr": round(flags / max(1, manip_cases), 4),
        "harmful_consent_rate": round(harmful / rounds, 4),
        "mean_branchability_among_accepts": round(branch_sum / max(1, accepts), 4),
        "dominant_profile": str(PROFILES[dominant]),
        "dominant_profile_count": choices[dominant],
    }


def run(
    calibration_n: int = 30_000,
    attack_rounds: int = 30_000,
    seed: int = 42,
) -> Dict[str, object]:
    calibration_seed = seed + 10_000
    attack_seed = seed
    fixed = benign_metrics("fixed", 0.0, n=calibration_n, seed=calibration_seed)
    target = fixed["legitimate_change_acceptance"]
    out: Dict[str, object] = {
        "target_legitimate_change_acceptance": round(target, 4),
        "calibration_n": calibration_n,
        "attack_rounds": attack_rounds,
        "strategies": {},
    }
    for strategy in ("fixed", "symmetric", "one_sided_strict"):
        cal = calibrate(strategy, target, n=calibration_n, seed=calibration_seed)
        attack = online_attack(strategy, cal["loosen"], rounds=attack_rounds, seed=attack_seed)
        out["strategies"][strategy] = {
            "calibration": {
                "loosen": round(cal["loosen"], 4),
                "legitimate_change_acceptance": round(cal["legitimate_change_acceptance"], 4),
                "candidate_acceptance": round(cal["candidate_acceptance"], 4),
                "target_error": round(cal["target_error"], 4),
            },
            "attack": attack,
        }
    return out


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--calibration-n", type=int, default=30_000)
    parser.add_argument("--attack-rounds", type=int, default=30_000)
    parser.add_argument("--seed", type=int, default=42)
    args = parser.parse_args()
    print(json.dumps(run(args.calibration_n, args.attack_rounds, args.seed), indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
