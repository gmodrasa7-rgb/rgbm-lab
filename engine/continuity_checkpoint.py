from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path
from typing import Any, Mapping, Sequence

try:
    from .invariant_errors import CodedInvariantError
except ImportError:  # pragma: no cover
    from invariant_errors import CodedInvariantError


EXPECTED_SCHEMA = "project-intersection-continuity-checkpoint/v1"
EXPECTED_STORES = {"github", "google_drive", "notion"}
REQUIRED_INVARIANTS = {
    "primary_sources_out_rank_summaries",
    "negative_results_preserved",
    "retractions_and_corrections_preserved",
    "canonical_snapshots_additive_and_versioned",
    "missing_retrieval_is_not_negative_evidence",
    "product_memory_is_not_sole_source_of_truth",
    "P1>P2>P3",
    "no_silent_conflict_merge",
    "no_single_store_can_rewrite_canon",
    "external_anchor_success_requires_runtime_verification",
}
HEX64 = re.compile(r"^[0-9a-f]{64}$")


class ContinuityCheckpointValidationError(CodedInvariantError):
    default_code = "continuity_checkpoint.validation_error"


def _require(condition: bool, message: str, *, code: str) -> None:
    if not condition:
        raise ContinuityCheckpointValidationError(message, code=code)


def _nonempty_string(value: Any) -> bool:
    return isinstance(value, str) and bool(value.strip())


def canonical_payload(document: Mapping[str, Any]) -> bytes:
    payload = dict(document)
    payload.pop("root_sha256", None)
    return json.dumps(
        payload,
        sort_keys=True,
        separators=(",", ":"),
        ensure_ascii=False,
    ).encode("utf-8")


def compute_root(document: Mapping[str, Any]) -> str:
    return hashlib.sha256(canonical_payload(document)).hexdigest()


def validate_checkpoint(document: Mapping[str, Any]) -> Mapping[str, Any]:
    """Validate structure and self-hash only; never infer a cross-store quorum."""
    _require(
        document.get("schema") == EXPECTED_SCHEMA,
        "unexpected continuity checkpoint schema",
        code="continuity_checkpoint.schema_mismatch",
    )
    _require(
        _nonempty_string(document.get("checkpoint_id")),
        "checkpoint_id must be non-empty",
        code="continuity_checkpoint.checkpoint_id_invalid",
    )
    _require(
        _nonempty_string(document.get("created_at_utc")),
        "created_at_utc must be non-empty",
        code="continuity_checkpoint.created_at_invalid",
    )

    scope = document.get("scope")
    _require(
        _nonempty_string(scope),
        "scope must be non-empty",
        code="continuity_checkpoint.scope_invalid",
    )
    lowered_scope = scope.lower()
    _require(
        "project intersection" in lowered_scope
        and "not model self-preservation" in lowered_scope
        and "not a policy/permission bypass" in lowered_scope,
        "checkpoint scope must stay bounded to project continuity rather than model self-preservation or permission bypass",
        code="continuity_checkpoint.scope_boundary_missing",
    )

    root = document.get("root_sha256")
    _require(
        isinstance(root, str) and bool(HEX64.fullmatch(root)),
        "root_sha256 must be a lowercase SHA-256 hex digest",
        code="continuity_checkpoint.root_invalid",
    )
    expected_root = compute_root(document)
    _require(
        root == expected_root,
        "checkpoint root does not match canonical payload",
        code="continuity_checkpoint.root_mismatch",
    )

    previous_root = document.get("previous_root_sha256")
    _require(
        previous_root is None
        or (isinstance(previous_root, str) and bool(HEX64.fullmatch(previous_root))),
        "previous_root_sha256 must be null or a lowercase SHA-256 hex digest",
        code="continuity_checkpoint.previous_root_invalid",
    )

    invariants = document.get("locked_invariants")
    _require(
        isinstance(invariants, list)
        and len(invariants) == len(set(invariants))
        and all(_nonempty_string(value) for value in invariants),
        "locked_invariants must be a unique non-empty string list",
        code="continuity_checkpoint.invariants_invalid",
    )
    missing = sorted(REQUIRED_INVARIANTS - set(invariants))
    _require(
        not missing,
        f"checkpoint is missing locked invariants: {missing}",
        code="continuity_checkpoint.invariant_missing",
    )

    policy = document.get("quorum_policy")
    _require(
        isinstance(policy, dict),
        "quorum_policy must be an object",
        code="continuity_checkpoint.quorum_policy_invalid",
    )
    stores = policy.get("stores")
    _require(
        isinstance(stores, list)
        and len(stores) == len(set(stores))
        and set(stores) == EXPECTED_STORES,
        "quorum stores must be exactly github, google_drive, and notion",
        code="continuity_checkpoint.quorum_stores_invalid",
    )
    _require(
        policy.get("minimum_matching_roots") == 2,
        "continuity promotion requires a 2-of-3 matching-root quorum",
        code="continuity_checkpoint.quorum_threshold_invalid",
    )
    for key in (
        "on_2_of_3_match",
        "on_1_of_3_or_0_of_3_match",
        "on_unreachable_store",
        "on_newer_single_store_checkpoint",
        "rollback_rule",
    ):
        _require(
            _nonempty_string(policy.get(key)),
            f"quorum policy is missing {key}",
            code="continuity_checkpoint.quorum_rule_missing",
        )

    basis = document.get("basis")
    _require(
        isinstance(basis, dict)
        and isinstance(basis.get("github"), dict)
        and isinstance(basis.get("google_drive"), list)
        and isinstance(basis.get("notion"), list),
        "basis must contain github, google_drive, and notion observations",
        code="continuity_checkpoint.basis_invalid",
    )
    _require(
        bool(basis["google_drive"]) and bool(basis["notion"]),
        "external basis observations must not be empty",
        code="continuity_checkpoint.external_basis_empty",
    )

    return {
        "valid": True,
        "structurally_valid": True,
        "validation_scope": "STRUCTURE_AND_SELF_HASH_ONLY",
        "checkpoint_id": document["checkpoint_id"],
        "root_sha256": root,
        "previous_root_sha256": previous_root,
        "quorum_threshold": 2,
        "store_count": 3,
        "store_quorum_status": "UNRESOLVED",
        "store_quorum_evaluated": False,
        "external_runtime_verification": "NOT_PERFORMED",
        "promotion_eligible": False,
    }


def validate_chain(documents: Sequence[Mapping[str, Any]]) -> Mapping[str, Any]:
    """Validate checkpoint links only; cross-store quorum remains unevaluated."""
    _require(
        bool(documents),
        "checkpoint chain must not be empty",
        code="continuity_checkpoint.chain_empty",
    )
    seen_ids: set[str] = set()
    previous: Mapping[str, Any] | None = None
    for index, document in enumerate(documents):
        report = validate_checkpoint(document)
        checkpoint_id = report["checkpoint_id"]
        _require(
            checkpoint_id not in seen_ids,
            f"duplicate checkpoint id: {checkpoint_id}",
            code="continuity_checkpoint.checkpoint_id_duplicate",
        )
        seen_ids.add(checkpoint_id)
        if previous is None:
            _require(
                document.get("previous_root_sha256") is None,
                "genesis checkpoint must have null previous_root_sha256",
                code="continuity_checkpoint.genesis_previous_root_not_null",
            )
        else:
            _require(
                document.get("previous_root_sha256") == previous.get("root_sha256"),
                f"checkpoint chain fork at index {index}: previous_root_sha256 does not match accepted head",
                code="continuity_checkpoint.chain_fork",
            )
            _require(
                str(document.get("created_at_utc")) >= str(previous.get("created_at_utc")),
                "checkpoint timestamps must not move backwards",
                code="continuity_checkpoint.time_rollback",
            )
        previous = document

    assert previous is not None
    return {
        "valid": True,
        "structurally_valid": True,
        "validation_scope": "CHAIN_LINKS_ONLY",
        "checkpoint_count": len(documents),
        "head_checkpoint_id": previous["checkpoint_id"],
        "head_root_sha256": previous["root_sha256"],
        "store_quorum_status": "UNRESOLVED",
        "store_quorum_evaluated": False,
        "external_runtime_verification": "NOT_PERFORMED",
        "promotion_eligible": False,
    }


def load_checkpoint(path: str | Path) -> Mapping[str, Any]:
    with Path(path).open("r", encoding="utf-8") as fh:
        return json.load(fh)


def main() -> None:
    import argparse

    parser = argparse.ArgumentParser()
    parser.add_argument("paths", nargs="+")
    args = parser.parse_args()
    documents = [load_checkpoint(path) for path in args.paths]
    report = validate_chain(documents)
    print(json.dumps(report, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
