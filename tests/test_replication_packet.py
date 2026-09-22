from copy import deepcopy
from pathlib import Path
import sys

import pytest


ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from engine.replication_packet import (  # noqa: E402
    ReplicationPacketError,
    validate_replication_packet,
)


def _packet(mode="EXTERNAL_REPRODUCTION"):
    independent = mode != "EXTERNAL_REPRODUCTION"
    packet = {
        "schema": "project-intersection-replication-packet/v1",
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
            "integrity_ref": "sha256:precommitment-v1",
        },
        "artifact_boundary": {
            "source_commit_or_snapshot": "commit://abc123",
            "input_artifacts": [
                {"ref": "artifact://input", "integrity": "sha256:input"}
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
            "precommitment_integrity_ref": "sha256:precommitment-v1",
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
                {"ref": "artifact://result", "integrity": "sha256:result"}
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
                {"ref": "artifact://result", "integrity": "sha256:result"}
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
    packet["result_record"]["precommitment_integrity_ref"] = "sha256:tampered"
    with pytest.raises(ReplicationPacketError, match="preserve the exact prospective precommitment"):
        validate_replication_packet(packet)


def test_preregistered_packet_cannot_contain_completed_result():
    packet = _packet("INDEPENDENT_SYNTHETIC_REPLICATION")
    packet["result_record"].update(
        {
            "run_status": "COMPLETED",
            "result_class": "SUPPORTED_WITHIN_SCOPE",
            "output_artifacts": [
                {"ref": "artifact://result", "integrity": "sha256:result"}
            ],
        }
    )
    with pytest.raises(ReplicationPacketError, match="PRE_REGISTERED packet must remain NOT_RUN"):
        validate_replication_packet(packet)
