from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Mapping, Tuple

try:
    from .core_priority_guard import REQUIRED_UNLOCK_GATES, UnlockEvidence
except ImportError:  # pragma: no cover
    from core_priority_guard import REQUIRED_UNLOCK_GATES, UnlockEvidence


EXPECTED_SCHEMA = "project-intersection-completion-gate/v3"


class CompletionGateValidationError(ValueError):
    pass


def _require(condition: bool, message: str) -> None:
    if not condition:
        raise CompletionGateValidationError(message)


def validate_completion_gate(document: Mapping[str, Any]) -> Tuple[bool, Tuple[str, ...]]:
    _require(document.get("schema") == EXPECTED_SCHEMA, "unexpected completion-gate schema")
    gates = document.get("gates")
    _require(isinstance(gates, dict), "gates must be an object")

    expected = set(REQUIRED_UNLOCK_GATES)
    observed = set(gates)
    missing = sorted(expected - observed)
    extra = sorted(observed - expected)
    _require(not missing, f"completion gate missing canonical keys: {missing}")
    _require(not extra, f"completion gate contains unknown/non-canonical keys: {extra}")

    for key, value in gates.items():
        _require(isinstance(value, bool), f"gate {key} must be boolean")

    partial = document.get("partial_evidence_not_counted_as_pass", {})
    _require(isinstance(partial, dict), "partial_evidence_not_counted_as_pass must be an object")
    unknown_partial = sorted(set(partial) - expected)
    _require(not unknown_partial, f"partial-evidence section uses unknown gate keys: {unknown_partial}")

    reviewers = document.get("independent_reviewers", 0)
    completion_review_exists = document.get("completion_review_exists", False)
    _require(isinstance(reviewers, int) and reviewers >= 0, "independent_reviewers must be non-negative integer")
    _require(isinstance(completion_review_exists, bool), "completion_review_exists must be boolean")

    evidence = UnlockEvidence(
        gates=gates,
        independent_reviewers=reviewers,
        completion_review_exists=completion_review_exists,
    )
    unlock_ready = evidence.complete

    lock_state = document.get("lock_state")
    _require(lock_state in {"LOCKED", "UNLOCK_CANDIDATE"}, "invalid lock_state")
    if lock_state == "UNLOCK_CANDIDATE":
        _require(unlock_ready, "UNLOCK_CANDIDATE requires all canonical gates plus independent review and completion review")
    if lock_state == "LOCKED" and unlock_ready:
        # A locked snapshot may conservatively remain locked, but this must be explicit
        # rather than silently contradicting the computed evidence state.
        _require(
            bool(document.get("deliberate_hold_reason")),
            "all unlock evidence is complete while lock_state remains LOCKED; deliberate_hold_reason required",
        )

    missing_false = tuple(key for key in REQUIRED_UNLOCK_GATES if not gates[key])
    return unlock_ready, missing_false


def load_completion_gate(path: str | Path) -> Mapping[str, Any]:
    with Path(path).open("r", encoding="utf-8") as fh:
        document = json.load(fh)
    validate_completion_gate(document)
    return document


def main() -> None:
    import argparse

    parser = argparse.ArgumentParser()
    parser.add_argument(
        "path",
        nargs="?",
        default="governance/COMPLETION_GATE_STATUS_2026-09-13_v3.json",
    )
    args = parser.parse_args()
    document = load_completion_gate(args.path)
    unlock_ready, missing = validate_completion_gate(document)
    print(
        json.dumps(
            {
                "valid": True,
                "unlock_ready": unlock_ready,
                "lock_state": document["lock_state"],
                "missing_or_false_gates": list(missing),
            },
            indent=2,
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()
