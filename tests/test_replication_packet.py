from copy import deepcopy
import hashlib
import multiprocessing
import os
from pathlib import Path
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
        "schema": "project-intersection-replication-packet/v2",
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



def _tool_effect_audit(status="CONFIRMED", oracle="AUTHORITATIVE_POST_STATE_READBACK", reported=True):
    return {
        "operation_id": "op-1",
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
