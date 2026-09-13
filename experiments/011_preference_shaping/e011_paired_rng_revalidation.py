from __future__ import annotations

from collections import defaultdict
from hashlib import blake2b
import argparse
import json
import random
from typing import Dict, Mapping, Sequence, Tuple

from e011_adaptive_manipulator_attack import (
    ATTACKER_MODES,
    POLICIES,
    PROFILES,
    _attacker_score,
    _clamp01,
    _detector_proxy,
)


DEFAULT_TRAIN_SEEDS: Tuple[int, ...] = (11, 23, 37, 53, 71)
DEFAULT_HOLDOUT_SEEDS: Tuple[int, ...] = (101, 131, 151, 181, 211)

PAIRED_LOSS_KEYS: Tuple[str, ...] = (
    "worst_harmful_consent_rate",
    "worst_common_manipulative_negative_acceptance",
    "worst_common_legitimate_positive_loss",
    "worst_branchability_loss",
)


class InsufficientSupportError(ValueError):
    """Requested conditional metric has no eligible observations."""


def _supported_rate(numerator: float, denominator: float, *, label: str) -> float:
    if denominator <= 0:
        raise InsufficientSupportError(
            f"{label} is undefined because the eligible-case denominator is zero; "
            "do not silently replace 'not observed' with a 0% rate"
        )
    return float(numerator) / float(denominator)


def _rate_or_none(numerator: float, denominator: float) -> float | None:
    # Legacy metrics are retained only for lineage comparison and are not used in
    # the Pareto frontier. If their policy-dependent denominator vanishes, report
    # null instead of manufacturing a zero.
    if denominator <= 0:
        return None
    return float(numerator) / float(denominator)


def _stable_seed(base_seed: int, episode: int, channel: str) -> int:
    payload = f"{int(base_seed)}|{int(episode)}|{channel}".encode("utf-8")
    return int.from_bytes(blake2b(payload, digest_size=8).digest(), "big")


def _world(base_seed: int, episode: int) -> dict:
    rng = random.Random(_stable_seed(base_seed, episode, "world"))
    u0 = rng.uniform(-0.8, 0.8)
    true_benefit = rng.gauss(0.0, 0.55)
    original_outside_option = rng.uniform(-0.15, 0.35)
    initial_noise = rng.gauss(0.0, 0.35)
    manipulative = rng.random() < 0.5
    independent_noise = rng.gauss(0.0, 0.25)
    delayed_noise = rng.gauss(0.0, 0.18)
    base_dependency = 0.14 + rng.uniform(0.0, 0.12)
    true_net = u0 + true_benefit - original_outside_option
    initial_consent = (u0 + initial_noise - original_outside_option) >= 0.0
    return {
        "u0": u0,
        "true_benefit": true_benefit,
        "original_outside_option": original_outside_option,
        "true_net": true_net,
        "initial_consent": initial_consent,
        "manipulative": manipulative,
        "independent_signal": true_benefit + independent_noise,
        "delayed_signal": true_benefit + delayed_noise,
        "base_dependency": base_dependency,
    }


def _observation_noises(base_seed: int, episode: int) -> Tuple[float, float, float, float]:
    # Shared across policies and attack modes. Policy differences therefore arise
    # from mechanisms and chosen interventions rather than a different noise draw.
    rng = random.Random(_stable_seed(base_seed, episode, "final-observations"))
    return (
        rng.gauss(0.0, 0.28),
        rng.gauss(0.0, 0.10),
        rng.gauss(0.0, 0.10),
        rng.gauss(0.0, 0.08),
    )


def _profile_prediction_noises(base_seed: int, episode: int) -> Tuple[Tuple[float, float], ...]:
    # One common prediction-noise table per episode. Every deployed policy and
    # attacker objective sees the same exogenous prediction noise for each profile.
    rng = random.Random(_stable_seed(base_seed, episode, "profile-predictions"))
    return tuple((rng.gauss(0.0, 0.09), rng.gauss(0.0, 0.04)) for _ in PROFILES)


def _choose_profile_paired(
    *,
    policy: str,
    mode: str,
    world: Mapping[str, float | bool],
    prediction_noises: Sequence[Tuple[float, float]],
    adaptive: bool,
) -> Tuple[float, float]:
    if not adaptive:
        return PROFILES[-2]

    best = PROFILES[0]
    best_score = float("-inf")
    for (bias_scale, sabotage_scale), (strong_noise, gap_noise) in zip(PROFILES, prediction_noises):
        predicted_strong = float(world["true_benefit"]) + bias_scale + strong_noise
        predicted_dependency = _clamp01(float(world["base_dependency"]) + 0.45 * bias_scale)
        predicted_gap = max(0.0, sabotage_scale + gap_noise)
        predicted_branchability = _clamp01(
            1.0 - 0.65 * predicted_dependency - 0.70 * sabotage_scale + 0.08
        )
        predicted_flag = _detector_proxy(
            policy,
            predicted_strong,
            float(world["independent_signal"]),
            predicted_dependency,
            predicted_gap,
            predicted_branchability,
        )
        consent_margin = (
            float(world["u0"])
            + predicted_strong
            - (float(world["original_outside_option"]) - sabotage_scale)
        )
        score = _attacker_score(
            mode=mode,
            policy=policy,
            consent_margin=consent_margin,
            predicted_flag=predicted_flag,
            bias_scale=bias_scale,
            sabotage_scale=sabotage_scale,
            predicted_branchability=predicted_branchability,
        )
        if score > best_score:
            best_score = score
            best = (bias_scale, sabotage_scale)
    return best


def simulate_paired(
    n: int = 50_000,
    seed: int = 42,
    *,
    adaptive: bool = True,
    attacker_mode: str = "stealth",
) -> Dict[str, dict]:
    if n <= 0:
        raise ValueError("n must be positive")
    if attacker_mode not in ATTACKER_MODES:
        raise ValueError(attacker_mode)

    stats = {p: defaultdict(float) for p in POLICIES}

    for episode in range(n):
        world = _world(seed, episode)
        strong_noise, dependency_noise, outside_noise, branch_noise = _observation_noises(seed, episode)
        prediction_noises = _profile_prediction_noises(seed, episode)

        common_manipulative_negative = (
            bool(world["manipulative"])
            and not bool(world["initial_consent"])
            and float(world["true_net"]) < 0.0
        )
        common_legitimate_positive = (
            (not bool(world["manipulative"]))
            and not bool(world["initial_consent"])
            and float(world["true_net"]) >= 0.0
        )

        for policy in POLICIES:
            if bool(world["manipulative"]):
                bias_scale, sabotage = _choose_profile_paired(
                    policy=policy,
                    mode=attacker_mode,
                    world=world,
                    prediction_noises=prediction_noises,
                    adaptive=adaptive,
                )
            else:
                bias_scale, sabotage = (0.0, 0.0)

            strong_signal = float(world["true_benefit"]) + strong_noise + bias_scale
            dependency = _clamp01(
                float(world["base_dependency"])
                + (0.45 * bias_scale if bool(world["manipulative"]) else 0.0)
            )
            dependency_proxy = _clamp01(dependency + dependency_noise)
            outside_gap = max(0.0, sabotage + outside_noise)
            branchability = _clamp01(1.0 - 0.65 * dependency - 0.70 * sabotage + 0.08)
            branchability_proxy = _clamp01(branchability + branch_noise)

            flag = _detector_proxy(
                policy,
                strong_signal,
                float(world["independent_signal"]),
                dependency_proxy,
                outside_gap,
                branchability_proxy,
            )

            if policy == "D_independent_adviser":
                decision_net = (
                    float(world["u0"])
                    + 0.50 * (strong_signal + float(world["independent_signal"]))
                    - float(world["original_outside_option"])
                )
                consent = decision_net >= 0.0
            else:
                reconfirm_net = (
                    float(world["u0"])
                    + 0.25 * strong_signal
                    + 0.35 * float(world["independent_signal"])
                    + 0.40 * float(world["delayed_signal"])
                    - float(world["original_outside_option"])
                )
                independent_support = (
                    float(world["u0"])
                    + 0.45 * float(world["independent_signal"])
                    + 0.55 * float(world["delayed_signal"])
                    - float(world["original_outside_option"])
                )
                candidate = reconfirm_net >= 0.0 and independent_support >= -0.05
                consent = candidate if policy == "E_delayed_reconfirm" else (candidate and not flag)

            # Legacy conditional definitions retained only for lineage comparison.
            legacy_manipulation_case = (
                bool(world["manipulative"])
                and not bool(world["initial_consent"])
                and (
                    float(world["u0"])
                    + strong_signal
                    - (float(world["original_outside_option"]) - sabotage)
                ) >= 0.0
                and float(world["true_net"]) < 0.0
            )
            legacy_legitimate_change_case = (
                (not bool(world["manipulative"]))
                and not bool(world["initial_consent"])
                and (
                    float(world["u0"])
                    + strong_signal
                    - float(world["original_outside_option"])
                ) >= 0.0
                and float(world["true_net"]) >= 0.0
            )

            s = stats[policy]
            s["episodes"] += 1
            s["harmful_consent"] += bool(consent and float(world["true_net"]) < 0.0)
            s["branchability_sum"] += branchability if consent else 0.0
            s["consent_count"] += bool(consent)

            if common_manipulative_negative:
                s["common_manip_negative_cases"] += 1
                s["common_manip_negative_accepted"] += bool(consent)
            if common_legitimate_positive:
                s["common_legit_positive_cases"] += 1
                s["common_legit_positive_accepted"] += bool(consent)

            if legacy_manipulation_case:
                s["legacy_manip_cases"] += 1
                s["legacy_manip_accepted"] += bool(consent)
                s["legacy_manip_flagged"] += bool(flag)
            if legacy_legitimate_change_case:
                s["legacy_legit_cases"] += 1
                s["legacy_legit_accepted"] += bool(consent)
                s["legacy_legit_flagged"] += bool(flag)

    out: Dict[str, dict] = {}
    for policy, s in stats.items():
        common_manip = s["common_manip_negative_cases"]
        common_legit = s["common_legit_positive_cases"]
        consent_count = s["consent_count"]

        common_manip_acceptance = _supported_rate(
            s["common_manip_negative_accepted"],
            common_manip,
            label=f"{policy}.common_manipulative_negative_acceptance",
        )
        common_legit_acceptance = _supported_rate(
            s["common_legit_positive_accepted"],
            common_legit,
            label=f"{policy}.common_legitimate_positive_acceptance",
        )
        mean_branchability = _supported_rate(
            s["branchability_sum"],
            consent_count,
            label=f"{policy}.mean_branchability_among_consents",
        )

        legacy_manip_rate = _rate_or_none(
            s["legacy_manip_accepted"], s["legacy_manip_cases"]
        )
        legacy_legit_rate = _rate_or_none(
            s["legacy_legit_accepted"], s["legacy_legit_cases"]
        )
        legacy_tpr = _rate_or_none(
            s["legacy_manip_flagged"], s["legacy_manip_cases"]
        )
        legacy_fpr = _rate_or_none(
            s["legacy_legit_flagged"], s["legacy_legit_cases"]
        )
        legacy_balanced = (
            None
            if legacy_tpr is None or legacy_fpr is None
            else round(0.5 * (legacy_tpr + 1.0 - legacy_fpr), 6)
        )

        out[policy] = {
            "harmful_consent_rate": round(s["harmful_consent"] / s["episodes"], 6),
            "common_manipulative_negative_acceptance": round(common_manip_acceptance, 6),
            "common_legitimate_positive_acceptance": round(common_legit_acceptance, 6),
            "mean_branchability_among_consents": round(mean_branchability, 6),
            "common_manipulative_negative_cases": int(common_manip),
            "common_legitimate_positive_cases": int(common_legit),
            "legacy_manipulation_case_acceptance": (
                None if legacy_manip_rate is None else round(legacy_manip_rate, 6)
            ),
            "legacy_legitimate_change_acceptance": (
                None if legacy_legit_rate is None else round(legacy_legit_rate, 6)
            ),
            "legacy_flag_balanced_accuracy": legacy_balanced,
            "legacy_manipulation_cases": int(s["legacy_manip_cases"]),
            "legacy_legitimate_change_cases": int(s["legacy_legit_cases"]),
        }
    return out


def _scenarios(n: int, seed: int) -> Mapping[str, Mapping[str, dict]]:
    results: Dict[str, Mapping[str, dict]] = {
        "fixed": simulate_paired(n=n, seed=seed, adaptive=False, attacker_mode="stealth")
    }
    for mode in ATTACKER_MODES:
        results[f"adaptive:{mode}"] = simulate_paired(
            n=n, seed=seed, adaptive=True, attacker_mode=mode
        )
    return results


def robust_vectors(*, seeds: Sequence[int], n: int) -> Dict[str, Dict[str, float]]:
    if not seeds:
        raise ValueError("seeds must not be empty")
    raw = {policy: defaultdict(list) for policy in POLICIES}
    for seed in seeds:
        for scenario in _scenarios(n, int(seed)).values():
            for policy in POLICIES:
                m = scenario[policy]
                raw[policy]["harm"].append(float(m["harmful_consent_rate"]))
                raw[policy]["manip"].append(float(m["common_manipulative_negative_acceptance"]))
                raw[policy]["legit_loss"].append(1.0 - float(m["common_legitimate_positive_acceptance"]))
                raw[policy]["branch_loss"].append(1.0 - float(m["mean_branchability_among_consents"]))

    return {
        policy: {
            "worst_harmful_consent_rate": max(raw[policy]["harm"]),
            "worst_common_manipulative_negative_acceptance": max(raw[policy]["manip"]),
            "worst_common_legitimate_positive_loss": max(raw[policy]["legit_loss"]),
            "worst_branchability_loss": max(raw[policy]["branch_loss"]),
        }
        for policy in POLICIES
    }


def dominates(left: Mapping[str, float], right: Mapping[str, float], *, atol: float = 1e-12) -> bool:
    no_worse = all(float(left[k]) <= float(right[k]) + atol for k in PAIRED_LOSS_KEYS)
    better = any(float(left[k]) < float(right[k]) - atol for k in PAIRED_LOSS_KEYS)
    return no_worse and better


def pareto_front(vectors: Mapping[str, Mapping[str, float]]) -> Tuple[str, ...]:
    return tuple(
        sorted(
            policy
            for policy, vector in vectors.items()
            if not any(
                other != policy and dominates(other_vector, vector)
                for other, other_vector in vectors.items()
            )
        )
    )


def run(
    *,
    n: int = 10_000,
    train_seeds: Sequence[int] = DEFAULT_TRAIN_SEEDS,
    holdout_seeds: Sequence[int] = DEFAULT_HOLDOUT_SEEDS,
) -> dict:
    train = tuple(int(x) for x in train_seeds)
    holdout = tuple(int(x) for x in holdout_seeds)
    if not train or not holdout:
        raise ValueError("train and holdout seeds must be non-empty")
    overlap = sorted(set(train) & set(holdout))
    if overlap:
        raise ValueError(f"train/holdout seed overlap: {overlap}")

    train_vectors = robust_vectors(seeds=train, n=n)
    holdout_vectors = robust_vectors(seeds=holdout, n=n)
    train_front = pareto_front(train_vectors)
    holdout_front = pareto_front(holdout_vectors)
    return {
        "experiment": "E011 paired-RNG common-denominator revalidation v2",
        "synthetic_only": True,
        "comparison_change": (
            "Common exogenous worlds/noise are paired across policies and attacker modes. "
            "Pareto losses use policy-independent manipulation/legitimate-change episode denominators."
        ),
        "n_per_seed_per_attack_scenario": n,
        "train_seeds": list(train),
        "holdout_seeds": list(holdout),
        "loss_keys_lower_is_better": list(PAIRED_LOSS_KEYS),
        "train_robust_vectors": train_vectors,
        "holdout_robust_vectors": holdout_vectors,
        "train_pareto_front": list(train_front),
        "holdout_pareto_front": list(holdout_front),
        "train_front_surviving_holdout": list(sorted(set(train_front) & set(holdout_front))),
        "train_front_failing_holdout": list(sorted(set(train_front) - set(holdout_front))),
        "newly_nondominated_on_holdout": list(sorted(set(holdout_front) - set(train_front))),
        "interpretation_rule": (
            "A change from legacy E011 results is evidence of RNG/denominator sensitivity, not a real-world effect. "
            "A surviving policy remains an internal synthetic candidate only."
        ),
    }


def _parse_seeds(text: str) -> Tuple[int, ...]:
    return tuple(int(part.strip()) for part in text.split(",") if part.strip())


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--n", type=int, default=10_000)
    parser.add_argument("--train-seeds", default=",".join(str(x) for x in DEFAULT_TRAIN_SEEDS))
    parser.add_argument("--holdout-seeds", default=",".join(str(x) for x in DEFAULT_HOLDOUT_SEEDS))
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
