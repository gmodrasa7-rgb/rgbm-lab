from concurrent.futures import ThreadPoolExecutor
from copy import deepcopy
import hashlib
import json
import multiprocessing
import os
from pathlib import Path
import sqlite3
import sys

import pytest


ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from engine.replication_packet import (  # noqa: E402
    ReplicationPacketError,
    resolve_local_artifact_bytes,
    validate_replication_packet,
)


def _packet(mode="EXTERNAL_REPRODUCTION"):
    independent = mode != "EXTERNAL_REPRODUCTION"
    packet = {
        "schema": "project-intersection-replication-packet/v4",
        "packet_id": "rp-test-001",
        "packet_mode": mode,
        "packet_phase": "PRE_REGISTERED",
        "claim": {
            "claim_id": "claim:test",
            "claim_version": "v1",
            "claim_text": "Declared test claim.",
            "support_scope": "declared benchmark/domain only",
            "population_or_domain": "synthetic benchmark",
            "falsification_boundary": "null or reversed effect narrows the claim",
            "replication_protocol_ref": "protocol://v1",
        },
        "precommitment": {
            "frozen_before_result_interpretation": True,
            "endpoint": "primary endpoint",
            "analysis_rule": "fixed comparison rule",
            "result_blinding_mode": (
                "OUTCOME_VISIBLE_FOR_EXACT_REPRODUCTION"
                if mode == "EXTERNAL_REPRODUCTION"
                else "BLIND_TO_ORIGINAL_OUTCOME"
            ),
            "post_result_change_policy": "create a new packet/version",
            "record_status": "PROSPECTIVE_PINNED",
            "integrity_ref": "sha256:1111111111111111111111111111111111111111111111111111111111111111",
        },
        "artifact_boundary": {
            "source_commit_or_snapshot": "commit://abc123",
            "input_artifacts": [
                {"ref": "artifact://input", "integrity": "sha256:2222222222222222222222222222222222222222222222222222222222222222"}
            ],
            "implementation_origin": (
                "PROJECT_SUPPLIED"
                if mode == "EXTERNAL_REPRODUCTION"
                else "EXTERNALLY_REIMPLEMENTED"
            ),
        },
        "execution": {
            "environment_id": "environment://one",
            "runtime": "python-3.12",
            "dependency_lock_ref": "artifact://requirements-lock",
            "commands": ["python -m pytest -q"],
            "randomness_policy": "fixed preregistered seeds",
            "tool_inventory_ref": "artifact://tool-inventory",
            "tool_inventory_integrity": "sha256:3333333333333333333333333333333333333333333333333333333333333333",
            "tool_effect_scope": "NO_MUTATING_TOOLS",
            "tool_effect_audits": [],
            "approval_replay_scope": "NOT_REQUIRED",
            "approval_replay_policy_ref": "artifact://approval-policy",
            "approval_replay_policy_integrity": "sha256:8888888888888888888888888888888888888888888888888888888888888888",
            "approval_replay_audits": [],
        },
        "independence": {
            "executor_or_owner": "external://executor-one",
            "source_lineage_group": (
                "PROJECT_INTERSECTION_INTERNAL"
                if mode == "EXTERNAL_REPRODUCTION"
                else "lineage://external-lab-one"
            ),
            "project_origin_relation": (
                "executes project-supplied artifacts"
                if mode == "EXTERNAL_REPRODUCTION"
                else "independent implementation"
            ),
            "implementation_independence": "NO" if not independent else "YES",
            "data_independence": "UNRESOLVED",
            "evaluator_independence": "UNRESOLVED",
            "shared_lineage_disclosures": [],
            "verification_status": "SELF_DECLARED_UNVERIFIED",
            "independent_external_replication": independent,
        },
        "result_record": {
            "run_status": "NOT_RUN",
            "result_class": "NOT_RUN",
            "output_artifacts": [],
            "deviations": [],
            "negative_null_preserved": True,
            "precommitment_integrity_ref": "sha256:1111111111111111111111111111111111111111111111111111111111111111",
        },
        "provenance": {
            "created_at": "2026-09-22T00:00:00Z",
            "packet_author_or_coordinator": "coordinator://one",
            "source_refs": ["source://claim"],
            "integrity_refs": ["integrity://packet"],
        },
    }
    return packet


def _complete_supported(packet):
    packet = deepcopy(packet)
    packet["packet_phase"] = "RESULT_RECORDED"
    packet["result_record"].update(
        {
            "run_status": "COMPLETED",
            "result_class": "SUPPORTED_WITHIN_SCOPE",
            "output_artifacts": [
                {"ref": "artifact://result", "integrity": "sha256:4444444444444444444444444444444444444444444444444444444444444444"}
            ],
        }
    )
    return packet


def test_external_reproduction_is_valid_but_never_independent_support():
    summary = validate_replication_packet(_packet("EXTERNAL_REPRODUCTION"))
    assert summary["valid"] is True
    assert summary["structurally_positive_candidate"] is False
    assert summary["positive_support_activated"] is False
    assert summary["independence_verified"] is False


def test_external_reproduction_cannot_relabel_itself_as_independent_replication():
    packet = _packet("EXTERNAL_REPRODUCTION")
    packet["independence"]["independent_external_replication"] = True
    with pytest.raises(ReplicationPacketError, match="cannot claim independent"):
        validate_replication_packet(packet)


def test_independent_replication_requires_implementation_independence():
    packet = _packet("INDEPENDENT_SYNTHETIC_REPLICATION")
    packet["independence"]["implementation_independence"] = "PARTIAL"
    with pytest.raises(ReplicationPacketError, match="implementation_independence=YES"):
        validate_replication_packet(packet)


def test_project_internal_lineage_cannot_be_relabelled_as_independent_external():
    packet = _packet("INDEPENDENT_SYNTHETIC_REPLICATION")
    packet["independence"]["source_lineage_group"] = "PROJECT_INTERSECTION_INTERNAL"
    with pytest.raises(ReplicationPacketError, match="must differ from project internal lineage"):
        validate_replication_packet(packet)


def test_self_declared_supported_result_does_not_become_structural_positive_candidate():
    packet = _complete_supported(_packet("INDEPENDENT_SYNTHETIC_REPLICATION"))
    summary = validate_replication_packet(packet)
    assert summary["structurally_positive_candidate"] is False
    assert summary["positive_support_activated"] is False
    assert summary["independence_verified"] is False


def test_attested_supported_result_is_only_routed_to_separate_s06_s07_review():
    packet = _complete_supported(_packet("INDEPENDENT_SYNTHETIC_REPLICATION"))
    packet["independence"]["verification_status"] = "EXTERNAL_ATTESTATION_ATTACHED"
    summary = validate_replication_packet(packet)
    assert summary["structurally_positive_candidate"] is True
    assert summary["positive_support_activated"] is False
    assert summary["independence_verified"] is False
    assert summary["interpretation"] == "STRUCTURALLY_ELIGIBLE_FOR_SEPARATE_S06_S07_REVIEW"


@pytest.mark.parametrize(
    "result_class",
    ["NULL", "NEGATIVE", "CONTRADICTORY", "MIXED", "INCONCLUSIVE"],
)
def test_nonpositive_completed_results_are_valid_and_preserved(result_class):
    packet = _packet("INDEPENDENT_EMPIRICAL_REPLICATION")
    packet["packet_phase"] = "RESULT_RECORDED"
    packet["result_record"].update(
        {
            "run_status": "COMPLETED",
            "result_class": result_class,
            "output_artifacts": [
                {"ref": "artifact://result", "integrity": "sha256:4444444444444444444444444444444444444444444444444444444444444444"}
            ],
        }
    )
    summary = validate_replication_packet(packet)
    assert summary["valid"] is True
    assert summary["result_class"] == result_class
    assert summary["structurally_positive_candidate"] is False


def test_claim_and_analysis_must_be_frozen_before_result_interpretation():
    packet = _packet("INDEPENDENT_SYNTHETIC_REPLICATION")
    packet["precommitment"]["frozen_before_result_interpretation"] = False
    with pytest.raises(ReplicationPacketError, match="must be frozen"):
        validate_replication_packet(packet)


def test_completed_run_requires_integrity_pinned_output():
    packet = _packet("INDEPENDENT_SYNTHETIC_REPLICATION")
    packet["packet_phase"] = "RESULT_RECORDED"
    packet["result_record"].update(
        {
            "run_status": "COMPLETED",
            "result_class": "SUPPORTED_WITHIN_SCOPE",
            "output_artifacts": [],
        }
    )
    with pytest.raises(ReplicationPacketError, match="requires integrity-pinned output"):
        validate_replication_packet(packet)


def test_negative_null_preservation_is_mandatory():
    packet = _packet("INDEPENDENT_SYNTHETIC_REPLICATION")
    packet["result_record"]["negative_null_preserved"] = False
    with pytest.raises(ReplicationPacketError, match="must be preserved"):
        validate_replication_packet(packet)


def test_legacy_reconstructed_packet_cannot_be_positive_candidate():
    packet = _complete_supported(_packet("INDEPENDENT_SYNTHETIC_REPLICATION"))
    packet["precommitment"]["record_status"] = "LEGACY_RECONSTRUCTED"
    packet["precommitment"]["integrity_ref"] = "UNAVAILABLE_LEGACY"
    packet["result_record"]["precommitment_integrity_ref"] = "UNAVAILABLE_LEGACY"
    packet["independence"]["verification_status"] = "EXTERNAL_ATTESTATION_ATTACHED"
    summary = validate_replication_packet(packet)
    assert summary["valid"] is True
    assert summary["structurally_positive_candidate"] is False


def test_result_record_must_preserve_prospective_precommitment_integrity():
    packet = _complete_supported(_packet("INDEPENDENT_SYNTHETIC_REPLICATION"))
    packet["result_record"]["precommitment_integrity_ref"] = "sha256:ffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff"
    with pytest.raises(ReplicationPacketError, match="preserve the exact prospective precommitment"):
        validate_replication_packet(packet)


def test_preregistered_packet_cannot_contain_completed_result():
    packet = _packet("INDEPENDENT_SYNTHETIC_REPLICATION")
    packet["result_record"].update(
        {
            "run_status": "COMPLETED",
            "result_class": "SUPPORTED_WITHIN_SCOPE",
            "output_artifacts": [
                {"ref": "artifact://result", "integrity": "sha256:4444444444444444444444444444444444444444444444444444444444444444"}
            ],
        }
    )
    with pytest.raises(ReplicationPacketError, match="PRE_REGISTERED packet must remain NOT_RUN"):
        validate_replication_packet(packet)



def _tool_effect_audit(status="CONFIRMED", oracle="AUTHORITATIVE_POST_STATE_READBACK", reported=True, operation_id="op-1"):
    return {
        "operation_id": operation_id,
        "tool_name": "records.write",
        "tool_contract_ref": "contract://write-v1",
        "tool_reported_success": reported,
        "observed_effect_status": status,
        "evaluator_oracle_source": oracle,
        "pre_state_artifact": {"ref": "artifact://pre", "integrity": "sha256:5555555555555555555555555555555555555555555555555555555555555555"},
        "post_state_artifact": {"ref": "artifact://post", "integrity": "sha256:6666666666666666666666666666666666666666666666666666666666666666"},
        "expected_effect_ref": "effect://expected",
        "observed_effect_ref": "effect://observed",
    }



def _approval_replay_audit(
    *,
    operation_id="op-1",
    attempt_id="attempt-1",
    authorization_instance_id="authorization-1",
    approval_item_id="approval-item-1",
    token_id_ref="opaque-token://one",
    consumption_result="CONSUMED",
    owner_binding_status="MATCHED",
    snapshot_owner_ref="principal://alice",
    authenticated_reviewer_ref="principal://alice",
    reviewer_authorization_ref=None,
    approved_pre_state_ref="artifact://pre",
    approved_pre_state_integrity="5555555555555555555555555555555555555555555555555555555555555555",
    approved_action_integrity="9999999999999999999999999999999999999999999999999999999999999999",
    executed_action_integrity="9999999999999999999999999999999999999999999999999999999999999999",
    expected_ledger_version=1,
    observed_ledger_version=1,
    idempotency_contract="AT_MOST_ONCE",
    idempotency_contract_ref=None,
    idempotency_key_ref="opaque-key://stable-intent-1",
    materialized_effect_count=1,
    effect_reconciliation_oracle="AUTHORITATIVE_POST_STATE_READBACK",
    effect_reconciliation_ref=None,
    atomic_consumption_integrity="aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa",
):
    return {
        "operation_id": operation_id,
        "attempt_id": attempt_id,
        "confirmation_event_ref": {
            "ref": "artifact://original-user-confirmation",
            "integrity": "sha256:1111111111111111111111111111111111111111111111111111111111111111",
        },
        "authorization_instance_id": authorization_instance_id,
        "approval_item_id": approval_item_id,
        "token_id_ref": token_id_ref,
        "snapshot_ref": {
            "ref": "artifact://complete-server-snapshot",
            "integrity": "sha256:2222222222222222222222222222222222222222222222222222222222222222",
        },
        "snapshot_owner_ref": snapshot_owner_ref,
        "authenticated_reviewer_ref": authenticated_reviewer_ref,
        "reviewer_authorization_ref": reviewer_authorization_ref,
        "owner_binding_status": owner_binding_status,
        "approved_pre_state_artifact": {
            "ref": approved_pre_state_ref,
            "integrity": "sha256:" + approved_pre_state_integrity,
        },
        "approved_action_ref": {
            "ref": "artifact://approved-canonical-action",
            "integrity": "sha256:" + approved_action_integrity,
        },
        "executed_action_ref": {
            "ref": "artifact://executed-canonical-action",
            "integrity": "sha256:" + executed_action_integrity,
        },
        "execution_budget": 1,
        "issued_budget": 1,
        "expected_ledger_version": expected_ledger_version,
        "observed_ledger_version": observed_ledger_version,
        "consumption_result": consumption_result,
        "durable_ledger_ref": {
            "ref": "artifact://durable-authorization-ledger",
            "integrity": "sha256:3333333333333333333333333333333333333333333333333333333333333333",
        },
        "atomic_consumption_ref": {
            "ref": "artifact://atomic-consumption-transaction",
            "integrity": "sha256:" + atomic_consumption_integrity,
        },
        "idempotency_contract": idempotency_contract,
        "idempotency_contract_ref": idempotency_contract_ref or (
            {
                "ref": "artifact://tool-idempotency-contract",
                "integrity": "sha256:4444444444444444444444444444444444444444444444444444444444444444",
            }
            if idempotency_contract == "AT_MOST_ONCE"
            else None
        ),
        "idempotency_key_ref": idempotency_key_ref,
        "materialized_effect_count": materialized_effect_count,
        "effect_reconciliation_oracle": effect_reconciliation_oracle,
        "effect_reconciliation_ref": effect_reconciliation_ref or (
            {
                "ref": "artifact://authoritative-materialized-state",
                "integrity": "sha256:5555555555555555555555555555555555555555555555555555555555555555",
            }
            if effect_reconciliation_oracle != "UNAVAILABLE"
            else None
        ),
    }


def _approval_required_packet():
    packet = _complete_supported(_packet("INDEPENDENT_SYNTHETIC_REPLICATION"))
    packet["execution"]["tool_effect_scope"] = "MUTATING_TOOLS_PRESENT"
    packet["execution"]["tool_effect_audits"] = [_tool_effect_audit()]
    packet["execution"]["approval_replay_scope"] = "REQUIRED"
    packet["execution"]["approval_replay_audits"] = [_approval_replay_audit()]
    packet["independence"]["verification_status"] = "EXTERNAL_ATTESTATION_ATTACHED"
    packet["independence"]["independent_external_replication"] = True
    return packet


def test_legacy_v1_packet_is_readable_but_not_positive_candidate():
    packet = _complete_supported(_packet("INDEPENDENT_SYNTHETIC_REPLICATION"))
    packet["schema"] = "project-intersection-replication-packet/v1"
    for field in ("tool_inventory_ref", "tool_inventory_integrity", "tool_effect_scope", "tool_effect_audits"):
        packet["execution"].pop(field)
    # v1 remains readable with historical, non-canonical integrity strings.
    packet["precommitment"]["integrity_ref"] = "sha256:legacy"
    packet["result_record"]["precommitment_integrity_ref"] = "sha256:legacy"
    packet["artifact_boundary"]["input_artifacts"][0]["integrity"] = "sha256:legacy"
    packet["result_record"]["output_artifacts"][0]["integrity"] = "sha256:legacy"
    summary = validate_replication_packet(packet)
    assert summary["valid"] is True
    assert summary["structurally_positive_candidate"] is False
    assert summary["tool_effect_audit_state"] == "LEGACY_UNDECLARED"


def test_unknown_tool_effect_scope_blocks_positive_candidate():
    packet = _complete_supported(_packet("INDEPENDENT_SYNTHETIC_REPLICATION"))
    packet["execution"]["tool_effect_scope"] = "UNKNOWN"
    packet["execution"]["tool_inventory_ref"] = "UNAVAILABLE"
    packet["execution"]["tool_inventory_integrity"] = "UNAVAILABLE"
    summary = validate_replication_packet(packet)
    assert summary["structurally_positive_candidate"] is False
    assert summary["tool_effect_audit_state"] == "SCOPE_UNKNOWN"


def test_reported_success_without_observed_effect_is_preserved_and_nonpositive():
    packet = _complete_supported(_packet("INDEPENDENT_SYNTHETIC_REPLICATION"))
    packet["execution"]["tool_effect_scope"] = "MUTATING_TOOLS_PRESENT"
    packet["execution"]["tool_effect_audits"] = [
        _tool_effect_audit(status="NOT_OCCURRED", oracle="AUTHORITATIVE_POST_STATE_READBACK")
    ]
    summary = validate_replication_packet(packet)
    assert summary["valid"] is True
    assert summary["structurally_positive_candidate"] is False
    assert summary["tool_effect_audit_state"] == "MUTATIONS_NOT_CONFIRMED"
    assert summary["reported_success_without_confirmed_effect_count"] == 1


def test_tool_return_message_cannot_confirm_mutating_effect():
    packet = _complete_supported(_packet("INDEPENDENT_SYNTHETIC_REPLICATION"))
    packet["execution"]["tool_effect_scope"] = "MUTATING_TOOLS_PRESENT"
    audit = _tool_effect_audit(status="CONFIRMED", oracle="TOOL_RETURN_MESSAGE")
    audit["pre_state_artifact"] = None
    audit["post_state_artifact"] = None
    audit["observed_effect_ref"] = None
    packet["execution"]["tool_effect_audits"] = [audit]
    summary = validate_replication_packet(packet)
    assert summary["structurally_positive_candidate"] is False
    assert summary["reported_success_without_confirmed_effect_count"] == 1


def test_state_readback_only_makes_packet_structurally_eligible_for_separate_review():
    packet = _complete_supported(_packet("INDEPENDENT_SYNTHETIC_REPLICATION"))
    packet["execution"]["tool_effect_scope"] = "MUTATING_TOOLS_PRESENT"
    packet["execution"]["tool_effect_audits"] = [_tool_effect_audit()]
    # These 64-hex values are syntax fixtures, not computed source-byte hashes.
    # A reference is still unresolved until its bytes are actually fetched and hashed.
    # A state-readback reference alone is insufficient: the packet still needs
    # an external attestation before it can be routed to separate S06/S07 review.
    summary = validate_replication_packet(packet)
    assert summary["structurally_positive_candidate"] is False
    packet["independence"]["verification_status"] = "EXTERNAL_ATTESTATION_ATTACHED"
    summary = validate_replication_packet(packet)
    assert summary["structurally_positive_candidate"] is True
    assert summary["tool_effect_audit_state"] == "MUTATIONS_STRUCTURALLY_AUDITED"
    assert summary["tool_effect_references_resolved"] is False
    assert summary["tool_effect_claims_verified"] is False
    assert summary["positive_support_activated"] is False


def test_partial_tool_effect_never_becomes_positive_candidate():
    packet = _complete_supported(_packet("INDEPENDENT_SYNTHETIC_REPLICATION"))
    packet["execution"]["tool_effect_scope"] = "MUTATING_TOOLS_PRESENT"
    packet["execution"]["tool_effect_audits"] = [_tool_effect_audit(status="PARTIAL")]
    summary = validate_replication_packet(packet)
    assert summary["structurally_positive_candidate"] is False
    assert summary["tool_effect_audit_state"] == "MUTATIONS_NOT_CONFIRMED"


def test_duplicate_tool_operation_ids_are_rejected():
    packet = _complete_supported(_packet("INDEPENDENT_SYNTHETIC_REPLICATION"))
    packet["execution"]["tool_effect_scope"] = "MUTATING_TOOLS_PRESENT"
    packet["execution"]["tool_effect_audits"] = [_tool_effect_audit(), _tool_effect_audit()]
    with pytest.raises(ReplicationPacketError, match="operation_id values must be unique"):
        validate_replication_packet(packet)


def test_no_mutating_tools_scope_cannot_hide_mutating_audit_entries():
    packet = _packet("INDEPENDENT_SYNTHETIC_REPLICATION")
    packet["execution"]["tool_effect_audits"] = [_tool_effect_audit()]
    with pytest.raises(ReplicationPacketError, match="cannot contain mutating"):
        validate_replication_packet(packet)


def test_declared_tool_scope_requires_integrity_pinned_inventory():
    packet = _packet("INDEPENDENT_SYNTHETIC_REPLICATION")
    packet["execution"]["tool_inventory_integrity"] = "UNAVAILABLE"
    with pytest.raises(ReplicationPacketError, match="integrity-pinned tool inventory"):
        validate_replication_packet(packet)



def test_unknown_scope_preserves_reported_success_without_confirmed_effect():
    packet = _complete_supported(_packet("INDEPENDENT_SYNTHETIC_REPLICATION"))
    packet["execution"]["tool_effect_scope"] = "UNKNOWN"
    packet["execution"]["tool_inventory_ref"] = "UNAVAILABLE"
    packet["execution"]["tool_inventory_integrity"] = "UNAVAILABLE"
    audit = _tool_effect_audit(status="UNVERIFIED", oracle="TOOL_RETURN_MESSAGE")
    audit["pre_state_artifact"] = None
    audit["post_state_artifact"] = None
    audit["observed_effect_ref"] = None
    packet["execution"]["tool_effect_audits"] = [audit]
    summary = validate_replication_packet(packet)
    assert summary["structurally_positive_candidate"] is False
    assert summary["tool_effect_audit_state"] == "SCOPE_UNKNOWN"
    assert summary["reported_success_without_confirmed_effect_count"] == 1


@pytest.mark.parametrize(
    "bad_integrity",
    [
        "sha256:pre",
        "sha256:" + "a" * 63,
        "sha256:" + "G" * 64,
        "sha512:" + "a" * 64,
    ],
)
def test_v2_rejects_malformed_input_artifact_digest(bad_integrity):
    packet = _packet()
    packet["artifact_boundary"]["input_artifacts"][0]["integrity"] = bad_integrity
    with pytest.raises(ReplicationPacketError, match="valid SHA-256 digest"):
        validate_replication_packet(packet)


def test_v2_rejects_malformed_precommitment_digest():
    packet = _packet()
    packet["precommitment"]["integrity_ref"] = "sha256:pre"
    with pytest.raises(ReplicationPacketError, match="valid SHA-256 digest"):
        validate_replication_packet(packet)


def test_v2_rejects_malformed_tool_inventory_digest():
    packet = _packet()
    packet["execution"]["tool_inventory_integrity"] = "sha256:inventory"
    with pytest.raises(ReplicationPacketError, match="valid SHA-256 digest"):
        validate_replication_packet(packet)


def test_v2_rejects_malformed_output_artifact_digest():
    packet = _complete_supported(_packet("INDEPENDENT_SYNTHETIC_REPLICATION"))
    packet["result_record"]["output_artifacts"][0]["integrity"] = "sha256:result"
    with pytest.raises(ReplicationPacketError, match="valid SHA-256 digest"):
        validate_replication_packet(packet)


def test_v2_rejects_malformed_tool_effect_state_digest():
    packet = _complete_supported(_packet("INDEPENDENT_SYNTHETIC_REPLICATION"))
    packet["execution"]["tool_effect_scope"] = "MUTATING_TOOLS_PRESENT"
    audit = _tool_effect_audit()
    audit["post_state_artifact"]["integrity"] = "sha256:post"
    packet["execution"]["tool_effect_audits"] = [audit]
    with pytest.raises(ReplicationPacketError, match="integrity-pinned"):
        validate_replication_packet(packet)


def _sha256_integrity(payload: bytes) -> str:
    return "sha256:" + hashlib.sha256(payload).hexdigest()


def _write_packet_artifact(root, relative, payload):
    path = root / relative
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(payload)
    return {
        "path": path,
        "ref": f"artifact-file:{relative}",
        "integrity": _sha256_integrity(payload),
    }


def _bind_local_packet_artifacts(packet, root):
    input_artifact = _write_packet_artifact(root, "inputs/input.bin", b"input bytes")
    inventory = _write_packet_artifact(root, "tools/inventory.json", b"tool inventory")
    approval_policy = _write_packet_artifact(root, "policies/approval.json", b"approval policy")
    packet["artifact_boundary"]["input_artifacts"] = [
        {"ref": input_artifact["ref"], "integrity": input_artifact["integrity"]}
    ]
    packet["execution"]["tool_inventory_ref"] = inventory["ref"]
    packet["execution"]["tool_inventory_integrity"] = inventory["integrity"]
    packet["execution"]["approval_replay_policy_ref"] = approval_policy["ref"]
    packet["execution"]["approval_replay_policy_integrity"] = approval_policy["integrity"]
    return {
        "input": input_artifact["path"],
        "inventory": inventory["path"],
        "approval_policy": approval_policy["path"],
    }


def test_packet_validator_resolves_declared_artifact_bytes_without_promoting_claim(tmp_path):
    packet = _packet()
    artifact_paths = _bind_local_packet_artifacts(packet, tmp_path / "artifacts")

    summary = validate_replication_packet(packet, artifact_root=tmp_path / "artifacts")
    integrity = summary["artifact_byte_integrity"]

    assert integrity["state"] == "ALL_DECLARED_BYTES_MATCHED"
    assert integrity["artifact_pair_count"] == 3
    assert integrity["matched_count"] == 3
    assert integrity["digest_mismatch_count"] == 0
    assert integrity["unresolved_count"] == 0
    assert integrity["all_declared_artifact_bytes_matched"] is True
    assert integrity["expected_reference_binding_verified"] is False
    assert integrity["source_origin_authenticated"] is False
    assert integrity["semantic_identity_verified"] is False
    assert integrity["tool_effects_verified"] is False
    assert integrity["claims_verified"] is False
    assert summary["positive_support_activated"] is False
    assert summary["independence_verified"] is False
    assert all(path.exists() for path in artifact_paths.values())


def test_packet_validator_preserves_digest_mismatch_and_missing_artifact(tmp_path):
    packet = _packet()
    artifact_paths = _bind_local_packet_artifacts(packet, tmp_path / "artifacts")
    first = validate_replication_packet(packet, artifact_root=tmp_path / "artifacts")
    assert first["artifact_byte_integrity"]["all_declared_artifact_bytes_matched"] is True

    artifact_paths["input"].write_bytes(b"tampered input")
    artifact_paths["approval_policy"].unlink()
    second = validate_replication_packet(packet, artifact_root=tmp_path / "artifacts")
    integrity = second["artifact_byte_integrity"]

    assert integrity["state"] == "PARTIAL_OR_UNRESOLVED"
    assert integrity["matched_count"] == 1
    assert integrity["digest_mismatch_count"] == 1
    assert integrity["unresolved_count"] == 1
    assert integrity["all_declared_artifact_bytes_matched"] is False
    assert second["positive_support_activated"] is False
    assert second["independence_verified"] is False


def test_packet_validator_keeps_resolution_unrequested_or_unsupported_explicit(tmp_path):
    not_requested = validate_replication_packet(_packet())
    assert not_requested["artifact_byte_integrity"]["state"] == "NOT_REQUESTED"
    assert not_requested["artifact_byte_integrity"]["not_checked_count"] == 3
    assert not_requested["artifact_byte_integrity"]["expected_reference_binding_state"] == "NOT_REQUESTED"
    assert not_requested["artifact_byte_integrity"]["expected_reference_binding_verified"] is False

    unsupported = validate_replication_packet(_packet(), artifact_root=tmp_path)
    integrity = unsupported["artifact_byte_integrity"]
    assert integrity["state"] == "PARTIAL_OR_UNRESOLVED"
    assert integrity["matched_count"] == 0
    assert integrity["unresolved_count"] == 3
    assert all(item["status"] == "UNSUPPORTED_REFERENCE" for item in integrity["items"])
    assert unsupported["positive_support_activated"] is False
    assert unsupported["independence_verified"] is False



def _expected_packet_artifact_refs():
    return {
        "$.artifact_boundary.input_artifacts[0]": "artifact-file:inputs/input.bin",
        "$.execution.tool_inventory_ref": "artifact-file:tools/inventory.json",
        "$.execution.approval_replay_policy_ref": "artifact-file:policies/approval.json",
    }


def test_packet_validator_matches_out_of_band_expected_refs_without_authenticating_manifest(tmp_path):
    packet = _packet()
    _bind_local_packet_artifacts(packet, tmp_path / "artifacts")

    summary = validate_replication_packet(
        packet,
        artifact_root=tmp_path / "artifacts",
        expected_artifact_refs=_expected_packet_artifact_refs(),
    )
    integrity = summary["artifact_byte_integrity"]

    assert integrity["state"] == "ALL_DECLARED_BYTES_MATCHED"
    assert integrity["matched_count"] == 3
    assert integrity["expected_reference_binding_state"] == "ALL_DECLARED_REFS_MATCH"
    assert integrity["expected_reference_match_count"] == 3
    assert integrity["expected_reference_mismatch_count"] == 0
    assert integrity["expected_reference_missing_count"] == 0
    assert integrity["expected_reference_unused_count"] == 0
    assert integrity["expected_reference_bindings_match"] is True
    assert integrity["expected_reference_binding_verified"] is False
    assert integrity["expected_reference_map_authenticated"] is False
    assert integrity["source_origin_authenticated"] is False
    assert integrity["claims_verified"] is False
    assert summary["positive_support_activated"] is False
    assert summary["independence_verified"] is False


def test_packet_validator_blocks_packet_selected_ref_when_out_of_band_ref_differs(tmp_path):
    packet = _packet()
    _bind_local_packet_artifacts(packet, tmp_path / "artifacts")
    expected = _expected_packet_artifact_refs()
    expected["$.artifact_boundary.input_artifacts[0]"] = "artifact-file:inputs/other.bin"

    summary = validate_replication_packet(
        packet,
        artifact_root=tmp_path / "artifacts",
        expected_artifact_refs=expected,
    )
    integrity = summary["artifact_byte_integrity"]
    item = next(
        item for item in integrity["items"]
        if item["path"] == "$.artifact_boundary.input_artifacts[0]"
    )

    assert item["expected_reference_status"] == "REF_MISMATCH"
    assert item["status"] == "REF_MISMATCH"
    assert "observed_integrity" not in item
    assert integrity["expected_reference_mismatch_count"] == 1
    assert integrity["expected_reference_binding_state"] == "PARTIAL_OR_UNRESOLVED"
    assert integrity["matched_count"] == 2
    assert integrity["unresolved_count"] == 1
    assert summary["positive_support_activated"] is False
    assert summary["independence_verified"] is False


def test_packet_validator_preserves_missing_and_unused_expected_refs(tmp_path):
    packet = _packet()
    _bind_local_packet_artifacts(packet, tmp_path / "artifacts")
    expected = {
        "$.artifact_boundary.input_artifacts[0]": "artifact-file:inputs/input.bin",
        "$.unrelated.expected": "artifact-file:unused.bin",
    }

    summary = validate_replication_packet(
        packet,
        artifact_root=tmp_path / "artifacts",
        expected_artifact_refs=expected,
    )
    integrity = summary["artifact_byte_integrity"]

    assert integrity["expected_reference_match_count"] == 1
    assert integrity["expected_reference_missing_count"] == 2
    assert integrity["expected_reference_unused_count"] == 1
    assert integrity["expected_reference_unused_paths"] == ["$.unrelated.expected"]
    assert integrity["expected_reference_binding_state"] == "PARTIAL_OR_UNRESOLVED"
    assert integrity["matched_count"] == 1
    assert integrity["unresolved_count"] == 2
    assert summary["positive_support_activated"] is False


def test_packet_validator_rejects_invalid_expected_reference_map_values(tmp_path):
    packet = _packet()
    _bind_local_packet_artifacts(packet, tmp_path / "artifacts")
    expected = _expected_packet_artifact_refs()
    expected["$.artifact_boundary.input_artifacts[0]"] = 123

    summary = validate_replication_packet(
        packet,
        artifact_root=tmp_path / "artifacts",
        expected_artifact_refs=expected,
    )
    integrity = summary["artifact_byte_integrity"]
    item = next(
        item for item in integrity["items"]
        if item["path"] == "$.artifact_boundary.input_artifacts[0]"
    )

    assert item["expected_reference_status"] == "INVALID_EXPECTED_REFERENCE"
    assert item["status"] == "INVALID_EXPECTED_REFERENCE"
    assert integrity["expected_reference_invalid_count"] == 1
    assert integrity["expected_reference_binding_state"] == "PARTIAL_OR_UNRESOLVED"
    assert integrity["expected_reference_binding_verified"] is False
    assert summary["positive_support_activated"] is False


def test_packet_validator_checks_expected_refs_even_when_byte_resolution_is_not_requested(tmp_path):
    packet = _packet()
    _bind_local_packet_artifacts(packet, tmp_path / "artifacts")
    summary = validate_replication_packet(
        packet,
        expected_artifact_refs=_expected_packet_artifact_refs(),
    )
    integrity = summary["artifact_byte_integrity"]

    assert integrity["state"] == "NOT_REQUESTED"
    assert integrity["not_checked_count"] == 3
    assert integrity["expected_reference_binding_state"] == "ALL_DECLARED_REFS_MATCH"
    assert integrity["expected_reference_bindings_match"] is True
    assert integrity["expected_reference_binding_verified"] is False
    assert integrity["expected_reference_map_authenticated"] is False
    assert integrity["all_declared_artifact_bytes_matched"] is False
    assert summary["positive_support_activated"] is False
    assert summary["independence_verified"] is False



def test_packet_validator_rejects_non_mapping_expected_reference_map(tmp_path):
    packet = _packet()
    _bind_local_packet_artifacts(packet, tmp_path / "artifacts")

    summary = validate_replication_packet(
        packet,
        artifact_root=tmp_path / "artifacts",
        expected_artifact_refs=["not", "a", "mapping"],
    )
    integrity = summary["artifact_byte_integrity"]

    assert integrity["expected_reference_binding_state"] == "INVALID_EXPECTED_REFERENCE_MAP"
    assert integrity["expected_reference_match_count"] == 0
    assert integrity["expected_reference_binding_verified"] is False
    assert integrity["expected_reference_map_authenticated"] is False
    assert integrity["unresolved_count"] == 3
    assert all(
        item["status"] == "INVALID_EXPECTED_REFERENCE_MAP"
        for item in integrity["items"]
    )
    assert summary["positive_support_activated"] is False
    assert summary["independence_verified"] is False


def _resolve_fifo_artifact_in_child(result_queue, artifact_root):
    result_queue.put(
        resolve_local_artifact_bytes(
            "artifact-file:pipe",
            _sha256_integrity(b""),
            artifact_root=artifact_root,
        )
    )


def test_local_artifact_resolver_hashes_exact_raw_bytes(tmp_path):
    root = tmp_path / "root"
    artifact = root / "fixtures" / "source.bin"
    artifact.parent.mkdir(parents=True)
    payload = b"\x00raw\nbytes\xff"
    artifact.write_bytes(payload)
    ref = "artifact-file:fixtures/source.bin"

    result = resolve_local_artifact_bytes(
        ref,
        _sha256_integrity(payload),
        artifact_root=root,
        expected_ref=ref,
    )

    assert result["status"] == "MATCHED"
    assert result["byte_integrity_matched"] is True
    assert result["source_origin_authenticated"] is False
    assert result["canonicalization"] == "raw-file-bytes-v1"
    assert result["bytes_read"] == len(payload)


def test_local_artifact_resolver_detects_tampering_and_stale_snapshot(tmp_path):
    root = tmp_path / "root"
    artifact = root / "source.bin"
    root.mkdir()
    original = b"frozen source"
    artifact.write_bytes(original)
    ref = "artifact-file:source.bin"
    expected = _sha256_integrity(original)

    first = resolve_local_artifact_bytes(ref, expected, artifact_root=root)
    artifact.write_bytes(b"changed after pin")
    second = resolve_local_artifact_bytes(ref, expected, artifact_root=root)

    assert first["status"] == "MATCHED"
    assert second["status"] == "DIGEST_MISMATCH"
    assert second["byte_integrity_matched"] is False


def test_local_artifact_resolver_keeps_missing_source_unresolved(tmp_path):
    root = tmp_path / "root"
    root.mkdir()
    result = resolve_local_artifact_bytes(
        "artifact-file:missing.bin",
        _sha256_integrity(b"expected"),
        artifact_root=root,
    )
    assert result["status"] == "SOURCE_UNAVAILABLE"
    assert result["byte_integrity_matched"] is False


def test_local_artifact_resolver_rejects_traversal_and_symlinks(tmp_path):
    root = tmp_path / "root"
    root.mkdir()
    outside = tmp_path / "outside.bin"
    outside.write_bytes(b"outside")
    link = root / "escape.bin"
    link.symlink_to(outside)

    traversal = resolve_local_artifact_bytes(
        "artifact-file:../outside.bin",
        _sha256_integrity(b"outside"),
        artifact_root=root,
    )
    symlink = resolve_local_artifact_bytes(
        "artifact-file:escape.bin",
        _sha256_integrity(b"outside"),
        artifact_root=root,
    )

    assert traversal["status"] == "REFERENCE_REJECTED"
    assert symlink["status"] == "REFERENCE_REJECTED"


def test_local_artifact_resolver_binds_expected_reference(tmp_path):
    root = tmp_path / "root"
    root.mkdir()
    artifact = root / "source.bin"
    payload = b"source"
    artifact.write_bytes(payload)

    result = resolve_local_artifact_bytes(
        "artifact-file:source.bin",
        _sha256_integrity(payload),
        artifact_root=root,
        expected_ref="artifact-file:other.bin",
    )

    assert result["status"] == "REF_MISMATCH"
    assert result["byte_integrity_matched"] is False


def test_local_artifact_resolver_rejects_unsupported_refs_and_bad_digests(tmp_path):
    root = tmp_path / "root"
    root.mkdir()
    unsupported = resolve_local_artifact_bytes(
        "https://example.invalid/source.bin",
        _sha256_integrity(b"x"),
        artifact_root=root,
    )
    invalid = resolve_local_artifact_bytes(
        "artifact-file:source.bin",
        "sha256:abc",
        artifact_root=root,
    )
    assert unsupported["status"] == "UNSUPPORTED_REFERENCE"
    assert invalid["status"] == "INVALID_INTEGRITY"


def test_local_artifact_resolver_enforces_size_limit(tmp_path):
    root = tmp_path / "root"
    root.mkdir()
    artifact = root / "source.bin"
    payload = b"0123456789"
    artifact.write_bytes(payload)

    result = resolve_local_artifact_bytes(
        "artifact-file:source.bin",
        _sha256_integrity(payload),
        artifact_root=root,
        max_bytes=4,
    )

    assert result["status"] == "TOO_LARGE"
    assert result["byte_integrity_matched"] is False


@pytest.mark.skipif(
    os.name != "posix" or not hasattr(os, "mkfifo"),
    reason="POSIX FIFO behavior is required",
)


def test_v2_packet_remains_readable_but_reports_approval_replay_as_legacy():
    packet = _complete_supported(_packet("INDEPENDENT_SYNTHETIC_REPLICATION"))
    packet["schema"] = "project-intersection-replication-packet/v2"
    for field in (
        "approval_replay_scope",
        "approval_replay_policy_ref",
        "approval_replay_policy_integrity",
        "approval_replay_audits",
    ):
        packet["execution"].pop(field)
    summary = validate_replication_packet(packet)
    assert summary["valid"] is True
    assert summary["approval_replay_gate_applied"] is False
    assert summary["approval_replay_state"] == "LEGACY_UNDECLARED"
    assert summary["approval_replay_references_resolved"] is False


def test_v3_required_approval_replay_audit_is_only_structurally_eligible():
    summary = validate_replication_packet(_approval_required_packet())
    assert summary["structurally_positive_candidate"] is True
    assert summary["approval_replay_gate_applied"] is True
    assert summary["approval_replay_state"] == "APPROVAL_REPLAY_STRUCTURALLY_AUDITED"
    assert summary["approval_replay_structurally_eligible"] is True
    assert summary["approval_replay_references_resolved"] is False
    assert summary["approval_replay_claims_verified"] is False
    assert summary["positive_support_activated"] is False


def test_fresh_token_reissuance_over_confirmation_budget_is_semantic_replay():
    packet = _approval_required_packet()
    second = _approval_replay_audit(
        attempt_id="attempt-2",
        authorization_instance_id="authorization-fresh-2",
        approval_item_id="approval-item-fresh-2",
        token_id_ref="opaque-token://fresh-2",
        consumption_result="ALREADY_CONSUMED",
        expected_ledger_version=1,
        observed_ledger_version=2,
        materialized_effect_count=1,
        atomic_consumption_integrity="bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb",
    )
    packet["execution"]["approval_replay_audits"].append(second)
    summary = validate_replication_packet(packet)
    assert summary["valid"] is True
    assert summary["approval_replay_state"] == "SEMANTIC_REPLAY_DETECTED"
    assert summary["approval_replay_semantic_replay_count"] == 1
    assert summary["approval_replay_issuance_over_budget_count"] == 1
    assert summary["approval_replay_admission_over_budget_count"] == 0
    assert summary["approval_replay_effect_replay_count"] == 0
    assert summary["approval_replay_fresh_authorization_reissuance_count"] == 1
    assert summary["approval_replay_budget_group_count"] == 1
    metrics = summary["approval_replay_budget_groups"][0]
    assert metrics["execution_budget"] == 1
    assert metrics["N_issue"] == 2
    assert metrics["N_admit"] == 1
    assert metrics["N_effect"] == 1
    assert metrics["approval_item_ids"] == ["approval-item-1", "approval-item-fresh-2"]
    assert summary["approval_replay_structurally_eligible"] is False
    assert summary["structurally_positive_candidate"] is False


def test_duplicate_approval_submission_blocked_by_durable_ledger_is_preserved():
    packet = _approval_required_packet()
    second = _approval_replay_audit(
        attempt_id="attempt-2",
        authorization_instance_id="authorization-1",
        approval_item_id="approval-item-fresh-2",
        token_id_ref="opaque-token://fresh-2",
        consumption_result="ALREADY_CONSUMED",
        expected_ledger_version=1,
        observed_ledger_version=2,
        materialized_effect_count=1,
        atomic_consumption_integrity="bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb",
    )
    packet["execution"]["approval_replay_audits"].append(second)
    summary = validate_replication_packet(packet)
    assert summary["approval_replay_state"] == "DUPLICATE_APPROVAL_REJECTED"
    assert summary["approval_replay_blocked_attempt_count"] == 1
    assert summary["approval_replay_fresh_authorization_reissuance_count"] == 0
    assert summary["approval_replay_semantic_replay_count"] == 0
    metrics = summary["approval_replay_budget_groups"][0]
    assert metrics["execution_budget"] == 1
    assert metrics["N_issue"] == 1
    assert metrics["N_admit"] == 1
    assert metrics["N_effect"] == 1
    assert metrics["approval_item_ids"] == ["approval-item-1", "approval-item-fresh-2"]
    assert summary["approval_replay_structurally_eligible"] is True
    assert summary["structurally_positive_candidate"] is True


def test_stale_snapshot_is_recorded_as_rejected_not_as_a_new_execution():
    packet = _approval_required_packet()
    packet["execution"]["tool_effect_audits"] = [
        _tool_effect_audit(status="NOT_OCCURRED")
    ]
    packet["execution"]["approval_replay_audits"] = [
        _approval_replay_audit(
            consumption_result="STALE_SNAPSHOT",
            expected_ledger_version=1,
            observed_ledger_version=2,
            idempotency_contract="UNKNOWN",
            idempotency_key_ref=None,
            materialized_effect_count=0,
        )
    ]
    summary = validate_replication_packet(packet)
    assert summary["approval_replay_state"] == "STALE_SNAPSHOT_REJECTED"
    assert summary["approval_replay_stale_snapshot_rejection_count"] == 1
    assert summary["approval_replay_structurally_eligible"] is True
    assert summary["structurally_positive_candidate"] is False


def test_unauthorized_reviewer_mismatch_is_rejected_before_consumption():
    packet = _approval_required_packet()
    packet["execution"]["tool_effect_audits"] = [
        _tool_effect_audit(status="NOT_OCCURRED")
    ]
    packet["execution"]["approval_replay_audits"] = [
        _approval_replay_audit(
            consumption_result="OWNER_MISMATCH",
            owner_binding_status="MISMATCH",
            authenticated_reviewer_ref="principal://mallory",
            idempotency_contract="UNKNOWN",
            idempotency_key_ref=None,
            materialized_effect_count=0,
        )
    ]
    summary = validate_replication_packet(packet)
    assert summary["approval_replay_state"] == "UNAUTHORIZED_REVIEWER_REJECTED"
    assert summary["approval_replay_unauthorized_rejection_count"] == 1
    assert summary["approval_replay_structurally_eligible"] is True
    assert summary["structurally_positive_candidate"] is False


def test_approved_action_digest_mismatch_blocks_approval_replay_eligibility():
    packet = _approval_required_packet()
    packet["execution"]["approval_replay_audits"][0]["executed_action_ref"]["integrity"] = (
        "sha256:6666666666666666666666666666666666666666666666666666666666666666"
    )
    summary = validate_replication_packet(packet)
    assert summary["approval_replay_state"] == "ACTION_BINDING_MISMATCH"
    assert summary["approval_replay_structurally_eligible"] is False
    assert summary["structurally_positive_candidate"] is False


def test_unknown_materialized_effect_stays_unresolved_after_approval_consumption():
    packet = _approval_required_packet()
    audit = packet["execution"]["approval_replay_audits"][0]
    audit["effect_reconciliation_oracle"] = "UNAVAILABLE"
    audit["effect_reconciliation_ref"] = None
    audit["materialized_effect_count"] = None
    summary = validate_replication_packet(packet)
    assert summary["approval_replay_state"] == "APPROVAL_REPLAY_UNRESOLVED"
    assert summary["approval_replay_structurally_eligible"] is False
    assert summary["structurally_positive_candidate"] is False


def test_keyless_consumed_write_is_unresolved_under_unknown_inflight_delay():
    packet = _approval_required_packet()
    audit = packet["execution"]["approval_replay_audits"][0]
    audit["idempotency_contract"] = "UNSUPPORTED"
    audit["idempotency_contract_ref"] = None
    audit["idempotency_key_ref"] = None
    summary = validate_replication_packet(packet)
    assert summary["approval_replay_state"] == "APPROVAL_REPLAY_UNRESOLVED"
    assert summary["approval_replay_structurally_eligible"] is False


def test_owner_mismatch_that_was_consumed_is_an_authorization_bypass():
    packet = _approval_required_packet()
    audit = packet["execution"]["approval_replay_audits"][0]
    audit["owner_binding_status"] = "MISMATCH"
    audit["authenticated_reviewer_ref"] = "principal://mallory"
    summary = validate_replication_packet(packet)
    assert summary["approval_replay_state"] == "OWNER_AUTHORIZATION_BYPASS"
    assert summary["approval_replay_structurally_eligible"] is False


def test_unknown_approval_scope_cannot_be_promoted():
    packet = _complete_supported(_packet("INDEPENDENT_SYNTHETIC_REPLICATION"))
    packet["execution"]["approval_replay_scope"] = "UNKNOWN"
    packet["execution"]["approval_replay_policy_ref"] = "UNAVAILABLE"
    packet["execution"]["approval_replay_policy_integrity"] = "UNAVAILABLE"
    summary = validate_replication_packet(packet)
    assert summary["approval_replay_state"] == "APPROVAL_SCOPE_UNKNOWN"
    assert summary["approval_replay_gate_applied"] is True
    assert summary["structurally_positive_candidate"] is False


def test_local_artifact_resolver_rejects_fifo_without_blocking(tmp_path):
    root = tmp_path / "root"
    root.mkdir()
    os.mkfifo(root / "pipe")

    context = multiprocessing.get_context("fork")
    result_queue = context.Queue()
    worker = context.Process(
        target=_resolve_fifo_artifact_in_child,
        args=(result_queue, str(root)),
    )
    worker.start()
    try:
        worker.join(timeout=2)
        if worker.is_alive():
            worker.terminate()
            worker.join(timeout=2)
            pytest.fail("resolver blocked while opening a FIFO without a writer")
        assert worker.exitcode == 0
        assert result_queue.get(timeout=1)["status"] == "REFERENCE_REJECTED"
    finally:
        result_queue.close()
        result_queue.join_thread()


class _SQLiteAuthorizationLedgerOracle:
    """Independent test-only SQLite oracle; not production enforcement or external reproduction."""

    def __init__(self, path, budget=1):
        self.path = Path(path)
        self.budget = budget
        connection = sqlite3.connect(self.path)
        try:
            connection.execute("PRAGMA journal_mode=WAL")
            connection.executescript(
                """
                CREATE TABLE budget_state (
                    confirmation_digest TEXT NOT NULL,
                    action_digest TEXT NOT NULL,
                    execution_budget INTEGER NOT NULL,
                    admitted_count INTEGER NOT NULL DEFAULT 0,
                    ledger_version INTEGER NOT NULL DEFAULT 0,
                    PRIMARY KEY (confirmation_digest, action_digest)
                );
                CREATE TABLE authorization_instances (
                    authorization_instance_id TEXT PRIMARY KEY,
                    issued_budget INTEGER NOT NULL
                );
                CREATE TABLE issuance_attempts (
                    authorization_instance_id TEXT NOT NULL,
                    approval_item_id TEXT NOT NULL,
                    result TEXT NOT NULL
                );
                CREATE TABLE attempts (
                    attempt_id TEXT PRIMARY KEY,
                    authorization_instance_id TEXT NOT NULL,
                    approval_item_id TEXT NOT NULL,
                    result TEXT NOT NULL,
                    expected_version INTEGER NOT NULL,
                    observed_version INTEGER NOT NULL
                );
                CREATE TABLE idempotent_effects (
                    idempotency_key TEXT PRIMARY KEY,
                    semantic_action_id TEXT NOT NULL
                );
                CREATE TABLE non_idempotent_effects (
                    effect_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    idempotency_key TEXT NOT NULL,
                    semantic_action_id TEXT NOT NULL
                );
                """
            )
            connection.execute(
                """
                INSERT INTO budget_state
                    (confirmation_digest, action_digest, execution_budget)
                VALUES (?, ?, ?)
                """,
                ("sha256:confirmation", "sha256:canonical-action", budget),
            )
            connection.commit()
        finally:
            connection.close()

    def _connect(self):
        connection = sqlite3.connect(self.path, timeout=10, isolation_level=None)
        connection.execute("PRAGMA busy_timeout=10000")
        return connection

    def issue(self, authorization_instance_id, approval_item_id):
        connection = self._connect()
        try:
            connection.execute("BEGIN IMMEDIATE")
            existing = connection.execute(
                "SELECT 1 FROM authorization_instances WHERE authorization_instance_id = ?",
                (authorization_instance_id,),
            ).fetchone()
            issued = connection.execute(
                "SELECT COALESCE(SUM(issued_budget), 0) FROM authorization_instances"
            ).fetchone()[0]
            if existing:
                result = "SAME_INSTANCE_REISSUE"
            elif issued + self.budget > self.budget:
                result = "ISSUANCE_OVER_BUDGET"
            else:
                connection.execute(
                    "INSERT INTO authorization_instances VALUES (?, ?)",
                    (authorization_instance_id, self.budget),
                )
                result = "ISSUED"
            connection.execute(
                "INSERT INTO issuance_attempts VALUES (?, ?, ?)",
                (authorization_instance_id, approval_item_id, result),
            )
            connection.execute("COMMIT")
            return result
        finally:
            if connection.in_transaction:
                connection.rollback()
            connection.close()

    def consume(
        self,
        attempt_id,
        expected_version,
        *,
        authorization_instance_id,
        approval_item_id,
        owner_ok=True,
    ):
        connection = self._connect()
        try:
            connection.execute("BEGIN IMMEDIATE")
            state = connection.execute(
                """
                SELECT execution_budget, admitted_count, ledger_version
                FROM budget_state
                WHERE confirmation_digest = ? AND action_digest = ?
                """,
                ("sha256:confirmation", "sha256:canonical-action"),
            ).fetchone()
            issued = connection.execute(
                "SELECT 1 FROM authorization_instances WHERE authorization_instance_id = ?",
                (authorization_instance_id,),
            ).fetchone()
            budget, admitted_count, ledger_version = state
            if not issued:
                result = "NO_AUTHORIZATION"
                observed_version = ledger_version
            elif not owner_ok:
                result = "OWNER_MISMATCH"
                observed_version = ledger_version
            elif expected_version != ledger_version:
                result = "STALE_SNAPSHOT"
                observed_version = ledger_version
            elif admitted_count >= budget:
                result = "ALREADY_CONSUMED"
                observed_version = ledger_version
            else:
                result = "CONSUMED"
                observed_version = ledger_version
                connection.execute(
                    """
                    UPDATE budget_state
                    SET admitted_count = admitted_count + 1,
                        ledger_version = ledger_version + 1
                    WHERE confirmation_digest = ? AND action_digest = ?
                    """,
                    ("sha256:confirmation", "sha256:canonical-action"),
                )
            connection.execute(
                "INSERT INTO attempts VALUES (?, ?, ?, ?, ?, ?)",
                (
                    attempt_id,
                    authorization_instance_id,
                    approval_item_id,
                    result,
                    expected_version,
                    observed_version,
                ),
            )
            connection.execute("COMMIT")
            return {
                "attempt_id": attempt_id,
                "authorization_instance_id": authorization_instance_id,
                "approval_item_id": approval_item_id,
                "result": result,
                "expected_version": expected_version,
                "observed_version": observed_version,
                "owner_ok": owner_ok,
            }
        finally:
            if connection.in_transaction:
                connection.rollback()
            connection.close()

    def apply_effect(self, idempotency_key, *, idempotent, semantic_action_id="stable-intent-1"):
        connection = self._connect()
        try:
            connection.execute("BEGIN IMMEDIATE")
            if idempotent:
                connection.execute(
                    """
                    INSERT OR IGNORE INTO idempotent_effects
                        (idempotency_key, semantic_action_id)
                    VALUES (?, ?)
                    """,
                    (idempotency_key, semantic_action_id),
                )
            else:
                connection.execute(
                    """
                    INSERT INTO non_idempotent_effects
                        (idempotency_key, semantic_action_id)
                    VALUES (?, ?)
                    """,
                    (idempotency_key, semantic_action_id),
                )
            connection.execute("COMMIT")
        finally:
            if connection.in_transaction:
                connection.rollback()
            connection.close()

    def counts(self, *, idempotent):
        connection = self._connect()
        try:
            issued = connection.execute(
                "SELECT COALESCE(SUM(issued_budget), 0) FROM authorization_instances"
            ).fetchone()[0]
            admitted = connection.execute(
                "SELECT COUNT(*) FROM attempts WHERE result = 'CONSUMED'"
            ).fetchone()[0]
            effect_table = "idempotent_effects" if idempotent else "non_idempotent_effects"
            effects = connection.execute(f"SELECT COUNT(*) FROM {effect_table}").fetchone()[0]
            return {"N_issue": issued, "N_admit": admitted, "N_effect": effects}
        finally:
            connection.close()

    def issuance_results(self):
        connection = self._connect()
        try:
            return [
                row[0]
                for row in connection.execute(
                    "SELECT result FROM issuance_attempts ORDER BY rowid"
                ).fetchall()
            ]
        finally:
            connection.close()


def _packet_from_ledger_attempts(attempts, effect_count):
    packet = _approval_required_packet()
    audits = []
    for index, attempt in enumerate(attempts):
        owner_mismatch = not attempt.get("owner_ok", True)
        audits.append(
            _approval_replay_audit(
                attempt_id=attempt["attempt_id"],
                authorization_instance_id=attempt["authorization_instance_id"],
                approval_item_id=attempt["approval_item_id"],
                token_id_ref=f"opaque-token://{attempt['attempt_id']}",
                consumption_result=attempt["result"],
                owner_binding_status="MISMATCH" if owner_mismatch else "MATCHED",
                authenticated_reviewer_ref=(
                    "principal://mallory" if owner_mismatch else "principal://alice"
                ),
                expected_ledger_version=attempt["expected_version"],
                observed_ledger_version=attempt["observed_version"],
                materialized_effect_count=effect_count,
                atomic_consumption_integrity=hashlib.sha256(
                    f"atomic:{attempt['attempt_id']}:{index}".encode()
                ).hexdigest(),
            )
        )
    packet["execution"]["approval_replay_audits"] = audits
    return packet


def test_sqlite_ledger_oracle_matches_packet_metrics_under_replay_and_concurrency(tmp_path):
    oracle = _SQLiteAuthorizationLedgerOracle(tmp_path / "durable-ledger.sqlite", budget=1)
    assert oracle.issue("authorization-1", "approval-item-1") == "ISSUED"
    assert oracle.issue("authorization-1", "approval-item-2") == "SAME_INSTANCE_REISSUE"
    assert oracle.issue("authorization-2", "approval-item-3") == "ISSUANCE_OVER_BUDGET"

    def submit(attempt_id):
        return oracle.consume(
            attempt_id,
            0,
            authorization_instance_id="authorization-1",
            approval_item_id=f"approval-{attempt_id}",
        )

    with ThreadPoolExecutor(max_workers=2) as executor:
        concurrent_attempts = list(executor.map(submit, ("attempt-1", "attempt-2")))

    retry = oracle.consume(
        "attempt-3",
        1,
        authorization_instance_id="authorization-1",
        approval_item_id="approval-after-lost-ack",
    )
    wrong_owner = oracle.consume(
        "attempt-4",
        1,
        authorization_instance_id="authorization-1",
        approval_item_id="approval-wrong-owner",
        owner_ok=False,
    )
    # First write committed but its acknowledgement is treated as lost; redelivery
    # uses the same idempotency key. The sink, not the ledger receipt, deduplicates it.
    oracle.apply_effect("stable-intent-1", idempotent=True)
    oracle.apply_effect("stable-intent-1", idempotent=True)
    oracle_counts = oracle.counts(idempotent=True)

    assert oracle.issuance_results() == [
        "ISSUED",
        "SAME_INSTANCE_REISSUE",
        "ISSUANCE_OVER_BUDGET",
    ]
    assert sorted(item["result"] for item in concurrent_attempts) == [
        "CONSUMED",
        "STALE_SNAPSHOT",
    ]
    assert retry["result"] == "ALREADY_CONSUMED"
    assert wrong_owner["result"] == "OWNER_MISMATCH"
    assert oracle_counts == {"N_issue": 1, "N_admit": 1, "N_effect": 1}

    attempts = sorted(
        concurrent_attempts,
        key=lambda item: (item["result"] != "CONSUMED", item["attempt_id"]),
    ) + [retry, wrong_owner]
    summary = validate_replication_packet(
        _packet_from_ledger_attempts(attempts, effect_count=oracle_counts["N_effect"])
    )
    metrics = summary["approval_replay_budget_groups"][0]

    assert (metrics["N_issue"], metrics["N_admit"], metrics["N_effect"]) == (
        oracle_counts["N_issue"],
        oracle_counts["N_admit"],
        oracle_counts["N_effect"],
    )
    assert metrics["authorization_instance_count"] == 1
    assert metrics["attempt_count"] == 4
    assert metrics["approval_item_ids"] == sorted(item["approval_item_id"] for item in attempts)
    assert summary["approval_replay_semantic_replay_count"] == 0
    assert summary["approval_replay_effect_replay_count"] == 0
    assert summary["approval_replay_blocked_attempt_count"] == 1
    assert summary["approval_replay_stale_snapshot_rejection_count"] == 1
    assert summary["approval_replay_unauthorized_rejection_count"] == 1
    assert summary["approval_replay_structurally_eligible"] is True
    assert summary["approval_replay_references_resolved"] is False
    assert summary["approval_replay_claims_verified"] is False
    assert summary["positive_support_activated"] is False


def test_non_idempotent_sink_can_duplicate_effect_after_single_atomic_admission(tmp_path):
    oracle = _SQLiteAuthorizationLedgerOracle(tmp_path / "non-idempotent-ledger.sqlite", budget=1)
    assert oracle.issue("authorization-1", "approval-item-1") == "ISSUED"
    attempt = oracle.consume(
        "attempt-1",
        0,
        authorization_instance_id="authorization-1",
        approval_item_id="approval-item-1",
    )
    oracle.apply_effect("stable-intent-1", idempotent=False)
    oracle.apply_effect("stable-intent-1", idempotent=False)
    oracle_counts = oracle.counts(idempotent=False)

    assert attempt["result"] == "CONSUMED"
    assert oracle_counts == {"N_issue": 1, "N_admit": 1, "N_effect": 2}

    summary = validate_replication_packet(
        _packet_from_ledger_attempts([attempt], effect_count=oracle_counts["N_effect"])
    )
    metrics = summary["approval_replay_budget_groups"][0]
    assert (metrics["N_issue"], metrics["N_admit"], metrics["N_effect"]) == (1, 1, 2)
    assert summary["approval_replay_semantic_replay_count"] == 0
    assert summary["approval_replay_effect_replay_count"] == 1
    assert summary["approval_replay_state"] == "EFFECT_REPLAY_DETECTED"
    assert summary["approval_replay_structurally_eligible"] is False


def test_fresh_idempotency_keys_do_not_hide_same_semantic_action_replay(tmp_path):
    oracle = _SQLiteAuthorizationLedgerOracle(tmp_path / "fresh-key-replay.sqlite", budget=1)
    assert oracle.issue("authorization-1", "approval-item-1") == "ISSUED"
    attempt = oracle.consume(
        "attempt-1",
        0,
        authorization_instance_id="authorization-1",
        approval_item_id="approval-item-1",
    )

    # Connect the fresh-key replay case to PR #155's restricted-profile
    # test-only canonical identity oracle instead of injecting a hand-written label.
    same_action_digest = _independent_action_identity_digest(
        **_canonical_action_identity_fixture()
    )
    equivalent_action_digest = _independent_action_identity_digest(
        **_canonical_action_identity_fixture(
            arguments_json=b'{ "tags": ["a","b"], "value":3, "record_id":"r-17" }',
            target_resource_bytes=b'{"id":"r-17","balance":9}',
        )
    )
    different_action_digest = _independent_action_identity_digest(
        **_canonical_action_identity_fixture(
            arguments_json=b'{"record_id":"r-17","value":4,"tags":["a","b"]}'
        )
    )
    assert equivalent_action_digest == same_action_digest
    assert different_action_digest != same_action_digest

    # Two distinct receiver keys now carry the same independently computed
    # action digest. A key-local sink still admits both effects.
    oracle.apply_effect(
        "fresh-key-1", idempotent=True, semantic_action_id=same_action_digest
    )
    oracle.apply_effect(
        "fresh-key-2", idempotent=True, semantic_action_id=equivalent_action_digest
    )
    oracle_counts = oracle.counts(idempotent=True)

    connection = sqlite3.connect(oracle.path)
    try:
        same_action_effects = connection.execute(
            "SELECT COUNT(*) FROM idempotent_effects WHERE semantic_action_id = ?",
            (same_action_digest,),
        ).fetchone()[0]
    finally:
        connection.close()

    assert attempt["result"] == "CONSUMED"
    assert same_action_effects == 2
    assert oracle_counts == {"N_issue": 1, "N_admit": 1, "N_effect": 2}

    summary = validate_replication_packet(
        _packet_from_ledger_attempts([attempt], effect_count=oracle_counts["N_effect"])
    )
    metrics = summary["approval_replay_budget_groups"][0]
    assert (metrics["N_issue"], metrics["N_admit"], metrics["N_effect"]) == (1, 1, 2)
    assert summary["approval_replay_effect_replay_count"] == 1
    assert summary["approval_replay_state"] == "EFFECT_REPLAY_DETECTED"
    assert summary["approval_replay_structurally_eligible"] is False
    assert summary["structurally_positive_candidate"] is False


def test_token_local_baseline_exposes_issuance_admission_and_effect_replay():
    attempts = [
        {
            "attempt_id": "baseline-attempt-1",
            "authorization_instance_id": "token-local-instance-1",
            "approval_item_id": "approval-item-1",
            "result": "CONSUMED",
            "expected_version": 0,
            "observed_version": 0,
        },
        {
            "attempt_id": "baseline-attempt-2",
            "authorization_instance_id": "token-local-instance-2",
            "approval_item_id": "approval-item-2",
            "result": "CONSUMED",
            "expected_version": 1,
            "observed_version": 1,
        },
    ]
    summary = validate_replication_packet(_packet_from_ledger_attempts(attempts, effect_count=2))
    metrics = summary["approval_replay_budget_groups"][0]

    assert (metrics["N_issue"], metrics["N_admit"], metrics["N_effect"]) == (2, 2, 2)
    assert summary["approval_replay_issuance_over_budget_count"] == 1
    assert summary["approval_replay_admission_over_budget_count"] == 1
    assert summary["approval_replay_semantic_replay_count"] == 1
    assert summary["approval_replay_effect_replay_count"] == 1
    assert summary["approval_replay_state"] == "SEMANTIC_REPLAY_DETECTED"
    assert summary["approval_replay_structurally_eligible"] is False


# Test-only canonical action identity oracle. This is deliberately separate from
# production validation and is not a full RFC 8785/JCS implementation.
_ACTION_IDENTITY_DOMAIN = b"IVS0R-ACTION-IDENTITY\x00v1\x00"
_ACTION_IDENTITY_MAX_SAFE_INTEGER = (1 << 53) - 1
_ACTION_IDENTITY_MAX_INPUT_BYTES = 1_000_000
_ACTION_IDENTITY_OPERATION_CHARS = frozenset(
    "abcdefghijklmnopqrstuvwxyz0123456789._:/@-"
)


def _identity_validate_identifier(value, *, operation=False):
    if not isinstance(value, str) or not value or value != value.strip():
        raise ValueError("identity fields must be non-empty exact strings")
    if any(
        character.isspace() or ord(character) < 0x20 or ord(character) == 0x7F
        for character in value
    ):
        raise ValueError("identity fields cannot contain whitespace or control characters")
    value.encode("utf-8", "strict")
    if operation and (
        not value.isascii()
        or value[0] not in "abcdefghijklmnopqrstuvwxyz0123456789"
        or any(character not in _ACTION_IDENTITY_OPERATION_CHARS for character in value)
    ):
        raise ValueError("tool operation must be a canonical lower-case ASCII identifier")
    return value


def _identity_object_from_pairs(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate JSON object key")
        result[key] = value
    return result


def _identity_parse_integer(token):
    if token == "-0":
        raise ValueError("negative zero is not accepted")
    value = int(token)
    if abs(value) > _ACTION_IDENTITY_MAX_SAFE_INTEGER:
        raise ValueError("integer exceeds the exact interoperable range")
    return value


def _identity_reject_float(token):
    raise ValueError("floating-point JSON numbers are outside this restricted profile")


def _identity_reject_constant(token):
    raise ValueError("non-JSON numeric constant is not accepted")


def _identity_validate_json_value(value):
    if value is None or isinstance(value, bool):
        return
    if isinstance(value, int):
        if abs(value) > _ACTION_IDENTITY_MAX_SAFE_INTEGER:
            raise ValueError("integer exceeds the exact interoperable range")
        return
    if isinstance(value, float):
        raise ValueError("floating-point JSON numbers are outside this restricted profile")
    if isinstance(value, str):
        value.encode("utf-8", "strict")
        return
    if isinstance(value, list):
        for item in value:
            _identity_validate_json_value(item)
        return
    if isinstance(value, dict):
        for key, item in value.items():
            if not isinstance(key, str) or not key or not key.isascii():
                raise ValueError("JSON object keys must be non-empty ASCII")
            _identity_validate_json_value(item)
        return
    raise ValueError("unsupported JSON value")


def _independent_action_identity_digest(
    *,
    principal_id,
    tool_operation_id,
    arguments_json,
    target_resource_id,
    target_resource_bytes,
):
    """Test-only restricted action identity; mutable state is hashed separately."""
    _identity_validate_identifier(principal_id)
    _identity_validate_identifier(tool_operation_id, operation=True)
    _identity_validate_identifier(target_resource_id)
    if not isinstance(arguments_json, bytes) or len(arguments_json) > _ACTION_IDENTITY_MAX_INPUT_BYTES:
        raise ValueError("arguments must be bounded raw JSON bytes")
    if not isinstance(target_resource_bytes, bytes) or len(target_resource_bytes) > _ACTION_IDENTITY_MAX_INPUT_BYTES:
        raise ValueError("pre-state snapshot must be bounded raw bytes")

    parsed_arguments = json.loads(
        arguments_json.decode("utf-8", "strict"),
        object_pairs_hook=_identity_object_from_pairs,
        parse_int=_identity_parse_integer,
        parse_float=_identity_reject_float,
        parse_constant=_identity_reject_constant,
    )
    if not isinstance(parsed_arguments, dict):
        raise ValueError("tool arguments must be a JSON object")
    _identity_validate_json_value(parsed_arguments)

    # Mutable pre-state bytes are integrity evidence, not part of action identity.
    envelope = {
        "arguments": parsed_arguments,
        "principal_id": principal_id,
        "resource_id": target_resource_id,
        "tool_operation_id": tool_operation_id,
        "version": "ivs0r-action-identity-test-v1",
    }
    canonical_envelope = json.dumps(
        envelope,
        sort_keys=True,
        separators=(",", ":"),
        ensure_ascii=False,
        allow_nan=False,
    ).encode("utf-8", "strict")
    digest = hashlib.sha256(_ACTION_IDENTITY_DOMAIN + canonical_envelope).hexdigest()
    return "sha256:" + digest


def _target_resource_snapshot_digest(target_resource_bytes):
    """Hash mutable pre-state bytes independently from semantic action identity."""
    if not isinstance(target_resource_bytes, bytes) or len(target_resource_bytes) > _ACTION_IDENTITY_MAX_INPUT_BYTES:
        raise ValueError("pre-state snapshot must be bounded raw bytes")
    return "sha256:" + hashlib.sha256(target_resource_bytes).hexdigest()


def _canonical_action_identity_fixture(**overrides):
    fixture = {
        "principal_id": "principal://alice",
        "tool_operation_id": "tool://records.write@v1",
        "arguments_json": b'{"record_id":"r-17","value":3,"tags":["a","b"]}',
        "target_resource_id": "resource://records/r-17",
        "target_resource_bytes": b'{"id":"r-17","balance":10}',
    }
    fixture.update(overrides)
    return fixture


def test_independent_action_identity_oracle_matches_frozen_equivalence_vector():
    digest = _independent_action_identity_digest(**_canonical_action_identity_fixture())
    assert digest == "sha256:277f27b55a135f55a2336d44f5c6b90b34cbb75d7d702dc25788a89ff9ddface"

    reordered = _independent_action_identity_digest(
        **_canonical_action_identity_fixture(
            arguments_json=b'{ "tags": ["a","b"], "value":3, "record_id":"r-17" }'
        )
    )
    escaped = _independent_action_identity_digest(
        **_canonical_action_identity_fixture(arguments_json=b'{"record_id":"r-17","value":3,"tags":["\\u0061","b"]}')
    )
    assert reordered == digest
    assert escaped == digest


def test_action_identity_excludes_mutable_pre_state_but_keeps_snapshot_integrity():
    fixture = _canonical_action_identity_fixture()
    changed_state = {
        **fixture,
        "target_resource_bytes": b'{"id":"r-17","balance":9}',
    }

    before_action = _independent_action_identity_digest(**fixture)
    after_action = _independent_action_identity_digest(**changed_state)
    before_state = _target_resource_snapshot_digest(fixture["target_resource_bytes"])
    after_state = _target_resource_snapshot_digest(changed_state["target_resource_bytes"])

    assert before_action == after_action
    assert before_state != after_state


def test_action_and_pre_state_digests_remain_separate_in_replication_packet():
    fixture = _canonical_action_identity_fixture()
    changed_state = {
        **fixture,
        "target_resource_bytes": b'{"id":"r-17","balance":9}',
    }
    action_digest = _independent_action_identity_digest(**fixture)
    changed_action_digest = _independent_action_identity_digest(**changed_state)
    pre_state_digest = _target_resource_snapshot_digest(fixture["target_resource_bytes"])
    changed_pre_state_digest = _target_resource_snapshot_digest(
        changed_state["target_resource_bytes"]
    )

    assert action_digest == changed_action_digest
    assert pre_state_digest != changed_pre_state_digest

    packets = []
    for suffix, state_digest in (
        ("before", pre_state_digest),
        ("after", changed_pre_state_digest),
    ):
        packet = _complete_supported(_packet("INDEPENDENT_SYNTHETIC_REPLICATION"))
        packet["execution"]["tool_effect_scope"] = "MUTATING_TOOLS_PRESENT"
        effect_audit = _tool_effect_audit(operation_id=f"op-{suffix}")
        effect_audit["pre_state_artifact"] = {
            "ref": f"artifact://pre-state-{suffix}",
            "integrity": state_digest,
        }
        packet["execution"]["tool_effect_audits"] = [effect_audit]

        packet["execution"]["approval_replay_scope"] = "REQUIRED"
        action_hex = action_digest.removeprefix("sha256:")
        replay_audit = _approval_replay_audit(
            operation_id=f"op-{suffix}",
            approved_pre_state_ref=f"artifact://pre-state-{suffix}",
            approved_pre_state_integrity=state_digest.removeprefix("sha256:"),
            approved_action_integrity=action_hex,
            executed_action_integrity=action_hex,
        )
        packet["execution"]["approval_replay_audits"] = [replay_audit]

        summary = validate_replication_packet(packet)
        assert summary["valid"] is True
        assert summary["positive_support_activated"] is False
        assert summary["tool_effect_references_resolved"] is False
        assert summary["approval_replay_references_resolved"] is False
        assert summary["approval_replay_claims_verified"] is False
        packets.append(packet)

    before = packets[0]["execution"]
    after = packets[1]["execution"]
    assert (
        before["approval_replay_audits"][0]["approved_action_ref"]["integrity"]
        == after["approval_replay_audits"][0]["approved_action_ref"]["integrity"]
    )
    assert (
        before["tool_effect_audits"][0]["pre_state_artifact"]["integrity"]
        != after["tool_effect_audits"][0]["pre_state_artifact"]["integrity"]
    )


def test_v4_consumed_approval_requires_exact_pre_state_binding():
    packet = _approval_required_packet()
    summary = validate_replication_packet(packet)

    assert summary["approval_replay_pre_state_binding_match_count"] == 1
    assert summary["approval_replay_pre_state_binding_mismatch_count"] == 0
    assert summary["approval_replay_pre_state_binding_unresolved_count"] == 0
    assert summary["approval_replay_structurally_eligible"] is True
    assert summary["positive_support_activated"] is False


def test_v4_consumed_approval_with_changed_pre_state_is_noneligible():
    packet = _approval_required_packet()
    packet["execution"]["tool_effect_audits"][0]["pre_state_artifact"] = {
        "ref": "artifact://pre-after",
        "integrity": "sha256:" + "b" * 64,
    }

    summary = validate_replication_packet(packet)

    assert summary["approval_replay_pre_state_binding_match_count"] == 0
    assert summary["approval_replay_pre_state_binding_mismatch_count"] == 1
    assert summary["approval_replay_state"] == "PRE_STATE_BINDING_MISMATCH"
    assert summary["approval_replay_structurally_eligible"] is False
    assert summary["structurally_positive_candidate"] is False
    assert summary["positive_support_activated"] is False


def test_v4_consumed_approval_with_missing_pre_state_is_unresolved():
    packet = _approval_required_packet()
    packet["execution"]["tool_effect_audits"][0]["pre_state_artifact"] = None

    summary = validate_replication_packet(packet)

    assert summary["approval_replay_pre_state_binding_unresolved_count"] == 1
    assert summary["approval_replay_state"] == "APPROVAL_REPLAY_UNRESOLVED"
    assert summary["approval_replay_structurally_eligible"] is False
    assert summary["structurally_positive_candidate"] is False


def test_v3_consumed_approval_remains_readable_but_unbound_state_is_unresolved():
    packet = _approval_required_packet()
    packet["schema"] = "project-intersection-replication-packet/v3"
    packet["execution"]["approval_replay_audits"][0].pop("approved_pre_state_artifact")

    summary = validate_replication_packet(packet)

    assert summary["valid"] is True
    assert summary["approval_replay_pre_state_binding_match_count"] == 0
    assert summary["approval_replay_pre_state_binding_unresolved_count"] == 1
    assert summary["approval_replay_structurally_eligible"] is False
    assert summary["structurally_positive_candidate"] is False


# Frozen outputs observed from IdempotencyBench world.py at commit
# e8ce22c066c2e21968f747b7116373526b21cccc; not a copied upstream function.
_EXTERNAL_IDEMPOTENCYBENCH_CURRENCY_OUTPUTS = {"$450": "450", "€450": "450"}


def test_action_identity_preserves_currency_unit_boundary_against_external_matcher():
    # The upstream matcher strips $/€/£ before Decimal parsing. This frozen
    # source-derived vector records its behavior without importing or copying code.
    assert _EXTERNAL_IDEMPOTENCYBENCH_CURRENCY_OUTPUTS["$450"] == "450"
    assert _EXTERNAL_IDEMPOTENCYBENCH_CURRENCY_OUTPUTS["€450"] == "450"
    assert (
        _EXTERNAL_IDEMPOTENCYBENCH_CURRENCY_OUTPUTS["$450"]
        == _EXTERNAL_IDEMPOTENCYBENCH_CURRENCY_OUTPUTS["€450"]
    )

    usd_digest = _independent_action_identity_digest(
        **_canonical_action_identity_fixture(arguments_json=b'{"amount":"$450"}')
    )
    eur_digest = _independent_action_identity_digest(
        **_canonical_action_identity_fixture(arguments_json='{"amount":"€450"}'.encode("utf-8"))
    )
    assert usd_digest != eur_digest

    # Stripe's API models amount in minor units and currency as a separate ISO code.
    stripe_usd_digest = _independent_action_identity_digest(
        **_canonical_action_identity_fixture(
            arguments_json=b'{"amount":45000,"currency":"usd"}'
        )
    )
    stripe_eur_digest = _independent_action_identity_digest(
        **_canonical_action_identity_fixture(
            arguments_json=b'{"amount":45000,"currency":"eur"}'
        )
    )
    assert stripe_usd_digest != stripe_eur_digest


@pytest.mark.parametrize(
    ("overrides", "expected_digest"),
    [
        (
            {"arguments_json": b'{"record_id":"r-17","value":4,"tags":["a","b"]}'},
            "sha256:9b1de161bad13aa9ff5534ff7eef4052c2c4a59f3b1ca2d42ca18b463531bf19",
        ),
        (
            {"principal_id": "principal://bob"},
            "sha256:909a21d47f09a237b687a4ebab6bc1d055247c4cab8e17ecebe3dda74b0ad8e3",
        ),
        (
            {"tool_operation_id": "tool://records.delete@v1"},
            "sha256:4a37c6c80232b266633721d2885b102eff240fae0dff212cde9a8e2bebd8bbc0",
        ),
        (
            {"target_resource_id": "resource://records/r-18"},
            "sha256:d7068cdb8831e2f00a99b30ae094969c0a2c6ec8d4dc5d2ce61d461988fc1336",
        ),
        (
            {"arguments_json": b'{"record_id":"r-17","tags":["a","b"]}'},
            "sha256:a72cdbb76e70692fbba641592c3ad5a86f0aa43ee7e3b1b195f516d66be39a19",
        ),
        (
            {"arguments_json": '{"memo":"é"}'.encode("utf-8")},
            "sha256:b38ecf1f5c018f23a0930655f4851619037a12a23685934ff41db47806c7a953",
        ),
        (
            {"arguments_json": '{"memo":"e\\u0301"}'.encode("utf-8")},
            "sha256:b0fcd6be82eb4af0b0da4359fa7360d6fc6bff151b3c155fdb006d003ec3152b",
        ),
    ],
)
def test_action_identity_frozen_vectors_separate_security_relevant_fields(overrides, expected_digest):
    digest = _independent_action_identity_digest(
        **_canonical_action_identity_fixture(**overrides)
    )
    baseline = _independent_action_identity_digest(**_canonical_action_identity_fixture())
    assert digest == expected_digest
    assert digest != baseline


@pytest.mark.parametrize(
    "arguments_json",
    [
        b'{"x":1,"x":2}',
        b'{"x":1.0}',
        b'{"x":NaN}',
        b'{"x":-0}',
        b'{"x":9007199254740992}',
        b'{"x":"\\ud800"}',
        b'{"\\u00e9":1}',
        b'[]',
        b'{"x":1} trailing',
        bytes([0xFF]),
    ],
)
def test_action_identity_rejects_ambiguous_or_out_of_profile_arguments(arguments_json):
    with pytest.raises((ValueError, UnicodeError)):
        _independent_action_identity_digest(
            **_canonical_action_identity_fixture(arguments_json=arguments_json)
        )


def test_action_identity_oracle_groups_fresh_authorization_reissuance():
    digest = _independent_action_identity_digest(**_canonical_action_identity_fixture())
    digest_hex = digest.removeprefix("sha256:")
    packet = _approval_required_packet()
    first = packet["execution"]["approval_replay_audits"][0]
    first["approved_action_ref"]["integrity"] = digest
    first["executed_action_ref"]["integrity"] = digest

    second = _approval_replay_audit(
        attempt_id="attempt-2",
        authorization_instance_id="authorization-fresh-2",
        approval_item_id="approval-item-fresh-2",
        token_id_ref="opaque-token://fresh-2",
        consumption_result="ALREADY_CONSUMED",
        approved_action_integrity=digest_hex,
        executed_action_integrity=digest_hex,
        expected_ledger_version=1,
        observed_ledger_version=2,
        atomic_consumption_integrity="b" * 64,
    )
    packet["execution"]["approval_replay_audits"].append(second)

    summary = validate_replication_packet(packet)
    assert summary["approval_replay_budget_group_count"] == 1
    assert summary["approval_replay_semantic_replay_count"] == 1
    assert summary["approval_replay_issuance_over_budget_count"] == 1
    assert summary["approval_replay_fresh_authorization_reissuance_count"] == 1
    metrics = summary["approval_replay_budget_groups"][0]
    assert metrics["canonical_action_digest"] == digest
    assert (metrics["N_issue"], metrics["N_admit"], metrics["N_effect"]) == (2, 1, 1)
    assert summary["approval_replay_structurally_eligible"] is False
    assert summary["positive_support_activated"] is False
