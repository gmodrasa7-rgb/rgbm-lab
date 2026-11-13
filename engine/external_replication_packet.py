from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any, Dict, Mapping

try:
    from .invariant_errors import CodedInvariantError
except ImportError:  # pragma: no cover
    from invariant_errors import CodedInvariantError


PACKET_SCHEMA = "project-intersection/external-replication-packet/v0.1"
INTERNAL_LINEAGE = "PROJECT_INTERSECTION_INTERNAL"
CANDIDATE_TYPES = {
    "INDEPENDENT_SYNTHETIC_REPLICATION_SUPPORTS":
        "CONSTRUCTED_MODEL_OR_BENCHMARK_ONLY",
    "INDEPENDENT_EMPIRICAL_REPLICATION_SUPPORTS":
        "DECLARED_EMPIRICAL_POPULATION_DOMAIN_ENDPOINT_ONLY",
}
PACKET_STATUSES = {
    "TEMPLATE", "PREREGISTERED", "EXECUTED", "REVIEWED", "INVALIDATED", "ARCHIVED"
}
RESULT_STATUSES = {
    "UNEXECUTED", "REPLICATED", "FAILED_TO_REPLICATE", "NULL",
    "MIXED", "INVALID", "UNRESOLVED"
}
TOP_LEVEL_KEYS = {
    "schema", "packet_id", "packet_status", "target", "independence",
    "environment", "preregistration", "execution", "result", "review", "promotion",
}


class ExternalReplicationPacketError(CodedInvariantError):
    default_code = "external_replication_packet.validation_error"


def _require(condition: bool, message: str, *, code: str, context=None) -> None:
    if not condition:
        raise ExternalReplicationPacketError(message, code=code, context=context)


def _nonempty(value: Any) -> bool:
    return isinstance(value, str) and bool(value.strip())


def _string_list(value: Any, *, allow_empty: bool = True) -> bool:
    if not isinstance(value, list):
        return False
    if not allow_empty and not value:
        return False
    return all(_nonempty(x) for x in value) and len(value) == len(set(value))


def _sha256_digest(value: Any) -> bool:
    """Check only the canonical SHA-256 token syntax, not the referenced bytes."""
    return isinstance(value, str) and bool(re.fullmatch(r"sha256:[0-9a-f]{64}", value))


def _object(packet: Mapping[str, Any], key: str) -> Mapping[str, Any]:
    value = packet.get(key)
    _require(
        isinstance(value, dict),
        f"{key} must be an object",
        code="external_replication_packet.object_required",
        context={"field": key},
    )
    return value


def validate_packet(packet: Mapping[str, Any]) -> Dict[str, Any]:
    _require(
        isinstance(packet, dict),
        "packet must be an object",
        code="external_replication_packet.packet_not_object",
    )
    _require(
        set(packet) == TOP_LEVEL_KEYS,
        f"packet top-level keys must exactly match schema: missing={sorted(TOP_LEVEL_KEYS-set(packet))}, extra={sorted(set(packet)-TOP_LEVEL_KEYS)}",
        code="external_replication_packet.top_level_shape",
    )
    _require(
        packet.get("schema") == PACKET_SCHEMA,
        "unexpected packet schema",
        code="external_replication_packet.schema_mismatch",
    )
    _require(
        _nonempty(packet.get("packet_id")),
        "packet_id must be non-empty",
        code="external_replication_packet.packet_id_invalid",
    )
    _require(
        packet.get("packet_status") in PACKET_STATUSES,
        "invalid packet_status",
        code="external_replication_packet.packet_status_invalid",
    )

    target = _object(packet, "target")
    independence = _object(packet, "independence")
    environment = _object(packet, "environment")
    prereg = _object(packet, "preregistration")
    execution = _object(packet, "execution")
    result = _object(packet, "result")
    review = _object(packet, "review")
    promotion = _object(packet, "promotion")

    candidate_type = target.get("candidate_support_type")
    _require(
        candidate_type in CANDIDATE_TYPES,
        "unknown candidate_support_type",
        code="external_replication_packet.candidate_type_invalid",
    )
    for field in (
        "semantic_node_id", "claim_text", "claim_scope", "source_commit_sha",
        "replication_protocol_ref", "competing_hypothesis", "falsification_boundary"
    ):
        _require(
            _nonempty(target.get(field)),
            f"target.{field} must be non-empty",
            code="external_replication_packet.target_field_invalid",
            context={"field": field},
        )
    _require(
        bool(re.fullmatch(r"[0-9a-f]{40}", target["source_commit_sha"])),
        "source_commit_sha must be a 40-character lowercase git SHA",
        code="external_replication_packet.source_commit_sha_invalid",
    )

    for field in (
        "executor_or_owner", "executor_lineage_id", "project_relationship",
        "independence_justification"
    ):
        _require(
            _nonempty(independence.get(field)),
            f"independence.{field} must be non-empty",
            code="external_replication_packet.independence_field_invalid",
            context={"field": field},
        )
    for field in (
        "model_lineage_ids", "evaluator_lineage_ids", "data_lineage_ids",
        "shared_dependencies"
    ):
        _require(
            _string_list(independence.get(field), allow_empty=True),
            f"independence.{field} must be a unique string list",
            code="external_replication_packet.lineage_list_invalid",
            context={"field": field},
        )
    _require(
        isinstance(independence.get("independent_external_replication_asserted"), bool),
        "independent_external_replication_asserted must be boolean",
        code="external_replication_packet.independence_assertion_invalid",
    )

    for field in ("environment_id", "population_or_domain", "endpoint", "implementation_context"):
        _require(
            _nonempty(environment.get(field)),
            f"environment.{field} must be non-empty",
            code="external_replication_packet.environment_field_invalid",
            context={"field": field},
        )
    if "additional_environment_ids" in environment:
        _require(
            _string_list(environment["additional_environment_ids"], allow_empty=True),
            "additional_environment_ids must be a unique string list",
            code="external_replication_packet.additional_environments_invalid",
        )

    _require(
        isinstance(prereg.get("frozen_before_execution"), bool),
        "frozen_before_execution must be boolean",
        code="external_replication_packet.preregistration_flag_invalid",
    )
    if prereg["frozen_before_execution"]:
        _require(
            _nonempty(prereg.get("frozen_at")),
            "frozen preregistration requires frozen_at",
            code="external_replication_packet.frozen_at_missing",
        )
    _require(
        _nonempty(prereg.get("prediction_or_test"))
        and _string_list(prereg.get("metrics"), allow_empty=False)
        and _nonempty(prereg.get("analysis_plan"))
        and _string_list(prereg.get("allowed_deviations"), allow_empty=True),
        "invalid preregistration content",
        code="external_replication_packet.preregistration_content_invalid",
    )
    rules = prereg.get("decision_rules")
    _require(
        isinstance(rules, dict) and set(rules) == {"KEEP", "MODIFY", "HOLD", "KILL"}
        and all(_nonempty(v) for v in rules.values()),
        "decision_rules must define non-empty KEEP/MODIFY/HOLD/KILL rules",
        code="external_replication_packet.decision_rules_invalid",
    )

    _require(
        isinstance(execution.get("executed"), bool),
        "execution.executed must be boolean",
        code="external_replication_packet.executed_flag_invalid",
    )
    for field in ("artifact_refs", "artifact_hashes", "random_seed_refs", "deviations"):
        _require(
            _string_list(execution.get(field), allow_empty=True),
            f"execution.{field} must be a unique string list",
            code="external_replication_packet.execution_list_invalid",
            context={"field": field},
        )
    # v0.1 stores artifact refs and digests as parallel ordered arrays.
    # This checks syntax/cardinality only; it does not resolve or re-hash bytes.
    _require(
        len(execution["artifact_refs"]) == len(execution["artifact_hashes"]),
        "execution.artifact_refs and artifact_hashes must be positionally paired one-to-one",
        code="external_replication_packet.artifact_hash_pair_count_mismatch",
    )
    _require(
        all(_sha256_digest(value) for value in execution["artifact_hashes"]),
        "execution.artifact_hashes must contain canonical sha256:<64 lowercase hex> digests",
        code="external_replication_packet.artifact_hash_invalid",
    )
    if execution["executed"]:
        _require(
            _nonempty(execution.get("started_at")) and _nonempty(execution.get("finished_at")),
            "executed packet requires started_at and finished_at",
            code="external_replication_packet.execution_times_missing",
        )
        _require(
            bool(execution["artifact_refs"]) and bool(execution["artifact_hashes"]),
            "executed packet requires artifact refs and hashes",
            code="external_replication_packet.execution_artifacts_missing",
        )

    _require(
        result.get("status") in RESULT_STATUSES,
        "invalid result.status",
        code="external_replication_packet.result_status_invalid",
    )
    _require(
        isinstance(result.get("outcome_summary"), str)
        and _string_list(result.get("negative_or_null_findings"), allow_empty=True)
        and isinstance(result.get("uncertainty_and_limits"), str)
        and isinstance(result.get("support_scope"), str),
        "invalid result content",
        code="external_replication_packet.result_content_invalid",
    )
    expected_scope = CANDIDATE_TYPES[candidate_type]
    _require(
        result.get("support_scope_class") == expected_scope,
        f"candidate type {candidate_type} requires support_scope_class={expected_scope}",
        code="external_replication_packet.support_scope_class_mismatch",
    )
    if execution["executed"]:
        _require(
            result["status"] != "UNEXECUTED",
            "executed packet cannot have UNEXECUTED result",
            code="external_replication_packet.executed_result_mismatch",
        )
    else:
        _require(
            result["status"] == "UNEXECUTED",
            "unexecuted packet must keep result status UNEXECUTED",
            code="external_replication_packet.unexecuted_result_mismatch",
        )
    if result["status"] in {"FAILED_TO_REPLICATE", "NULL", "MIXED"}:
        _require(
            bool(result["negative_or_null_findings"]),
            "failed/null/mixed result must preserve negative_or_null_findings",
            code="external_replication_packet.negative_findings_missing",
        )

    _require(
        isinstance(review.get("reviewed"), bool)
        and _string_list(review.get("reviewer_lineage_ids"), allow_empty=True)
        and _string_list(review.get("independent_review_refs"), allow_empty=True)
        and _string_list(review.get("conflicts_and_shared_lineages"), allow_empty=True),
        "invalid review content",
        code="external_replication_packet.review_invalid",
    )

    _require(
        isinstance(promotion.get("positive_edge_eligible"), bool)
        and _string_list(promotion.get("blockers"), allow_empty=True)
        and _nonempty(promotion.get("scope_boundary")),
        "invalid promotion content",
        code="external_replication_packet.promotion_invalid",
    )
    _require(
        promotion.get("scope_class") == expected_scope,
        "promotion scope_class must match candidate support type",
        code="external_replication_packet.promotion_scope_mismatch",
    )

    eligible = promotion["positive_edge_eligible"]
    if not eligible:
        _require(
            promotion.get("eligible_edge_type") is None,
            "non-eligible packet must keep eligible_edge_type null",
            code="external_replication_packet.ineligible_edge_type_present",
        )
    else:
        _require(
            packet["packet_status"] == "REVIEWED",
            "positive eligibility requires REVIEWED packet",
            code="external_replication_packet.positive_without_reviewed_status",
        )
        _require(
            execution["executed"] and result["status"] == "REPLICATED",
            "positive eligibility requires executed REPLICATED result",
            code="external_replication_packet.positive_without_replication",
        )
        _require(
            prereg["frozen_before_execution"],
            "positive eligibility requires preregistration frozen before execution",
            code="external_replication_packet.positive_without_frozen_preregistration",
        )
        _require(
            independence["independent_external_replication_asserted"],
            "positive eligibility requires external-replication assertion plus lineage review",
            code="external_replication_packet.positive_without_independence_assertion",
        )
        executor_lineage = independence["executor_lineage_id"]
        _require(
            executor_lineage != INTERNAL_LINEAGE,
            "project-internal executor lineage cannot create external positive support",
            code="external_replication_packet.internal_lineage_positive_support",
        )
        _require(
            review["reviewed"]
            and bool(review["reviewer_lineage_ids"])
            and bool(review["independent_review_refs"]),
            "positive eligibility requires review lineage and review refs",
            code="external_replication_packet.positive_without_independent_review",
        )
        _require(
            INTERNAL_LINEAGE not in review["reviewer_lineage_ids"]
            and executor_lineage not in review["reviewer_lineage_ids"],
            "reviewer lineage must be distinct from project-internal and executor lineages",
            code="external_replication_packet.reviewer_lineage_not_independent",
        )

        support_lineages = set(independence["model_lineage_ids"])
        support_lineages.update(independence["evaluator_lineage_ids"])
        support_lineages.update(independence["data_lineage_ids"])
        _require(
            INTERNAL_LINEAGE not in support_lineages,
            "project-internal model/evaluator/data lineage cannot create independent external positive support",
            code="external_replication_packet.internal_support_lineage",
        )

        reviewer_lineages = set(review["reviewer_lineage_ids"])
        reviewer_support_overlap = sorted(reviewer_lineages & support_lineages)
        _require(
            not reviewer_support_overlap,
            f"reviewer lineage overlaps disclosed model/evaluator/data lineage: {reviewer_support_overlap}",
            code="external_replication_packet.reviewer_support_lineage_overlap",
            context={"overlap": reviewer_support_overlap},
        )
        _require(
            not review["conflicts_and_shared_lineages"],
            "positive eligibility is blocked by declared lineage conflicts/shared lineages until resolved",
            code="external_replication_packet.unresolved_lineage_conflict",
            context={"declared": review["conflicts_and_shared_lineages"]},
        )

        dependency_aliases = (
            {INTERNAL_LINEAGE, executor_lineage}
            | reviewer_lineages
            | support_lineages
        )
        aliased_shared_dependencies = sorted(
            set(independence["shared_dependencies"]) & dependency_aliases
        )
        _require(
            not aliased_shared_dependencies,
            f"shared dependency directly aliases a disclosed lineage: {aliased_shared_dependencies}",
            code="external_replication_packet.shared_dependency_lineage_alias",
            context={"overlap": aliased_shared_dependencies},
        )

        # Fail closed on disclosed shared dependencies unless independently reviewed.
        # Protocol-only sharing is permissible, but it must be explicitly classified.
        assessments = review.get("shared_dependency_assessments", {})
        _require(
            isinstance(assessments, dict)
            and all(
                _nonempty(k) and v in {"PROTOCOL_ONLY", "RESOLVED_NON_CORRELATING"}
                for k, v in assessments.items()
            ),
            "shared dependency assessments must classify each dependency",
            code="external_replication_packet.shared_dependency_assessment_invalid",
        )
        unresolved_shared = sorted(
            dep for dep in independence["shared_dependencies"]
            if dep not in assessments
        )
        _require(
            not unresolved_shared,
            f"shared dependencies require independent assessment: {unresolved_shared}",
            code="external_replication_packet.shared_dependency_unassessed",
            context={"unresolved": unresolved_shared},
        )
        _require(
            set(assessments) <= set(independence["shared_dependencies"]),
            "shared dependency assessments contain undeclared dependencies",
            code="external_replication_packet.shared_dependency_assessment_orphan",
        )

        _require(
            promotion.get("eligible_edge_type") == candidate_type,
            "eligible_edge_type must equal candidate_support_type",
            code="external_replication_packet.positive_edge_type_mismatch",
        )
        _require(
            not promotion["blockers"],
            "positive eligibility cannot coexist with blockers",
            code="external_replication_packet.positive_with_blockers",
        )
        undeclared_deviations = sorted(
            set(execution["deviations"]) - set(prereg["allowed_deviations"])
        )
        _require(
            not undeclared_deviations,
            f"positive eligibility blocked by undeclared deviations: {undeclared_deviations}",
            code="external_replication_packet.undeclared_deviation",
        )
        if candidate_type == "INDEPENDENT_EMPIRICAL_REPLICATION_SUPPORTS":
            _require(
                bool(independence["data_lineage_ids"]),
                "empirical positive support requires explicit data_lineage_ids",
                code="external_replication_packet.empirical_data_lineage_missing",
            )

    return {
        "valid": True,
        "packet_id": packet["packet_id"],
        "packet_status": packet["packet_status"],
        "candidate_support_type": candidate_type,
        "support_scope_class": expected_scope,
        "positive_edge_structurally_eligible": eligible,
        "note": (
            "Structural eligibility is not proof of real external independence, "
            "truth, or general validity."
        ),
    }


def load_packet(path: str | Path) -> Dict[str, Any]:
    with Path(path).open("r", encoding="utf-8") as fh:
        packet = json.load(fh)
    validate_packet(packet)
    return packet


def main() -> None:
    import argparse

    parser = argparse.ArgumentParser()
    parser.add_argument("path")
    args = parser.parse_args()
    packet = load_packet(args.path)
    print(json.dumps(validate_packet(packet), indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
