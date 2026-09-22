from copy import deepcopy
import json
from pathlib import Path
import sys

import pytest


ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from engine.evaluation_ledger import (  # noqa: E402
    LedgerValidationError,
    promotion_candidates,
    unresolved_survivors,
    validate_ledger,
)


LEDGER_PATH = ROOT / "governance" / "EVALUATION_LEDGER_2026-09-13.json"


def _ledger():
    return json.loads(LEDGER_PATH.read_text(encoding="utf-8"))


def _external_candidate(base):
    candidate = deepcopy(base)
    candidate.update(
        {
            "id": "valid-promotion-shape",
            "decision": "KEEP",
            "independent_external": True,
            "cross_environment": True,
            "synthetic_only": False,
            "general_promotion_allowed": True,
            "evidence_class": ["external_replication", "historical_transfer"],
            "provenance": [
                "external://replication-report-1",
                "historical://transfer-dataset-1",
                "review://external-review-1",
            ],
            "evidence_provenance": {
                "external_replication": ["external://replication-report-1"],
                "historical_transfer": ["historical://transfer-dataset-1"],
            },
            "external_evaluator_ids": ["evaluator://external-one"],
            "external_evaluator_lineage_ids": ["lineage://external-lab-one"],
            "external_review_refs": ["review://external-review-1"],
            "environment_ids": ["environment://internal-family", "environment://historical-one"],
        }
    )
    return candidate


def test_current_ledger_validates_and_has_no_general_promotion():
    ledger = _ledger()
    count, ids = validate_ledger(ledger)
    assert count >= 7
    assert len(ids) == count
    assert promotion_candidates(ledger) == []
    assert unresolved_survivors(ledger)


def test_synthetic_internal_claim_cannot_be_generally_promoted():
    ledger = _ledger()
    candidate = deepcopy(ledger["records"][-1])
    candidate["id"] = "synthetic-promotion-should-fail"
    candidate["general_promotion_allowed"] = True
    ledger["records"].append(candidate)
    with pytest.raises(LedgerValidationError):
        validate_ledger(ledger)


def test_external_and_cross_environment_are_both_required_for_promotion():
    ledger = _ledger()
    candidate = deepcopy(ledger["records"][-1])
    candidate.update(
        {
            "id": "partial-external-promotion-should-fail",
            "decision": "KEEP",
            "independent_external": True,
            "cross_environment": False,
            "synthetic_only": False,
            "general_promotion_allowed": True,
            "evidence_class": ["external_replication"],
        }
    )
    ledger["records"].append(candidate)
    with pytest.raises(LedgerValidationError):
        validate_ledger(ledger)


def test_killed_claim_cannot_be_repromoted():
    ledger = _ledger()
    killed = _external_candidate(ledger["records"][0])
    killed["id"] = "killed-repromotion-should-fail"
    killed["decision"] = "KILL"
    ledger["records"].append(killed)
    with pytest.raises(LedgerValidationError, match="killed claim"):
        validate_ledger(ledger)


def test_unknown_evidence_class_is_rejected():
    ledger = _ledger()
    candidate = deepcopy(ledger["records"][-1])
    candidate["id"] = "unknown-evidence-class"
    candidate["evidence_class"] = ["synthetic", "model_says_so"]
    ledger["records"].append(candidate)
    with pytest.raises(LedgerValidationError, match="unknown evidence"):
        validate_ledger(ledger)


def test_independent_external_flag_requires_external_replication_evidence():
    ledger = _ledger()
    candidate = deepcopy(ledger["records"][-1])
    candidate.update(
        {
            "id": "spoofed-independent-external",
            "independent_external": True,
            "cross_environment": False,
            "synthetic_only": True,
            "evidence_class": ["synthetic", "internal_code"],
        }
    )
    ledger["records"].append(candidate)
    with pytest.raises(LedgerValidationError, match="external_replication"):
        validate_ledger(ledger)


def test_cross_environment_flag_requires_transfer_or_real_world_evidence():
    ledger = _ledger()
    candidate = deepcopy(ledger["records"][-1])
    candidate.update(
        {
            "id": "spoofed-cross-environment",
            "cross_environment": True,
            "synthetic_only": True,
            "evidence_class": ["synthetic", "internal_code"],
        }
    )
    ledger["records"].append(candidate)
    with pytest.raises(LedgerValidationError, match="historical_transfer or empirical_real_world"):
        validate_ledger(ledger)


def test_synthetic_only_flag_must_match_evidence_classes():
    ledger = _ledger()
    candidate = deepcopy(ledger["records"][-1])
    candidate.update(
        {
            "id": "synthetic-flag-mismatch",
            "independent_external": True,
            "cross_environment": True,
            "synthetic_only": True,
            "evidence_class": ["external_replication", "historical_transfer"],
        }
    )
    ledger["records"].append(candidate)
    with pytest.raises(LedgerValidationError, match="synthetic_only"):
        validate_ledger(ledger)


def test_non_synthetic_label_without_class_specific_provenance_is_rejected():
    ledger = _ledger()
    candidate = _external_candidate(ledger["records"][-1])
    candidate.pop("evidence_provenance")
    ledger["records"].append(candidate)
    with pytest.raises(LedgerValidationError, match="evidence_provenance"):
        validate_ledger(ledger)


def test_external_reviewer_count_cannot_be_spoofed_by_duplicate_lineage():
    ledger = _ledger()
    candidate = _external_candidate(ledger["records"][-1])
    candidate["external_evaluator_ids"] = ["evaluator://one", "evaluator://two"]
    candidate["external_evaluator_lineage_ids"] = ["lineage://same", "lineage://same"]
    candidate["external_review_refs"] = ["review://external-review-1", "review://external-review-2"]
    candidate["provenance"].append("review://external-review-2")
    ledger["records"].append(candidate)
    with pytest.raises(LedgerValidationError, match="lineages must be distinct"):
        validate_ledger(ledger)


def test_cross_environment_requires_at_least_two_environment_ids():
    ledger = _ledger()
    candidate = _external_candidate(ledger["records"][-1])
    candidate["environment_ids"] = ["environment://one"]
    ledger["records"].append(candidate)
    with pytest.raises(LedgerValidationError, match="at least two"):
        validate_ledger(ledger)


def test_general_promotion_requires_provenance_coupled_external_and_cross_environment_evidence():
    ledger = _ledger()
    candidate = _external_candidate(ledger["records"][-1])
    ledger["records"].append(candidate)
    count, _ = validate_ledger(ledger)
    assert count == len(ledger["records"])
    assert promotion_candidates(ledger)[-1]["id"] == "valid-promotion-shape"



GRAPH_PATH = ROOT / "state" / "RESEARCH_RELATION_GRAPH_v0_3.json"
GRAPH_GATE_PATH = ROOT / "state" / "EVIDENCE_EDGE_SEMANTIC_GATE_v0_1.json"


def _graph_and_gate():
    return (
        json.loads(GRAPH_PATH.read_text(encoding="utf-8")),
        json.loads(GRAPH_GATE_PATH.read_text(encoding="utf-8")),
    )


def test_current_typed_evidence_graph_gate_validates_fail_closed():
    from engine.evaluation_ledger import validate_evidence_graph_gate
    graph, gate = _graph_and_gate()
    summary = validate_evidence_graph_gate(graph, gate)
    assert summary["evidence_nodes"] == 59
    assert summary["typed_evidence_edges"] == 188
    assert summary["positive_support_edges"] == 0
    assert summary["raw_degree_as_confidence"] == "PROHIBITED"


def test_high_raw_degree_does_not_become_support_or_confidence():
    from engine.evaluation_ledger import summarize_evidence_target
    graph, gate = _graph_and_gate()
    summary = summarize_evidence_target(graph, gate, "P1S01-U04")
    assert summary["raw_incoming_typed_edges"] == 19
    assert summary["positive_support_edges"] == 0
    assert summary["confidence"] is None


def test_negative_unresolved_review_attack_and_analogy_edges_never_count_positive():
    from engine.evaluation_ledger import summarize_evidence_target
    graph, gate = _graph_and_gate()
    for target_id in ("P1S04-U06", "P1S01-U11", "P1S01-U13"):
        summary = summarize_evidence_target(graph, gate, target_id)
        assert summary["positive_support_edges"] == 0
        assert (
            summary["non_positive_informative_edges"]
            + summary["prohibited_positive_aggregation_edges"]
            == summary["raw_incoming_typed_edges"]
        )


def test_raw_graph_confidence_api_is_explicitly_forbidden():
    from engine.evaluation_ledger import EvidenceGraphGateError, raw_graph_confidence
    graph, gate = _graph_and_gate()
    with pytest.raises(EvidenceGraphGateError, match="raw graph degree cannot be converted to confidence"):
        raw_graph_confidence(graph, gate, "P1S01-U04")


def test_unknown_evidence_edge_type_fails_closed():
    from engine.evaluation_ledger import EvidenceGraphGateError, validate_evidence_graph_gate
    graph, gate = _graph_and_gate()
    mutated = deepcopy(graph)
    evidence_id = next(node["id"] for node in mutated["nodes"] if node.get("type") == "EVIDENCE_UNIT")
    mutated["edges"].append({"from": evidence_id, "to": "P1S01-U04", "type": "MYSTERY_SUPPORT"})
    with pytest.raises(EvidenceGraphGateError, match="unclassified edge types"):
        validate_evidence_graph_gate(mutated, gate)


def test_gate_categories_must_be_disjoint():
    from engine.evaluation_ledger import EvidenceGraphGateError, validate_evidence_graph_gate
    graph, gate = _graph_and_gate()
    mutated = deepcopy(gate)
    mutated["positive_support_edge_types"] = ["SYNTHETIC_TESTS"]
    with pytest.raises(EvidenceGraphGateError, match="overlap gate categories"):
        validate_evidence_graph_gate(graph, mutated)


def test_future_positive_support_type_requires_metadata_policy():
    from engine.evaluation_ledger import EvidenceGraphGateError, validate_evidence_graph_gate
    graph, gate = _graph_and_gate()
    mutated_gate = deepcopy(gate)
    mutated_graph = deepcopy(graph)
    mutated_gate["positive_support_edge_types"] = ["EMPIRICAL_SUPPORTS"]
    mutated_gate["positive_support_requirements"]["required_edge_fields"] = []
    evidence_id = next(node["id"] for node in mutated_graph["nodes"] if node.get("type") == "EVIDENCE_UNIT")
    mutated_graph["edges"].append({"from": evidence_id, "to": "P1S01-U04", "type": "EMPIRICAL_SUPPORTS"})
    mutated_gate["current_graph_observation"]["typed_evidence_edges"] += 1
    mutated_gate["current_graph_observation"]["explicitly_positive_support_edges"] = 1
    with pytest.raises(EvidenceGraphGateError, match="require explicit edge metadata"):
        validate_evidence_graph_gate(mutated_graph, mutated_gate)


def _enable_positive_support(mutated_gate):
    mutated_gate["positive_support_edge_types"] = ["EMPIRICAL_SUPPORTS"]


PACKET_REF = "replication-packet://RP-EXT-001"


def _positive_edge(source_id, lineage_id, packet_ref=PACKET_REF):
    return {
        "from": source_id,
        "to": "P1S01-U04",
        "type": "EMPIRICAL_SUPPORTS",
        "source_class": "external_replication",
        "population_or_domain": "held-out external environment",
        "provenance": ["external://replication-report"],
        "lineage_id": lineage_id,
        "falsification_boundary": "fails if held-out effect is absent or reverses",
        "support_scope": "declared benchmark/domain only",
        "replication_protocol_ref": "external://protocol-v1",
        "executor_or_owner": "external://executor-one",
        "independent_external_replication": True,
        "replication_packet_ref": packet_ref,
    }


def test_future_positive_support_rejects_internal_source_even_with_edge_metadata():
    from engine.evaluation_ledger import EvidenceGraphGateError, validate_evidence_graph_gate
    graph, gate = _graph_and_gate()
    mutated_gate = deepcopy(gate)
    mutated_graph = deepcopy(graph)
    _enable_positive_support(mutated_gate)
    evidence_id = next(node["id"] for node in mutated_graph["nodes"] if node.get("type") == "EVIDENCE_UNIT")
    lineage_id = next(
        node["source_lineage_group"]
        for node in mutated_graph["nodes"]
        if node.get("id") == evidence_id
    )
    mutated_graph["edges"].append(_positive_edge(evidence_id, lineage_id))
    mutated_gate["current_graph_observation"]["typed_evidence_edges"] += 1
    mutated_gate["current_graph_observation"]["explicitly_positive_support_edges"] = 1
    with pytest.raises(EvidenceGraphGateError, match="independent external replication"):
        validate_evidence_graph_gate(mutated_graph, mutated_gate)


def test_positive_support_counts_independent_lineages_not_duplicate_edges():
    from engine.evaluation_ledger import summarize_evidence_target
    graph, gate = _graph_and_gate()
    mutated_gate = deepcopy(gate)
    mutated_graph = deepcopy(graph)
    _enable_positive_support(mutated_gate)

    evidence_nodes = [
        node for node in mutated_graph["nodes"]
        if node.get("type") == "EVIDENCE_UNIT"
    ][:2]
    shared_lineage = "lineage://external-lab-one"
    for node in evidence_nodes:
        node["source_lineage_group"] = shared_lineage
        node["independent_external_replication"] = True
        node["project_claim_direct_validation"] = True
        node["replication_packet_ref"] = PACKET_REF

    for node in evidence_nodes:
        mutated_graph["edges"].append(_positive_edge(node["id"], shared_lineage))

    mutated_gate["current_graph_observation"]["typed_evidence_edges"] += 2
    mutated_gate["current_graph_observation"]["explicitly_positive_support_edges"] = 2

    summary = summarize_evidence_target(
        mutated_graph,
        mutated_gate,
        "P1S01-U04",
        validated_packet_refs={PACKET_REF},
    )
    assert summary["positive_support_edges"] == 2
    assert summary["independent_positive_support_lineages"] == 1
    assert summary["independent_confirmation_count"] == 1


def test_positive_support_fails_closed_without_validated_packet_registry():
    from engine.evaluation_ledger import EvidenceGraphGateError, validate_evidence_graph_gate
    graph, gate = _graph_and_gate()
    mutated_gate = deepcopy(gate)
    mutated_graph = deepcopy(graph)
    _enable_positive_support(mutated_gate)

    source = next(
        node for node in mutated_graph["nodes"]
        if node.get("type") == "EVIDENCE_UNIT"
    )
    lineage_id = "lineage://external-lab-one"
    source["source_lineage_group"] = lineage_id
    source["independent_external_replication"] = True
    source["project_claim_direct_validation"] = True
    source["replication_packet_ref"] = PACKET_REF

    mutated_graph["edges"].append(_positive_edge(source["id"], lineage_id))
    mutated_gate["current_graph_observation"]["typed_evidence_edges"] += 1
    mutated_gate["current_graph_observation"]["explicitly_positive_support_edges"] = 1

    with pytest.raises(EvidenceGraphGateError, match="not in the separately validated packet registry"):
        validate_evidence_graph_gate(mutated_graph, mutated_gate)
