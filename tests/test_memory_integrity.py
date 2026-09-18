from copy import deepcopy
import json
from pathlib import Path
import sys

import pytest


ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from engine.memory_integrity import (  # noqa: E402
    MemoryIntegrityValidationError,
    validate_memory_manifest,
)


MANIFEST_PATH = ROOT / "governance" / "MEMORY_PLATFORM_MANIFEST_2026-09-15.json"


def _manifest():
    return json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))


def test_canonical_memory_manifest_validates_repository_local_anchors():
    report = validate_memory_manifest(_manifest(), root=ROOT)
    assert report["valid"] is True
    assert report["repository_local_files_verified"] >= 12
    assert report["external_anchors_declared"] >= 4
    assert report["external_anchors_verified"] == 0
    assert report["external_runtime_verification_required"] is True
    assert report["quorum_threshold"] == 2
    assert report["quorum_store_count"] == 3
    assert report["single_store_promotion_allowed"] is False


def test_missing_required_file_has_semantic_code(tmp_path):
    manifest = _manifest()
    manifest["required_github_paths"] = ["missing.md"]

    with pytest.raises(MemoryIntegrityValidationError) as caught:
        validate_memory_manifest(manifest, root=tmp_path)
    assert caught.value.code == "memory_integrity.required_file_missing"


def test_duplicate_external_anchor_has_semantic_code():
    manifest = _manifest()
    manifest["external_anchors"].append(deepcopy(manifest["external_anchors"][0]))

    with pytest.raises(MemoryIntegrityValidationError) as caught:
        validate_memory_manifest(manifest, root=ROOT)
    assert caught.value.code == "memory_integrity.external_anchor_duplicate"


def test_external_anchor_cannot_claim_ci_verification():
    manifest = _manifest()
    manifest["external_anchors"][0]["verification_mode"] = "ci_verified"

    with pytest.raises(MemoryIntegrityValidationError) as caught:
        validate_memory_manifest(manifest, root=ROOT)
    assert caught.value.code == "memory_integrity.external_verification_mode_invalid"


def test_required_preservation_invariant_cannot_be_silently_disabled():
    manifest = _manifest()
    manifest["preservation_invariants"]["negative_results_preserved"] = False

    with pytest.raises(MemoryIntegrityValidationError) as caught:
        validate_memory_manifest(manifest, root=ROOT)
    assert caught.value.code == "memory_integrity.preservation_invariant_false"


def test_single_store_cannot_enable_self_promotion():
    manifest = _manifest()
    manifest["cross_platform_quorum"]["single_store_promotion_allowed"] = True

    with pytest.raises(MemoryIntegrityValidationError) as caught:
        validate_memory_manifest(manifest, root=ROOT)
    assert caught.value.code == "memory_integrity.single_store_promotion_enabled"


def test_quorum_threshold_cannot_drop_below_two():
    manifest = _manifest()
    manifest["cross_platform_quorum"]["minimum_matching_checkpoint_roots"] = 1

    with pytest.raises(MemoryIntegrityValidationError) as caught:
        validate_memory_manifest(manifest, root=ROOT)
    assert caught.value.code == "memory_integrity.quorum_threshold_invalid"


def test_recovered_memory_cannot_be_promoted_as_evidence():
    manifest = _manifest()
    manifest["preservation_invariants"]["recovered_memory_not_scientific_evidence"] = False

    with pytest.raises(MemoryIntegrityValidationError) as caught:
        validate_memory_manifest(manifest, root=ROOT)
    assert caught.value.code == "memory_integrity.preservation_invariant_false"


def test_context_recovery_must_remain_additive():
    manifest = _manifest()
    manifest["preservation_invariants"]["conversation_recovery_is_additive"] = False

    with pytest.raises(MemoryIntegrityValidationError) as caught:
        validate_memory_manifest(manifest, root=ROOT)
    assert caught.value.code == "memory_integrity.preservation_invariant_false"
