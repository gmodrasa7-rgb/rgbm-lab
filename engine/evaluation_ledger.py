from __future__ import annotations

import json
from pathlib import Path
from typing import AbstractSet, Any, Dict, List, Mapping, Tuple

try:
    from .invariant_errors import CodedInvariantError
    from .positive_support_packet_binding import (
        PositiveSupportPacketBindingError,
        require_validated_replication_packet_binding,
    )
except ImportError:  # pragma: no cover
    from invariant_errors import CodedInvariantError
    from positive_support_packet_binding import (
        PositiveSupportPacketBindingError,
        require_validated_replication_packet_binding,
    )


ALLOWED_DECISIONS = {"KEEP", "MODIFY", "KILL", "HOLD"}
ALLOWED_EVIDENCE_CLASSES = {
    "synthetic",
    "internal_code",
    "historical_transfer",
    "external_replication",
    "empirical_real_world",
}
NON_SYNTHETIC_EVIDENCE_CLASSES = {
    "historical_transfer",
    "external_replication",
    "empirical_real_world",
}
CROSS_ENVIRONMENT_EVIDENCE_CLASSES = {
    "historical_transfer",
    "empirical_real_world",
}
REQUIRED_RECORD_FIELDS = {
    "id",
    "claim",
    "attack",
    "decision",
    "reason",
    "evidence_class",
    "independent_external",
    "cross_environment",
    "synthetic_only",
    "general_promotion_allowed",
    "provenance",
}


class LedgerValidationError(CodedInvariantError):
    default_code = "evaluation_ledger.validation_error"


class EvidenceGraphGateError(CodedInvariantError):
    default_code = "evaluation_ledger.evidence_graph_gate_error"


def _require(
    condition: bool,
    message: str,
    *,
    code: str | None = None,
) -> None:
    if not condition:
        raise LedgerValidationError(message, code=code)


def _nonempty_string(value: Any) -> bool:
    return isinstance(value, str) and bool(value.strip())


def _nonempty_list(value: Any) -> bool:
    return isinstance(value, list) and bool(value) and all(_nonempty_string(x) for x in value)


def _unique_nonempty_list(value: Any) -> bool:
    return _nonempty_list(value) and len(value) == len(set(value))




GRAPH_GATE_LIST_FIELDS = (
    "positive_support_edge_types",
    "non_positive_but_informative_edge_types",
    "prohibited_positive_aggregation_edge_types",
)


def _gate_require(
    condition: bool,
    message: str,
    *,
    code: str,
    context: Mapping[str, Any] | None = None,
) -> None:
    if not condition:
        raise EvidenceGraphGateError(message, code=code, context=context)


def _meaningful_gate_value(value: Any) -> bool:
    if isinstance(value, str):
        return bool(value.strip())
    if isinstance(value, (list, tuple, set, dict)):
        return bool(value)
    return value is not None


def validate_evidence_graph_gate(
    graph: Mapping[str, Any],
    gate: Mapping[str, Any],
    validated_packet_refs: AbstractSet[str] | None = None,
) -> Dict[str, Any]:
    """Fail closed before typed evidence edges are aggregated downstream."""

    categories: Dict[str, set[str]] = {}
    for field in GRAPH_GATE_LIST_FIELDS:
        values = gate.get(field)
        _gate_require(
            _unique_nonempty_list(values) or values == [],
            f"{field} must be a unique list of non-empty strings",
            code="evaluation_ledger.graph_gate_type_list_invalid",
            context={"field": field},
        )
        categories[field] = set(values)

    category_names = list(categories)
    for i, left in enumerate(category_names):
        for right in category_names[i + 1 :]:
            overlap = sorted(categories[left] & categories[right])
            _gate_require(
                not overlap,
                f"evidence edge types overlap gate categories: {overlap}",
                code="evaluation_ledger.graph_gate_category_overlap",
                context={"left": left, "right": right, "overlap": overlap},
            )

    nodes = graph.get("nodes")
    edges = graph.get("edges")
    _gate_require(
        isinstance(nodes, list) and isinstance(edges, list),
        "graph must contain node and edge lists",
        code="evaluation_ledger.graph_shape_invalid",
    )

    evidence_nodes_by_id = {
        node.get("id"): node
        for node in nodes
        if isinstance(node, dict)
        and node.get("type") == "EVIDENCE_UNIT"
        and _nonempty_string(node.get("id"))
    }
    evidence_node_ids = set(evidence_nodes_by_id)
    _gate_require(
        bool(evidence_node_ids),
        "graph contains no EVIDENCE_UNIT nodes",
        code="evaluation_ledger.graph_evidence_nodes_missing",
    )

    allowed_types = set().union(*categories.values())
    evidence_edges = [
        edge
        for edge in edges
        if isinstance(edge, dict) and edge.get("from") in evidence_node_ids
    ]
    unknown_types = sorted(
        {
            edge.get("type")
            for edge in evidence_edges
            if not _nonempty_string(edge.get("type"))
            or edge.get("type") not in allowed_types
        },
        key=lambda value: str(value),
    )
    _gate_require(
        not unknown_types,
        f"evidence edges contain unclassified edge types: {unknown_types}",
        code="evaluation_ledger.graph_gate_unknown_edge_type",
        context={"unknown_types": unknown_types},
    )

    positive_types = categories["positive_support_edge_types"]
    positive_edges = [edge for edge in evidence_edges if edge.get("type") in positive_types]

    requirements = gate.get("positive_support_requirements", {})
    _gate_require(
        isinstance(requirements, dict),
        "positive_support_requirements must be an object",
        code="evaluation_ledger.graph_gate_positive_requirements_invalid",
    )
    required_fields = requirements.get("required_edge_fields", [])
    _gate_require(
        _unique_nonempty_list(required_fields) or required_fields == [],
        "positive support required_edge_fields must be a unique string list",
        code="evaluation_ledger.graph_gate_positive_fields_invalid",
    )
    if positive_types:
        _gate_require(
            bool(required_fields),
            "positive support types require explicit edge metadata requirements",
            code="evaluation_ledger.graph_gate_positive_policy_missing",
        )
        for edge in positive_edges:
            missing = [
                field
                for field in required_fields
                if not _meaningful_gate_value(edge.get(field))
            ]
            _gate_require(
                not missing,
                f"positive-support edge lacks required metadata: {missing}",
                code="evaluation_ledger.graph_positive_edge_metadata_missing",
                context={
                    "from": edge.get("from"),
                    "to": edge.get("to"),
                    "type": edge.get("type"),
                    "missing": missing,
                },
            )
            source_node = evidence_nodes_by_id[edge["from"]]
            _gate_require(
                source_node.get("independent_external_replication") is True,
                "positive-support edge requires an evidence node marked as independent external replication",
                code="evaluation_ledger.graph_positive_source_not_independent_external",
                context={"from": edge.get("from"), "to": edge.get("to")},
            )
            _gate_require(
                source_node.get("project_claim_direct_validation") is True,
                "positive-support edge requires an evidence node explicitly marked for direct project-claim validation",
                code="evaluation_ledger.graph_positive_source_not_direct_validation",
                context={"from": edge.get("from"), "to": edge.get("to")},
            )
            canonical_lineage = source_node.get("source_lineage_group")
            _gate_require(
                _nonempty_string(canonical_lineage),
                "positive-support evidence node requires canonical source_lineage_group",
                code="evaluation_ledger.graph_positive_source_lineage_missing",
                context={"from": edge.get("from")},
            )
            _gate_require(
                edge.get("lineage_id") == canonical_lineage,
                "positive-support edge lineage_id must match the source node canonical lineage",
                code="evaluation_ledger.graph_positive_lineage_mismatch",
                context={
                    "from": edge.get("from"),
                    "edge_lineage_id": edge.get("lineage_id"),
                    "canonical_lineage": canonical_lineage,
                },
            )
            try:
                require_validated_replication_packet_binding(
                    source_node,
                    edge,
                    validated_packet_refs or set(),
                )
            except PositiveSupportPacketBindingError as exc:
                raise EvidenceGraphGateError(
                    str(exc),
                    code="evaluation_ledger.graph_positive_packet_binding_invalid",
                    context={
                        "from": edge.get("from"),
                        "to": edge.get("to"),
                        "replication_packet_ref": edge.get("replication_packet_ref"),
                        "binding_error_code": getattr(exc, "code", None),
                    },
                ) from exc

    observation = gate.get("current_graph_observation", {})
    if isinstance(observation, dict):
        checks = (
            ("evidence_nodes", len(evidence_node_ids), "graph_gate_node_count_stale"),
            ("typed_evidence_edges", len(evidence_edges), "graph_gate_edge_count_stale"),
            ("explicitly_positive_support_edges", len(positive_edges), "graph_gate_positive_count_stale"),
        )
        for field, actual, suffix in checks:
            declared = observation.get(field)
            if declared is not None:
                _gate_require(
                    declared == actual,
                    f"gate {field} count is stale",
                    code=f"evaluation_ledger.{suffix}",
                    context={"declared": declared, "actual": actual},
                )

    edge_type_counts: Dict[str, int] = {}
    for edge in evidence_edges:
        edge_type = str(edge["type"])
        edge_type_counts[edge_type] = edge_type_counts.get(edge_type, 0) + 1

    return {
        "evidence_nodes": len(evidence_node_ids),
        "typed_evidence_edges": len(evidence_edges),
        "positive_support_edges": len(positive_edges),
        "independent_positive_support_lineages": len(
            {edge["lineage_id"] for edge in positive_edges}
        ),
        "edge_type_counts": dict(sorted(edge_type_counts.items())),
        "raw_degree_as_confidence": "PROHIBITED",
        "confidence_aggregation": (
            "AVAILABLE_ONLY_THROUGH_EXPLICIT_POSITIVE_SUPPORT_POLICY"
            if positive_types
            else "HOLD_NO_POSITIVE_SUPPORT_EDGE_TYPES_DEFINED"
        ),
    }


def summarize_evidence_target(
    graph: Mapping[str, Any],
    gate: Mapping[str, Any],
    target_id: str,
    validated_packet_refs: AbstractSet[str] | None = None,
) -> Dict[str, Any]:
    """Preserve typed counts without converting degree into support/confidence."""

    validate_evidence_graph_gate(graph, gate, validated_packet_refs)
    _gate_require(
        _nonempty_string(target_id),
        "target_id must be a non-empty string",
        code="evaluation_ledger.graph_target_id_invalid",
    )
    evidence_node_ids = {
        node.get("id")
        for node in graph["nodes"]
        if isinstance(node, dict) and node.get("type") == "EVIDENCE_UNIT"
    }
    incoming = [
        edge
        for edge in graph["edges"]
        if isinstance(edge, dict)
        and edge.get("from") in evidence_node_ids
        and edge.get("to") == target_id
    ]
    by_type: Dict[str, int] = {}
    for edge in incoming:
        edge_type = str(edge["type"])
        by_type[edge_type] = by_type.get(edge_type, 0) + 1

    positive_types = set(gate["positive_support_edge_types"])
    informative_types = set(gate["non_positive_but_informative_edge_types"])
    prohibited_types = set(gate["prohibited_positive_aggregation_edge_types"])
    positive_incoming = [edge for edge in incoming if edge.get("type") in positive_types]
    independent_positive_lineages = {
        edge["lineage_id"] for edge in positive_incoming
    }
    return {
        "target_id": target_id,
        "raw_incoming_typed_edges": len(incoming),
        "positive_support_edges": len(positive_incoming),
        "independent_positive_support_lineages": len(independent_positive_lineages),
        "independent_confirmation_count": len(independent_positive_lineages),
        "non_positive_informative_edges": sum(1 for edge in incoming if edge.get("type") in informative_types),
        "prohibited_positive_aggregation_edges": sum(1 for edge in incoming if edge.get("type") in prohibited_types),
        "edge_type_counts": dict(sorted(by_type.items())),
        "confidence": None,
        "confidence_status": "RAW_DEGREE_NOT_A_CONFIDENCE_METRIC",
    }


def raw_graph_confidence(
    graph: Mapping[str, Any],
    gate: Mapping[str, Any],
    target_id: str,
) -> float:
    validate_evidence_graph_gate(graph, gate)
    raise EvidenceGraphGateError(
        f"raw graph degree cannot be converted to confidence for target {target_id}",
        code="evaluation_ledger.raw_graph_confidence_prohibited",
        context={"target_id": target_id},
    )


def load_evidence_graph_with_gate(
    graph_path: str | Path,
    gate_path: str | Path,
) -> Tuple[Dict[str, Any], Dict[str, Any], Dict[str, Any]]:
    with Path(graph_path).open("r", encoding="utf-8") as fh:
        graph = json.load(fh)
    with Path(gate_path).open("r", encoding="utf-8") as fh:
        gate = json.load(fh)
    summary = validate_evidence_graph_gate(graph, gate)
    return graph, gate, summary


def validate_record(record: Mapping[str, Any]) -> None:
    missing = REQUIRED_RECORD_FIELDS - set(record)
    record_id = record.get("id", "<unknown>")
    _require(
        not missing,
        f"record {record_id} missing fields: {sorted(missing)}",
        code="evaluation_ledger.required_fields_missing",
    )

    for key in ("id", "claim", "attack", "reason"):
        _require(
            _nonempty_string(record[key]),
            f"record {record_id}: {key} must be non-empty string",
            code="evaluation_ledger.text_field_invalid",
        )

    _require(
        record["decision"] in ALLOWED_DECISIONS,
        f"invalid decision: {record['decision']}",
        code="evaluation_ledger.decision_invalid",
    )

    evidence = record["evidence_class"]
    _require(
        _unique_nonempty_list(evidence),
        "evidence_class must be a unique non-empty string list",
        code="evaluation_ledger.evidence_class_invalid",
    )
    unknown_evidence = sorted(set(evidence) - ALLOWED_EVIDENCE_CLASSES)
    _require(
        not unknown_evidence,
        f"record {record_id}: unknown evidence classes: {unknown_evidence}",
        code="evaluation_ledger.evidence_class_unknown",
    )

    provenance = record["provenance"]
    _require(
        _unique_nonempty_list(provenance),
        "provenance must be a unique non-empty string list",
        code="evaluation_ledger.provenance_invalid",
    )
    provenance_set = set(provenance)

    for key in (
        "independent_external",
        "cross_environment",
        "synthetic_only",
        "general_promotion_allowed",
    ):
        _require(
            isinstance(record[key], bool),
            f"{key} must be boolean",
            code="evaluation_ledger.boolean_field_invalid",
        )

    # Semantic terminal states have precedence over generic promotion-shape checks.
    # Otherwise a generic KEEP-only rule shadows the more important fact that a KILL
    # record is being resurrected as promotable.
    if record["decision"] == "KILL" and record["general_promotion_allowed"]:
        raise LedgerValidationError(
            "killed claim cannot be promoted",
            code="evaluation_ledger.killed_claim_repromotion",
        )

    evidence_set = set(evidence)
    nonsynthetic = evidence_set & NON_SYNTHETIC_EVIDENCE_CLASSES
    has_non_synthetic = bool(nonsynthetic)
    expected_synthetic_only = not has_non_synthetic
    _require(
        record["synthetic_only"] == expected_synthetic_only,
        f"record {record_id}: synthetic_only flag disagrees with evidence_class",
        code="evaluation_ledger.synthetic_flag_mismatch",
    )

    if nonsynthetic:
        evidence_provenance = record.get("evidence_provenance")
        _require(
            isinstance(evidence_provenance, dict),
            f"record {record_id}: non-synthetic evidence requires evidence_provenance mapping",
            code="evaluation_ledger.evidence_provenance_missing",
        )
        unknown_mapping = sorted(set(evidence_provenance) - evidence_set)
        _require(
            not unknown_mapping,
            f"record {record_id}: evidence_provenance contains classes absent from evidence_class: {unknown_mapping}",
            code="evaluation_ledger.evidence_provenance_unknown_class",
        )
        for evidence_class in sorted(nonsynthetic):
            refs = evidence_provenance.get(evidence_class)
            _require(
                _unique_nonempty_list(refs),
                f"record {record_id}: {evidence_class} requires unique non-empty provenance refs",
                code="evaluation_ledger.evidence_provenance_refs_invalid",
            )
            outside = sorted(set(refs) - provenance_set)
            _require(
                not outside,
                f"record {record_id}: {evidence_class} refs must also appear in record provenance: {outside}",
                code="evaluation_ledger.evidence_provenance_not_in_record",
            )

    if record["independent_external"]:
        _require(
            "external_replication" in evidence_set,
            f"record {record_id}: independent_external requires external_replication evidence",
            code="evaluation_ledger.external_flag_without_replication",
        )
        evaluator_ids = record.get("external_evaluator_ids")
        evaluator_lineages = record.get("external_evaluator_lineage_ids")
        review_refs = record.get("external_review_refs")
        _require(
            _unique_nonempty_list(evaluator_ids),
            f"record {record_id}: independent external evidence requires external_evaluator_ids",
            code="evaluation_ledger.external_evaluator_ids_invalid",
        )
        # Lineage duplicates are not a generic list-format problem: they are the
        # substantive failure of independence. Keep the dedicated invariant reachable.
        _require(
            _nonempty_list(evaluator_lineages),
            f"record {record_id}: independent external evidence requires external_evaluator_lineage_ids",
            code="evaluation_ledger.external_evaluator_lineages_invalid",
        )
        _require(
            _unique_nonempty_list(review_refs),
            f"record {record_id}: independent external evidence requires external_review_refs",
            code="evaluation_ledger.external_review_refs_invalid",
        )
        _require(
            len(evaluator_ids) == len(evaluator_lineages) == len(review_refs),
            f"record {record_id}: external evaluator ids, lineage ids, and review refs must align one-to-one",
            code="evaluation_ledger.external_review_triplet_misaligned",
        )
        _require(
            len(set(evaluator_lineages)) == len(evaluator_lineages),
            f"record {record_id}: external evaluator lineages must be distinct",
            code="evaluation_ledger.external_lineage_not_independent",
        )
        _require(
            not (set(review_refs) - provenance_set),
            f"record {record_id}: external review refs must appear in provenance",
            code="evaluation_ledger.external_review_not_in_provenance",
        )
    if "external_replication" in evidence_set:
        _require(
            record["independent_external"],
            f"record {record_id}: external_replication evidence requires independent_external=true",
            code="evaluation_ledger.replication_without_external_flag",
        )

    if record["cross_environment"]:
        _require(
            bool(evidence_set & CROSS_ENVIRONMENT_EVIDENCE_CLASSES),
            f"record {record_id}: cross_environment requires historical_transfer or empirical_real_world evidence",
            code="evaluation_ledger.cross_environment_without_transfer_class",
        )
        environment_ids = record.get("environment_ids")
        _require(
            _unique_nonempty_list(environment_ids) and len(environment_ids) >= 2,
            f"record {record_id}: cross_environment requires at least two distinct environment_ids",
            code="evaluation_ledger.environment_diversity_insufficient",
        )
    if evidence_set & CROSS_ENVIRONMENT_EVIDENCE_CLASSES:
        _require(
            record["cross_environment"],
            f"record {record_id}: transfer/real-world evidence requires cross_environment=true",
            code="evaluation_ledger.transfer_class_without_cross_environment_flag",
        )

    if record["general_promotion_allowed"]:
        _require(
            record["independent_external"],
            "general promotion requires independent external attack",
            code="evaluation_ledger.promotion_without_external_attack",
        )
        _require(
            record["cross_environment"],
            "general promotion requires cross-environment evidence",
            code="evaluation_ledger.promotion_without_cross_environment",
        )
        _require(
            not record["synthetic_only"],
            "synthetic-only claim cannot be generally promoted",
            code="evaluation_ledger.synthetic_claim_promotion",
        )
        _require(
            record["decision"] == "KEEP",
            "only a surviving KEEP claim can be generally promoted",
            code="evaluation_ledger.nonkeep_claim_promotion",
        )
        _require(
            "external_replication" in evidence_set,
            "general promotion requires explicit external_replication evidence class",
            code="evaluation_ledger.promotion_without_replication_class",
        )
        _require(
            bool(evidence_set & CROSS_ENVIRONMENT_EVIDENCE_CLASSES),
            "general promotion requires explicit historical_transfer or empirical_real_world evidence class",
            code="evaluation_ledger.promotion_without_transfer_class",
        )


def validate_ledger(ledger: Mapping[str, Any]) -> Tuple[int, Tuple[str, ...]]:
    _require(
        ledger.get("schema") == "project-intersection-evaluation-ledger/v1",
        "unexpected ledger schema",
        code="evaluation_ledger.schema_mismatch",
    )
    records = ledger.get("records")
    _require(
        isinstance(records, list),
        "records must be a list",
        code="evaluation_ledger.records_not_list",
    )
    ids: List[str] = []
    for record in records:
        _require(
            isinstance(record, dict),
            "each record must be an object",
            code="evaluation_ledger.record_not_object",
        )
        validate_record(record)
        ids.append(str(record["id"]))
    _require(
        len(ids) == len(set(ids)),
        "record ids must be unique",
        code="evaluation_ledger.record_id_duplicate",
    )
    return len(ids), tuple(ids)


def load_ledger(path: str | Path) -> Dict[str, Any]:
    with Path(path).open("r", encoding="utf-8") as fh:
        ledger = json.load(fh)
    validate_ledger(ledger)
    return ledger


def promotion_candidates(ledger: Mapping[str, Any]) -> List[Mapping[str, Any]]:
    validate_ledger(ledger)
    return [r for r in ledger["records"] if r["general_promotion_allowed"]]


def unresolved_survivors(ledger: Mapping[str, Any]) -> List[Mapping[str, Any]]:
    validate_ledger(ledger)
    return [
        r
        for r in ledger["records"]
        if r["decision"] in {"KEEP", "HOLD", "MODIFY"}
        and not r["general_promotion_allowed"]
    ]


def main() -> None:
    import argparse

    parser = argparse.ArgumentParser("path", add_help=True)
    parser.add_argument(
        "path",
        nargs="?",
        default="governance/EVALUATION_LEDGER_2026-09-13.json",
    )
    parser.add_argument("--graph", default=None)
    parser.add_argument("--evidence-gate", default=None)
    args = parser.parse_args()
    ledger = load_ledger(args.path)
    count, _ = validate_ledger(ledger)
    payload: Dict[str, Any] = {
        "valid": True,
        "records": count,
        "promotion_candidates": len(promotion_candidates(ledger)),
        "unresolved_survivors": [r["id"] for r in unresolved_survivors(ledger)],
    }
    if bool(args.graph) != bool(args.evidence_gate):
        parser.error("--graph and --evidence-gate must be supplied together")
    if args.graph and args.evidence_gate:
        _, _, graph_summary = load_evidence_graph_with_gate(args.graph, args.evidence_gate)
        payload["evidence_graph_gate"] = graph_summary
    print(json.dumps(payload, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
