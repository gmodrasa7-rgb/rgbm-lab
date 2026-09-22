import pytest

from engine.positive_support_packet_binding import (
    PositiveSupportPacketBindingError,
    require_validated_replication_packet_binding,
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
