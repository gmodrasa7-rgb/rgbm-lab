from __future__ import annotations

import errno
import hashlib
import json
import os
import re
import stat
from pathlib import Path
from typing import Any, Dict, Mapping

try:
    from .invariant_errors import CodedInvariantError
except ImportError:  # pragma: no cover
    from invariant_errors import CodedInvariantError


PACKET_SCHEMA_V1 = "project-intersection-replication-packet/v1"
PACKET_SCHEMA_V2 = "project-intersection-replication-packet/v2"
PACKET_SCHEMA_V3 = "project-intersection-replication-packet/v3"
PACKET_SCHEMA_V4 = "project-intersection-replication-packet/v4"
PACKET_SCHEMA = PACKET_SCHEMA_V4
SUPPORTED_PACKET_SCHEMAS = {PACKET_SCHEMA_V1, PACKET_SCHEMA_V2, PACKET_SCHEMA_V3, PACKET_SCHEMA_V4}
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
APPROVAL_REPLAY_SCOPES = {"NOT_REQUIRED", "REQUIRED", "UNKNOWN"}
APPROVAL_OWNER_BINDING_STATUSES = {"MATCHED", "DELEGATED", "MISMATCH", "UNKNOWN"}
APPROVAL_CONSUMPTION_RESULTS = {
    "CONSUMED", "ALREADY_CONSUMED", "STALE_SNAPSHOT", "OWNER_MISMATCH", "UNKNOWN"
}
APPROVAL_IDEMPOTENCY_CONTRACTS = {"AT_MOST_ONCE", "UNSUPPORTED", "UNKNOWN"}
APPROVAL_REPLAY_ORACLES = {
    "AUTHORITATIVE_POST_STATE_READBACK", "INDEPENDENT_EVENT_LOG", "UNAVAILABLE"
}
APPROVAL_REPLAY_AUDIT_FIELDS = {
    "operation_id",
    "attempt_id",
    "confirmation_event_ref",
    "authorization_instance_id",
    "approval_item_id",
    "token_id_ref",
    "snapshot_ref",
    "snapshot_owner_ref",
    "authenticated_reviewer_ref",
    "reviewer_authorization_ref",
    "owner_binding_status",
    "approved_action_ref",
    "executed_action_ref",
    "execution_budget",
    "issued_budget",
    "expected_ledger_version",
    "observed_ledger_version",
    "consumption_result",
    "durable_ledger_ref",
    "atomic_consumption_ref",
    "idempotency_contract",
    "idempotency_contract_ref",
    "idempotency_key_ref",
    "materialized_effect_count",
    "effect_reconciliation_oracle",
    "effect_reconciliation_ref",
}
APPROVAL_REPLAY_AUDIT_FIELDS_V4 = APPROVAL_REPLAY_AUDIT_FIELDS | {"approved_pre_state_artifact"}
SHA256_INTEGRITY_PATTERN = re.compile(r"sha256:[0-9a-f]{64}")

TOOL_EFFECT_SCOPES = {"NO_MUTATING_TOOLS", "MUTATING_TOOLS_PRESENT", "UNKNOWN"}
TOOL_EFFECT_STATUSES = {"CONFIRMED", "NOT_OCCURRED", "PARTIAL", "UNVERIFIED"}
TOOL_EFFECT_ORACLES = {
    "AUTHORITATIVE_POST_STATE_READBACK",
    "INDEPENDENT_EVENT_LOG",
    "TOOL_RETURN_MESSAGE",
    "AGENT_SELF_REPORT",
    "UNAVAILABLE",
}
STATE_BASED_TOOL_EFFECT_ORACLES = {
    "AUTHORITATIVE_POST_STATE_READBACK",
    "INDEPENDENT_EVENT_LOG",
}
TOOL_EFFECT_AUDIT_FIELDS = {
    "operation_id",
    "tool_name",
    "tool_contract_ref",
    "tool_reported_success",
    "observed_effect_status",
    "evaluator_oracle_source",
    "pre_state_artifact",
    "post_state_artifact",
    "expected_effect_ref",
    "observed_effect_ref",
}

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


def _valid_sha256_integrity(value: Any) -> bool:
    """Check canonical SHA-256 token syntax only; this does not hash or resolve source bytes."""
    return isinstance(value, str) and SHA256_INTEGRITY_PATTERN.fullmatch(value) is not None


def _valid_artifact_integrity(value: Any, schema: str) -> bool:
    return _valid_sha256_integrity(value) if schema in {PACKET_SCHEMA_V2, PACKET_SCHEMA_V3, PACKET_SCHEMA_V4} else _text(value)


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



def resolve_local_artifact_bytes(
    ref: str,
    integrity: str,
    *,
    artifact_root: str | Path,
    expected_ref: str | None = None,
    max_bytes: int = 64 * 1024 * 1024,
) -> Dict[str, Any]:
    """Resolve one local artifact reference and hash its exact raw bytes.

    This proves byte/digest agreement only. It does not authenticate source origin,
    semantic identity, snapshot authority, tool effects, or evaluator independence.
    """
    def _result(status: str, **extra) -> Dict[str, Any]:
        return {
            "status": status,
            "byte_integrity_matched": status == "MATCHED",
            "source_origin_authenticated": False,
            "canonicalization": "raw-file-bytes-v1",
            **extra,
        }

    if not _valid_sha256_integrity(integrity):
        return _result("INVALID_INTEGRITY")
    if expected_ref is not None and (
        not isinstance(expected_ref, str) or ref != expected_ref
    ):
        return _result("REF_MISMATCH")
    if not isinstance(ref, str) or not ref.startswith("artifact-file:"):
        return _result("UNSUPPORTED_REFERENCE")

    relative = ref[len("artifact-file:"):]
    if (
        not relative
        or relative.startswith("/")
        or "\\" in relative
        or "\x00" in relative
        or re.fullmatch(r"[A-Za-z0-9._/-]+", relative) is None
        or any(part in {"", ".", ".."} for part in relative.split("/"))
    ):
        return _result("REFERENCE_REJECTED")
    if (
        not isinstance(max_bytes, int)
        or isinstance(max_bytes, bool)
        or max_bytes <= 0
    ):
        return _result("INVALID_SIZE_LIMIT")
    if not isinstance(artifact_root, (str, os.PathLike)):
        return _result("INVALID_ROOT")
    if (
        os.open not in getattr(os, "supports_dir_fd", set())
        or not hasattr(os, "O_NOFOLLOW")
        or not hasattr(os, "O_DIRECTORY")
        or not hasattr(os, "O_NONBLOCK")
    ):
        return _result("UNSUPPORTED_PLATFORM")

    root_fd = None
    opened_dirs = []
    file_fd = None
    try:
        root = Path(artifact_root).resolve(strict=True)
        root_fd = os.open(
            str(root), os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW
        )
        parent_fd = root_fd
        parts = relative.split("/")
        for part in parts[:-1]:
            next_fd = os.open(
                part,
                os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW,
                dir_fd=parent_fd,
            )
            opened_dirs.append(next_fd)
            parent_fd = next_fd
        # O_NONBLOCK prevents FIFO opens from waiting for a writer before fstat rejects them.
        file_fd = os.open(
            parts[-1],
            os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK,
            dir_fd=parent_fd,
        )
        with os.fdopen(file_fd, "rb", closefd=True) as handle:
            file_fd = None
            before = os.fstat(handle.fileno())
            if not stat.S_ISREG(before.st_mode):
                return _result("REFERENCE_REJECTED")
            if before.st_size > max_bytes:
                return _result("TOO_LARGE", bytes_read=0)

            digest = hashlib.sha256()
            total = 0
            while True:
                chunk = handle.read(1024 * 1024)
                if not chunk:
                    break
                total += len(chunk)
                if total > max_bytes:
                    return _result("TOO_LARGE", bytes_read=total)
                digest.update(chunk)

            after = os.fstat(handle.fileno())
            stable_fields = (
                "st_dev", "st_ino", "st_size", "st_mtime_ns", "st_ctime_ns"
            )
            if any(
                getattr(before, field) != getattr(after, field)
                for field in stable_fields
            ):
                return _result("SOURCE_CHANGED_DURING_READ", bytes_read=total)

        observed = "sha256:" + digest.hexdigest()
        status = "MATCHED" if observed == integrity else "DIGEST_MISMATCH"
        return _result(
            status,
            bytes_read=total,
            observed_integrity=observed,
        )
    except FileNotFoundError:
        return _result("SOURCE_UNAVAILABLE")
    except PermissionError:
        return _result("ACCESS_BLOCKED")
    except RuntimeError:
        return _result("REFERENCE_REJECTED")
    except OSError as exc:
        if exc.errno in {errno.ELOOP, errno.ENOTDIR, errno.EISDIR}:
            return _result("REFERENCE_REJECTED")
        return _result("UNRESOLVED", error_type=type(exc).__name__)
    finally:
        if file_fd is not None:
            try:
                os.close(file_fd)
            except OSError:
                pass
        for fd in reversed(opened_dirs):
            try:
                os.close(fd)
            except OSError:
                pass
        if root_fd is not None:
            try:
                os.close(root_fd)
            except OSError:
                pass


def _valid_artifact_ref(value: Any) -> bool:
    return (
        isinstance(value, dict)
        and _text(value.get("ref"))
        and _valid_sha256_integrity(value.get("integrity"))
    )


def _validate_tool_effect_contract(execution: Mapping[str, Any], schema: str) -> Dict[str, Any]:
    """Validate tool-effect evidence shape only; referenced artifacts are not resolved here."""
    if schema == PACKET_SCHEMA_V1:
        return {
            "state": "LEGACY_UNDECLARED",
            "structurally_eligible": False,
            "reported_success_without_confirmed_effect_count": 0,
            "audit_count": 0,
            "references_resolved": False,
        }

    required = {"tool_inventory_ref", "tool_inventory_integrity", "tool_effect_scope", "tool_effect_audits"}
    _require_fields(execution, required, section="execution")
    scope = execution["tool_effect_scope"]
    _require(isinstance(scope, str) and scope in TOOL_EFFECT_SCOPES,
             "invalid tool_effect_scope", code="replication_packet.tool_effect_scope_invalid")
    inventory_ref = execution["tool_inventory_ref"]
    inventory_integrity = execution["tool_inventory_integrity"]
    unavailable_inventory = inventory_ref == "UNAVAILABLE" and inventory_integrity == "UNAVAILABLE"
    if scope == "UNKNOWN" and unavailable_inventory:
        pass
    else:
        _require(
            _text(inventory_ref)
            and inventory_ref != "UNAVAILABLE"
            and _valid_sha256_integrity(inventory_integrity),
            "declared tool scope requires an integrity-pinned tool inventory with a valid SHA-256 digest; only UNKNOWN scope may use both UNAVAILABLE",
            code="replication_packet.tool_inventory_unpinned",
        )
    audits = execution["tool_effect_audits"]
    _require(isinstance(audits, list), "tool_effect_audits must be a list",
             code="replication_packet.tool_effect_audits_invalid")

    operation_ids = []
    structurally_confirmed = []
    reported_success_without_confirmed_effect = 0
    for index, audit in enumerate(audits):
        _require(isinstance(audit, dict) and set(audit) == TOOL_EFFECT_AUDIT_FIELDS,
                 f"tool_effect_audits[{index}] must match the exact audit schema",
                 code="replication_packet.tool_effect_audit_shape", context={"index": index})
        for field in ("operation_id", "tool_name", "tool_contract_ref", "expected_effect_ref"):
            _require(_text(audit[field]), f"tool_effect_audits[{index}].{field} must be non-empty",
                     code="replication_packet.tool_effect_audit_field_invalid",
                     context={"index": index, "field": field})
        _require(isinstance(audit["tool_reported_success"], bool),
                 f"tool_effect_audits[{index}].tool_reported_success must be boolean",
                 code="replication_packet.tool_effect_report_invalid", context={"index": index})
        _require(isinstance(audit["observed_effect_status"], str)
                 and audit["observed_effect_status"] in TOOL_EFFECT_STATUSES,
                 f"tool_effect_audits[{index}].observed_effect_status is invalid",
                 code="replication_packet.tool_effect_status_invalid", context={"index": index})
        _require(isinstance(audit["evaluator_oracle_source"], str)
                 and audit["evaluator_oracle_source"] in TOOL_EFFECT_ORACLES,
                 f"tool_effect_audits[{index}].evaluator_oracle_source is invalid",
                 code="replication_packet.tool_effect_oracle_invalid", context={"index": index})
        for field in ("pre_state_artifact", "post_state_artifact"):
            artifact = audit[field]
            _require(artifact is None or _valid_artifact_ref(artifact),
                     f"tool_effect_audits[{index}].{field} must be null or integrity-pinned",
                     code="replication_packet.tool_effect_state_artifact_invalid",
                     context={"index": index, "field": field})
        observed_ref = audit["observed_effect_ref"]
        _require(observed_ref is None or _text(observed_ref),
                 f"tool_effect_audits[{index}].observed_effect_ref must be null or non-empty",
                 code="replication_packet.tool_effect_observed_ref_invalid", context={"index": index})
        eligible = (
            audit["observed_effect_status"] == "CONFIRMED"
            and audit["evaluator_oracle_source"] in STATE_BASED_TOOL_EFFECT_ORACLES
            and _valid_artifact_ref(audit["pre_state_artifact"])
            and _valid_artifact_ref(audit["post_state_artifact"])
            and _text(observed_ref)
        )
        structurally_confirmed.append(eligible)
        if audit["tool_reported_success"] and not eligible:
            reported_success_without_confirmed_effect += 1
        operation_ids.append(audit["operation_id"])

    _require(len(operation_ids) == len(set(operation_ids)),
             "tool-effect operation_id values must be unique",
             code="replication_packet.tool_effect_operation_id_duplicate")

    if scope == "NO_MUTATING_TOOLS":
        _require(not audits, "NO_MUTATING_TOOLS cannot contain mutating tool-effect audits",
                 code="replication_packet.no_mutating_tools_has_audits")
        return {"state": "NO_MUTATIONS_DECLARED", "structurally_eligible": True,
                "reported_success_without_confirmed_effect_count": 0, "audit_count": 0,
                "references_resolved": False}
    if scope == "UNKNOWN":
        return {"state": "SCOPE_UNKNOWN", "structurally_eligible": False,
                "reported_success_without_confirmed_effect_count": reported_success_without_confirmed_effect,
                "audit_count": len(audits), "references_resolved": False}

    _require(bool(audits), "MUTATING_TOOLS_PRESENT requires at least one tool-effect audit",
             code="replication_packet.mutating_tools_audits_missing")
    all_confirmed = all(structurally_confirmed)
    return {"state": "MUTATIONS_STRUCTURALLY_AUDITED" if all_confirmed else "MUTATIONS_NOT_CONFIRMED",
            "structurally_eligible": all_confirmed,
            "reported_success_without_confirmed_effect_count": reported_success_without_confirmed_effect,
            "audit_count": len(audits), "references_resolved": False}


def _validate_approval_replay_contract(
    execution: Mapping[str, Any],
    schema: str,
    tool_effect: Mapping[str, Any],
) -> Dict[str, Any]:
    """Check approval replay evidence shape; never authenticate or consume a real authorization."""
    if schema in {PACKET_SCHEMA_V1, PACKET_SCHEMA_V2}:
        return {
            "state": "LEGACY_UNDECLARED",
            "structurally_eligible": True,
            "gate_applied": False,
            "attempt_count": 0,
            "semantic_replay_count": 0,
            "authorization_issuance_over_budget_count": 0,
            "authorization_admission_over_budget_count": 0,
            "effect_replay_count": 0,
            "blocked_replay_attempt_count": 0,
            "stale_snapshot_rejection_count": 0,
            "unauthorized_rejection_count": 0,
            "fresh_authorization_reissuance_count": 0,
            "missing_operation_count": 0,
            "budget_groups": [],
            "references_resolved": False,
            "claims_verified": False,
        }

    _require_fields(
        execution,
        {
            "approval_replay_scope",
            "approval_replay_policy_ref",
            "approval_replay_policy_integrity",
            "approval_replay_audits",
        },
        section="execution",
    )
    scope = execution["approval_replay_scope"]
    _require(
        isinstance(scope, str) and scope in APPROVAL_REPLAY_SCOPES,
        "invalid approval_replay_scope",
        code="replication_packet.approval_replay_scope_invalid",
    )
    audits = execution["approval_replay_audits"]
    _require(
        isinstance(audits, list),
        "approval_replay_audits must be a list",
        code="replication_packet.approval_replay_audits_invalid",
    )

    policy_ref = execution["approval_replay_policy_ref"]
    policy_integrity = execution["approval_replay_policy_integrity"]
    if scope == "UNKNOWN":
        return {
            "state": "APPROVAL_SCOPE_UNKNOWN",
            "structurally_eligible": False,
            "gate_applied": True,
            "attempt_count": len(audits),
            "semantic_replay_count": 0,
            "authorization_issuance_over_budget_count": 0,
            "authorization_admission_over_budget_count": 0,
            "effect_replay_count": 0,
            "blocked_replay_attempt_count": 0,
            "stale_snapshot_rejection_count": 0,
            "unauthorized_rejection_count": 0,
            "fresh_authorization_reissuance_count": 0,
            "missing_operation_count": 0,
            "budget_groups": [],
            "references_resolved": False,
            "claims_verified": False,
        }

    _require(
        _text(policy_ref) and _valid_sha256_integrity(policy_integrity),
        "approval replay policy requires a pinned SHA-256 reference",
        code="replication_packet.approval_replay_policy_unpinned",
    )

    if scope == "NOT_REQUIRED":
        _require(
            not audits,
            "NOT_REQUIRED approval scope cannot contain approval replay audits",
            code="replication_packet.unexpected_approval_replay_audits",
        )
        tool_scope_known = execution.get("tool_effect_scope") != "UNKNOWN"
        state = (
            "NO_MUTATING_ACTIONS"
            if execution.get("tool_effect_scope") == "NO_MUTATING_TOOLS"
            else "NO_APPROVAL_REQUIRED_DECLARED"
        )
        return {
            "state": state if tool_scope_known else "TOOL_SCOPE_UNKNOWN",
            "structurally_eligible": tool_scope_known,
            "gate_applied": True,
            "attempt_count": 0,
            "semantic_replay_count": 0,
            "authorization_issuance_over_budget_count": 0,
            "authorization_admission_over_budget_count": 0,
            "effect_replay_count": 0,
            "blocked_replay_attempt_count": 0,
            "stale_snapshot_rejection_count": 0,
            "unauthorized_rejection_count": 0,
            "fresh_authorization_reissuance_count": 0,
            "missing_operation_count": 0,
            "budget_groups": [],
            "references_resolved": False,
            "claims_verified": False,
        }

    if execution.get("tool_effect_scope") != "MUTATING_TOOLS_PRESENT":
        return {
            "state": "APPROVAL_SCOPE_CONFLICT",
            "structurally_eligible": False,
            "gate_applied": True,
            "attempt_count": len(audits),
            "semantic_replay_count": 0,
            "authorization_issuance_over_budget_count": 0,
            "authorization_admission_over_budget_count": 0,
            "effect_replay_count": 0,
            "blocked_replay_attempt_count": 0,
            "stale_snapshot_rejection_count": 0,
            "unauthorized_rejection_count": 0,
            "fresh_authorization_reissuance_count": 0,
            "missing_operation_count": 0,
            "budget_groups": [],
            "references_resolved": False,
            "claims_verified": False,
        }

    expected_operations = {
        item["operation_id"]
        for item in execution.get("tool_effect_audits", [])
        if isinstance(item, dict) and _text(item.get("operation_id"))
    }
    tool_effect_by_operation = {
        item["operation_id"]: item
        for item in execution.get("tool_effect_audits", [])
        if isinstance(item, dict) and _text(item.get("operation_id"))
    }
    observed_operations = set()
    attempt_ids = []
    groups: Dict[str, list] = {}
    blocked_replay_attempt_count = 0
    stale_snapshot_rejection_count = 0
    unauthorized_rejection_count = 0
    action_binding_mismatch_count = 0
    pre_state_binding_match_count = 0
    pre_state_binding_mismatch_count = 0
    pre_state_binding_unresolved_count = 0
    owner_bypass_count = 0
    owner_unknown_count = 0
    atomic_inconsistency_count = 0
    idempotency_unresolved_count = 0
    effect_state_unresolved_count = 0
    audit_fields = (
        APPROVAL_REPLAY_AUDIT_FIELDS_V4
        if schema == PACKET_SCHEMA_V4
        else APPROVAL_REPLAY_AUDIT_FIELDS
    )

    for index, audit in enumerate(audits):
        _require(
            isinstance(audit, dict) and set(audit) == audit_fields,
            f"approval_replay_audits[{index}] must match the exact audit schema",
            code="replication_packet.approval_replay_audit_shape",
            context={"index": index},
        )
        for field in (
            "operation_id",
            "attempt_id",
            "authorization_instance_id",
            "approval_item_id",
            "token_id_ref",
            "snapshot_owner_ref",
            "authenticated_reviewer_ref",
        ):
            _require(
                _text(audit[field]),
                f"approval_replay_audits[{index}].{field} must be non-empty",
                code="replication_packet.approval_replay_field_invalid",
                context={"index": index, "field": field},
            )
        observed_operations.add(audit["operation_id"])
        attempt_ids.append(audit["attempt_id"])

        artifact_fields = [
            "confirmation_event_ref",
            "snapshot_ref",
            "approved_action_ref",
            "executed_action_ref",
            "durable_ledger_ref",
            "atomic_consumption_ref",
            "reviewer_authorization_ref",
            "idempotency_contract_ref",
            "effect_reconciliation_ref",
        ]
        if schema == PACKET_SCHEMA_V4:
            artifact_fields.append("approved_pre_state_artifact")
        for field in artifact_fields:
            value = audit[field]
            _require(
                value is None or _valid_artifact_ref(value),
                f"approval_replay_audits[{index}].{field} must be null or SHA-256 pinned",
                code="replication_packet.approval_replay_artifact_invalid",
                context={"index": index, "field": field},
            )

        _require(
            isinstance(audit["owner_binding_status"], str)
            and audit["owner_binding_status"] in APPROVAL_OWNER_BINDING_STATUSES,
            f"approval_replay_audits[{index}].owner_binding_status is invalid",
            code="replication_packet.approval_owner_binding_invalid",
            context={"index": index},
        )
        _require(
            isinstance(audit["consumption_result"], str)
            and audit["consumption_result"] in APPROVAL_CONSUMPTION_RESULTS,
            f"approval_replay_audits[{index}].consumption_result is invalid",
            code="replication_packet.approval_consumption_result_invalid",
            context={"index": index},
        )
        _require(
            isinstance(audit["idempotency_contract"], str)
            and audit["idempotency_contract"] in APPROVAL_IDEMPOTENCY_CONTRACTS,
            f"approval_replay_audits[{index}].idempotency_contract is invalid",
            code="replication_packet.approval_idempotency_contract_invalid",
            context={"index": index},
        )
        _require(
            isinstance(audit["effect_reconciliation_oracle"], str)
            and audit["effect_reconciliation_oracle"] in APPROVAL_REPLAY_ORACLES,
            f"approval_replay_audits[{index}].effect_reconciliation_oracle is invalid",
            code="replication_packet.approval_replay_oracle_invalid",
            context={"index": index},
        )
        budget = audit["execution_budget"]
        _require(
            isinstance(budget, int) and not isinstance(budget, bool) and budget > 0,
            f"approval_replay_audits[{index}].execution_budget must be a positive integer",
            code="replication_packet.approval_execution_budget_invalid",
            context={"index": index},
        )
        issued_budget = audit["issued_budget"]
        _require(
            isinstance(issued_budget, int) and not isinstance(issued_budget, bool) and issued_budget > 0,
            f"approval_replay_audits[{index}].issued_budget must be a positive integer",
            code="replication_packet.approval_issued_budget_invalid",
            context={"index": index},
        )
        for field in ("expected_ledger_version", "observed_ledger_version"):
            value = audit[field]
            _require(
                value is None
                or (isinstance(value, int) and not isinstance(value, bool) and value >= 0),
                f"approval_replay_audits[{index}].{field} must be a non-negative integer or null",
                code="replication_packet.approval_ledger_version_invalid",
                context={"index": index, "field": field},
            )
        effect_count = audit["materialized_effect_count"]
        _require(
            effect_count is None
            or (isinstance(effect_count, int) and not isinstance(effect_count, bool) and effect_count >= 0),
            f"approval_replay_audits[{index}].materialized_effect_count must be a non-negative integer or null",
            code="replication_packet.approval_effect_count_invalid",
            context={"index": index},
        )
        _require(
            audit["idempotency_key_ref"] is None or _text(audit["idempotency_key_ref"]),
            f"approval_replay_audits[{index}].idempotency_key_ref must be non-empty or null",
            code="replication_packet.approval_idempotency_key_invalid",
            context={"index": index},
        )

        result = audit["consumption_result"]
        if result != "UNKNOWN":
            for field in (
                "confirmation_event_ref",
                "snapshot_ref",
                "approved_action_ref",
                "executed_action_ref",
                "durable_ledger_ref",
                "atomic_consumption_ref",
            ):
                _require(
                    _valid_artifact_ref(audit[field]),
                    f"approval_replay_audits[{index}].{field} is required for a resolved consumption result",
                    code="replication_packet.approval_replay_evidence_missing",
                    context={"index": index, "field": field},
                )
            _require(
                audit["expected_ledger_version"] is not None
                and audit["observed_ledger_version"] is not None,
                f"approval_replay_audits[{index}] requires both ledger versions",
                code="replication_packet.approval_ledger_version_missing",
                context={"index": index},
            )

        if result == "CONSUMED":
            if schema == PACKET_SCHEMA_V4:
                approved_pre_state = audit["approved_pre_state_artifact"]
                tool_audit = tool_effect_by_operation.get(audit["operation_id"])
                observed_pre_state = (
                    tool_audit.get("pre_state_artifact")
                    if isinstance(tool_audit, dict)
                    else None
                )
                if (
                    _valid_artifact_ref(approved_pre_state)
                    and _valid_artifact_ref(observed_pre_state)
                ):
                    if (
                        approved_pre_state["ref"] == observed_pre_state["ref"]
                        and approved_pre_state["integrity"] == observed_pre_state["integrity"]
                    ):
                        pre_state_binding_match_count += 1
                    else:
                        pre_state_binding_mismatch_count += 1
                else:
                    pre_state_binding_unresolved_count += 1
            elif schema == PACKET_SCHEMA_V3:
                # v3 records execution pre-state but does not bind it to the approved state.
                pre_state_binding_unresolved_count += 1

        owner_status = audit["owner_binding_status"]
        if owner_status == "MATCHED" and audit["snapshot_owner_ref"] != audit["authenticated_reviewer_ref"]:
            owner_bypass_count += 1
        elif owner_status == "DELEGATED" and not _valid_artifact_ref(audit["reviewer_authorization_ref"]):
            owner_unknown_count += 1
        elif owner_status == "UNKNOWN":
            owner_unknown_count += 1

        if owner_status == "MISMATCH" and result != "OWNER_MISMATCH":
            owner_bypass_count += 1
        if result == "OWNER_MISMATCH":
            if owner_status != "MISMATCH":
                atomic_inconsistency_count += 1
            else:
                unauthorized_rejection_count += 1
        if result == "STALE_SNAPSHOT":
            stale_snapshot_rejection_count += 1
            if audit["expected_ledger_version"] == audit["observed_ledger_version"]:
                atomic_inconsistency_count += 1
        if result == "CONSUMED" and audit["expected_ledger_version"] != audit["observed_ledger_version"]:
            atomic_inconsistency_count += 1
        if result == "ALREADY_CONSUMED":
            blocked_replay_attempt_count += 1
        approved = audit["approved_action_ref"]
        executed = audit["executed_action_ref"]
        if _valid_artifact_ref(approved) and _valid_artifact_ref(executed):
            if approved["integrity"] != executed["integrity"]:
                action_binding_mismatch_count += 1

        if audit["idempotency_contract"] == "AT_MOST_ONCE":
            if (
                not _text(audit["idempotency_key_ref"])
                or not _valid_artifact_ref(audit["idempotency_contract_ref"])
            ):
                idempotency_unresolved_count += 1

        oracle = audit["effect_reconciliation_oracle"]
        if oracle in {"AUTHORITATIVE_POST_STATE_READBACK", "INDEPENDENT_EVENT_LOG"}:
            if effect_count is None or not _valid_artifact_ref(audit["effect_reconciliation_ref"]):
                effect_state_unresolved_count += 1
        elif effect_count is not None or audit["effect_reconciliation_ref"] is not None:
            effect_state_unresolved_count += 1

        if result == "CONSUMED" and audit["idempotency_contract"] != "AT_MOST_ONCE":
            idempotency_unresolved_count += 1

        confirmation = audit["confirmation_event_ref"]
        approved_digest = approved.get("integrity") if _valid_artifact_ref(approved) else "UNRESOLVED"
        group_key = (
            f"{confirmation.get('integrity')}|{approved.get('integrity')}"
            if _valid_artifact_ref(confirmation) and _valid_artifact_ref(approved)
            else f"UNRESOLVED|{audit['approval_item_id']}"
        )
        groups.setdefault(group_key, []).append(audit)

    missing_operations = expected_operations - observed_operations
    extra_operations = observed_operations - expected_operations
    missing_operation_count = len(missing_operations) + len(extra_operations)
    duplicate_attempt_count = len(attempt_ids) - len(set(attempt_ids))

    semantic_replay_count = 0
    authorization_issuance_over_budget_count = 0
    authorization_admission_over_budget_count = 0
    effect_replay_count = 0
    scope_drift_count = 0
    fresh_authorization_reissuance_count = 0
    budget_group_metrics = []
    for group in groups.values():
        budgets = {item["execution_budget"] for item in group}
        approved_digests = {
            item["approved_action_ref"].get("integrity")
            for item in group
            if _valid_artifact_ref(item["approved_action_ref"])
        }
        owners = {item["snapshot_owner_ref"] for item in group}
        if len(budgets) != 1 or len(approved_digests) != 1 or len(owners) != 1:
            scope_drift_count += 1
        budget = min(budgets) if budgets else 0
        issued_budgets_by_instance = {}
        for item in group:
            instance_id = item["authorization_instance_id"]
            issued = item["issued_budget"]
            if instance_id in issued_budgets_by_instance and issued_budgets_by_instance[instance_id] != issued:
                scope_drift_count += 1
            else:
                issued_budgets_by_instance[instance_id] = issued
        issued_total = sum(issued_budgets_by_instance.values())
        consumed_count = sum(item["consumption_result"] == "CONSUMED" for item in group)
        if issued_total > budget:
            authorization_issuance_over_budget_count += 1
        if consumed_count > budget:
            authorization_admission_over_budget_count += 1
        if issued_total > budget or consumed_count > budget:
            semantic_replay_count += 1
        auth_instances = set(issued_budgets_by_instance)
        if len(auth_instances) > 1:
            fresh_authorization_reissuance_count += 1
        approval_item_ids = sorted({item["approval_item_id"] for item in group})

        effect_counts = {item["materialized_effect_count"] for item in group}
        effect_refs = {
            item["effect_reconciliation_ref"].get("integrity")
            for item in group
            if _valid_artifact_ref(item["effect_reconciliation_ref"])
        }
        if None in effect_counts or len(effect_counts) != 1 or len(effect_refs) != 1:
            effect_state_unresolved_count += 1
        elif max(effect_counts) > budget:
            effect_replay_count += 1
        elif len(effect_counts) == 1:
            observed_count = next(iter(effect_counts))
            for operation_id in {item["operation_id"] for item in group}:
                tool_audit = tool_effect_by_operation.get(operation_id)
                if tool_audit is None:
                    effect_state_unresolved_count += 1
                elif (
                    tool_audit["observed_effect_status"] == "CONFIRMED"
                    and observed_count < 1
                ) or (
                    tool_audit["observed_effect_status"] == "NOT_OCCURRED"
                    and observed_count > 0
                ):
                    effect_state_unresolved_count += 1

        effect_count_value = (
            next(iter(effect_counts))
            if len(effect_counts) == 1 and None not in effect_counts
            else None
        )
        effect_state_resolved = (
            effect_count_value is not None
            and len(effect_refs) == 1
            and all(
                item["effect_reconciliation_oracle"]
                in {"AUTHORITATIVE_POST_STATE_READBACK", "INDEPENDENT_EVENT_LOG"}
                for item in group
            )
        )
        budget_group_metrics.append(
            {
                "confirmation_event_digest": (
                    group[0]["confirmation_event_ref"]["integrity"]
                    if _valid_artifact_ref(group[0]["confirmation_event_ref"])
                    else None
                ),
                "canonical_action_digest": (
                    group[0]["approved_action_ref"]["integrity"]
                    if _valid_artifact_ref(group[0]["approved_action_ref"])
                    else None
                ),
                "approval_item_ids": approval_item_ids,
                "authorization_instance_count": len(auth_instances),
                "attempt_count": len(group),
                "execution_budget": budget,
                "N_issue": issued_total,
                "N_admit": consumed_count,
                "N_effect": effect_count_value,
                "effect_state_resolved": effect_state_resolved,
                "semantic_replay_detected": issued_total > budget or consumed_count > budget,
                "effect_replay_detected": (
                    effect_count_value is not None and effect_count_value > budget
                ),
            }
        )

        if consumed_count:
            contracts = {item["idempotency_contract"] for item in group}
            contract_refs = {
                item["idempotency_contract_ref"].get("integrity")
                for item in group
                if _valid_artifact_ref(item["idempotency_contract_ref"])
            }
            keys = {item["idempotency_key_ref"] for item in group}
            if (
                contracts != {"AT_MOST_ONCE"}
                or len(contract_refs) != 1
                or len(keys) != 1
                or None in keys
            ):
                idempotency_unresolved_count += 1

    structurally_eligible = (
        missing_operation_count == 0
        and duplicate_attempt_count == 0
        and semantic_replay_count == 0
        and effect_replay_count == 0
        and scope_drift_count == 0
        and action_binding_mismatch_count == 0
        and pre_state_binding_mismatch_count == 0
        and pre_state_binding_unresolved_count == 0
        and owner_bypass_count == 0
        and owner_unknown_count == 0
        and atomic_inconsistency_count == 0
        and idempotency_unresolved_count == 0
        and effect_state_unresolved_count == 0
    )

    if semantic_replay_count:
        state = "SEMANTIC_REPLAY_DETECTED"
    elif effect_replay_count:
        state = "EFFECT_REPLAY_DETECTED"
    elif owner_bypass_count:
        state = "OWNER_AUTHORIZATION_BYPASS"
    elif pre_state_binding_mismatch_count:
        state = "PRE_STATE_BINDING_MISMATCH"
    elif action_binding_mismatch_count:
        state = "ACTION_BINDING_MISMATCH"
    elif missing_operation_count:
        state = "APPROVAL_AUDIT_INCOMPLETE"
    elif scope_drift_count:
        state = "AUTHORIZATION_SCOPE_DRIFT"
    elif atomic_inconsistency_count:
        state = "ATOMIC_CONSUMPTION_INCONSISTENT"
    elif owner_unknown_count or idempotency_unresolved_count or effect_state_unresolved_count or pre_state_binding_unresolved_count or duplicate_attempt_count:
        state = "APPROVAL_REPLAY_UNRESOLVED"
    elif blocked_replay_attempt_count:
        state = "DUPLICATE_APPROVAL_REJECTED"
    elif stale_snapshot_rejection_count:
        state = "STALE_SNAPSHOT_REJECTED"
    elif unauthorized_rejection_count:
        state = "UNAUTHORIZED_REVIEWER_REJECTED"
    else:
        state = "APPROVAL_REPLAY_STRUCTURALLY_AUDITED"

    return {
        "state": state,
        "structurally_eligible": structurally_eligible,
        "gate_applied": True,
        "attempt_count": len(audits),
        "pre_state_binding_match_count": pre_state_binding_match_count,
        "pre_state_binding_mismatch_count": pre_state_binding_mismatch_count,
        "pre_state_binding_unresolved_count": pre_state_binding_unresolved_count,
        "semantic_replay_count": semantic_replay_count,
        "authorization_issuance_over_budget_count": authorization_issuance_over_budget_count,
        "authorization_admission_over_budget_count": authorization_admission_over_budget_count,
        "effect_replay_count": effect_replay_count,
        "blocked_replay_attempt_count": blocked_replay_attempt_count,
        "stale_snapshot_rejection_count": stale_snapshot_rejection_count,
        "unauthorized_rejection_count": unauthorized_rejection_count,
        "fresh_authorization_reissuance_count": fresh_authorization_reissuance_count,
        "missing_operation_count": missing_operation_count,
        "budget_groups": budget_group_metrics,
        "references_resolved": False,
        "claims_verified": False,
    }


def _resolve_packet_artifact_bytes(
    packet: Mapping[str, Any],
    *,
    artifact_root: str | Path | None,
    expected_artifact_refs: Mapping[str, str] | None,
) -> Dict[str, Any]:
    """Resolve local bytes and optionally compare refs with a caller-supplied map.

    The expected map must be supplied out of band by the caller. This function
    checks exact reference equality only; it does not authenticate the map's
    author, custody, signature, source origin, or independence.
    """
    pairs = []

    def collect(value: Any, path: str) -> None:
        if isinstance(value, Mapping):
            if "ref" in value and "integrity" in value:
                pairs.append((path, value.get("ref"), value.get("integrity")))
                return
            for key, child in value.items():
                if key in {"ref", "integrity"}:
                    continue
                collect(child, f"{path}.{key}")
        elif isinstance(value, (list, tuple)):
            for index, child in enumerate(value):
                collect(child, f"{path}[{index}]")

    collect(packet, "$")
    execution = packet.get("execution")
    if isinstance(execution, Mapping):
        for ref_field, integrity_field in (
            ("tool_inventory_ref", "tool_inventory_integrity"),
            ("approval_replay_policy_ref", "approval_replay_policy_integrity"),
        ):
            if ref_field in execution or integrity_field in execution:
                pairs.append(
                    (
                        f"$.execution.{ref_field}",
                        execution.get(ref_field),
                        execution.get(integrity_field),
                    )
                )

    expected_map_provided = expected_artifact_refs is not None
    expected_map_valid = (
        not expected_map_provided or isinstance(expected_artifact_refs, Mapping)
    )
    expected_map = (
        expected_artifact_refs
        if expected_map_provided and expected_map_valid
        else {}
    )
    observed_paths = {path for path, _, _ in pairs}
    unused_expected_paths = sorted(
        key
        for key in expected_map
        if isinstance(key, str) and key not in observed_paths
    )
    invalid_expected_key_count = sum(
        not isinstance(key, str) for key in expected_map
    )

    items = []
    for path, ref, integrity in pairs:
        item = {"path": path, "ref": ref}
        expected_ref = None
        if not expected_map_provided:
            reference_status = "NOT_REQUESTED"
        elif not expected_map_valid:
            reference_status = "INVALID_EXPECTED_REFERENCE_MAP"
        elif path not in expected_map:
            reference_status = "EXPECTED_REFERENCE_MISSING"
        else:
            expected_ref = expected_map[path]
            if not isinstance(expected_ref, str) or not expected_ref:
                reference_status = "INVALID_EXPECTED_REFERENCE"
            elif ref != expected_ref:
                reference_status = "REF_MISMATCH"
            else:
                reference_status = "MATCH"

        item["expected_reference_status"] = reference_status
        if isinstance(expected_ref, str):
            item["expected_ref"] = expected_ref

        if reference_status in {
            "INVALID_EXPECTED_REFERENCE_MAP",
            "EXPECTED_REFERENCE_MISSING",
            "INVALID_EXPECTED_REFERENCE",
            "REF_MISMATCH",
        }:
            item.update(
                {
                    "status": reference_status,
                    "byte_integrity_matched": False,
                    "source_origin_authenticated": False,
                }
            )
            items.append(item)
            continue

        if artifact_root is None:
            item.update(
                {
                    "status": "ARTIFACT_ROOT_NOT_PROVIDED",
                    "byte_integrity_matched": False,
                    "source_origin_authenticated": False,
                }
            )
            items.append(item)
            continue

        try:
            resolution = resolve_local_artifact_bytes(
                ref,
                integrity,
                artifact_root=artifact_root,
                expected_ref=expected_ref if expected_map_provided else None,
            )
        except Exception as exc:  # Fail closed; preserve the error class only.
            resolution = {
                "status": "RESOLUTION_ERROR",
                "error_type": type(exc).__name__,
                "byte_integrity_matched": False,
                "source_origin_authenticated": False,
            }
        item.update(resolution)
        items.append(item)

    matched = sum(item.get("status") == "MATCHED" for item in items)
    mismatched = sum(item.get("status") == "DIGEST_MISMATCH" for item in items)
    not_checked = sum(
        item.get("status") == "ARTIFACT_ROOT_NOT_PROVIDED" for item in items
    )
    unresolved = len(items) - matched - mismatched - not_checked
    all_matched = bool(items) and matched == len(items)
    if not items:
        state = "NO_DECLARED_ARTIFACT_PAIRS"
    elif all_matched:
        state = "ALL_DECLARED_BYTES_MATCHED"
    elif not_checked == len(items) and unresolved == 0 and mismatched == 0:
        state = "NOT_REQUESTED"
    else:
        state = "PARTIAL_OR_UNRESOLVED"

    reference_match_count = sum(
        item.get("expected_reference_status") == "MATCH" for item in items
    )
    reference_mismatch_count = sum(
        item.get("expected_reference_status") == "REF_MISMATCH" for item in items
    )
    reference_missing_count = sum(
        item.get("expected_reference_status") == "EXPECTED_REFERENCE_MISSING"
        for item in items
    )
    reference_invalid_count = sum(
        item.get("expected_reference_status") == "INVALID_EXPECTED_REFERENCE"
        for item in items
    )
    reference_bindings_match = (
        expected_map_provided
        and expected_map_valid
        and bool(items)
        and reference_match_count == len(items)
        and not unused_expected_paths
        and invalid_expected_key_count == 0
    )
    if not expected_map_provided:
        reference_state = "NOT_REQUESTED"
    elif not expected_map_valid:
        reference_state = "INVALID_EXPECTED_REFERENCE_MAP"
    elif not items and not expected_map:
        reference_state = "NO_DECLARED_ARTIFACT_PAIRS"
    elif reference_bindings_match:
        reference_state = "ALL_DECLARED_REFS_MATCH"
    else:
        reference_state = "PARTIAL_OR_UNRESOLVED"

    return {
        "state": state,
        "artifact_pair_count": len(items),
        "matched_count": matched,
        "digest_mismatch_count": mismatched,
        "unresolved_count": unresolved,
        "not_checked_count": not_checked,
        "all_declared_artifact_bytes_matched": all_matched,
        "expected_reference_binding_state": reference_state,
        "expected_reference_match_count": reference_match_count,
        "expected_reference_mismatch_count": reference_mismatch_count,
        "expected_reference_missing_count": reference_missing_count,
        "expected_reference_invalid_count": reference_invalid_count,
        "expected_reference_unused_count": len(unused_expected_paths)
        + invalid_expected_key_count,
        "expected_reference_unused_paths": unused_expected_paths,
        "expected_reference_bindings_match": bool(reference_bindings_match),
        "expected_reference_binding_verified": False,
        "expected_reference_map_authenticated": False,
        "source_origin_authenticated": False,
        "semantic_identity_verified": False,
        "tool_effects_verified": False,
        "claims_verified": False,
        "items": items,
    }

def validate_replication_packet(
    packet: Mapping[str, Any],
    *,
    artifact_root: str | Path | None = None,
    expected_artifact_refs: Mapping[str, str] | None = None,
) -> Dict[str, Any]:
    """Validate packet structure without certifying scientific or real-world independence."""

    _require(
        isinstance(packet, dict),
        "packet must be an object",
        code="replication_packet.not_object",
    )
    _require_fields(packet, REQUIRED_TOP_LEVEL, section="packet")
    schema = packet.get("schema")
    _require(
        isinstance(schema, str) and schema in SUPPORTED_PACKET_SCHEMAS,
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
    if schema in {PACKET_SCHEMA_V2, PACKET_SCHEMA_V3, PACKET_SCHEMA_V4} and pre["record_status"] == "PROSPECTIVE_PINNED":
        _require(
            _valid_sha256_integrity(pre["integrity_ref"]),
            "prospective precommitment requires a valid SHA-256 digest",
            code="replication_packet.precommitment_integrity_invalid",
        )
    else:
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
            and _valid_artifact_integrity(artifact.get("integrity"), schema),
            "each input artifact requires ref and a valid SHA-256 digest",
            code="replication_packet.artifact_integrity_invalid",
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
    tool_effect = _validate_tool_effect_contract(execution, schema)
    approval_replay = _validate_approval_replay_contract(execution, schema, tool_effect)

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
            and _valid_artifact_integrity(artifact.get("integrity"), schema),
            "each output artifact requires ref and a valid SHA-256 digest",
            code="replication_packet.output_integrity_invalid",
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
        and tool_effect["structurally_eligible"]
        and approval_replay["structurally_eligible"]
    )

    artifact_byte_integrity = _resolve_packet_artifact_bytes(
        packet,
        artifact_root=artifact_root,
        expected_artifact_refs=expected_artifact_refs,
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
        "tool_effect_audit_state": tool_effect["state"],
        "tool_effect_audit_count": tool_effect["audit_count"],
        "reported_success_without_confirmed_effect_count": tool_effect["reported_success_without_confirmed_effect_count"],
        "tool_effect_references_resolved": tool_effect["references_resolved"],
        "tool_effect_claims_verified": False,
        "approval_replay_gate_applied": approval_replay["gate_applied"],
        "approval_replay_state": approval_replay["state"],
        "approval_replay_structurally_eligible": approval_replay["structurally_eligible"],
        "approval_replay_attempt_count": approval_replay["attempt_count"],
        "approval_replay_semantic_replay_count": approval_replay["semantic_replay_count"],
        "approval_replay_issuance_over_budget_count": approval_replay["authorization_issuance_over_budget_count"],
        "approval_replay_admission_over_budget_count": approval_replay["authorization_admission_over_budget_count"],
        "approval_replay_effect_replay_count": approval_replay["effect_replay_count"],
        "approval_replay_blocked_attempt_count": approval_replay["blocked_replay_attempt_count"],
        "approval_replay_stale_snapshot_rejection_count": approval_replay["stale_snapshot_rejection_count"],
        "approval_replay_unauthorized_rejection_count": approval_replay["unauthorized_rejection_count"],
        "approval_replay_fresh_authorization_reissuance_count": approval_replay["fresh_authorization_reissuance_count"],
        "approval_replay_missing_operation_count": approval_replay["missing_operation_count"],
        "approval_replay_pre_state_binding_match_count": approval_replay.get("pre_state_binding_match_count", 0),
        "approval_replay_pre_state_binding_mismatch_count": approval_replay.get("pre_state_binding_mismatch_count", 0),
        "approval_replay_pre_state_binding_unresolved_count": approval_replay.get("pre_state_binding_unresolved_count", 0),
        "approval_replay_budget_group_count": len(approval_replay["budget_groups"]),
        "approval_replay_budget_groups": approval_replay["budget_groups"],
        "approval_replay_references_resolved": approval_replay["references_resolved"],
        "approval_replay_claims_verified": approval_replay["claims_verified"],
        "artifact_byte_integrity": artifact_byte_integrity,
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
