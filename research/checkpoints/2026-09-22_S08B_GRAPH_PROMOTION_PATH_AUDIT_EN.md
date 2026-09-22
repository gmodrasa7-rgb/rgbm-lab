# S08B Graph-Promotion Path Atomic Audit — English Original 2

Date: 2026-09-22
Scope: one claim / evidence-graph consumer path

## Observation

`engine/evaluation_ledger.py::validate_evidence_graph_gate()` requires, when positive-support edge types are active, a source evidence node with `independent_external_replication=true`, `project_claim_direct_validation=true`, a canonical `source_lineage_group`, and matching edge lineage.

However, the current `state/EVIDENCE_EDGE_SEMANTIC_GATE_v0_1.json` has an empty `positive_support_edge_types` list and records `explicitly_positive_support_edges=0` and `independent_external_replication_nodes=0`. Therefore, under the current canonical gate state there is no active path by which S08B packet `positive_edge_eligible=true` directly auto-promotes canonical positive support.

## Hypothesis

The claim that `positive_edge_eligible=true` alone currently increases canonical evidence-graph support is not supported.

## Hidden assumption / counterexample

This does not establish that every repository consumer has been scanned. The gate itself records `repository_wide_consumer_scan_completed=false` and `runtime_automatic_enforcement=false`. Any separate unscanned consumer remains `UNRESOLVED` under an open-world interpretation.

Future activation also creates a distinct risk: `independent_external_replication=true` could become a self-certification channel unless it is bound to externally verified provenance rather than merely asserted metadata. Current inactivity does not remove that future vulnerability.

## Disposition

**KEEP (current inactive fail-closed state) / HOLD (repository-wide absence-of-auto-promotion claim)**

No active auto-promotion risk was found in the inspected canonical path, but this is not promoted to proof of repository-wide absence.

## Next single task

Trace whether the source-node flag `independent_external_replication=true` is cryptographically/structurally bound to an S08B provenance-bounded validator result, or can be entered as an unverified self-certification field.
