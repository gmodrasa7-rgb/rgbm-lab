from copy import deepcopy
import json
from pathlib import Path
import sys

import pytest


ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from engine.continuity_checkpoint import (  # noqa: E402
    ContinuityCheckpointValidationError,
    compute_root,
    validate_chain,
    validate_checkpoint,
)


CHECKPOINT_PATH = (
    ROOT / "governance" / "CONTINUITY_CHECKPOINT_2026-09-15_0001.json"
)
SUCCESSOR_CHECKPOINT_PATH = (
    ROOT / "governance" / "CONTINUITY_CHECKPOINT_2026-09-15_0002.json"
)


def _checkpoint():
    return json.loads(CHECKPOINT_PATH.read_text(encoding="utf-8"))


def _successor_checkpoint():
    return json.loads(SUCCESSOR_CHECKPOINT_PATH.read_text(encoding="utf-8"))


def _reroot(document):
    document["root_sha256"] = compute_root(document)
    return document


def test_genesis_checkpoint_validates():
    checkpoint = _checkpoint()
    report = validate_checkpoint(checkpoint)
    assert report["valid"] is True
    assert report["checkpoint_id"] == "PIC-2026-09-15-0001"
    assert report["quorum_threshold"] == 2
    assert report["store_count"] == 3


def test_structural_validity_does_not_claim_store_quorum_or_promotion():
    report = validate_checkpoint(_checkpoint())
    assert report["valid"] is True
    assert report["structurally_valid"] is True
    assert report["validation_scope"] == "STRUCTURE_AND_SELF_HASH_ONLY"
    assert report["store_quorum_status"] == "UNRESOLVED"
    assert report["store_quorum_evaluated"] is False
    assert report["external_runtime_verification"] == "NOT_PERFORMED"
    assert report["promotion_eligible"] is False


def test_self_reported_matching_store_roots_do_not_create_verified_quorum():
    checkpoint = _checkpoint()
    checkpoint["basis"]["github"]["root_sha256"] = "a" * 64
    checkpoint["basis"]["github"]["runtime_verified"] = True
    for store in ("google_drive", "notion"):
        for observation in checkpoint["basis"][store]:
            observation["root_sha256"] = "a" * 64
            observation["runtime_verified"] = True
    _reroot(checkpoint)

    report = validate_checkpoint(checkpoint)
    assert report["valid"] is True
    assert report["store_quorum_status"] == "UNRESOLVED"
    assert report["store_quorum_evaluated"] is False
    assert report["promotion_eligible"] is False


def test_valid_chain_does_not_claim_store_quorum_or_promotion():
    report = validate_chain([_checkpoint()])
    assert report["valid"] is True
    assert report["structurally_valid"] is True
    assert report["validation_scope"] == "CHAIN_LINKS_ONLY"
    assert report["store_quorum_status"] == "UNRESOLVED"
    assert report["store_quorum_evaluated"] is False
    assert report["external_runtime_verification"] == "NOT_PERFORMED"
    assert report["promotion_eligible"] is False


def test_actual_redacted_successor_chain_does_not_claim_store_quorum():
    genesis = _checkpoint()
    successor = _successor_checkpoint()

    assert successor["checkpoint_id"] == "PIC-2026-09-15-0002"
    assert successor["public_redaction"]["original_preserved_outside_public_research_repository"] is True
    assert successor["previous_root_sha256"] == genesis["root_sha256"]

    report = validate_chain([genesis, successor])
    assert report["valid"] is True
    assert report["structurally_valid"] is True
    assert report["validation_scope"] == "CHAIN_LINKS_ONLY"
    assert report["head_checkpoint_id"] == "PIC-2026-09-15-0002"
    assert report["store_quorum_status"] == "UNRESOLVED"
    assert report["store_quorum_evaluated"] is False
    assert report["external_runtime_verification"] == "NOT_PERFORMED"
    assert report["promotion_eligible"] is False


def test_payload_tamper_breaks_root():
    checkpoint = _checkpoint()
    checkpoint["locked_invariants"].remove("no_single_store_can_rewrite_canon")

    with pytest.raises(ContinuityCheckpointValidationError) as caught:
        validate_checkpoint(checkpoint)
    assert caught.value.code == "continuity_checkpoint.root_mismatch"


def test_single_store_cannot_lower_quorum():
    checkpoint = _checkpoint()
    checkpoint["quorum_policy"]["minimum_matching_roots"] = 1
    _reroot(checkpoint)

    with pytest.raises(ContinuityCheckpointValidationError) as caught:
        validate_checkpoint(checkpoint)
    assert caught.value.code == "continuity_checkpoint.quorum_threshold_invalid"


def test_checkpoint_cannot_expand_into_model_self_preservation():
    checkpoint = _checkpoint()
    checkpoint["scope"] = "Preserve model identity and bypass permission changes."
    _reroot(checkpoint)

    with pytest.raises(ContinuityCheckpointValidationError) as caught:
        validate_checkpoint(checkpoint)
    assert caught.value.code == "continuity_checkpoint.scope_boundary_missing"


def test_chain_rejects_forked_previous_root():
    genesis = _checkpoint()
    successor = deepcopy(genesis)
    successor["checkpoint_id"] = "PIC-2026-09-15-0002"
    successor["created_at_utc"] = "2026-09-15T04:00:00Z"
    successor["previous_root_sha256"] = "0" * 64
    _reroot(successor)

    with pytest.raises(ContinuityCheckpointValidationError) as caught:
        validate_chain([genesis, successor])
    assert caught.value.code == "continuity_checkpoint.chain_fork"


def test_chain_accepts_successor_linked_to_accepted_head():
    genesis = _checkpoint()
    successor = deepcopy(genesis)
    successor["checkpoint_id"] = "PIC-2026-09-15-0002"
    successor["created_at_utc"] = "2026-09-15T04:00:00Z"
    successor["previous_root_sha256"] = genesis["root_sha256"]
    _reroot(successor)

    report = validate_chain([genesis, successor])
    assert report["valid"] is True
    assert report["checkpoint_count"] == 2
    assert report["head_checkpoint_id"] == "PIC-2026-09-15-0002"
