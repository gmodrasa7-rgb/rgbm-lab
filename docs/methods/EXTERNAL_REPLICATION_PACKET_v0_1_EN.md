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

## Hidden-lineage observability limit

Failure to observe a disclosed lineage conflict is not proof of independence. A common parent lineage or shared dependency among organizations, models, evaluators, data, or tools can remain outside the validator's observation space when it is not disclosed in the packet.

Invariant:

`NO_DISCLOSED_LINEAGE_CONFLICT != PROVEN_INDEPENDENCE`

- A disclosed conflict blocks positive eligibility fail-closed.
- Absence of a disclosed conflict does not promote absence of hidden common lineage to TRUE.
- Independence judgment is structural eligibility bounded by the supplied provenance.
- Strong claims of actual independence require separate external provenance verification or independent audit.
- Unless completeness of the provenance observation space is established, absence of undisclosed lineage remains `UNRESOLVED`.

## Semantic boundary of `positive_edge_eligible`

The words `positive` and `eligible` do not mean that actual independence has been established or that canonical evidence-graph promotion has occurred.

`positive_edge_eligible = true` means only **candidate status after known structural blockers have been cleared within the supplied provenance observation boundary**.

Therefore:

`POSITIVE_EDGE_ELIGIBLE != PROVEN_INDEPENDENCE != GRAPH_PROMOTED_SUPPORT`

- Validator passage alone must not automatically create an `INDEPENDENT_*_SUPPORTS` edge in the canonical graph.
- If undisclosed lineage remains `UNRESOLVED`, actual independence remains `UNRESOLVED`.
- Promotion to an actual support edge requires a separate basis for provenance completeness/external verification and an explicit promotion decision record.
- A future schema version should preferentially migrate or split `positive_edge_eligible` into a non-promotional field such as `provenance_bounded_structural_candidate`.

Creating this schema does not imply external replication exists. Current independent external replication remains zero and positive-support edges remain zero.

The S08B validator can fail closed on disclosed lineage contamination; it does not claim to detect undisclosed lineage. Execution verification and external provenance verification remain separate stages.
