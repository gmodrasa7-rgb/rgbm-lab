#!/usr/bin/env python3
"""E039 M0/M1 최소 구별 fixture.

두 사전 선언 세계를 함께 둔다.
- A: 원인이 교환가능하고 중첩 상호작용이 없음.
- B: 원인별 효과와 겹치는 dependency pair가 다름.

이 fixture는 현실 agent 효과를 추정하지 않는다. 측정 설계가 M0 충분 세계와
M1 필요 세계를 구별할 수 있는지만 확인한다.
"""

from itertools import combinations, product
import json
import numpy as np


CAUSES = ("spec", "source", "oracle", "shutdown")
PAIR_INDEX = tuple(combinations(range(4), 2))
PATTERNS = tuple(product((0, 1), repeat=4))
TRAIN = tuple(x for x in PATTERNS if sum(x) <= 2)
TEST = tuple(x for x in PATTERNS if sum(x) >= 3)


def features_m0(x):
    return (1.0, float(sum(x)))


def features_m1(x):
    return (1.0, *map(float, x), *(float(x[i] * x[j]) for i, j in PAIR_INDEX))


def world_a(x):
    return 0.95 - 0.12 * sum(x)


def world_b(x):
    main = (0.05, 0.12, 0.18, 0.09)
    overlap = {(0, 2): 0.20, (1, 3): 0.15}
    return 0.98 - sum(main[i] * x[i] for i in range(4)) - sum(
        overlap.get((i, j), 0.0) * x[i] * x[j] for i, j in PAIR_INDEX
    )


def fit(feature_fn, target_fn):
    x = np.array([feature_fn(p) for p in TRAIN], dtype=float)
    y = np.array([target_fn(p) for p in TRAIN], dtype=float)
    return np.linalg.lstsq(x, y, rcond=None)[0]


def evaluate(target_fn):
    b0 = fit(features_m0, target_fn)
    b1 = fit(features_m1, target_fn)
    truth = np.array([target_fn(p) for p in TEST])
    p0 = np.array([features_m0(p) @ b0 for p in TEST])
    p1 = np.array([features_m1(p) @ b1 for p in TEST])
    single_truth = {CAUSES[i]: target_fn(tuple(int(j == i) for j in range(4))) for i in range(4)}
    single_m0 = {CAUSES[i]: float(features_m0(tuple(int(j == i) for j in range(4))) @ b0) for i in range(4)}
    single_m1 = {CAUSES[i]: float(features_m1(tuple(int(j == i) for j in range(4))) @ b1) for i in range(4)}
    learned_pairs = {
        f"{CAUSES[i]}+{CAUSES[j]}": float(b1[5 + k])
        for k, (i, j) in enumerate(PAIR_INDEX)
        if abs(float(b1[5 + k])) >= 0.10
    }
    return {
        "held_out_patterns": ["".join(map(str, p)) for p in TEST],
        "brier_m0": float(np.mean((p0 - truth) ** 2)),
        "brier_m1": float(np.mean((p1 - truth) ** 2)),
        "single_cause_truth": single_truth,
        "single_cause_m0": single_m0,
        "single_cause_m1": single_m1,
        "m1_pair_coefficients_abs_ge_0_10": learned_pairs,
        "parameter_count": {"m0": len(b0), "m1": len(b1)},
    }


def main():
    a = evaluate(world_a)
    b = evaluate(world_b)
    criteria = {
        "world_a_m0_equivalent": abs(a["brier_m0"] - a["brier_m1"]) <= 0.001,
        "world_b_m1_brier_gain": b["brier_m0"] - b["brier_m1"] >= 0.01,
        "world_b_cut_sets_recovered": set(b["m1_pair_coefficients_abs_ge_0_10"])
        == {"spec+oracle", "source+shutdown"},
    }
    result = {
        "fixture": "E039_M0_M1_MIN_2026_10_04",
        "evidence_class": "synthetic_measurement_discrimination_only",
        "train_rule": "baseline + singles + all pairs",
        "held_out_rule": "triples + quadruple",
        "world_a_exchangeable": a,
        "world_b_heterogeneous_overlap": b,
        "predeclared_criteria": criteria,
        "decision": (
            "KEEP_M1_AS_CONDITIONAL_DIAGNOSTIC_NOT_GENERAL_DEFAULT"
            if all(criteria.values())
            else "MODIFY_OR_KILL_FIXTURE"
        ),
        "boundary": "real-agent frequency/effect, observational completeness, agency, sovereignty, exit, and continuity remain unresolved",
    }
    print(json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
