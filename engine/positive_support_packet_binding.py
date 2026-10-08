from __future__ import annotations

from typing import Any, AbstractSet, Iterable, Mapping

try:
    from .invariant_errors import CodedInvariantError
    from .external_replication_packet import validate_packet
except ImportError:  # pragma: no cover
    from invariant_errors import CodedInvariantError
    from external_replication_packet import validate_packet


class PositiveSupportPacketBindingError(CodedInvariantError):
    default_code = "positive_support_packet_binding.validation_error"


def build_structurally_eligible_packet_refs(
    packets: Iterable[Mapping[str, Any]],
) -> frozenset[str]:
    """Derive conservative packet refs from successful external-packet validation.

    Inclusion means structural positive-edge eligibility only. It is not proof of
    real-world causal independence, truth, or general validity. Until semantic
    shared-dependency review is implemented, any declared shared dependency is
    held out of this registry rather than assumed harmless.
    """
    refs: set[str] = set()
    for packet in packets:
        summary = validate_packet(packet)
        shared_dependencies = packet.get("independence", {}).get("shared_dependencies", [])
        if (
            summary["positive_edge_structurally_eligible"] is True
            and all(
                packet.get("review", {}).get("shared_dependency_assessments", {}).get(dep)
                in {"PROTOCOL_ONLY", "RESOLVED_NON_CORRELATING"}
                for dep in shared_dependencies
            )
        ):
            refs.add(summary["packet_id"])
    return frozenset(refs)


def require_validated_replication_packet_binding(
    source_node: Mapping[str, Any],
    edge: Mapping[str, Any],
    validated_packet_refs: AbstractSet[str],
) -> str:
    """Require graph positive support to bind to a separately validated packet ref.

    This proves only structural binding to the supplied validated-ref registry.
    It does not prove real-world causal independence or the truth of an attestation.
    Prefer build_structurally_eligible_packet_refs() over caller-asserted registries.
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


def require_semantically_bound_replication_packet(
    source_node: Mapping[str, Any],
    edge: Mapping[str, Any],
    validated_packets: Mapping[str, Mapping[str, Any]],
) -> str:
    """Bind positive evidence to the validated packet's exact semantic target/type."""
    ref = require_validated_replication_packet_binding(
        source_node, edge, frozenset(validated_packets)
    )
    packet = validated_packets.get(ref)
    if packet is None:
        raise PositiveSupportPacketBindingError(
            "validated packet metadata missing",
            code="positive_support_packet_binding.packet_metadata_missing",
        )
    target = packet.get("target", {})
    node_id = source_node.get("semantic_node_id")
    if node_id != target.get("semantic_node_id"):
        raise PositiveSupportPacketBindingError(
            "packet semantic target mismatch",
            code="positive_support_packet_binding.semantic_target_mismatch",
        )
    edge_type = edge.get("type")
    if edge_type != target.get("candidate_support_type"):
        raise PositiveSupportPacketBindingError(
            "packet support type mismatch",
            code="positive_support_packet_binding.support_type_mismatch",
        )
    return ref
