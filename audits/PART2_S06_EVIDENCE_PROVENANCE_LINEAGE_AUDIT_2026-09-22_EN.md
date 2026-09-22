# PART 2 S06 Evidence Provenance and Lineage-Independence Audit — English Original 2
### 2026-09-22

Status: **COMPLETE / EXTERNAL REPLICATION FRONTIER OPEN**

The v0.3 graph currently contains 59 evidence nodes and 188 typed evidence edges.

Lineage separation yields:
- Project Intersection internal evidence nodes: **58**
- typed edges from those internal nodes: **183**
- external prior-art map nodes: **1**
- `EXTERNAL_PRIOR_ART_INFORMS` edges from that map: **5**
- independent external replication nodes: **0**
- independent external replication lineages: **0**
- positive-support edges: **0**

Therefore evidence-node count, edge count, distinct experiment IDs, or review-file count must not be converted into independent-confirmation count.

Internal evidence now shares the top-level origin group `PROJECT_INTERSECTION_INTERNAL`, while distinct experiments/reviews/attack cases retain separate artifact sublineages. This preserves within-project methodological information without relabeling it as external independence.

The external prior-art map is labeled `EXTERNAL_PRIOR_ART_MAP_UNRESOLVED_SUBLINEAGES`. Individual underlying papers may have distinct lineages, but the graph node does not establish their independence, direct applicability, or replication of Project Intersection.

Strongest counterexample: distinct internal experiments can use different mechanisms, seeds, models, or failure surfaces and can add genuine information. Common project origin blocks an **external-independence** claim; it does not imply that all internal evidence is redundant.

Disposition:
- raw node/edge count as independent confirmation: **KILL**
- typed provenance preservation: **KEEP**
- internal methodological diversity: **KEEP without external-independence promotion**
- external prior art as test/competing-hypothesis generator: **KEEP**
- current independent external replication claim: **FALSE_SUPPORTED**

## Implementation audit reinforcement

The S06 re-audit found a latent mismatch between the semantic rule and a future positive-evidence consumer.

Because the current graph has zero positive-support edges, the pre-fix implementation did not create current evidence laundering. However, once a positive-support type is activated, multiple positive edges from one lineage could be exposed as raw edge count, and an edge lineage declaration was not directly bound to the source evidence node's external-independence state.

The stored validator now requires:
- the positive-support source node to have `independent_external_replication=true`;
- the source node to have `project_claim_direct_validation=true`;
- edge `lineage_id` to exactly match source-node `source_lineage_group`;
- independent confirmation to be reported as the count of distinct validated lineages, not positive-edge count;
- S06 regression tests to include the additional S07 support-scope/protocol/executor metadata.

Current execution boundary:
- code and regression tests stored: **TRUE_SUPPORTED**
- observed pytest/CI PASS: **UNRESOLVED**
- real-world causal/organizational/data/evaluator independence of an external lineage: **OUTSIDE_REPOSITORY_METADATA_SUPPORT**

Repository metadata can enforce declarations and consistency checks; it cannot substitute for evidence that the external lineage is actually independent.

Next gate: **PART 2 S07 — External Validation Frontier & Minimum Replication Protocol**.
