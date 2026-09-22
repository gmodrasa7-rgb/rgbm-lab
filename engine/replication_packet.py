from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict, Mapping

try:
    from .invariant_errors import CodedInvariantError
except ImportError:  # pragma: no cover
    from invariant_errors import CodedInvariantError


PACKET_SCHEMA = "project-intersection-replication-packet/v1"
PACKET_MODES = {
    "EXTERNAL_REPRODUCTION",
    "INDEPENDENT_SYNTHETIC_REPLICATION",
    "INDEPENDENT_EMPIRICAL_REPLICATION",
}
RESULT_BLINDING_MODES = {
    "BLIND_TO_ORIGINAL_OUTCOME",
    "OUTCOME_VISIBLE_FOR_EXACT_REPRODUCTION",
    "NOT_APPLICABLE",
}
RUN_STATUSES = {"NOT_RUN", "COMPLETED", "FAILED_TO_RUN"}
RESULT_CLASSES = {
    "NOT_RUN",
    "REPRODUCED",
    "SUPPORTED_WITHIN_SCOPE",
    "NULL",
    "NEGATIVE",
    "CONTRADICTORY",
    "MIXED",
    "INCONCLUSIVE",
    "EXECUTION_FAILURE",
}
VERIFICATION_STATUSES = {
    "SELF_DECLARED_UNVERIFIED",
    "EXTERNAL_ATTESTATION_ATTACHED",
    "INDEPENDENCE_AUDIT_ATTACHED",
}
PACKET_PHASES = {"PRE_REGISTERED", "RESULT_RECORDED"}
PRECOMMITMENT_RECORD_STATUSES = {"PROSPECTIVE_PINNED", "LEGACY_RECONSTRUCTED"}
TRI_STATE = {"YES", "NO", "PARTIAL", "UNRESOLVED"}

REQUIRED_TOP_LEVEL = {
    "schema",
    "packet_id",
    "packet_mode",
    "packet_phase",
    "claim",
    "precommitment",
    "artifact_boundary",
    "execution",
    "independence",
    "result_record",
    "provenance",
}


class ReplicationPacketError(CodedInvariantError):
    default_code = "replication_packet.validation_error"


def _require(condition: bool, message: str, *, code: str, context=None) -> None:
    if not condition:
        raise ReplicationPacketError(message, code=code, context=context)


def _text(value: Any) -> bool:
    return isinstance(value, str) and bool(value.strip())


def _text_list(value: Any, *, allow_empty: bool = False) -> bool:
    if not isinstance(value, list):
        return False
    if not value:
        return allow_empty
    return all(_text(x) for x in value) and len(value) == len(set(value))


def _mapping(value: Any) -> bool:
    return isinstance(value, dict)


def _require_fields(obj: Mapping[str, Any], fields, *, section: str) -> None:
    missing = sorted(field for field in fields if field not in obj)
    _require(
        not missing,
        f"{section} missing required fields: {missing}",
        code="replication_packet.required_fields_missing",
        context={"section": section, "missing": missing},
    )


def validate_replication_packet(packet: Mapping[str, Any]) -> Dict[str, Any]:
    """Validate packet structure without certifying scientific or real-world independence."""

    _require(
        isinstance(packet, dict),
        "packet must be an object",
        code="replication_packet.not_object",
    )
    _require_fields(packet, REQUIRED_TOP_LEVEL, section="packet")
    _require(
        packet.get("schema") == PACKET_SCHEMA,
        "unexpected packet schema",
        code="replication_packet.schema_mismatch",
    )
    _require(
        _text(packet.get("packet_id")),
        "packet_id must be non-empty",
        code="replication_packet.packet_id_invalid",
    )

    mode = packet.get("packet_mode")
    _require(
        mode in PACKET_MODES,
        f"unknown packet_mode: {mode!r}",
        code="replication_packet.mode_invalid",
    )
    phase = packet.get("packet_phase")
    _require(
        phase in PACKET_PHASES,
        f"unknown packet_phase: {phase!r}",
        code="replication_packet.phase_invalid",
    )

    claim = packet["claim"]
    _require(_mapping(claim), "claim must be an object", code="replication_packet.claim_invalid")
    _require_fields(
        claim,
        {
            "claim_id",
            "claim_version",
            "claim_text",
            "support_scope",
            "population_or_domain",
            "falsification_boundary",
            "replication_protocol_ref",
        },
        section="claim",
    )
    for field in (
        "claim_id",
        "claim_version",
        "claim_text",
        "support_scope",
        "population_or_domain",
        "falsification_boundary",
        "replication_protocol_ref",
    ):
        _require(
            _text(claim[field]),
            f"claim.{field} must be non-empty",
            code="replication_packet.claim_field_invalid",
            context={"field": field},
        )

    pre = packet["precommitment"]
    _require(_mapping(pre), "precommitment must be an object", code="replication_packet.precommitment_invalid")
    _require_fields(
        pre,
        {
            "frozen_before_result_interpretation",
            "endpoint",
            "analysis_rule",
            "result_blinding_mode",
            "post_result_change_policy",
            "record_status",
            "integrity_ref",
        },
        section="precommitment",
    )
    _require(
        pre["frozen_before_result_interpretation"] is True,
        "claim/endpoint/analysis must be frozen before result interpretation",
        code="replication_packet.precommitment_not_frozen",
    )
    _require(
        pre["result_blinding_mode"] in RESULT_BLINDING_MODES,
        "invalid result_blinding_mode",
        code="replication_packet.blinding_mode_invalid",
    )
    _require(
        pre["record_status"] in PRECOMMITMENT_RECORD_STATUSES,
        "invalid precommitment record_status",
        code="replication_packet.precommitment_record_status_invalid",
    )
    _require(
        _text(pre["integrity_ref"]),
        "precommitment.integrity_ref must be non-empty",
        code="replication_packet.precommitment_integrity_missing",
    )
    if pre["record_status"] == "PROSPECTIVE_PINNED":
        _require(
            pre["integrity_ref"] != "UNAVAILABLE_LEGACY",
            "prospective precommitment requires an immutable integrity reference",
            code="replication_packet.prospective_precommitment_unpinned",
        )
    for field in ("endpoint", "analysis_rule", "post_result_change_policy"):
        _require(
            _text(pre[field]),
            f"precommitment.{field} must be non-empty",
            code="replication_packet.precommitment_field_invalid",
            context={"field": field},
        )

    boundary = packet["artifact_boundary"]
    _require(_mapping(boundary), "artifact_boundary must be an object", code="replication_packet.artifact_boundary_invalid")
    _require_fields(
        boundary,
        {"source_commit_or_snapshot", "input_artifacts", "implementation_origin"},
        section="artifact_boundary",
    )
    _require(
        _text(boundary["source_commit_or_snapshot"]),
        "artifact source snapshot must be pinned",
        code="replication_packet.source_snapshot_missing",
    )
    _require(
        isinstance(boundary["input_artifacts"], list) and bool(boundary["input_artifacts"]),
        "input_artifacts must be a non-empty list",
        code="replication_packet.input_artifacts_missing",
    )
    for artifact in boundary["input_artifacts"]:
        _require(
            isinstance(artifact, dict)
            and _text(artifact.get("ref"))
            and _text(artifact.get("integrity")),
            "each input artifact requires ref and integrity",
            code="replication_packet.artifact_integrity_missing",
        )
    _require(
        _text(boundary["implementation_origin"]),
        "implementation_origin must be explicit",
        code="replication_packet.implementation_origin_missing",
    )

    execution = packet["execution"]
    _require(_mapping(execution), "execution must be an object", code="replication_packet.execution_invalid")
    _require_fields(
        execution,
        {"environment_id", "runtime", "dependency_lock_ref", "commands", "randomness_policy"},
        section="execution",
    )
    for field in ("environment_id", "runtime", "dependency_lock_ref", "randomness_policy"):
        _require(
            _text(execution[field]),
            f"execution.{field} must be non-empty",
            code="replication_packet.execution_field_invalid",
            context={"field": field},
        )
    _require(
        _text_list(execution["commands"]),
        "execution.commands must be a unique non-empty string list",
        code="replication_packet.commands_invalid",
    )

    independence = packet["independence"]
    _require(_mapping(independence), "independence must be an object", code="replication_packet.independence_invalid")
    _require_fields(
        independence,
        {
            "executor_or_owner",
            "source_lineage_group",
            "project_origin_relation",
            "implementation_independence",
            "data_independence",
            "evaluator_independence",
            "shared_lineage_disclosures",
            "verification_status",
            "independent_external_replication",
        },
        section="independence",
    )
    for field in ("executor_or_owner", "source_lineage_group", "project_origin_relation"):
        _require(
            _text(independence[field]),
            f"independence.{field} must be non-empty",
            code="replication_packet.independence_field_invalid",
            context={"field": field},
        )
    for field in ("implementation_independence", "data_independence", "evaluator_independence"):
        _require(
            independence[field] in TRI_STATE,
            f"invalid tri-state independence field: {field}",
            code="replication_packet.independence_state_invalid",
            context={"field": field},
        )
    _require(
        _text_list(independence["shared_lineage_disclosures"], allow_empty=True),
        "shared_lineage_disclosures must be a unique string list",
        code="replication_packet.shared_lineage_invalid",
    )
    _require(
        independence["verification_status"] in VERIFICATION_STATUSES,
        "invalid independence verification_status",
        code="replication_packet.verification_status_invalid",
    )
    _require(
        isinstance(independence["independent_external_replication"], bool),
        "independent_external_replication must be boolean",
        code="replication_packet.external_flag_invalid",
    )

    result = packet["result_record"]
    _require(_mapping(result), "result_record must be an object", code="replication_packet.result_record_invalid")
    _require_fields(
        result,
        {
            "run_status",
            "result_class",
            "output_artifacts",
            "deviations",
            "negative_null_preserved",
            "precommitment_integrity_ref",
        },
        section="result_record",
    )
    _require(
        result["run_status"] in RUN_STATUSES,
        "invalid run_status",
        code="replication_packet.run_status_invalid",
    )
    _require(
        result["result_class"] in RESULT_CLASSES,
        "invalid result_class",
        code="replication_packet.result_class_invalid",
    )
    _require(
        _text_list(result["deviations"], allow_empty=True),
        "deviations must be a unique string list",
        code="replication_packet.deviations_invalid",
    )
    _require(
        isinstance(result["output_artifacts"], list),
        "output_artifacts must be a list",
        code="replication_packet.output_artifacts_invalid",
    )
    for artifact in result["output_artifacts"]:
        _require(
            isinstance(artifact, dict)
            and _text(artifact.get("ref"))
            and _text(artifact.get("integrity")),
            "each output artifact requires ref and integrity",
            code="replication_packet.output_integrity_missing",
        )
    _require(
        result["negative_null_preserved"] is True,
        "negative/null outcomes must be preserved",
        code="replication_packet.negative_null_not_preserved",
    )
    _require(
        _text(result["precommitment_integrity_ref"]),
        "result_record.precommitment_integrity_ref must be non-empty",
        code="replication_packet.result_precommitment_integrity_missing",
    )
    if pre["record_status"] == "PROSPECTIVE_PINNED":
        _require(
            result["precommitment_integrity_ref"] == pre["integrity_ref"],
            "result record must preserve the exact prospective precommitment integrity reference",
            code="replication_packet.precommitment_integrity_mismatch",
        )
    if phase == "PRE_REGISTERED":
        _require(
            result["run_status"] == "NOT_RUN",
            "PRE_REGISTERED packet must remain NOT_RUN",
            code="replication_packet.preregistered_has_result",
        )
    if phase == "RESULT_RECORDED":
        _require(
            result["run_status"] != "NOT_RUN",
            "RESULT_RECORDED packet requires a recorded run outcome",
            code="replication_packet.result_phase_without_result",
        )

    if result["run_status"] == "NOT_RUN":
        _require(
            result["result_class"] == "NOT_RUN",
            "NOT_RUN status requires NOT_RUN result_class",
            code="replication_packet.not_run_result_mismatch",
        )
    if result["run_status"] == "FAILED_TO_RUN":
        _require(
            result["result_class"] == "EXECUTION_FAILURE",
            "FAILED_TO_RUN requires EXECUTION_FAILURE result_class",
            code="replication_packet.execution_failure_mismatch",
        )
    if result["run_status"] == "COMPLETED":
        _require(
            result["result_class"] not in {"NOT_RUN", "EXECUTION_FAILURE"},
            "completed run requires a completed scientific result class",
            code="replication_packet.completed_result_mismatch",
        )
        _require(
            bool(result["output_artifacts"]),
            "completed run requires integrity-pinned output artifacts",
            code="replication_packet.completed_outputs_missing",
        )

    provenance = packet["provenance"]
    _require(_mapping(provenance), "provenance must be an object", code="replication_packet.provenance_invalid")
    _require_fields(
        provenance,
        {"created_at", "packet_author_or_coordinator", "source_refs", "integrity_refs"},
        section="provenance",
    )
    for field in ("created_at", "packet_author_or_coordinator"):
        _require(
            _text(provenance[field]),
            f"provenance.{field} must be non-empty",
            code="replication_packet.provenance_field_invalid",
            context={"field": field},
        )
    _require(
        _text_list(provenance["source_refs"]),
        "provenance.source_refs must be non-empty and unique",
        code="replication_packet.source_refs_invalid",
    )
    _require(
        _text_list(provenance["integrity_refs"]),
        "provenance.integrity_refs must be non-empty and unique",
        code="replication_packet.integrity_refs_invalid",
    )

    if mode == "EXTERNAL_REPRODUCTION":
        _require(
            independence["independent_external_replication"] is False,
            "external reproduction cannot claim independent external replication",
            code="replication_packet.reproduction_claims_independence",
        )
    else:
        _require(
            independence["source_lineage_group"] != "PROJECT_INTERSECTION_INTERNAL",
            "independent replication lineage must differ from project internal lineage",
            code="replication_packet.project_internal_lineage_relabel",
        )
        _require(
            independence["implementation_independence"] == "YES",
            "independent replication requires implementation_independence=YES",
            code="replication_packet.implementation_not_independent",
        )

    structurally_positive_candidate = (
        mode in {
            "INDEPENDENT_SYNTHETIC_REPLICATION",
            "INDEPENDENT_EMPIRICAL_REPLICATION",
        }
        and phase == "RESULT_RECORDED"
        and result["run_status"] == "COMPLETED"
        and result["result_class"] == "SUPPORTED_WITHIN_SCOPE"
        and pre["record_status"] == "PROSPECTIVE_PINNED"
        and result["precommitment_integrity_ref"] == pre["integrity_ref"]
        and independence["independent_external_replication"] is True
        and independence["implementation_independence"] == "YES"
        and independence["source_lineage_group"] != "PROJECT_INTERSECTION_INTERNAL"
        and independence["verification_status"] != "SELF_DECLARED_UNVERIFIED"
    )

    return {
        "valid": True,
        "packet_id": packet["packet_id"],
        "packet_mode": mode,
        "packet_phase": phase,
        "precommitment_record_status": pre["record_status"],
        "run_status": result["run_status"],
        "result_class": result["result_class"],
        "structurally_positive_candidate": structurally_positive_candidate,
        "positive_support_activated": False,
        "independence_verified": False,
        "independence_status": independence["verification_status"],
        "support_scope": claim["support_scope"],
        "interpretation": (
            "STRUCTURALLY_ELIGIBLE_FOR_SEPARATE_S06_S07_REVIEW"
            if structurally_positive_candidate
            else "NO_POSITIVE_SUPPORT_ELIGIBILITY_FROM_PACKET_STRUCTURE_ALONE"
        ),
    }


def load_replication_packet(path: str | Path) -> Dict[str, Any]:
    with Path(path).open("r", encoding="utf-8") as fh:
        packet = json.load(fh)
    validate_replication_packet(packet)
    return packet
