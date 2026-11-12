from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Callable, Mapping, Tuple

try:
    from .core_priority_guard import REQUIRED_UNLOCK_GATES, UnlockEvidence
    from .invariant_errors import CodedInvariantError
except ImportError:  # pragma: no cover
    from core_priority_guard import REQUIRED_UNLOCK_GATES, UnlockEvidence
    from invariant_errors import CodedInvariantError


EXPECTED_SCHEMA = "project-intersection-completion-gate/v4"


class CompletionGateValidationError(CodedInvariantError):
    default_code = "completion_gate.validation_error"


def _require(
    condition: bool,
    message: str,
    *,
    code: str | None = None,
) -> None:
    if not condition:
        raise CompletionGateValidationError(message, code=code)


def _valid_refs(
    values: Any,
    *,
    allow_empty: bool = False,
    require_unique: bool = True,
) -> bool:
    if not isinstance(values, list):
        return False
    if not values:
        return allow_empty
    if not all(isinstance(v, str) and bool(v.strip()) for v in values):
        return False
    return (not require_unique) or len(values) == len(set(values))


def _trusted_artifact_readback(
    verifier: Callable[[str, str], bool] | None, ref: str, role: str
) -> bool:
    """Caller-owned live validation; a string/URL alone is never verified evidence.

    This boundary cannot authenticate the caller. The default CLI provides no
    verifier, and therefore cannot promote a structural candidate to unlock.
    """
    if not callable(verifier):
        return False
    try:
        return verifier(ref, role) is True
    except Exception:
        return False


def _validate_review_triplet(
    document: Mapping[str, Any],
) -> Tuple[Tuple[str, ...], Tuple[str, ...], Tuple[str, ...]]:
    reviewer_ids = document.get("independent_reviewer_ids", [])
    reviewer_lineages = document.get("independent_reviewer_lineage_ids", [])
    review_refs = document.get("independent_review_refs", [])

    _require(
        _valid_refs(reviewer_ids, allow_empty=True, require_unique=True),
        "independent_reviewer_ids must be a unique list of non-empty strings",
        code="completion_gate.reviewer_ids_invalid",
    )
    # Do not reject duplicate lineage through a generic uniqueness validator. The
    # dedicated independence invariant below must remain reachable and observable.
    _require(
        _valid_refs(reviewer_lineages, allow_empty=True, require_unique=False),
        "independent_reviewer_lineage_ids must be a list of non-empty strings",
        code="completion_gate.reviewer_lineages_invalid",
    )
    _require(
        _valid_refs(review_refs, allow_empty=True, require_unique=True),
        "independent_review_refs must be a unique list of non-empty strings",
        code="completion_gate.review_refs_invalid",
    )

    _require(
        len(reviewer_ids) == len(reviewer_lineages) == len(review_refs),
        "reviewer ids, reviewer lineage ids, and independent review refs must have equal lengths",
        code="completion_gate.reviewer_triplet_misaligned",
    )
    _require(
        len(reviewer_lineages) == len(set(reviewer_lineages)),
        "independent reviewer lineage ids must be distinct",
        code="completion_gate.reviewer_lineage_not_independent",
    )
    return tuple(reviewer_ids), tuple(reviewer_lineages), tuple(review_refs)


def validate_completion_gate(
    document: Mapping[str, Any],
    *,
    verify_artifact: Callable[[str, str], bool] | None = None,
) -> Tuple[bool, Tuple[str, ...]]:
    _require(
        document.get("schema") == EXPECTED_SCHEMA,
        "unexpected completion-gate schema",
        code="completion_gate.schema_mismatch",
    )
    _require(
        "independent_reviewers" not in document,
        "v4 forbids legacy reviewer-count field; record reviewer identities, lineages, and review refs instead",
        code="completion_gate.legacy_reviewer_count_forbidden",
    )
    _require(
        "completion_review_exists" not in document,
        "v4 forbids legacy completion-review boolean; record completion_review_refs instead",
        code="completion_gate.legacy_completion_boolean_forbidden",
    )

    gates = document.get("gates")
    _require(
        isinstance(gates, dict),
        "gates must be an object",
        code="completion_gate.gates_not_object",
    )

    expected = set(REQUIRED_UNLOCK_GATES)
    observed = set(gates)
    missing = sorted(expected - observed)
    extra = sorted(observed - expected)
    _require(
        not missing,
        f"completion gate missing canonical keys: {missing}",
        code="completion_gate.gate_keys_missing",
    )
    _require(
        not extra,
        f"completion gate contains unknown/non-canonical keys: {extra}",
        code="completion_gate.gate_keys_extra",
    )

    for key, value in gates.items():
        _require(
            isinstance(value, bool),
            f"gate {key} must be boolean",
            code="completion_gate.gate_value_not_boolean",
        )

    gate_evidence = document.get("gate_evidence_refs")
    _require(
        isinstance(gate_evidence, dict),
        "gate_evidence_refs must be an object",
        code="completion_gate.evidence_map_missing",
    )
    evidence_missing = sorted(expected - set(gate_evidence))
    evidence_extra = sorted(set(gate_evidence) - expected)
    _require(
        not evidence_missing,
        f"gate_evidence_refs missing canonical keys: {evidence_missing}",
        code="completion_gate.evidence_keys_missing",
    )
    _require(
        not evidence_extra,
        f"gate_evidence_refs contains unknown keys: {evidence_extra}",
        code="completion_gate.evidence_keys_extra",
    )

    normalized_evidence = {}
    for key in REQUIRED_UNLOCK_GATES:
        refs = gate_evidence[key]
        _require(
            _valid_refs(refs, allow_empty=True, require_unique=True),
            f"gate evidence for {key} must be a unique list of non-empty strings",
            code="completion_gate.gate_evidence_invalid",
        )
        if gates[key]:
            _require(
                bool(refs),
                f"true gate {key} requires at least one reviewable evidence reference",
                code="completion_gate.true_gate_without_evidence",
            )
        normalized_evidence[key] = tuple(refs)

    partial = document.get("partial_evidence_not_counted_as_pass", {})
    _require(
        isinstance(partial, dict),
        "partial_evidence_not_counted_as_pass must be an object",
        code="completion_gate.partial_evidence_not_object",
    )
    unknown_partial = sorted(set(partial) - expected)
    _require(
        not unknown_partial,
        f"partial-evidence section uses unknown gate keys: {unknown_partial}",
        code="completion_gate.partial_evidence_unknown_gate",
    )

    reviewer_ids, reviewer_lineages, review_refs = _validate_review_triplet(document)

    completion_review_refs = document.get("completion_review_refs", [])
    _require(
        _valid_refs(completion_review_refs, allow_empty=True, require_unique=True),
        "completion_review_refs must be a unique list of non-empty strings",
        code="completion_gate.completion_review_refs_invalid",
    )

    evidence = UnlockEvidence(
        gates=gates,
        gate_evidence_refs=normalized_evidence,
        independent_reviewer_ids=reviewer_ids,
        independent_reviewer_lineage_ids=reviewer_lineages,
        independent_review_refs=review_refs,
        completion_review_refs=tuple(completion_review_refs),
    )
    structural_candidate = evidence.complete
    # Structure and unique lineage labels are not artifact existence, authenticity,
    # independent custody, or independent reviewer identity. All evidence classes
    # need a trusted live verifier before claiming actionable unlock readiness.
    proof_claims = [
        (ref, f"gate:{gate}")
        for gate in REQUIRED_UNLOCK_GATES
        for ref in normalized_evidence[gate]
    ]
    proof_claims.extend((ref, "reviewer_identity") for ref in reviewer_ids)
    proof_claims.extend((ref, "reviewer_lineage") for ref in reviewer_lineages)
    proof_claims.extend((ref, "independent_review") for ref in review_refs)
    proof_claims.extend((ref, "completion_review") for ref in completion_review_refs)
    unlock_ready = structural_candidate and all(
        _trusted_artifact_readback(verify_artifact, ref, role)
        for ref, role in proof_claims
    )

    lock_state = document.get("lock_state")
    _require(
        lock_state in {"LOCKED", "UNLOCK_CANDIDATE"},
        "invalid lock_state",
        code="completion_gate.lock_state_invalid",
    )
    if lock_state == "UNLOCK_CANDIDATE":
        _require(
            unlock_ready,
            "UNLOCK_CANDIDATE requires trusted artifact readback plus canonical gates, distinct independent reviewer lineage, and completion-review refs",
            code="completion_gate.unlock_candidate_without_complete_evidence",
        )
    if lock_state == "LOCKED" and structural_candidate:
        _require(
            isinstance(document.get("deliberate_hold_reason"), str)
            and bool(document.get("deliberate_hold_reason", "").strip()),
            "all unlock evidence is complete while lock_state remains LOCKED; deliberate_hold_reason required",
            code="completion_gate.complete_but_locked_without_reason",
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
