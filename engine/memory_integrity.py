from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Mapping

try:
    from .invariant_errors import CodedInvariantError
except ImportError:  # pragma: no cover
    from invariant_errors import CodedInvariantError


EXPECTED_SCHEMA = "project-intersection-memory-platform/v1"
ALLOWED_EXTERNAL_PLATFORMS = {"google_drive", "notion"}
EXPECTED_QUORUM_STORES = {"github", "google_drive", "notion"}
REQUIRED_PRESERVATION_INVARIANTS = {
    "primary_sources_out_rank_summaries",
    "negative_results_preserved",
    "retractions_and_corrections_preserved",
    "canonical_snapshots_additive_and_versioned",
    "missing_retrieval_is_not_negative_evidence",
    "product_memory_is_not_sole_source_of_truth",
    "external_anchor_success_requires_runtime_verification",
    "no_single_store_can_rewrite_canon",
    "continuity_checkpoint_requires_two_of_three_quorum",
    "conversation_recovery_is_additive",
    "recovered_memory_not_scientific_evidence",
    "context_loss_requires_repository_diff",
}


class MemoryIntegrityValidationError(CodedInvariantError):
    default_code = "memory_integrity.validation_error"


def _require(condition: bool, message: str, *, code: str) -> None:
    if not condition:
        raise MemoryIntegrityValidationError(message, code=code)


def _nonempty_string(value: Any) -> bool:
    return isinstance(value, str) and bool(value.strip())


def _validate_repo_relative_path(root: Path, raw_path: str) -> Path:
    path = Path(raw_path)
    _require(
        not path.is_absolute() and ".." not in path.parts,
        f"required GitHub path must stay inside repository: {raw_path}",
        code="memory_integrity.unsafe_repository_path",
    )
    resolved_root = root.resolve()
    resolved = (root / path).resolve()
    _require(
        resolved == resolved_root or resolved_root in resolved.parents,
        f"required GitHub path escapes repository: {raw_path}",
        code="memory_integrity.repository_path_escape",
    )
    _require(
        resolved.is_file(),
        f"required memory/governance file is missing: {raw_path}",
        code="memory_integrity.required_file_missing",
    )
    _require(
        resolved.stat().st_size > 0,
        f"required memory/governance file is empty: {raw_path}",
        code="memory_integrity.required_file_empty",
    )
    return resolved


def validate_memory_manifest(
    document: Mapping[str, Any],
    *,
    root: str | Path,
) -> Mapping[str, Any]:
    root_path = Path(root)
    _require(
        root_path.is_dir(),
        f"repository root does not exist: {root_path}",
        code="memory_integrity.root_missing",
    )
    _require(
        document.get("schema") == EXPECTED_SCHEMA,
        "unexpected memory-platform manifest schema",
        code="memory_integrity.schema_mismatch",
    )
    _require(
        _nonempty_string(document.get("snapshot_date")),
        "snapshot_date must be a non-empty string",
        code="memory_integrity.snapshot_date_invalid",
    )
    _require(
        _nonempty_string(document.get("repository")),
        "repository must be a non-empty string",
        code="memory_integrity.repository_invalid",
    )

    required_paths = document.get("required_github_paths")
    _require(
        isinstance(required_paths, list)
        and bool(required_paths)
        and all(_nonempty_string(value) for value in required_paths),
        "required_github_paths must be a non-empty list of non-empty strings",
        code="memory_integrity.required_paths_invalid",
    )
    _require(
        len(required_paths) == len(set(required_paths)),
        "required_github_paths must not contain duplicates",
        code="memory_integrity.required_paths_duplicate",
    )
    for raw_path in required_paths:
        _validate_repo_relative_path(root_path, raw_path)

    anchors = document.get("external_anchors")
    _require(
        isinstance(anchors, list) and bool(anchors),
        "external_anchors must be a non-empty list",
        code="memory_integrity.external_anchors_invalid",
    )
    anchor_keys: set[tuple[str, str]] = set()
    for anchor in anchors:
        _require(
            isinstance(anchor, dict),
            "every external anchor must be an object",
            code="memory_integrity.external_anchor_not_object",
        )
        platform = anchor.get("platform")
        locator = anchor.get("locator")
        role = anchor.get("role")
        verification_mode = anchor.get("verification_mode")
        _require(
            platform in ALLOWED_EXTERNAL_PLATFORMS,
            f"unsupported external anchor platform: {platform!r}",
            code="memory_integrity.external_platform_invalid",
        )
        _require(
            _nonempty_string(locator),
            "external anchor locator must be a non-empty string",
            code="memory_integrity.external_locator_invalid",
        )
        _require(
            _nonempty_string(role),
            "external anchor role must be a non-empty string",
            code="memory_integrity.external_role_invalid",
        )
        _require(
            verification_mode == "runtime_required",
            "external anchors must require runtime verification; repository CI cannot certify external reachability",
            code="memory_integrity.external_verification_mode_invalid",
        )
        key = (platform, locator)
        _require(
            key not in anchor_keys,
            f"duplicate external anchor: {platform}:{locator}",
            code="memory_integrity.external_anchor_duplicate",
        )
        anchor_keys.add(key)

    invariants = document.get("preservation_invariants")
    _require(
        isinstance(invariants, dict),
        "preservation_invariants must be an object",
        code="memory_integrity.preservation_invariants_invalid",
    )
    missing_invariants = sorted(REQUIRED_PRESERVATION_INVARIANTS - set(invariants))
    _require(
        not missing_invariants,
        f"missing preservation invariants: {missing_invariants}",
        code="memory_integrity.preservation_invariant_missing",
    )
    false_invariants = sorted(
        key for key in REQUIRED_PRESERVATION_INVARIANTS if invariants.get(key) is not True
    )
    _require(
        not false_invariants,
        f"required preservation invariants must remain true: {false_invariants}",
        code="memory_integrity.preservation_invariant_false",
    )

    quorum = document.get("cross_platform_quorum")
    _require(
        isinstance(quorum, dict),
        "cross_platform_quorum must be an object",
        code="memory_integrity.quorum_invalid",
    )
    stores = quorum.get("stores")
    _require(
        isinstance(stores, list)
        and len(stores) == len(set(stores))
        and set(stores) == EXPECTED_QUORUM_STORES,
        "cross-platform quorum stores must be exactly github, google_drive, and notion",
        code="memory_integrity.quorum_stores_invalid",
    )
    _require(
        quorum.get("minimum_matching_checkpoint_roots") == 2,
        "canonical promotion must require 2-of-3 matching checkpoint roots",
        code="memory_integrity.quorum_threshold_invalid",
    )
    _require(
        quorum.get("single_store_promotion_allowed") is False,
        "a single store must not be able to promote canonical state",
        code="memory_integrity.single_store_promotion_enabled",
    )
    _require(
        quorum.get("forks_require_quarantine_and_provenance_review") is True,
        "checkpoint forks must require quarantine and provenance review",
        code="memory_integrity.fork_quarantine_disabled",
    )
    checkpoint_path = quorum.get("checkpoint_path")
    validator_path = quorum.get("validator_path")
    _require(
        _nonempty_string(checkpoint_path) and _nonempty_string(validator_path),
        "quorum checkpoint and validator paths must be non-empty",
        code="memory_integrity.quorum_paths_invalid",
    )
    _validate_repo_relative_path(root_path, checkpoint_path)
    _validate_repo_relative_path(root_path, validator_path)

    restore_order = document.get("runtime_restore_order")
    _require(
        isinstance(restore_order, list)
        and bool(restore_order)
        and all(_nonempty_string(value) for value in restore_order),
        "runtime_restore_order must be a non-empty list of non-empty strings",
        code="memory_integrity.restore_order_invalid",
    )
    _require(
        len(restore_order) == len(set(restore_order)),
        "runtime_restore_order must not contain duplicates",
        code="memory_integrity.restore_order_duplicate",
    )
    _require(
        "continuity_checkpoint_quorum_and_chain" in restore_order,
        "runtime restore order must include checkpoint quorum and chain validation",
        code="memory_integrity.restore_order_missing_quorum",
    )

    return {
        "valid": True,
        "repository_local_files_verified": len(required_paths),
        "external_anchors_declared": len(anchors),
        "external_anchors_verified": 0,
        "external_runtime_verification_required": True,
        "quorum_threshold": 2,
        "quorum_store_count": 3,
        "single_store_promotion_allowed": False,
    }


def load_memory_manifest(path: str | Path) -> Mapping[str, Any]:
    with Path(path).open("r", encoding="utf-8") as fh:
        return json.load(fh)


def main() -> None:
    import argparse

    parser = argparse.ArgumentParser()
    parser.add_argument(
        "path",
        nargs="?",
        default="governance/MEMORY_PLATFORM_MANIFEST_2026-09-15.json",
    )
    parser.add_argument("--root", default=".")
    args = parser.parse_args()

    document = load_memory_manifest(args.path)
    report = validate_memory_manifest(document, root=args.root)
    print(json.dumps(report, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
