import pytest

from engine.positive_support_packet_binding import (
    PositiveSupportPacketBindingError,
    require_validated_replication_packet_binding,
    require_semantically_bound_replication_packet,
)


PACKET_REF = "replication-packet://RP-EXT-001"


def _source(ref=PACKET_REF):
    return {"replication_packet_ref": ref}


def _edge(ref=PACKET_REF):
    return {"replication_packet_ref": ref}


def test_matching_ref_in_validated_registry_is_structurally_bound():
    assert require_validated_replication_packet_binding(
        _source(), _edge(), {PACKET_REF}
    ) == PACKET_REF


def test_arbitrary_bool_style_metadata_cannot_replace_packet_ref():
    source = {"independent_external_replication": True}
    edge = {"independent_external_replication": True}
    with pytest.raises(PositiveSupportPacketBindingError, match="source requires replication_packet_ref"):
        require_validated_replication_packet_binding(source, edge, {PACKET_REF})


def test_unvalidated_packet_ref_fails_closed():
    with pytest.raises(PositiveSupportPacketBindingError, match="not in the separately validated packet registry"):
        require_validated_replication_packet_binding(_source(), _edge(), set())


def test_source_edge_packet_ref_mismatch_fails_closed():
    with pytest.raises(PositiveSupportPacketBindingError, match="must match"):
        require_validated_replication_packet_binding(
            _source(), _edge("replication-packet://OTHER"), {PACKET_REF}
        )


def test_semantic_binding_rejects_packet_reuse_for_other_claim():
    packet = {
        "target": {
            "semantic_node_id": "P1S01-U05",
            "candidate_support_type": "INDEPENDENT_SYNTHETIC_REPLICATION_SUPPORTS",
        }
    }
    source = {
        "replication_packet_ref": PACKET_REF,
        "semantic_node_id": "OTHER-NODE",
    }
    edge = {
        "replication_packet_ref": PACKET_REF,
        "type": "INDEPENDENT_SYNTHETIC_REPLICATION_SUPPORTS",
    }
    with pytest.raises(PositiveSupportPacketBindingError, match="semantic target mismatch"):
        require_semantically_bound_replication_packet(
            source, edge, {PACKET_REF: packet}
        )


def test_semantic_binding_rejects_support_type_reuse():
    packet = {
        "target": {
            "semantic_node_id": "P1S01-U05",
            "candidate_support_type": "INDEPENDENT_SYNTHETIC_REPLICATION_SUPPORTS",
        }
    }
    source = {
        "replication_packet_ref": PACKET_REF,
        "semantic_node_id": "P1S01-U05",
    }
    edge = {
        "replication_packet_ref": PACKET_REF,
        "type": "INDEPENDENT_EMPIRICAL_REPLICATION_SUPPORTS",
    }
    with pytest.raises(PositiveSupportPacketBindingError, match="support type mismatch"):
        require_semantically_bound_replication_packet(
            source, edge, {PACKET_REF: packet}
        )
