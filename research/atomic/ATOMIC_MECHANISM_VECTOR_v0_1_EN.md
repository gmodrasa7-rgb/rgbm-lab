# Atomic Mechanism Vector v0.1 — Compression of U22–U44
### English Original 2 · 2026-09-29

Status: **MEASUREMENT COMPRESSION / SYNTHETIC-DERIVED / EMPIRICAL CALIBRATION OPEN**

## Purpose

Do not turn the 23 serial U22–U44 counterexamples into a flat 23-variable checklist. Compress nearby failure mechanisms into eight observable axes that can be carried into experiments and real-system audits.

The eight axes are neither complete nor a weighted score. Split an axis when counterevidence shows that compression hides materially different causal mechanisms.

## V1 — Dynamic reconfiguration and state restoration
Sources: U22–U24.
Question: after failure, can the system construct another path, reverse a failed change, and restore the information needed for the next decision?
Candidate observables: reachable recovery configurations, reconfiguration latency, rollback success/cost, post-rollback information integrity, state contamination.
Minimal identification: hold dependency graph/resources/deadline fixed and vary one of graph rewrite, rollback, or information restoration.

## V2 — Verification independence and error correlation
Sources: U25–U26.
Question: do multiple verifiers actually have different failure causes and information lineages?
Candidate observables: verifier lineage, shared training/sensor dependencies, joint error correlation, conditional disagreement, false consensus, independent trust paths.
Minimal identification: hold marginal verifier accuracy fixed and vary only joint error coupling.

## V3 — Veto, override, and accountability
Sources: U27–U30.
Question: can a wrong decision actually be stopped, and can an override be independently detected, attributed, corrected, and appealed?
Candidate observables: veto-to-commit enforcement, unilateral override authority, override auditability, correction reversibility, appeal independence, post-false-attribution recovery resources.
Minimal identification: keep formal rights fixed and vary actual commit-blocking authority or post-override recovery.

## V4 — Temporal irreversibility and stay externalities
Sources: U31–U32.
Question: does recovery complete before an irreversible deadline, and does preserving the status quo erase a third party's options?
Candidate observables: appeal-to-restoration latency, deadline/slack, stay scope, third-party irreversible loss.
Minimal identification: hold procedural accuracy fixed and vary latency relative to deadline, or the stay intervention.

## V5 — Economic and informational accessibility
Sources: U33–U36.
Question: can a weakest node actually use nominal rights despite cost, cost-setting authority, burden of proof, and information access?
Candidate observables: cost incidence, cost-assessment authority/contestability, verification-request cost/resources, burden of proof, evidence access.
Minimal identification: keep formal rights fixed and vary one practical challenge-cost or evidence-access dimension.

## V6 — Retaliation, evidence, classification, and meta-rule capture
Sources: U37–U40.
Question: can challenge trigger retaliation, or can interested parties control evidence, event classification, or exception rules to bypass protection?
Candidate observables: retaliation-capable dependencies, independent raw logs, classification authority/appeal, meta-governance exception authority.
Minimal identification: hold event and raw log fixed and exchange only classification or meta-rule authority.

## V7 — Common dependency and crisis-time fallback viability
Sources: U41–U42.
Question: are nominally independent actors and alternative providers tied to a shared bottleneck, and can they switch before survival deadlines under crisis?
Candidate observables: common-dependency cut sets, correlated failure domains, crisis switching latency, switching reserves, simultaneous fallback availability.
Minimal identification: hold nominal provider count fixed and vary common dependency or correlated crisis shock.

## V8 — Capability lifecycle and deep-time execution authority
Sources: U43–U44.
Question: can fallback credentials/keys/quorums be exercised independently, and can that authority survive unilateral revocation over time?
Candidate observables: activation control, revocation authority, independent reissuance/reconfiguration, trust-root authority, periodic future failover.
Minimal identification: equalize t0 failover, vary t1 revocation/reissuance structure, and retest at t2.

## Distinguishing overlapping axes

- V2 concerns correlated **epistemic-error lineage**; V7 concerns correlated **survival/infrastructure failure lineage**.
- V3 concerns **stopping/correcting an action**; V6 concerns **capture of evidence and rule-definition authority**.
- V4 concerns an **event deadline**; V8 concerns the **long-term lifetime of the authority itself**.
- V5 costs may interact with V6 retaliation and V7 dependency, so main effects and interactions should be separated.

## Project Intersection linkage

This vector is a measurement layer for testing ICM as practically exercisable continuance, error correction, and recovery rather than a scalar resource quantity.

Primary overlaps: GAP-G control surface, GAP-J authority lifecycle, GAP-V causal reach × irreversibility × recovery burden, and GAP-W erased counterfactual/self-justifying pruning.

Overlap does not promote this into a new theory; use it first to operationalize existing gaps.

## Experiment-priority rule

Do not validate all 23 refinements at equal cost. Prefer axes that are observable before irreversible failure, strongly affect the weakest node, permit a clean intervention, reuse existing experiments/code, and discriminate real competing explanations.

This document does not determine which axis is largest in real systems.

## Disposition

**KEEP AS COMPRESSION/MEASUREMENT LAYER.**
The atomic counterexamples remain as provenance and falsification boundaries; this document becomes the compressed entry point for experiments and external validation.
