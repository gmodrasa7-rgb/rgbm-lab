# PART 2 S08 Replication Packet and Independent-Reproduction Interface Audit — English Original 2
### 2026-09-22

Status: **INTERFACE DEFINED / LEGACY REPRODUCTION CLASSIFIED / EXECUTION VERIFICATION HOLD**

S08 defines the minimum machine-readable interface for external reproduction and independent replication while keeping packet validity separate from evidence promotion.

The central correction is that an **external executor is not necessarily an independent implementation**. The existing E007 public bundle pins source, archive integrity, isolated tests, commands, expected outputs, and an external post-download verification. This is strong evidence that the supplied artifact is computationally reproducible. It is not by itself evidence that an independently implemented lineage reproduces the mechanism, because the same implementation defect can reproduce outside the project.

Three modes are therefore separated:

- **EXTERNAL_REPRODUCTION** — external rerun of project-supplied code/data/artifacts; computational reproducibility only; never independent positive support.
- **INDEPENDENT_SYNTHETIC_REPLICATION** — an external lineage independently reimplements/tests a preregistered synthetic claim; any support remains bounded to the declared constructed model/benchmark.
- **INDEPENDENT_EMPIRICAL_REPLICATION** — an external lineage tests a preregistered claim on real-world observations/data; any support remains bounded to the declared population/domain, endpoint, protocol, and uncertainty boundary.

The packet schema records claim/version/scope/falsification boundary, preregistered endpoint and analysis rule, source and artifact integrity, runtime and dependencies, lineage disclosures, implementation/data/evaluator independence, result class, output integrity, negative/null preservation, and provenance.

A future positive candidate additionally requires a **PROSPECTIVE_PINNED** precommitment whose immutable integrity reference is carried unchanged into the result record. A retrospectively reconstructed legacy packet can preserve provenance but cannot prove that the endpoint or claim was fixed before the result was observed.

Worked example: `state/PART2_S08_E007_EXTERNAL_REPRODUCTION_PACKET_v0_1.json`.

E007 is classified as:
- mode: **EXTERNAL_REPRODUCTION**
- result: **REPRODUCED**
- implementation independence: **NO**
- independent external replication: **false**
- positive-support eligible: **false**
- precommitment record: **LEGACY_RECONSTRUCTED**

This does not downgrade the reproduction result; it limits the claim to what was actually tested.

NULL, NEGATIVE, CONTRADICTORY, MIXED, and INCONCLUSIVE outcomes remain valid completed packet outcomes. A packet system that only accepts successful replication would encode publication bias.

Strongest counterexample: overly strict metadata requirements can discard genuinely useful external evidence, while weak requirements let the same code/data/evaluator lineage masquerade as independence. The validator therefore checks structural and lineage consistency but deliberately does **not** certify real-world independence, activate positive support, or decide scientific truth. Even a structurally eligible positive candidate is routed to separate S06/S07 review.

Epistemic status:
- reproduction/replication distinction: **TRUE_SUPPORTED**
- validator stored: **TRUE_SUPPORTED**
- regression tests stored: **TRUE_SUPPORTED**
- observed execution of those tests in the current connector session: **UNRESOLVED**
- E007 as independent external replication: **FALSE_SUPPORTED**
- actual external lineage independence: **OUTSIDE_REPOSITORY_METADATA_SUPPORT**
- current positive-support edges/types: **0 / 0**

Disposition:
- reproduction/replication split: **KEEP**
- external rerun → independent support promotion: **KILL**
- packet structure → proof of real-world independence: **KILL**
- prospective precommitment integrity: **KEEP**
- negative/null preservation: **KEEP**
- activate positive support now: **KILL**

Next gate: **PART 2 S09 — Replication Packet Attack Audit & First Prospective Pilot Selection**.
