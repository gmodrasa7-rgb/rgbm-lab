# S08B Canonical Positive-Support Packet Binding Integration — English Original 2

Date: 2026-09-23
Scope: one code integration / canonical evidence consumer

## Observation

The packet-binding primitive existed, but the canonical `engine/evaluation_ledger.py` consumer did not call it, leaving integration on HOLD.

The canonical positive-support path only checked source independence/direct-validation booleans and lineage equality, without packet-provenance binding.

## Hypothesis

If the canonical consumer requires a separately validated packet registry whenever a positive edge exists, and binds identical source/edge packet refs to that registry, arbitrary flag-only self-certification becomes fail-closed at the graph-consumer layer.

## Hidden assumption

The provenance of `validated_packet_refs` is not yet guaranteed. This integration strengthens structural binding only; it does not establish real-world causal independence or attestation truth.

## Competing hypothesis

A policy-level packet requirement is sufficient without runtime binding.

Rejected: before this change, the policy text had no corresponding canonical consumer call path.

## Strongest counterexample

A caller able to insert a fake packet ref into `validated_packet_refs` can still satisfy the new structural gate.

Therefore the next unresolved boundary is registry construction: the registry must itself be derived from successful packet validation rather than caller assertion.

## Minimal implementation

1. Added `validated_packet_refs` to `validate_evidence_graph_gate`.
2. Every positive edge invokes `require_validated_replication_packet_binding()`.
3. Missing/unregistered refs fail closed as `EvidenceGraphGateError`.
4. `summarize_evidence_target()` propagates the registry.
5. Added `replication_packet_ref` to required positive-edge metadata.
6. Updated positive-lineage regression specification to provide an explicit validated registry.
7. Added a regression specification requiring failure when a positive edge has no validated registry.

The canonical graph still has no active positive-support edge types, so existing active evidence state is unchanged.

## Verification boundary

GitHub readback confirms the stored code, test, and gate changes.

No pytest/CI execution success was observed in this connector session, so this is not promoted to a runtime execution PASS.

## Disposition

**KEEP integration / HOLD validator-derived registry provenance**

- Canonical packet-binding call path: KEEP
- Fail-closed specification without validated registry: KEEP
- Structural binding as proof of real external independence: KILL
- Registry guaranteed to derive only from successful packet validators: HOLD

## Stored commits

- `engine/evaluation_ledger.py`: `075214f8`
- `tests/test_evaluation_ledger.py`: `50e19e54`
- `state/EVIDENCE_EDGE_SEMANTIC_GATE_v0_1.json`: `0c0f3963`

## Next single task

Bind `validated_packet_refs` to a **registry constructed from successful replication-packet validator outputs**, rather than a caller-supplied arbitrary set.
