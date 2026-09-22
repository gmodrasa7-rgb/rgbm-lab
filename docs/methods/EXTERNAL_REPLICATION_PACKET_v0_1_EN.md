# External Independent Replication Packet v0.1 — English Original 2
### Project Intersection / PART 2 S08A
### 2026-09-22

Status: **INTERFACE DEFINED / NO EXECUTION CLAIM**

This interface lets an external lineage reproduce or falsify a bounded Project Intersection claim without trusting the project's narrative.

A packet binds together the frozen claim and scope, competing hypothesis, falsification boundary, provenance and lineage disclosures, environment, preregistration, execution artifacts, negative/null findings, review, and promotion boundary.

Required blocks:
1. Target — semantic node/claim, scope, source commit, protocol ref, competitor, falsification boundary.
2. Independence — executor/control, model, evaluator, and data lineages; project relationship; shared dependencies.
3. Environment — environment ID, population/domain, endpoint, implementation context.
4. Preregistration — frozen-before-execution state, metrics, analysis plan, and KEEP/MODIFY/HOLD/KILL rules.
5. Execution — actual execution status, timestamps, artifact refs/hashes, seeds, deviations.
6. Result — replicated/failed/null/mixed/invalid/unresolved, including negative findings and bounded support scope.
7. Review/Promotion — reviewer lineages, review refs, conflicts/shared lineages, eligibility blockers, and scope boundary.

A self-asserted independence boolean is never sufficient. Post-result claim/endpoint changes create a new packet/version. Failed, null, or mixed replications remain evidence and cannot be deleted or sign-flipped.

Creating this schema does not imply external replication exists. Current independent external replication remains zero and positive-support edges remain zero.

S08B will connect this schema to a fail-closed validator and regression tests; execution verification remains separate.
