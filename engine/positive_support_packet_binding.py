from __future__ import annotations

from typing import Any, AbstractSet, Mapping

try:
    from .invariant_errors import CodedInvariantError
except ImportError:  # pragma: no cover
    from invariant_errors import CodedInvariantError


class PositiveSupportPacketBindingError(CodedInvariantError):
    default_code = "positive_support_packet_binding.validation_error"


def require_validated_replication_packet_binding(
    source_node: Mapping[str, Any],
    edge: Mapping[str, Any],
    validated_packet_refs: AbstractSet[str],
) -> str:
    """Require graph positive support to bind to a separately validated packet ref.

    This proves only structural binding to the caller-supplied validated-ref registry.
    It does not prove real-world causal independence or the truth of an attestation.
    """
    source_ref = source_node.get("replication_packet_ref")
    edge_ref = edge.get("replication_packet_ref")

    if not isinstance(source_ref, str) or not source_ref.strip():
        raise PositiveSupportPacketBindingError(
            "positive-support source requires replication_packet_ref",
            code="positive_support_packet_binding.source_ref_missing",
        )
    if not isinstance(edge_ref, str) or not edge_ref.strip():
        raise PositiveSupportPacketBindingError(
            "positive-support edge requires replication_packet_ref",
            code="positive_support_packet_binding.edge_ref_missing",
        )
    if source_ref != edge_ref:
        raise PositiveSupportPacketBindingError(
            "source and edge replication_packet_ref must match",
            code="positive_support_packet_binding.ref_mismatch",
            context={"source_ref": source_ref, "edge_ref": edge_ref},
        )
    if source_ref not in validated_packet_refs:
        raise PositiveSupportPacketBindingError(
            "replication_packet_ref is not in the separately validated packet registry",
            code="positive_support_packet_binding.ref_not_validated",
            context={"replication_packet_ref": source_ref},
        )
    return source_ref
