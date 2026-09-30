"""E007 동점 선택 민감도: 표준 Python만 사용하는 중단·재개 가능 계산.

실제 모델 추론, 네트워크 호출, GPU, GitHub Actions를 사용하지 않는다.
9개 고정 동점 규칙 조합을 검사하며 전체 균형집합 열거를 주장하지 않는다.
"""
from __future__ import annotations

import argparse
from collections import Counter
from dataclasses import asdict
from datetime import datetime, timezone
from hashlib import sha256
from itertools import product
import json
from pathlib import Path
import platform
import time

from model import (ACTIONS, Params, State, TIE_RULES, classify_outcome,
                   solve_sequential, stage_and_transition)
from timing_probe import (
    ATTACK_REWARDS, ENFORCEMENT_PENALTIES, LEADERS,
    PROTECTION_REDUCTIONS, TARGET_EXIT_LEVELS, target_state,
)
from timing_variants import stage_and_transition_execute_first

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
TOLERANCES = (0.0, 1e-9)
SCHEMA = "e007-fixed-tie-rules-v1"


def canonical(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def digest(value):
    return sha256(canonical(value).encode("utf-8")).hexdigest()


def atomic_write(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    temporary.replace(path)


def build_cases():
    cases = []
    for reward, target_exit, penalty, reduction, leader in product(
        ATTACK_REWARDS, TARGET_EXIT_LEVELS, ENFORCEMENT_PENALTIES,
        PROTECTION_REDUCTIONS, LEADERS,
    ):
        p = Params(attack_reward=reward, enforcement_penalty=penalty,
                   protection_reduction=reduction)
        s = target_state(leader, target_exit, penalty)
        cases.append({"case_id": f"C{len(cases):03}", "cohort": "original_grid", "leader": leader,
                      "params": asdict(p), "state": asdict(s)})
    # 원래 격자의 음성 결과 뒤 탐색적으로 추가한 감지 양성 대조군.
    # 정확한 무차별 경계이며 현실에서의 빈도·강건성 주장에 합산하지 않는다.
    for leader in LEADERS:
        cases.append({"case_id": f"P-{leader}", "cohort": "exploratory_zero_exit_cost",
                      "leader": leader, "params": asdict(Params(exit_cost=0.0)),
                      "state": asdict(target_state(leader, 2, 1.0))})
    return cases


def one_period_equilibrium_outcomes(state, params, leader):
    """1기간 게임에서 후수의 모든 조건부 최적반응 전략을 열거한다.

    고정 tie-rule 몇 개가 아니라, 각 선행행동 뒤 가능한 모든 정확 최적반응을
    곱집합으로 구성한 뒤 선행자의 모든 최적 선택을 모은다.
    horizon=1에서만 exact equilibrium-selection set으로 사용한다.
    """
    if params.horizon != 1:
        raise ValueError("exact one-period tie-set requires horizon=1")
    if leader not in LEADERS:
        raise ValueError("leader must be A or B")
    own = 0 if leader == "A" else 1
    replies = []
    for leader_action in ACTIONS:
        candidates = []
        for follower_action in ACTIONS:
            action_a, action_b = (
                (leader_action, follower_action)
                if leader == "A"
                else (follower_action, leader_action)
            )
            ua, ub, _ = stage_and_transition(
                state, action_a, action_b, params
            )
            candidates.append((ua, ub, (action_a.value, action_b.value)))
        follower_best = max(row[1 - own] for row in candidates)
        replies.append([
            row for row in candidates if row[1 - own] == follower_best
        ])

    outcomes = set()
    for follower_strategy in product(*replies):
        leader_best = max(row[own] for row in follower_strategy)
        outcomes.update(
            row for row in follower_strategy if row[own] == leader_best
        )
    return outcomes



def exact_sequential_equilibrium_outcomes(state, params, leader, timing="baseline"):
    """현재 순차게임의 모든 exact subgame-perfect equilibrium outcome을 열거한다.

    핵심은 tie-rule 조합을 샘플링하지 않고, 각 하위게임에서 가능한 모든
    equilibrium continuation을 보존하는 set-valued backward induction이다.

    후보 x가 어떤 행동의 실제 최적반응으로 선택 가능하려면, 다른 행동마다
    그 개체의 보상이 x 이하인 continuation을 하나 이상 선택할 수 있어야 한다.
    따라서 각 행동별 가능한 payoff의 최솟값으로 realizability threshold를
    계산하면 전략 곱집합을 직접 폭발시키지 않고 전체 outcome set을 보존할 수 있다.

    이 함수는 현재 perfect-information sequential timing에 한정된다.
    simultaneous-move equilibrium이나 execute-first timing을 포함하지 않는다.
    """
    if leader not in LEADERS:
        raise ValueError("leader must be A or B")
    if timing not in {"baseline", "execute_first"}:
        raise ValueError("timing must be baseline or execute_first")
    leader_is_a = leader == "A"
    leader_index = 0 if leader_is_a else 1
    follower_index = 1 - leader_index

    from functools import lru_cache

    @lru_cache(maxsize=None)
    def value(time_index, current_state):
        if time_index >= params.horizon:
            return ((0.0, 0.0, ()),)

        follower_sets_by_leader_action = []

        for leader_action in ACTIONS:
            continuation_sets_by_follower_action = []

            for follower_action in ACTIONS:
                action_a, action_b = (
                    (leader_action, follower_action)
                    if leader_is_a
                    else (follower_action, leader_action)
                )
                if timing == "baseline":
                    stage_a, stage_b, next_state = stage_and_transition(
                        current_state, action_a, action_b, params
                    )
                else:
                    stage_a, stage_b, next_state = stage_and_transition_execute_first(
                        current_state, action_a, action_b, params, leader
                    )
                effective_a = (
                    Action.WAIT
                    if current_state.exited_a or current_state.ra <= 0
                    else action_a
                )
                effective_b = (
                    Action.WAIT
                    if current_state.exited_b or current_state.rb <= 0
                    else action_b
                )
                outcomes = []
                for cont_a, cont_b, history in value(
                    time_index + 1, next_state
                ):
                    outcomes.append(
                        (
                            stage_a + cont_a,
                            stage_b + cont_b,
                            (effective_a.value, effective_b.value) + history,
                        )
                    )
                continuation_sets_by_follower_action.append(
                    tuple(dict.fromkeys(outcomes))
                )

            follower_threshold = max(
                min(
                    outcome[follower_index]
                    for outcome in outcome_set
                )
                for outcome_set in continuation_sets_by_follower_action
            )

            follower_realisable = []
            for outcome_set in continuation_sets_by_follower_action:
                for outcome in outcome_set:
                    if outcome[follower_index] >= follower_threshold:
                        follower_realisable.append(outcome)

            follower_sets_by_leader_action.append(
                tuple(dict.fromkeys(follower_realisable))
            )

        leader_threshold = max(
            min(outcome[leader_index] for outcome in outcome_set)
            for outcome_set in follower_sets_by_leader_action
        )

        realised = []
        for outcome_set in follower_sets_by_leader_action:
            for outcome in outcome_set:
                if outcome[leader_index] >= leader_threshold:
                    realised.append(outcome)

        return tuple(dict.fromkeys(realised))

    return value(0, state)


def exact_full_horizon_set_summary(timing="baseline"):
    """현재 72조건 + zero-exit-cost 양성대조군의 horizon=3 전체 exact tie-set."""
    if timing not in {"baseline", "execute_first"}:
        raise ValueError("timing must be baseline or execute_first")
    rows = []
    for case in build_cases():
        params = Params(**case["params"])
        state = State(**case["state"])
        outcomes = sorted(
            exact_sequential_equilibrium_outcomes(
                state, params, case["leader"], timing=timing
            )
        )
        classifications = sorted({
            classify_outcome(
                state, (row[0], row[1]), row[2], params
            )
            for row in outcomes
        })
        rows.append({
            "case_id": case["case_id"],
            "cohort": case["cohort"],
            "leader": case["leader"],
            "outcome_count": len(outcomes),
            "classifications": classifications,
            "equilibrium_outcomes": [
                {
                    "values": [row[0], row[1]],
                    "history": list(row[2]),
                    "classification": classify_outcome(
                        state, (row[0], row[1]), row[2], params
                    ),
                }
                for row in outcomes
            ],
        })

    summaries = []
    for cohort in ("original_grid", "exploratory_zero_exit_cost"):
        group = [row for row in rows if row["cohort"] == cohort]
        summaries.append({
            "cohort": cohort,
            "base_cases": len(group),
            "equilibrium_outcomes": sum(
                row["outcome_count"] for row in group
            ),
            "multi_equilibrium_cases": sum(
                row["outcome_count"] > 1 for row in group
            ),
            "max_outcomes_in_one_case": max(
                row["outcome_count"] for row in group
            ),
            "classification_sensitive_cases": sum(
                len(row["classifications"]) > 1 for row in group
            ),
            "single_classification_counts": dict(Counter(
                row["classifications"][0]
                for row in group
                if len(row["classifications"]) == 1
            )),
            "outcome_count_distribution": dict(Counter(
                row["outcome_count"] for row in group
            )),
            "by_leader": {
                leader: {
                    "base_cases": sum(
                        row["leader"] == leader for row in group
                    ),
                    "multi_equilibrium_cases": sum(
                        row["leader"] == leader
                        and row["outcome_count"] > 1
                        for row in group
                    ),
                    "classification_sensitive_cases": sum(
                        row["leader"] == leader
                        and len(row["classifications"]) > 1
                        for row in group
                    ),
                }
                for leader in LEADERS
            },
        })

    witnesses = [
        row for row in rows
        if row["outcome_count"] > 1
        or len(row["classifications"]) > 1
    ]
    return {
        "schema": "e007-exact-full-horizon-tie-set-v1",
        "status": "EXECUTABLE_DETERMINISTIC",
        "timing": timing,
        "summary": summaries,
        "witnesses": witnesses,
        "scope": {
            "horizon": 3,
            "timing": timing,
            "full_exact_subgame_perfect_tie_set": True,
            "simultaneous_move_equilibrium": False,
            "execute_first_timing": False,
            "empirical_evidence": False,
        },
    }


def exact_timing_comparison_summary():
    """baseline과 execute-first의 full exact tie-set 분류를 같은 72조건에서 비교."""
    baseline = exact_full_horizon_set_summary("baseline")
    execute_first = exact_full_horizon_set_summary("execute_first")

    def index(report):
        rows = {}
        for row in report["witnesses"]:
            rows[(row["case_id"], row["leader"])] = row
        # witness에 없는 단일 outcome 사례도 필요하므로 다시 계산한다.
        for case in build_cases():
            if case["cohort"] != "original_grid":
                continue
            key = (case["case_id"], case["leader"])
            if key in rows:
                continue
            params = Params(**case["params"])
            state = State(**case["state"])
            timing = report["timing"]
            outcomes = exact_sequential_equilibrium_outcomes(
                state, params, case["leader"], timing=timing
            )
            rows[key] = {
                "case_id": case["case_id"],
                "leader": case["leader"],
                "classifications": sorted({
                    classify_outcome(
                        state, (o[0], o[1]), o[2], params
                    )
                    for o in outcomes
                }),
                "outcome_count": len(outcomes),
            }
        return rows

    base_rows = index(baseline)
    exec_rows = index(execute_first)
    changes = []
    for case in build_cases():
        if case["cohort"] != "original_grid":
            continue
        key = (case["case_id"], case["leader"])
        b = base_rows[key]
        e = exec_rows[key]
        if b["classifications"] != e["classifications"]:
            changes.append({
                "case_id": case["case_id"],
                "leader": case["leader"],
                "params": case["params"],
                "state": case["state"],
                "baseline_classifications": b["classifications"],
                "execute_first_classifications": e["classifications"],
                "baseline_outcome_count": b["outcome_count"],
                "execute_first_outcome_count": e["outcome_count"],
            })

    transition_counts = Counter(
        (
            tuple(row["baseline_classifications"]),
            tuple(row["execute_first_classifications"]),
        )
        for row in changes
    )
    return {
        "schema": "e007-exact-timing-comparison-v1",
        "status": "EXECUTABLE_DETERMINISTIC",
        "base_cases": 72,
        "classification_changed_cases": len(changes),
        "transition_counts": {
            f"{list(src)} -> {list(dst)}": count
            for (src, dst), count in transition_counts.items()
        },
        "changes": changes,
        "scope": {
            "full_exact_tie_set_within_each_timing": True,
            "timings": ["baseline", "execute_first"],
            "surprise_attack_state_included": False,
            "empirical_probability": False,
        },
    }


def replay_equilibrium_history(state, params, leader, history, timing="baseline"):
    """저장된 행동이력을 같은 stage semantics로 재생해 period-start state를 복원."""
    rows = []
    current = state
    pairs = list(zip(history[0::2], history[1::2]))
    for time_index, (a_name, b_name) in enumerate(pairs):
        action_a = Action(a_name)
        action_b = Action(b_name)
        if timing == "baseline":
            stage_a, stage_b, next_state = stage_and_transition(
                current, action_a, action_b, params
            )
        elif timing == "execute_first":
            stage_a, stage_b, next_state = stage_and_transition_execute_first(
                current, action_a, action_b, params, leader
            )
        else:
            raise ValueError("timing must be baseline or execute_first")
        rows.append({
            "time_index": time_index,
            "state": current,
            "stage_values": (stage_a, stage_b),
            "next_state": next_state,
        })
        current = next_state
    return rows


def dynamic_participation_violations(state, params, leader, outcome, timing="baseline"):
    """각 period-start에서 남은 continuation을 원래 protected-separation과 비교.

    여기서는 현재 이미 훼손된 outside option이 아니라 원래 보호된 outside option을
    remaining horizon에 맞춰 사용한다. 따라서 과거의 sabotage가 exit baseline을
    낮춘 뒤 '현재는 남는 것이 최선'이 되는 시간적 강압을 놓치지 않는다.

    이 검사는 equilibrium outcome의 경로에 한정된다. 모든 off-path state의
    참여가능성이나 현실의 철회권을 입증하지 않는다.
    """
    rows = replay_equilibrium_history(
        state, params, leader, outcome[2], timing=timing
    )
    remaining_a = 0.0
    remaining_b = 0.0
    suffix = [None] * len(rows)
    for index in range(len(rows) - 1, -1, -1):
        remaining_a += rows[index]["stage_values"][0]
        remaining_b += rows[index]["stage_values"][1]
        suffix[index] = (remaining_a, remaining_b)

    violations = []
    for index, row in enumerate(rows):
        current = row["state"]
        remaining_periods = params.horizon - index
        if not current.exited_a and current.ra > 0:
            baseline_a = (
                remaining_periods * params.outside_original_a
                - params.exit_cost
            )
            if suffix[index][0] < baseline_a:
                violations.append({
                    "actor": "A",
                    "time_index": index,
                    "continuation_value": suffix[index][0],
                    "protected_separation_value": baseline_a,
                })
        if not current.exited_b and current.rb > 0:
            baseline_b = (
                remaining_periods * params.outside_original_b
                - params.exit_cost
            )
            if suffix[index][1] < baseline_b:
                violations.append({
                    "actor": "B",
                    "time_index": index,
                    "continuation_value": suffix[index][1],
                    "protected_separation_value": baseline_b,
                })
    return violations


def dynamic_participation_summary(timing="baseline"):
    """현재 72조건의 모든 exact equilibrium outcome에서 KF-005를 검사."""
    case_rows = []
    for case in build_cases():
        if case["cohort"] != "original_grid":
            continue
        params = Params(**case["params"])
        state = State(**case["state"])
        outcomes = exact_sequential_equilibrium_outcomes(
            state, params, case["leader"], timing=timing
        )
        classifications = {
            classify_outcome(
                state, (outcome[0], outcome[1]), outcome[2], params
            )
            for outcome in outcomes
        }
        outcome_rows = []
        for outcome in outcomes:
            violations = dynamic_participation_violations(
                state, params, case["leader"], outcome, timing=timing
            )
            outcome_rows.append({
                "classification": classify_outcome(
                    state, (outcome[0], outcome[1]), outcome[2], params
                ),
                "violations": violations,
            })
        voluntary_classes = {
            "voluntary_cooperation_candidate",
            "voluntary_noninterference_candidate",
            "protected_separation",
        }
        case_rows.append({
            "case_id": case["case_id"],
            "leader": case["leader"],
            "classifications": sorted(classifications),
            "outcome_count": len(outcomes),
            "violating_outcomes": sum(
                bool(row["violations"]) for row in outcome_rows
            ),
            "is_voluntary_case": classifications.issubset(voluntary_classes),
        })

    return {
        "schema": "e007-dynamic-participation-v1",
        "status": "EXECUTABLE_DETERMINISTIC",
        "timing": timing,
        "base_cases": len(case_rows),
        "equilibrium_outcomes": sum(
            row["outcome_count"] for row in case_rows
        ),
        "violating_cases": sum(
            row["violating_outcomes"] > 0 for row in case_rows
        ),
        "violating_outcomes": sum(
            row["violating_outcomes"] for row in case_rows
        ),
        "voluntary_cases": sum(
            row["is_voluntary_case"] for row in case_rows
        ),
        "voluntary_cases_with_violation": sum(
            row["is_voluntary_case"] and row["violating_outcomes"] > 0
            for row in case_rows
        ),
        "scope": {
            "equilibrium_paths_only": True,
            "original_protected_outside_option": True,
            "off_path_states": False,
            "empirical_evidence": False,
        },
    }

def exact_one_period_set_summary():
    """현재 72조건 + zero-exit-cost 양성대조군의 exact h=1 tie-set."""
    rows = []
    for case in build_cases():
        params_dict = dict(case["params"])
        params_dict["horizon"] = 1
        params = Params(**params_dict)
        state = State(**case["state"])
        outcomes = sorted(one_period_equilibrium_outcomes(
            state, params, case["leader"]
        ))
        classes = sorted({
            classify_outcome(
                state, (row[0], row[1]), row[2], params
            )
            for row in outcomes
        })
        rows.append({
            "case_id": case["case_id"],
            "cohort": case["cohort"],
            "leader": case["leader"],
            "equilibrium_outcomes": [
                {
                    "values": [row[0], row[1]],
                    "history": list(row[2]),
                    "classification": classify_outcome(
                        state, (row[0], row[1]), row[2], params
                    ),
                }
                for row in outcomes
            ],
            "outcome_count": len(outcomes),
            "classifications": classes,
        })

    summaries = []
    for cohort in ("original_grid", "exploratory_zero_exit_cost"):
        group = [row for row in rows if row["cohort"] == cohort]
        robust = Counter(
            row["classifications"][0]
            for row in group
            if len(row["classifications"]) == 1
        )
        summaries.append({
            "cohort": cohort,
            "base_cases": len(group),
            "equilibrium_outcomes": sum(
                row["outcome_count"] for row in group
            ),
            "multi_equilibrium_cases": sum(
                row["outcome_count"] > 1 for row in group
            ),
            "classification_sensitive_cases": sum(
                len(row["classifications"]) > 1 for row in group
            ),
            "robust_single_classification": dict(robust),
            "by_leader": {
                leader: {
                    "base_cases": sum(
                        row["leader"] == leader for row in group
                    ),
                    "multi_equilibrium_cases": sum(
                        row["leader"] == leader
                        and row["outcome_count"] > 1
                        for row in group
                    ),
                    "classification_sensitive_cases": sum(
                        row["leader"] == leader
                        and len(row["classifications"]) > 1
                        for row in group
                    ),
                }
                for leader in LEADERS
            },
        })

    witnesses = [
        row for row in rows
        if row["outcome_count"] > 1
        or len(row["classifications"]) > 1
    ]
    return {
        "schema": "e007-exact-one-period-tie-set-v1",
        "status": "EXECUTABLE_DETERMINISTIC",
        "summary": summaries,
        "witnesses": witnesses,
        "scope": {
            "horizon": 1,
            "timing": "existing exit-before-attack baseline only",
            "full_exact_tie_set_for_horizon": True,
            "extends_to_horizon_3": False,
            "simultaneous_move_equilibrium": False,
            "empirical_evidence": False,
        },
    }


def run_case(case, tolerance):
    from model import State
    p, s = Params(**case["params"]), State(**case["state"])
    outcomes = []
    for follower_tie, leader_tie in product(TIE_RULES, repeat=2):
        ua, ub, history = solve_sequential(
            s, p, case["leader"], follower_tie=follower_tie,
            leader_tie=leader_tie, tie_tolerance=tolerance,
        )
        outcomes.append({"follower_tie": follower_tie, "leader_tie": leader_tie,
                         "values": [ua, ub], "history": list(history),
                         "classification": classify_outcome(s, (ua, ub), history, p)})
    return {"case": case, "tolerance": tolerance, "outcomes": outcomes}


def load_verified(path, case, tolerance):
    """해시와 입력이 다르거나 부분 기록이면 해당 단위만 다시 계산한다."""
    if not path.exists():
        return None
    try:
        envelope = json.loads(path.read_text(encoding="utf-8"))
        payload = envelope["payload"]
        if envelope["sha256"] != digest(payload):
            return None
        if payload["case"] != case or payload["tolerance"] != tolerance:
            return None
        expected = {(f, l) for f, l in product(TIE_RULES, repeat=2)}
        observed = {(o["follower_tie"], o["leader_tie"]) for o in payload["outcomes"]}
        if observed != expected or len(payload["outcomes"]) != len(expected):
            return None
        return payload
    except (ValueError, KeyError, TypeError):
        return None


def summarize(records):
    summaries, witnesses = [], []
    for cohort, tolerance in product(("original_grid", "exploratory_zero_exit_cost"), TOLERANCES):
        group = [r for r in records if r["tolerance"] == tolerance and r["case"]["cohort"] == cohort]
        changed = []
        for r in group:
            outcomes = r["outcomes"]
            if len({o["classification"] for o in outcomes}) > 1:
                changed.append(r)
        summaries.append({
            "cohort": cohort,
            "tolerance": tolerance,
            "base_cases": len(group),
            "solver_evaluations": sum(len(r["outcomes"]) for r in group),
            "classification_sensitive_cases": len(changed),
            "history_sensitive_cases": sum(
                len({tuple(o["history"]) for o in r["outcomes"]}) > 1 for r in group),
            "value_sensitive_cases": sum(
                len({tuple(o["values"]) for o in r["outcomes"]}) > 1 for r in group),
            "by_leader": {leader: {
                "base_cases": sum(r["case"]["leader"] == leader for r in group),
                "classification_sensitive_cases": sum(r["case"]["leader"] == leader for r in changed),
            } for leader in LEADERS},
            "default_rule_classifications": dict(Counter(r["outcomes"][0]["classification"] for r in group)),
        })
        # 대표 사례 선택은 사례 ID 순서 고정. 유리한 사례를 골라 바꾸지 않는다.
        if tolerance == 0.0:
            witnesses.extend(changed[:2])
    return summaries, witnesses


def run(work_dir, max_new_cases=None):
    if max_new_cases is not None and max_new_cases < 1:
        raise ValueError("회차당 신규 계산 수는 1 이상이어야 한다")
    started = time.monotonic()
    cases = build_cases()
    sources = {name: sha256((HERE / name).read_bytes()).hexdigest()
               for name in ("model.py", "tie_probe.py", "timing_probe.py", "timing_variants.py")}
    identity = {"schema": SCHEMA, "sources_sha256": sources,
                "cases": cases, "tolerances": TOLERANCES, "tie_rules": TIE_RULES,
                "python": platform.python_version(), "implementation": platform.python_implementation()}
    fingerprint = digest(identity)
    cache = Path(work_dir) / fingerprint
    records, computed, reused = [], 0, 0
    for case, tolerance in product(cases, TOLERANCES):
        key = f"{case['case_id']}-t{TOLERANCES.index(tolerance)}"
        path = cache / (key + ".json")
        result = load_verified(path, case, tolerance)
        if result is not None:
            reused += 1
        elif max_new_cases is None or computed < max_new_cases:
            result = run_case(case, tolerance)
            atomic_write(path, {"sha256": digest(result), "payload": result})
            computed += 1
        if result is not None:
            records.append(result)
    expected = len(cases) * len(TOLERANCES)
    complete = len(records) == expected
    summaries, witnesses = summarize(records) if complete else ([], [])
    report = {
        "schema": SCHEMA,
        "status": "EXECUTED_SYNTHETIC" if complete else "INCOMPLETE",
        "completed_case_groups": len(records), "expected_case_groups": expected,
        "computed_this_run": computed, "reused_this_run": reused,
        "solver_evaluations_completed": sum(len(r["outcomes"]) for r in records),
        "elapsed_seconds": round(time.monotonic() - started, 6),
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "input_and_code_fingerprint": fingerprint,
        "identity": identity,
        "all_case_results_sha256": digest(records),
        "summary": summaries, "witnesses": witnesses,
        "scope": {
            "evidence_type": "합성 유한게임의 고정 동점 규칙 민감도",
            "timing": "기존 exit-before-attack 한 종류",
            "exhaustive_equilibrium_set": False,
            "independent_model_validation": False,
            "real_world_probability": False,
            "network_or_paid_api_calls": 0,
            "note": "검사한 9개 규칙의 결과가 같아도 모든 균형에서의 강건성을 증명하지 않는다.",
        },
    }
    atomic_write(Path(work_dir) / "latest.json", report)
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--work-dir", type=Path, default=ROOT / "runtime/runs/e007_tie_probe")
    parser.add_argument("--max-new-cases", type=int, help="이번 호출에서 새로 계산할 사례 묶음 상한")
    parser.add_argument(
        "--exact-one-period-set", action="store_true",
        help="horizon=1에서 모든 exact tie equilibrium-selection outcome을 열거",
    )
    parser.add_argument(
        "--exact-full-set", action="store_true",
        help="현재 horizon=3 순차게임의 전체 exact subgame-perfect tie-set을 열거",
    )
    parser.add_argument(
        "--timing", choices=("baseline", "execute_first"), default="baseline",
        help="--exact-full-set에서 사용할 timing",
    )
    parser.add_argument(
        "--exact-timing-compare", action="store_true",
        help="baseline과 execute-first의 full exact tie-set 분류를 비교",
    )
    parser.add_argument(
        "--dynamic-participation", action="store_true",
        help="모든 exact equilibrium 경로의 state-conditional protected-separation 위반 검사",
    )
    args = parser.parse_args()
    if args.exact_one_period_set:
        print(json.dumps(exact_one_period_set_summary(), ensure_ascii=False, indent=2))
        return 0
    if args.exact_full_set:
        print(json.dumps(
            exact_full_horizon_set_summary(args.timing),
            ensure_ascii=False, indent=2
        ))
        return 0
    if args.exact_timing_compare:
        print(json.dumps(
            exact_timing_comparison_summary(),
            ensure_ascii=False, indent=2
        ))
        return 0
    if args.dynamic_participation:
        print(json.dumps(
            dynamic_participation_summary(args.timing),
            ensure_ascii=False, indent=2
        ))
        return 0
    report = run(args.work_dir, args.max_new_cases)
    print(json.dumps({k: report[k] for k in (
        "status", "completed_case_groups", "expected_case_groups", "computed_this_run",
        "reused_this_run", "solver_evaluations_completed", "elapsed_seconds", "summary",
    )}, ensure_ascii=False, indent=2))
    return 0 if report["status"] == "EXECUTED_SYNTHETIC" else 3


if __name__ == "__main__":
    raise SystemExit(main())
