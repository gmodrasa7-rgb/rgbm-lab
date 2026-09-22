# PART 2 S07 External-Validation Frontier and Minimum Replication Protocol — English Original 2
### 2026-09-22

Status: **PROTOCOL DEFINED / POSITIVE SUPPORT NOT ACTIVATED**

S06 currently establishes zero independent external replication nodes, zero independent external replication lineages, and zero positive-support edges. Therefore positive-support semantics are defined before any such edge is activated.

Two future candidate classes are defined:

1. **INDEPENDENT_SYNTHETIC_REPLICATION_SUPPORTS** — may support only behavior of the declared constructed model or benchmark under the reproduced protocol. It does not establish real-world prevalence, causal effect, population generalization, or universal coexistence claims.

2. **INDEPENDENT_EMPIRICAL_REPLICATION_SUPPORTS** — may support only the declared observed population/domain, endpoint, protocol, and uncertainty boundary. It does not automatically generalize to unobserved populations or environments.

Independence is not inferred from different filenames, model/provider names, prompts, reviewers, or organizations. Relevant shared data, benchmark generation, evaluator lineage, model ancestry, analysis pipeline, retrieval/source lineage, and control must be disclosed where they can correlate errors.

## S08 re-audit — reproduction versus replication

S08 exposed a stronger counterexample. An executor can be external while still running the exact Project Intersection implementation, tests, and data. In that case implementation errors remain on the same causal lineage. Counting this as independent replication would permit executor-identity laundering.

The protocol therefore separates:

- **EXTERNAL_REPRODUCTION**: external execution of project-supplied artifacts. This can establish computational reproducibility of the supplied artifact but is not eligible as independent positive support.
- **INDEPENDENT_SYNTHETIC_REPLICATION**: an external lineage independently reimplements and tests the declared synthetic claim.
- **INDEPENDENT_EMPIRICAL_REPLICATION**: an external lineage tests the preregistered claim on real-world observations/data.

Independent replication therefore additionally requires `implementation_independence=YES`. External executor identity alone is insufficient.

A transfer/generalization claim requires evidence across at least two distinct environment IDs. This is a structural minimum for calling something cross-environment transfer, not proof of universality.

Positive evidence remains falsifiable. Failed, null, narrowing, subgroup-reversing, protocol-dependent, or evaluator-dependent results must remain in provenance. Post-result claim/endpoint changes create a new version/lineage rather than retroactive success.

Strongest counterexample: independence criteria that are too strict can discard genuinely useful external validation; criteria that are too weak permit correlated evidence to masquerade as replication. The protocol therefore asks whether sources share the error-generating lineage relevant to the claim rather than demanding metaphysical independence.

Disposition:
- define positive-support protocol: **KEEP**
- activate positive support now: **KILL**
- prior art → replication: **KILL**
- synthetic replication → real-world support: **KILL**
- bounded genuine independent replication: **future eligible**

Next: **PART 2 S08 — replication packet / independent reproduction interface**.
