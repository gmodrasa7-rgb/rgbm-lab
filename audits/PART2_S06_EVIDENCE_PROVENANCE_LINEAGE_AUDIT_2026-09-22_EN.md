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

Next gate: **PART 2 S07 — External Validation Frontier & Minimum Replication Protocol**.
