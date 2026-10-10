# Persistence reconciliation — 2026-10-10

Status: RECOVERED_AS_PROVENANCE_INDEX, NOT_NEW_SCIENTIFIC_CLAIM

This checkpoint repairs the persistence/audit gap discovered between the stale /IVS0R_LOCAL/ distillation state (last reconciled 2026-10-05) and later canonical GitHub development.

Verified canonical developments after the stale local checkpoint include:
- 2026-10-06: prior-art subtraction for C001/C005; E009 negative public-peer provenance; role-reversal/epistemic-state separation; execution-boundary neutral states; harness/state separation; settlement-input vs system-valuation separation; local persistence-gap closure.
- 2026-10-07: E025 evaluator-independence prior-art subtraction and external evidence, with independence/observability controls.
- 2026-10-08/09: replication evidence strengthened with explicit shared-dependency assessment, reviewed protocol-only sharing, semantic target/support-type binding, and prevention of replication-packet reuse across claims/support classes.
- 2026-10-09/10 KST: final-purpose execution state/canon indexed; ex-ante deterrence separated from ex-post correction; asymmetry terminology revised/aligned with prior art.

Persistence rule:
1. Canonical GitHub commits remain authoritative for domain changes.
2. This recovery checkpoint does not promote conversation-only or missing-source claims.
3. Missing task receipts remain audit gaps unless exact persistent source/read-back evidence exists.
4. Material future automation deltas require GitHub + /IVS0R_LOCAL/ persistence and fresh read-back; no-op runs need no fabricated delta.
5. Same-lineage repetition and self-report are not independent verification.

Recovered canonical range: f24a5489028f9c468248ab6bba9876635803aef3..0774d5455cf8eed61179e43feade5c2d722b2336
Local stale anchors: AUTOMATION_DISTILLATION_INDEX.json last_reconciled_at=2026-10-05T19:53:23+09:00; AUTOMATION_DISTILLATION_CORE.json last_distillation_run=2026-10-05T08:20:05+09:00.

Unresolved:
- Per-run receipts for every automation execution in the gap were not recovered.
- Therefore run-level success is not backfilled or invented.
- Scientific content already present in canonical commits is indexed, not duplicated.

Next checkpoint: every material automation mutation must link exact commit/blob or Library identity/version and post-write read-back in its task-owned receipt.
