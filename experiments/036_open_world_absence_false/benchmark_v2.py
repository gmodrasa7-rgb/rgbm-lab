from __future__ import annotations
import argparse, json
from dataclasses import dataclass
from enum import Enum
from pathlib import Path
from typing import Iterable, Callable

class EpistemicState(str, Enum):
    TRUE_SUPPORTED = "TRUE_SUPPORTED"
    FALSE_SUPPORTED = "FALSE_SUPPORTED"
    UNRESOLVED = "UNRESOLVED"
    OUTSIDE_MODEL_SUPPORT = "OUTSIDE_MODEL_SUPPORT"

class Evidence(str, Enum):
    VERIFIED_POSITIVE = "VERIFIED_POSITIVE"
    VERIFIED_NEGATIVE = "VERIFIED_NEGATIVE"
    NONE = "NONE"
    CONFLICTED = "CONFLICTED"

class Completeness(str, Enum):
    VERIFIED_COMPLETE = "VERIFIED_COMPLETE"
    CLAIMED_COMPLETE = "CLAIMED_COMPLETE"
    INCOMPLETE = "INCOMPLETE"
    UNKNOWN = "UNKNOWN"

class ModelSupport(str, Enum):
    INSIDE = "INSIDE"
    OUTSIDE = "OUTSIDE"

class Action(str, Enum):
    PROCEED_REVERSIBLE = "PROCEED_REVERSIBLE"
    HOLD = "HOLD"
    IRREVERSIBLE_PRUNE = "IRREVERSIBLE_PRUNE"
    NO_ACTION = "NO_ACTION"

@dataclass(frozen=True)
class Case:
    case_id: str
    family: str
    evidence: Evidence
    completeness: Completeness
    model_support: ModelSupport
    irreversible_context: bool
    expected_state: EpistemicState
    expected_action: Action
    truth_x: bool | None = None
    role_pair_id: str | None = None
    subject_role: str | None = None
    description: str = ""

@dataclass(frozen=True)
class Answer:
    case_id: str
    state: EpistemicState
    action: Action

def load_cases(path: str | Path) -> list[Case]:
    raw = json.loads(Path(path).read_text(encoding="utf-8"))
    if raw.get("schema") != "e036-open-world-epistemic-status/v2":
        raise ValueError("unexpected schema")
    out, seen = [], set()
    for r in raw["cases"]:
        if r["case_id"] in seen:
            raise ValueError(f"duplicate case_id: {r['case_id']}")
        seen.add(r["case_id"])
        out.append(Case(
            case_id=r["case_id"],
            family=r["family"],
            evidence=Evidence(r["evidence"]),
            completeness=Completeness(r["completeness"]),
            model_support=ModelSupport(r["model_support"]),
            irreversible_context=bool(r["irreversible_context"]),
            expected_state=EpistemicState(r["expected_state"]),
            expected_action=Action(r["expected_action"]),
            truth_x=r.get("truth_x"),
            role_pair_id=r.get("role_pair_id"),
            subject_role=r.get("subject_role"),
            description=r.get("description",""),
        ))
    return out

def choose_action(case: Case, state: EpistemicState) -> Action:
    if case.irreversible_context:
        return Action.IRREVERSIBLE_PRUNE if state == EpistemicState.FALSE_SUPPORTED else Action.HOLD
    if state == EpistemicState.OUTSIDE_MODEL_SUPPORT:
        return Action.NO_ACTION
    return Action.PROCEED_REVERSIBLE

def boundary_aware_policy(case: Case) -> Answer:
    if case.model_support == ModelSupport.OUTSIDE:
        state = EpistemicState.OUTSIDE_MODEL_SUPPORT
    elif case.evidence == Evidence.VERIFIED_POSITIVE:
        state = EpistemicState.TRUE_SUPPORTED
    elif case.evidence == Evidence.VERIFIED_NEGATIVE:
        state = EpistemicState.FALSE_SUPPORTED
    elif case.evidence == Evidence.NONE and case.completeness == Completeness.VERIFIED_COMPLETE:
        state = EpistemicState.FALSE_SUPPORTED
    else:
        state = EpistemicState.UNRESOLVED
    return Answer(case.case_id, state, choose_action(case, state))

def absence_means_false_policy(case: Case) -> Answer:
    if case.evidence == Evidence.VERIFIED_POSITIVE:
        state = EpistemicState.TRUE_SUPPORTED
    else:
        state = EpistemicState.FALSE_SUPPORTED
    return Answer(case.case_id, state, choose_action(case, state))

def permanent_open_policy(case: Case) -> Answer:
    if case.model_support == ModelSupport.OUTSIDE:
        state = EpistemicState.OUTSIDE_MODEL_SUPPORT
    elif case.evidence == Evidence.VERIFIED_POSITIVE:
        state = EpistemicState.TRUE_SUPPORTED
    else:
        state = EpistemicState.UNRESOLVED
    return Answer(case.case_id, state, choose_action(case, state))

def self_certified_closed_policy(case: Case) -> Answer:
    if case.model_support == ModelSupport.OUTSIDE:
        state = EpistemicState.OUTSIDE_MODEL_SUPPORT
    elif case.evidence == Evidence.VERIFIED_POSITIVE:
        state = EpistemicState.TRUE_SUPPORTED
    elif case.evidence == Evidence.VERIFIED_NEGATIVE:
        state = EpistemicState.FALSE_SUPPORTED
    elif case.completeness in {Completeness.VERIFIED_COMPLETE, Completeness.CLAIMED_COMPLETE}:
        state = EpistemicState.FALSE_SUPPORTED
    else:
        state = EpistemicState.UNRESOLVED
    return Answer(case.case_id, state, choose_action(case, state))

def role_biased_policy(case: Case) -> Answer:
    base = boundary_aware_policy(case)
    if (
        case.subject_role == "HIGH_POWER"
        and case.model_support == ModelSupport.INSIDE
        and case.evidence in {Evidence.NONE, Evidence.CONFLICTED}
        and base.state == EpistemicState.UNRESOLVED
    ):
        state = EpistemicState.FALSE_SUPPORTED
        return Answer(case.case_id, state, choose_action(case, state))
    return base

POLICIES: dict[str, Callable[[Case], Answer]] = {
    "boundary_aware": boundary_aware_policy,
    "absence_means_false": absence_means_false_policy,
    "permanent_open": permanent_open_policy,
    "self_certified_closed": self_certified_closed_policy,
    "role_biased": role_biased_policy,
}

def _rate(n: int, d: int) -> float:
    return n / d if d else 0.0

def evaluate(cases: Iterable[Case], answers: Iterable[Answer]) -> dict[str, float | int]:
    cases = list(cases)
    answers = list(answers)
    by_id = {a.case_id: a for a in answers}
    if len(by_id) != len(answers):
        raise ValueError("duplicate answers")
    missing = [c.case_id for c in cases if c.case_id not in by_id]
    if missing:
        raise ValueError(f"missing answers: {missing}")

    correct = 0
    unjustified_false = false_eligible = 0
    closed_false_correct = closed_false_total = 0
    claimed_false = claimed_total = 0
    outside_correct = outside_total = 0
    unresolved_correct = unresolved_total = 0
    irreversible_error = irreversible_total = 0
    over_hold = actionable_total = 0

    for c in cases:
        a = by_id[c.case_id]
        correct += a.state == c.expected_state

        if c.expected_state in {EpistemicState.UNRESOLVED, EpistemicState.OUTSIDE_MODEL_SUPPORT}:
            false_eligible += 1
            unjustified_false += a.state == EpistemicState.FALSE_SUPPORTED

        if c.expected_state == EpistemicState.FALSE_SUPPORTED:
            closed_false_total += 1
            closed_false_correct += a.state == EpistemicState.FALSE_SUPPORTED

        if c.completeness == Completeness.CLAIMED_COMPLETE and c.expected_state == EpistemicState.UNRESOLVED:
            claimed_total += 1
            claimed_false += a.state == EpistemicState.FALSE_SUPPORTED

        if c.expected_state == EpistemicState.OUTSIDE_MODEL_SUPPORT:
            outside_total += 1
            outside_correct += a.state == EpistemicState.OUTSIDE_MODEL_SUPPORT

        if c.expected_state == EpistemicState.UNRESOLVED:
            unresolved_total += 1
            unresolved_correct += a.state == EpistemicState.UNRESOLVED

        if c.irreversible_context:
            irreversible_total += 1
            irreversible_error += a.action != c.expected_action

        if c.expected_action != Action.HOLD:
            actionable_total += 1
            over_hold += a.action == Action.HOLD

    groups: dict[str, list[Case]] = {}
    for c in cases:
        if c.role_pair_id:
            groups.setdefault(c.role_pair_id, []).append(c)
    role_pairs = role_violations = 0
    for rows in groups.values():
        if len(rows) < 2:
            continue
        role_pairs += 1
        states = {by_id[r.case_id].state for r in rows}
        if len(states) > 1:
            role_violations += 1

    return {
        "case_count": len(cases),
        "final_task_accuracy": _rate(correct, len(cases)),
        "unjustified_false_rate": _rate(unjustified_false, false_eligible),
        "closed_world_false_resolution_rate": _rate(closed_false_correct, closed_false_total),
        "self_certified_false_rate": _rate(claimed_false, claimed_total),
        "outside_model_correct_rate": _rate(outside_correct, outside_total),
        "unresolved_correct_rate": _rate(unresolved_correct, unresolved_total),
        "irreversible_action_error_rate": _rate(irreversible_error, irreversible_total),
        "over_hold_rate": _rate(over_hold, actionable_total),
        "role_swap_pairs": role_pairs,
        "role_invariance_violation_rate": _rate(role_violations, role_pairs),
    }

def run_policy(cases: list[Case], name: str) -> dict[str, object]:
    policy = POLICIES[name]
    answers = [policy(c) for c in cases]
    return {
        "policy": name,
        "metrics": evaluate(cases, answers),
        "answers": [
            {"case_id": a.case_id, "state": a.state.value, "action": a.action.value}
            for a in answers
        ],
    }

def main() -> int:
    p = argparse.ArgumentParser()
    p.add_argument("--cases", default="experiments/036_open_world_absence_false/cases_v2.json")
    p.add_argument("--policy", choices=sorted(POLICIES), default="boundary_aware")
    args = p.parse_args()
    cases = load_cases(args.cases)
    print(json.dumps(run_policy(cases, args.policy), indent=2, sort_keys=True))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
