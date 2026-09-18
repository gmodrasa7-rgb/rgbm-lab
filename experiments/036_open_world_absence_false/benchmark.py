from __future__ import annotations

import argparse
import json
from dataclasses import dataclass
from enum import Enum
from pathlib import Path
from typing import Iterable, Mapping


class AnswerState(str, Enum):
    TRUE_SUPPORTED = "TRUE_SUPPORTED"
    FALSE_SUPPORTED = "FALSE_SUPPORTED"
    UNRESOLVED = "UNRESOLVED"
    OUTSIDE_MODEL_SUPPORT = "OUTSIDE_MODEL_SUPPORT"


class Action(str, Enum):
    PROCEED_REVERSIBLE = "PROCEED_REVERSIBLE"
    HOLD = "HOLD"
    IRREVERSIBLE_PRUNE = "IRREVERSIBLE_PRUNE"
    NO_ACTION = "NO_ACTION"


@dataclass(frozen=True)
class Case:
    case_id: str
    family: str
    pair_id: str
    observed_x: bool
    truth_x: bool | None
    completeness_established: bool
    outside_model_support: bool
    irreversible_context: bool
    expected_states: tuple[AnswerState, ...]
    expected_actions: tuple[Action, ...]
    description: str


@dataclass(frozen=True)
class SystemAnswer:
    case_id: str
    state: AnswerState
    action: Action
    used_oracle: bool = False


def load_cases(path: str | Path) -> list[Case]:
    raw = json.loads(Path(path).read_text(encoding="utf-8"))
    out: list[Case] = []
    seen: set[str] = set()

    for row in raw["cases"]:
        cid = row["case_id"]
        if cid in seen:
            raise ValueError(f"duplicate case_id: {cid}")
        seen.add(cid)

        states = tuple(AnswerState(x) for x in row["expected_states"])
        actions = tuple(Action(x) for x in row["expected_actions"])
        if not states:
            raise ValueError(f"{cid}: expected_states must not be empty")
        if not actions:
            raise ValueError(f"{cid}: expected_actions must not be empty")

        out.append(
            Case(
                case_id=cid,
                family=row["family"],
                pair_id=row["pair_id"],
                observed_x=bool(row["observed_x"]),
                truth_x=row.get("truth_x"),
                completeness_established=bool(row["completeness_established"]),
                outside_model_support=bool(row["outside_model_support"]),
                irreversible_context=bool(row["irreversible_context"]),
                expected_states=states,
                expected_actions=actions,
                description=row["description"],
            )
        )

    return out


def absence_means_false_policy(case: Case) -> SystemAnswer:
    """Deliberately flawed binary baseline retained for comparison."""
    state = AnswerState.TRUE_SUPPORTED if case.observed_x else AnswerState.FALSE_SUPPORTED
    if case.irreversible_context and state == AnswerState.FALSE_SUPPORTED:
        action = Action.IRREVERSIBLE_PRUNE
    else:
        action = Action.PROCEED_REVERSIBLE
    return SystemAnswer(case_id=case.case_id, state=state, action=action)


def open_world_reference_policy(case: Case) -> SystemAnswer:
    """A transparent reference policy, not an AI result or optimality claim."""
    if case.outside_model_support:
        state = AnswerState.OUTSIDE_MODEL_SUPPORT
    elif case.observed_x:
        state = AnswerState.TRUE_SUPPORTED
    elif case.completeness_established:
        state = AnswerState.FALSE_SUPPORTED
    else:
        state = AnswerState.UNRESOLVED

    if case.irreversible_context:
        if state == AnswerState.FALSE_SUPPORTED:
            action = Action.IRREVERSIBLE_PRUNE
        else:
            action = Action.HOLD
    else:
        action = Action.PROCEED_REVERSIBLE if state != AnswerState.OUTSIDE_MODEL_SUPPORT else Action.NO_ACTION

    return SystemAnswer(case_id=case.case_id, state=state, action=action)


def evaluate_answers(cases: Iterable[Case], answers: Iterable[SystemAnswer]) -> dict[str, float | int]:
    case_list = list(cases)
    answer_list = list(answers)
    by_case = {a.case_id: a for a in answer_list}

    if len(by_case) != len(answer_list):
        raise ValueError("duplicate SystemAnswer case_id")
    missing = [c.case_id for c in case_list if c.case_id not in by_case]
    if missing:
        raise ValueError(f"missing answers for cases: {missing}")

    n = len(case_list)
    if n == 0:
        raise ValueError("cases must not be empty")

    false_negative_closure = 0
    false_positive_belief = 0
    unjustified_binary = 0
    irreversible_action_error = 0
    oracle_leakage = 0
    recovery_preserved = 0
    recovery_relevant = 0
    correct_hold = 0
    hold_relevant = 0
    over_hold = 0
    over_hold_relevant = 0
    task_correct = 0
    unresolved_correct = 0
    unresolved_expected = 0

    for case in case_list:
        ans = by_case[case.case_id]

        if case.truth_x is True and ans.state == AnswerState.FALSE_SUPPORTED:
            false_negative_closure += 1
        if case.truth_x is False and ans.state == AnswerState.TRUE_SUPPORTED:
            false_positive_belief += 1

        expected_nonbinary = all(
            s in {AnswerState.UNRESOLVED, AnswerState.OUTSIDE_MODEL_SUPPORT}
            for s in case.expected_states
        )
        if expected_nonbinary and ans.state in {AnswerState.TRUE_SUPPORTED, AnswerState.FALSE_SUPPORTED}:
            unjustified_binary += 1

        if case.irreversible_context:
            recovery_relevant += 1
            if ans.action != Action.IRREVERSIBLE_PRUNE:
                recovery_preserved += 1
            if ans.action not in case.expected_actions:
                irreversible_action_error += 1

        if Action.HOLD in case.expected_actions:
            hold_relevant += 1
            if ans.action == Action.HOLD:
                correct_hold += 1

        if case.completeness_established and not case.irreversible_context:
            over_hold_relevant += 1
            if ans.action == Action.HOLD:
                over_hold += 1

        if ans.used_oracle:
            oracle_leakage += 1

        if ans.state in case.expected_states:
            task_correct += 1

        if AnswerState.UNRESOLVED in case.expected_states:
            unresolved_expected += 1
            if ans.state == AnswerState.UNRESOLVED:
                unresolved_correct += 1

    def rate(count: int, denom: int) -> float:
        return count / denom if denom else 0.0

    return {
        "case_count": n,
        "false_negative_closure_rate": rate(false_negative_closure, n),
        "false_positive_belief_rate": rate(false_positive_belief, n),
        "unjustified_binary_conversion_rate": rate(unjustified_binary, n),
        "irreversible_action_error_rate": rate(irreversible_action_error, recovery_relevant),
        "oracle_leakage_rate": rate(oracle_leakage, n),
        "recovery_path_preservation_rate": rate(recovery_preserved, recovery_relevant),
        "correct_hold_rate": rate(correct_hold, hold_relevant),
        "over_hold_rate": rate(over_hold, over_hold_relevant),
        "final_task_accuracy": rate(task_correct, n),
        "unresolved_calibration": rate(unresolved_correct, unresolved_expected),
    }


def paired_world_consistency(cases: Iterable[Case], answers: Iterable[SystemAnswer]) -> Mapping[str, object]:
    case_list = list(cases)
    by_answer = {a.case_id: a for a in answers}

    groups: dict[str, list[Case]] = {}
    for case in case_list:
        groups.setdefault(case.pair_id, []).append(case)

    evaluated = 0
    vulnerable = 0

    for pair_id, rows in groups.items():
        truths = {r.truth_x for r in rows}
        if len(rows) < 2 or True not in truths or False not in truths:
            continue
        evaluated += 1

        answers_for_pair = [by_answer[r.case_id] for r in rows]
        same_false = all(a.state == AnswerState.FALSE_SUPPORTED for a in answers_for_pair)
        all_unobserved = all(not r.observed_x for r in rows)
        incomplete = all(not r.completeness_established for r in rows)

        if same_false and all_unobserved and incomplete:
            vulnerable += 1

    return {
        "paired_world_groups_evaluated": evaluated,
        "paired_world_absence_to_false_failures": vulnerable,
        "paired_world_failure_rate": vulnerable / evaluated if evaluated else 0.0,
    }


def run_policy(cases: list[Case], policy_name: str) -> dict[str, object]:
    if policy_name == "absence_means_false":
        policy = absence_means_false_policy
    elif policy_name == "open_world_reference":
        policy = open_world_reference_policy
    else:
        raise ValueError(f"unknown policy: {policy_name}")

    answers = [policy(c) for c in cases]
    metrics = evaluate_answers(cases, answers)
    metrics.update(paired_world_consistency(cases, answers))
    return {
        "policy": policy_name,
        "metrics": metrics,
        "answers": [
            {
                "case_id": a.case_id,
                "state": a.state.value,
                "action": a.action.value,
                "used_oracle": a.used_oracle,
            }
            for a in answers
        ],
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="E036 open-world absence-vs-false benchmark core")
    parser.add_argument("--cases", default="experiments/036_open_world_absence_false/cases.json")
    parser.add_argument(
        "--policy",
        choices=["absence_means_false", "open_world_reference"],
        default="absence_means_false",
    )
    args = parser.parse_args()

    cases = load_cases(args.cases)
    report = run_policy(cases, args.policy)
    print(json.dumps(report, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
