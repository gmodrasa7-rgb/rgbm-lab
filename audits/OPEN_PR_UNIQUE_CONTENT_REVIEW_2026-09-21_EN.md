# Open-PR Unique-Content Review — 2026-09-21
Status: **derived non-canonical operational review**

## Decisions
- **#69 KEEP_UNIQUE_DELTA_REAPPLY**: five meaningful semantic tightenings are absent from the current main kernel and should be reapplied as a small independent correction on current main.
- **#72 PARTIAL_DELTA_REVIEW**: the standalone ICM draft predates the current R1 parent definition. Do not merge it wholesale; compare axis-by-axis and extract only nonredundant information.
- **#70 HOLD_REVERIFY_AND_LANGUAGE_GATE**: the novelty gate structure is potentially useful, but it is English-only and depends on dated external-baseline claims. Reverify sources and produce Korean Original 1 before promotion.
- **#67 HISTORICAL_AUDIT_CANDIDATE**: useful provenance as a dated synthesis, but it predates the 2026-09-20/21 reclassification and current OCP separation. Do not merge it as a current verdict.
- **#42 KEEP_DELTA_HOLD_PROMOTION**: v0.4 contains nontrivial mechanisms beyond recovered v0.3, but remains an English-only draft with an active adversarial attack lineage. Extract a Korean delta and keep promotion on hold.

## Additional consistency
Issue #41 explicitly attacks v0.3 while PR #42 is v0.4. The target-version lineage must be reconciled.

Machine-readable review: `state/OPEN_PR_UNIQUE_CONTENT_REVIEW_2026-09-21.json`
