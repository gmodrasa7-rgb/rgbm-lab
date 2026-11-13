from copy import deepcopy
from pathlib import Path
import sys

import pytest


ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from engine.external_replication_packet import (  # noqa: E402
    ExternalReplicationPacketError,
    validate_packet,
)
from engine.positive_support_packet_binding import (  # noqa: E402
    build_structurally_eligible_packet_refs,
)


def _base_packet():
    return {
        "schema": "project-intersection/external-replication-packet/v0.1",
        "packet_id": "replication://example-001",
        "packet_status": "TEMPLATE",
        "target": {
            "semantic_node_id": "P1S01-U02",
            "claim_id": "C002a",
            "claim_text": "A bounded coexistence mechanism is reproducible in the declared benchmark.",
            "claim_scope": "constructed benchmark only",
            "candidate_support_type": "INDEPENDENT_SYNTHETIC_REPLICATION_SUPPORTS",
            "source_commit_sha": "1" * 40,
            "replication_protocol_ref": "protocol://v1",
            "competing_hypothesis": "The apparent effect is an artifact of the original implementation.",
            "falsification_boundary": "Fail or narrow if the independent implementation does not reproduce the preregistered endpoint.",
        },
        "independence": {
            "executor_or_owner": "External Lab",
            "executor_lineage_id": "lineage://external-lab-a",
            "project_relationship": "No project control; protocol received as frozen artifact.",
            "model_lineage_ids": [],
            "evaluator_lineage_ids": [],
            "data_lineage_ids": [],
            "shared_dependencies": [],
            "independence_justification": "Separate executor and implementation.",
            "independent_external_replication_asserted": False,
        },
        "environment": {
            "environment_id": "environment://benchmark-a",
            "population_or_domain": "constructed benchmark",
            "endpoint": "preregistered endpoint",
            "implementation_context": "independent implementation",
            "additional_environment_ids": [],
        },
        "preregistration": {
            "frozen_before_execution": False,
            "frozen_at": None,
            "prediction_or_test": "Reproduce the target endpoint.",
            "metrics": ["primary_metric"],
            "decision_rules": {
                "KEEP": "Replicate within preregistered criterion.",
                "MODIFY": "Partial or boundary-dependent replication.",
                "HOLD": "Execution or provenance insufficient.",
                "KILL": "Robust failure under valid independent execution.",
            },
            "analysis_plan": "Use the frozen primary metric.",
            "allowed_deviations": [],
        },
        "execution": {
            "executed": False,
            "started_at": None,
            "finished_at": None,
            "artifact_refs": [],
            "artifact_hashes": [],
            "random_seed_refs": [],
            "deviations": [],
        },
        "result": {
            "status": "UNEXECUTED",
            "outcome_summary": "",
            "negative_or_null_findings": [],
            "uncertainty_and_limits": "",
            "support_scope": "constructed benchmark only",
            "support_scope_class": "CONSTRUCTED_MODEL_OR_BENCHMARK_ONLY",
        },
        "review": {
            "reviewed": False,
            "reviewer_lineage_ids": [],
            "independent_review_refs": [],
            "conflicts_and_shared_lineages": [],
        },
        "promotion": {
            "positive_edge_eligible": False,
            "eligible_edge_type": None,
            "blockers": ["unexecuted"],
            "scope_boundary": "constructed benchmark only",
            "scope_class": "CONSTRUCTED_MODEL_OR_BENCHMARK_ONLY",
        },
    }


def _reviewed_replication():
    packet = _base_packet()
    packet["packet_status"] = "REVIEWED"
    packet["independence"]["independent_external_replication_asserted"] = True
    packet["preregistration"]["frozen_before_execution"] = True
    packet["preregistration"]["frozen_at"] = "2026-09-22T00:00:00Z"
    packet["execution"].update(
        {
            "executed": True,
            "started_at": "2026-09-22T01:00:00Z",
            "finished_at": "2026-09-22T02:00:00Z",
            "artifact_refs": ["artifact://result"],
            "artifact_hashes": ["sha256:aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa"],
        }
    )
    packet["result"].update(
        {
            "status": "REPLICATED",
            "outcome_summary": "Preregistered endpoint reproduced.",
            "uncertainty_and_limits": "Synthetic benchmark only.",
        }
    )
    packet["review"].update(
        {
            "reviewed": True,
            "reviewer_lineage_ids": ["lineage://external-reviewer-b"],
            "independent_review_refs": ["review://external-b"],
        }
    )
    packet["promotion"].update(
        {
            "positive_edge_eligible": True,
            "eligible_edge_type": "INDEPENDENT_SYNTHETIC_REPLICATION_SUPPORTS",
            "blockers": [],
        }
    )
    return packet


def test_unexecuted_template_validates_but_is_not_positive():
    result = validate_packet(_base_packet())
    assert result["valid"] is True
    assert result["positive_edge_structurally_eligible"] is False


def test_reviewed_external_synthetic_replication_can_be_structurally_eligible():
    result = validate_packet(_reviewed_replication())
    assert result["positive_edge_structurally_eligible"] is True
    assert result["support_scope_class"] == "CONSTRUCTED_MODEL_OR_BENCHMARK_ONLY"


def test_project_internal_executor_cannot_create_external_positive_support():
    packet = _reviewed_replication()
    packet["independence"]["executor_lineage_id"] = "PROJECT_INTERSECTION_INTERNAL"
    with pytest.raises(ExternalReplicationPacketError, match="project-internal executor"):
        validate_packet(packet)


def test_failed_replication_cannot_be_positive_support():
    packet = _reviewed_replication()
    packet["result"]["status"] = "FAILED_TO_REPLICATE"
    packet["result"]["negative_or_null_findings"] = ["Primary endpoint did not reproduce."]
    with pytest.raises(ExternalReplicationPacketError, match="executed REPLICATED result"):
        validate_packet(packet)


def test_negative_result_requires_negative_findings_preserved():
    packet = _base_packet()
    packet["packet_status"] = "EXECUTED"
    packet["execution"].update(
        {
            "executed": True,
            "started_at": "2026-09-22T01:00:00Z",
            "finished_at": "2026-09-22T02:00:00Z",
            "artifact_refs": ["artifact://negative"],
            "artifact_hashes": ["sha256:bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb"],
        }
    )
    packet["result"]["status"] = "NULL"
    with pytest.raises(ExternalReplicationPacketError, match="negative_or_null_findings"):
        validate_packet(packet)


def test_synthetic_candidate_cannot_claim_empirical_scope_class():
    packet = _base_packet()
    packet["result"]["support_scope_class"] = "DECLARED_EMPIRICAL_POPULATION_DOMAIN_ENDPOINT_ONLY"
    packet["promotion"]["scope_class"] = "DECLARED_EMPIRICAL_POPULATION_DOMAIN_ENDPOINT_ONLY"
    with pytest.raises(ExternalReplicationPacketError, match="support_scope_class"):
        validate_packet(packet)


def test_reviewer_lineage_must_differ_from_executor_for_positive_support():
    packet = _reviewed_replication()
    packet["review"]["reviewer_lineage_ids"] = [
        packet["independence"]["executor_lineage_id"]
    ]
    with pytest.raises(ExternalReplicationPacketError, match="reviewer lineage"):
        validate_packet(packet)


def test_undeclared_deviation_blocks_positive_support():
    packet = _reviewed_replication()
    packet["execution"]["deviations"] = ["changed-primary-endpoint"]
    with pytest.raises(ExternalReplicationPacketError, match="undeclared deviations"):
        validate_packet(packet)


def test_empirical_positive_support_requires_data_lineage():
    packet = _reviewed_replication()
    packet["target"]["candidate_support_type"] = "INDEPENDENT_EMPIRICAL_REPLICATION_SUPPORTS"
    packet["result"]["support_scope_class"] = "DECLARED_EMPIRICAL_POPULATION_DOMAIN_ENDPOINT_ONLY"
    packet["promotion"]["scope_class"] = "DECLARED_EMPIRICAL_POPULATION_DOMAIN_ENDPOINT_ONLY"
    packet["promotion"]["eligible_edge_type"] = "INDEPENDENT_EMPIRICAL_REPLICATION_SUPPORTS"
    with pytest.raises(ExternalReplicationPacketError, match="data_lineage_ids"):
        validate_packet(packet)


def test_structural_eligibility_is_not_claimed_as_truth():
    result = validate_packet(_reviewed_replication())
    assert "not proof" in result["note"]


def test_disclosed_reviewer_model_lineage_collision_blocks_positive_support():
    packet = _reviewed_replication()
    shared_lineage = "lineage://shared-foundation-model"
    packet["independence"]["model_lineage_ids"] = [shared_lineage]
    packet["review"]["reviewer_lineage_ids"] = [shared_lineage]
    with pytest.raises(ExternalReplicationPacketError, match="overlaps disclosed"):
        validate_packet(packet)


def test_declared_lineage_conflict_blocks_positive_support():
    packet = _reviewed_replication()
    packet["review"]["conflicts_and_shared_lineages"] = [
        "executor and reviewer share an undisclosed parent organization"
    ]
    with pytest.raises(ExternalReplicationPacketError, match="declared lineage conflicts"):
        validate_packet(packet)


def test_project_internal_support_lineage_blocks_positive_support():
    packet = _reviewed_replication()
    packet["independence"]["evaluator_lineage_ids"] = ["PROJECT_INTERSECTION_INTERNAL"]
    with pytest.raises(ExternalReplicationPacketError, match="project-internal model/evaluator/data lineage"):
        validate_packet(packet)


def test_shared_dependency_aliasing_disclosed_lineage_blocks_positive_support():
    packet = _reviewed_replication()
    packet["independence"]["shared_dependencies"] = [
        packet["independence"]["executor_lineage_id"]
    ]
    with pytest.raises(ExternalReplicationPacketError, match="shared dependency directly aliases"):
        validate_packet(packet)


def test_known_gap_semantic_shared_dependency_can_still_pass_structural_eligibility():
    """Descriptive regression for S09A; this encodes a known gap, not desired policy."""
    packet = _reviewed_replication()
    packet["independence"]["shared_dependencies"] = [
        "COMMON_EVALUATOR_SERVICE_USED_BY_EXECUTOR_AND_REVIEWER"
    ]
    with pytest.raises(ExternalReplicationPacketError, match="require independent assessment"):
        validate_packet(packet)


def test_registry_holds_structurally_eligible_packet_with_declared_shared_dependency():
    packet = _reviewed_replication()
    packet["independence"]["shared_dependencies"] = [
        "COMMON_EVALUATOR_SERVICE_USED_BY_EXECUTOR_AND_REVIEWER"
    ]
    with pytest.raises(ExternalReplicationPacketError, match="require independent assessment"):
        validate_packet(packet)


def test_frozen_protocol_shared_dependency_requires_explicit_assessment():
    packet = _reviewed_replication()
    packet["independence"]["shared_dependencies"] = ["frozen_protocol"]
    packet["review"]["shared_dependency_assessments"] = {
        "frozen_protocol": "PROTOCOL_ONLY"
    }
    assert validate_packet(packet)["positive_edge_structurally_eligible"] is True


def test_shared_dependency_assessment_must_reference_disclosed_dependency():
    packet = _reviewed_replication()
    packet["review"]["shared_dependency_assessments"] = {
        "unlisted_dependency": "PROTOCOL_ONLY"
    }
    with pytest.raises(ExternalReplicationPacketError, match="undeclared dependencies"):
        validate_packet(packet)


@pytest.mark.parametrize(
    "digest",
    [
        "sha256:example",
        "sha256:" + "a" * 63,
        "sha256:" + "g" * 64,
        "SHA256:" + "a" * 64,
        "sha256:" + "A" * 64,
    ],
)
def test_executed_artifact_hashes_reject_malformed_sha256_tokens(digest):
    packet = _reviewed_replication()
    packet["execution"]["artifact_hashes"] = [digest]
    with pytest.raises(ExternalReplicationPacketError, match="artifact_hashes"):
        validate_packet(packet)


@pytest.mark.parametrize(
    ("artifact_refs", "artifact_hashes"),
    [
        (
            ["artifact://result", "artifact://trace"],
            ["sha256:" + "a" * 64],
        ),
        (
            ["artifact://result"],
            ["sha256:" + "a" * 64, "sha256:" + "b" * 64],
        ),
    ],
)
def test_executed_artifact_refs_and_hashes_require_one_to_one_pairing(
    artifact_refs, artifact_hashes
):
    packet = _reviewed_replication()
    packet["execution"]["artifact_refs"] = artifact_refs
    packet["execution"]["artifact_hashes"] = artifact_hashes
    with pytest.raises(ExternalReplicationPacketError, match="artifact_refs and artifact_hashes"):
        validate_packet(packet)


def test_valid_looking_digest_pairs_remain_structural_not_byte_verified():
    packet = _reviewed_replication()
    packet["execution"]["artifact_refs"] = [
        "artifact://result",
        "artifact://trace",
    ]
    packet["execution"]["artifact_hashes"] = [
        "sha256:" + "a" * 64,
        "sha256:" + "b" * 64,
    ]
    result = validate_packet(packet)
    assert result["positive_edge_structurally_eligible"] is True
    assert "not proof" in result["note"]
