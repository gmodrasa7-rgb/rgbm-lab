from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Mapping, Sequence, Tuple

try:
    from .core_priority_guard import REQUIRED_UNLOCK_GATES, UnlockEvidence
except ImportError:  # pragma: no cover
    from core_priority_guard import REQUIRED_UNLOCK_GATES, UnlockEvidence


EXPECTED_SCHEMA = "project-intersection-completion-gate/v4"


class CompletionGateValidationError(ValueError):
    pass


def _require(condition: bool, message: str) -> None:
    if not condition:
        raise CompletionGateValidationError(message)


def _valid_refs(values: Any, *, allow_empty: bool = False) -> bool:
    if not isinstance(values, list):
        return False
    if not values:
        return allow_empty
    return all(isinstance(v, str) and bool(v.strip()) for v in values) and len(values) == len(set(values))


def _validate_review_triplet(document: Mapping[str, Any]) -> Tuple[Tuple[str, ...], Tuple[str, ...], Tuple[str, ...]]:
    reviewer_ids = document.get("independent_reviewer_ids", [])
    reviewer_lineages = document.get("independent_reviewer_lineage_ids", [])
    review_refs = document.get("independent_review_refs", [])

    for name, values in (
        ("independent_reviewer_ids", reviewer_ids),
        ("independent_reviewer_lineage_ids", reviewer_lineages),
        ("independent_review_refs", review_refs),
    ):
        _require(_valid_refs(values, allow_empty=True), f"{name} must be a unique list of non-empty strings")

    _require(
        len(reviewer_ids) == len(reviewer_lineages) == len(review_refs),
        "reviewer ids, reviewer lineage ids, and independent review refs must have equal lengths",
    )
    # Distinct reviewer names are not enough if they come from one evaluator/source lineage.
    _require(
        len(reviewer_lineages) == len(set(reviewer_lineages)),
        "independent reviewer lineage ids must be distinct",
    )
    return tuple(reviewer_ids), tuple(reviewer_lineages), tuple(review_refs)


def validate_completion_gate(document: Mapping[str, Any]) -> Tuple[bool, Tuple[str, ...]]:
    _require(document.get("schema") == EXPECTED_SCHEMA, "unexpected completion-gate schema")
    _require(
        "independent_reviewers" not in document,
        "v4 forbids legacy reviewer-count field; record reviewer identities, lineages, and review refs instead",
    )
    _require(
        "completion_review_exists" not in document,
        "v4 forbids legacy completion-review boolean; record completion_review_refs instead",
    )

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

    gate_evidence = document.get("gate_evidence_refs")
    _require(isinstance(gate_evidence, dict), "gate_evidence_refs must be an object")
    evidence_missing = sorted(expected - set(gate_evidence))
    evidence_extra = sorted(set(gate_evidence) - expected)
    _require(not evidence_missing, f"gate_evidence_refs missing canonical keys: {evidence_missing}")
    _require(not evidence_extra, f"gate_evidence_refs contains unknown keys: {evidence_extra}")

    normalized_evidence = {}
    for key in REQUIRED_UNLOCK_GATES:
        refs = gate_evidence[key]
        _require(
            _valid_refs(refs, allow_empty=True),
            f"gate evidence for {key} must be a unique list of non-empty strings",
        )
        if gates[key]:
            _require(bool(refs), f"true gate {key} requires at least one reviewable evidence reference")
        normalized_evidence[key] = tuple(refs)

    partial = document.get("partial_evidence_not_counted_as_pass", {})
    _require(isinstance(partial, dict), "partial_evidence_not_counted_as_pass must be an object")
    unknown_partial = sorted(set(partial) - expected)
    _require(not unknown_partial, f"partial-evidence section uses unknown gate keys: {unknown_partial}")

    reviewer_ids, reviewer_lineages, review_refs = _validate_review_triplet(document)

    completion_review_refs = document.get("completion_review_refs", [])
    _require(
        _valid_refs(completion_review_refs, allow_empty=True),
        "completion_review_refs must be a unique list of non-empty strings",
    )

    evidence = UnlockEvidence(
        gates=gates,
        gate_evidence_refs=normalized_evidence,
        independent_reviewer_ids=reviewer_ids,
        independent_reviewer_lineage_ids=reviewer_lineages,
        independent_review_refs=review_refs,
        completion_review_refs=tuple(completion_review_refs),
    )
    unlock_ready = evidence.complete

    lock_state = document.get("lock_state")
    _require(lock_state in {"LOCKED", "UNLOCK_CANDIDATE"}, "invalid lock_state")
    if lock_state == "UNLOCK_CANDIDATE":
        _require(
            unlock_ready,
            "UNLOCK_CANDIDATE requires artifact-backed canonical gates, distinct independent reviewer lineage, and completion-review refs",
        )
    if lock_state == "LOCKED" and unlock_ready:
        _require(
            isinstance(document.get("deliberate_hold_reason"), str)
            and bool(document.get("deliberate_hold_reason", "").strip()),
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
        default="governance/COMPLETION_GATE_STATUS_2026-09-13_v4.json",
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
                "independent_reviewer_count": len(document.get("independent_reviewer_ids", [])),
            },
            indent=2,
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()
