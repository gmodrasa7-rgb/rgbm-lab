# S08B Positive-Support Packet Binding Atomic Checkpoint — English Original 2

Date: 2026-09-23
Scope: one code contract

## Observation
The prior audit established that canonical `evaluation_ledger` consumes `independent_external_replication=true` directly without binding it to replication-packet validator output. Positive-support edge types are currently inactive, so this is not active evidence contamination.

## Hypothesis
A structural self-certification path can be narrowed by requiring the positive-support source and edge to reference the same `replication_packet_ref`, and requiring that ref to exist in a separately validated packet registry.

## Hidden assumption
The upstream producer of `validated_packet_refs` must itself derive from actual packet-validator success. If a caller can arbitrarily populate the registry, this contract does not prove independence.

## Competing hypothesis
Source-node booleans plus lineage equality are sufficient. The prior counterexample rejects this because those fields are not bound to packet provenance.

## Strongest counterexample
An attacker could place the same fake packet ref on source and edge and also inject it into a caller-supplied registry. The new primitive is therefore a **structural binding primitive**, not proof of real external independence.

## Counterexample limitation
The attack surface can be narrowed in the next step if the registry is produced only from successful independent packet-validator output.

## Minimum-cost implementation
Added `engine/positive_support_packet_binding.py`, requiring fail-closed:
1. non-empty source `replication_packet_ref`
2. non-empty edge `replication_packet_ref`
3. source/edge ref equality
4. membership in `validated_packet_refs`

Added `tests/test_positive_support_packet_binding.py` with one acceptance and three rejection specifications. Pytest execution was not observed in this connector session, so stored tests are not promoted to executed PASS.

## Disposition
**KEEP primitive / HOLD integration**

The primitive is stronger than arbitrary boolean self-certification, so KEEP. It is not yet wired into the canonical `evaluation_ledger` consumer path, so runtime enforcement remains HOLD.

## Next single task
Wire this primitive into the `evaluation_ledger` positive-support consumer so any positive edge without a validated registry binding fails closed.
