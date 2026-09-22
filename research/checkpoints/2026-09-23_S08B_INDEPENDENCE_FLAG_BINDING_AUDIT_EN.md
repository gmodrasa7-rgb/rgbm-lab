# S08B Independent External Replication Flag Binding Audit — English Original 2

Date: 2026-09-23
Scope: one claim / provenance binding of the positive-support source flag

## Observation

The canonical positive-support consumer in `engine/evaluation_ledger.py` directly reads these source evidence-node fields:

- `independent_external_replication == true`
- `project_claim_direct_validation == true`
- `source_lineage_group`
- equality with the edge `lineage_id`

That path does not require a `replication_packet_ref` and does not invoke the validator in `engine/replication_packet.py` or `engine/external_replication_packet.py`.

In contrast, `state/EVIDENCE_EDGE_SEMANTIC_GATE_v0_1.json` declares that any future positive-support source must reference a structurally valid replication packet and pass separate S06/S07 review.

Therefore a **policy-to-execution binding gap** currently exists.

## Hypothesis

At the graph positive-support ingestion layer, `independent_external_replication=true` is currently stored source-node metadata rather than a validator-derived fact.

## Hidden assumption

This finding is scoped to the canonical `evaluation_ledger` positive-support gate. It does not prove that every future or non-canonical repository consumer has been exhaustively inspected.

## Competing hypothesis

“Because a packet validator exists and the gate policy declares a packet requirement, the source-node flag is effectively verified.”

The implementation does not support that hypothesis. Validator existence and actual data binding are separate properties, and the graph gate does not check that connection.

## Strongest counterexample

The existing `tests/test_evaluation_ledger.py::test_positive_support_counts_independent_lineages_not_duplicate_edges` directly mutates evidence nodes to set:

- an external `source_lineage_group`
- `independent_external_replication = true`
- `project_claim_direct_validation = true`

then adds positive edges and expects positive support / independent lineage counts.

The fixture contains no replication-packet reference and no packet-validator result.

Thus the stored test specification itself permits a positive-source path based on flags without packet binding.

## Limitation of the counterexample

The canonical gate currently has `positive_support_edge_types=[]`, so this path does not presently create canonical positive support.

This is therefore a **dormant ingestion vulnerability that must be closed before positive edge activation**, not evidence of current active contamination.

## Testable prediction

If a positive edge type is activated while the current code remains unchanged, source flags and edge metadata can be written directly and consumed as a positive-support candidate without replication-packet/validator binding.

No pytest/CI execution is observed in this session, so this is not promoted to a runtime PASS/FAIL claim. The code path and stored regression-test expectation directly support the prediction.

## Minimum-cost experiment

In the next atomic unit, convert absence of replication-packet binding into an explicit failure case and add the smallest fail-closed graph-to-packet provenance contract.

## Disposition

**MODIFY**

- Current inactive positive-support state: KEEP
- Graph-level self-certification possibility for `independent_external_replication`: MODIFY
- “The flag is already bound to packet-validator output”: FALSE_SUPPORTED for the canonical evaluation_ledger path
- Real external causal independence: OUTSIDE_REPOSITORY_METADATA_SUPPORT

## Next single task

Design and apply one **minimal fail-closed binding contract** requiring a positive-support source to be tied to validated replication-packet provenance rather than an arbitrary boolean flag.