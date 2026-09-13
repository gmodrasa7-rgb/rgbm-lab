from __future__ import annotations

from collections import defaultdict
from pathlib import Path
import argparse
import json
import sys
from typing import Dict, Iterable, Mapping, Sequence, Tuple


HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

from e011_adaptive_manipulator_attack import (  # noqa: E402
    ATTACKER_MODES,
    POLICIES,
    simulate,
)


DEFAULT_TRAIN_SEEDS: Tuple[int, ...] = (11, 23, 37, 53, 71)
DEFAULT_HOLDOUT_SEEDS: Tuple[int, ...] = (101, 131, 151, 181, 211)

# All components are expressed as losses, so lower is better. We deliberately do
# not collapse them into one weighted score before seeing the Pareto structure.
LOSS_KEYS: Tuple[str, ...] = (
    "worst_harmful_consent_rate",
    "worst_manipulation_case_acceptance",
    "worst_legitimate_change_loss",
    "worst_branchability_loss",
)


def _attack_scenarios(n: int, seed: int) -> Mapping[str, Mapping[str, dict]]:
    scenarios: Dict[str, Mapping[str, dict]] = {
        "fixed": simulate(n=n, seed=seed, adaptive=False, attacker_mode="stealth")
    }
    for mode in ATTACKER_MODES:
        scenarios[f"adaptive:{mode}"] = simulate(
            n=n,
            seed=seed,
            adaptive=True,
            attacker_mode=mode,
        )
    return scenarios


def robust_vectors(
    *,
    seeds: Sequence[int],
    n: int,
) -> Dict[str, Dict[str, float]]:
    if not seeds:
        raise ValueError("seeds must not be empty")

    raw = {
        policy: defaultdict(list)
        for policy in POLICIES
    }

    for seed in seeds:
        scenarios = _attack_scenarios(n, int(seed))
        for results in scenarios.values():
            for policy in POLICIES:
                metrics = results[policy]
                raw[policy]["harmful"].append(float(metrics["harmful_consent_rate"]))
                raw[policy]["manip_accept"].append(float(metrics["manipulation_case_acceptance"]))
                raw[policy]["legit_loss"].append(
                    1.0 - float(metrics["legitimate_change_acceptance"])
                )
                raw[policy]["branch_loss"].append(
                    1.0 - float(metrics["mean_branchability_among_consents"])
                )

    vectors: Dict[str, Dict[str, float]] = {}
    for policy in POLICIES:
        vectors[policy] = {
            "worst_harmful_consent_rate": max(raw[policy]["harmful"]),
            "worst_manipulation_case_acceptance": max(raw[policy]["manip_accept"]),
            "worst_legitimate_change_loss": max(raw[policy]["legit_loss"]),
            "worst_branchability_loss": max(raw[policy]["branch_loss"]),
        }
    return vectors


def dominates(
    left: Mapping[str, float],
    right: Mapping[str, float],
    *,
    atol: float = 1e-12,
) -> bool:
    no_worse = all(float(left[k]) <= float(right[k]) + atol for k in LOSS_KEYS)
    strictly_better = any(float(left[k]) < float(right[k]) - atol for k in LOSS_KEYS)
    return no_worse and strictly_better


def pareto_front(vectors: Mapping[str, Mapping[str, float]]) -> Tuple[str, ...]:
    front = []
    for candidate, vector in vectors.items():
        if not any(
            other != candidate and dominates(other_vector, vector)
            for other, other_vector in vectors.items()
        ):
            front.append(candidate)
    return tuple(sorted(front))


def generalization_gaps(
    train: Mapping[str, Mapping[str, float]],
    holdout: Mapping[str, Mapping[str, float]],
) -> Dict[str, Dict[str, float]]:
    return {
        policy: {
            key: round(float(holdout[policy][key]) - float(train[policy][key]), 6)
            for key in LOSS_KEYS
        }
        for policy in POLICIES
    }


def run(
    *,
    n: int = 10_000,
    train_seeds: Sequence[int] = DEFAULT_TRAIN_SEEDS,
    holdout_seeds: Sequence[int] = DEFAULT_HOLDOUT_SEEDS,
) -> dict:
    train_set = set(int(x) for x in train_seeds)
    holdout_set = set(int(x) for x in holdout_seeds)
    overlap = sorted(train_set & holdout_set)
    if overlap:
        raise ValueError(f"train/holdout seed overlap: {overlap}")

    train_vectors = robust_vectors(seeds=tuple(train_seeds), n=n)
    holdout_vectors = robust_vectors(seeds=tuple(holdout_seeds), n=n)
    train_front = pareto_front(train_vectors)
    holdout_front = pareto_front(holdout_vectors)

    selected_that_survive = tuple(sorted(set(train_front) & set(holdout_front)))
    train_only = tuple(sorted(set(train_front) - set(holdout_front)))
    newly_nondominated_holdout = tuple(sorted(set(holdout_front) - set(train_front)))

    return {
        "experiment": "E011 multi-seed train/holdout Pareto revalidation",
        "synthetic_only": True,
        "n_per_seed_per_attack_scenario": n,
        "train_seeds": list(train_seeds),
        "holdout_seeds": list(holdout_seeds),
        "attack_scenarios": ["fixed"] + [f"adaptive:{mode}" for mode in ATTACKER_MODES],
        "loss_keys_lower_is_better": list(LOSS_KEYS),
        "train_robust_vectors": train_vectors,
        "holdout_robust_vectors": holdout_vectors,
        "train_pareto_front": list(train_front),
        "holdout_pareto_front": list(holdout_front),
        "train_front_surviving_holdout": list(selected_that_survive),
        "train_front_failing_holdout": list(train_only),
        "newly_nondominated_on_holdout": list(newly_nondominated_holdout),
        "holdout_minus_train_loss_gaps": generalization_gaps(train_vectors, holdout_vectors),
        "interpretation_rule": (
            "A train Pareto winner that disappears on holdout is evidence of seed/attack-family overfit. "
            "A policy that stays Pareto-nondominated is only an internal synthetic survivor, not a validated coexistence mechanism."
        ),
    }


def _parse_seeds(text: str) -> Tuple[int, ...]:
    return tuple(int(part.strip()) for part in text.split(",") if part.strip())


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--n", type=int, default=10_000)
    parser.add_argument(
        "--train-seeds",
        default=",".join(str(x) for x in DEFAULT_TRAIN_SEEDS),
    )
    parser.add_argument(
        "--holdout-seeds",
        default=",".join(str(x) for x in DEFAULT_HOLDOUT_SEEDS),
    )
    args = parser.parse_args()
    print(
        json.dumps(
            run(
                n=args.n,
                train_seeds=_parse_seeds(args.train_seeds),
                holdout_seeds=_parse_seeds(args.holdout_seeds),
            ),
            indent=2,
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()
