# PART 2 S01 Evidence-Lifecycle Structural Census — English Original 2
### 2026-09-22

Status: **COMPLETE — STRUCTURAL CENSUS / SEMANTIC VERIFICATION OPEN**

Scope: experiments (204), edge_cases (9), reviews (19), references (2); total **234 paths** at tree `bc89a275b9843c3e6af5a5c83293cbc30fc812a1`.

The primary current risk is promoting the existence of experiment artifacts into claims of execution, validation, replication, or real-world evidence. The project must distinguish program existence, code existence, result-named artifacts, explicit run records, synthetic results, empirical evidence, independent replication/review, and negative/KILL outcomes.

Structural filename/path census:
- NAV_OR_DESIGN 72
- CODE 51
- RESULT_OR_SUMMARY 26
- RUN_RECORD 2
- PROTOCOL_OR_SPEC 22
- AUDIT_OBSERVATION 33
- DATA_OR_STATE 14
- REVIEW_OR_NOTE 14

These are structural classes, not semantic evidence judgments.

Experiment/evaluation program directories: **39**.
Programs with result-named artifacts: **15**.
Programs with explicit RUN_RECORD.json: **2**.
Programs with protocol/spec artifacts: **6**.
Programs without explicit _KO named docs: **18**.
Programs without explicit _EN named docs: **18**.

Explicit run-record lineages at path level:
- `042_icm_integrated_stress`
- `043_recursive_extractive_future_dynamics`

A run record still does not establish validity, replication, or real-world transfer.

Identifier collisions remain E022, E037, and E039; use UID or full path, never the colliding numeric ID alone.

Required evidence-state vocabulary for S02:
`DESIGN_ONLY`, `CODE_PRESENT_NOT_EXECUTION_PROOF`, `EXECUTED_SYNTHETIC`, `EXECUTED_EMPIRICAL_INTERNAL`, `EXTERNAL_EVIDENCE_LINKED`, `INDEPENDENTLY_REPLICATED`, `NEGATIVE_RESULT`, `KILL_RESULT`, `EXECUTION_UNRESOLVED`.

Hard non-equivalences:
`PROGRAM_EXISTS != EXECUTED`;
`CODE_EXISTS != EXECUTED`;
`RESULT_NAMED_ARTIFACT_EXISTS != VERIFIED_RUN`;
`SYNTHETIC_RESULT != REAL_WORLD_EMPIRICAL_EVIDENCE`;
`REVIEW_EXISTS != INDEPENDENT_REPLICATION`;
`REFERENCE_EXISTS != SUPPORT_FOR_PROJECT_CLAIM`.

Next gate: **PART 2 S02** semantic read of all 39 experiment lineages, followed by independence classification of reviews/references.

Machine-readable state: `state/PART2_EVIDENCE_LIFECYCLE_CENSUS_v0_1.json`.
