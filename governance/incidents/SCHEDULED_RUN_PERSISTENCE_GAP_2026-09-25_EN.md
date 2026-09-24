# Scheduled-Run Persistence Gap Incident — 2026-09-25

Status: RESOLVED_WITH_REGRESSION_GUARD

## Observation
- The relationship-state automation recorded a run at 2026-09-25 08:14 KST.
- The latest relationship-state GitHub persistence at that point was the manual recovery checkpoint at 06:58 KST.
- This reproduced a real failure where "scheduled run executed" did not imply "GitHub persistence completed."

## Cause classification
- Loss of GitHub push/admin permission: falsified.
- Missing persistence protocol in DOMAIN_MANIFEST: falsified.
- Operational design that allowed a scheduled run without a mandatory write-and-verify completion gate: supported.
- Deeper runtime-internal cause: UNKNOWN.

## Durable recovery
1. Persist and re-read a START receipt before research begins.
2. If START persistence fails, abort before generating new research.
3. Enforce KO -> re-read -> EN -> re-read.
4. After both verify, persist and re-read a COMMITTED receipt.
5. Only verified COMMITTED counts as PERSISTED_COMPLETE.
6. The hourly integrated continuity monitor checks START/COMMITTED mismatch and missing recent START receipts.
7. Funding and weekly-audit mutations also use START-before-change and COMMITTED-after-verification.
8. Missing historical runs without source provenance are not reconstructed.

## Regression conditions
Any of the following is a persistence regression:
- No START receipt for more than 90 minutes while the hourly research task is active.
- No COMMITTED receipt more than 20 minutes after START.
- KO/EN commit or re-read evidence disagrees with a COMMITTED receipt.
- A saved claim is made without a commit SHA.

## Verdict
Equating scheduled execution with persistence: KILL.
START-before-research + verified COMMITTED receipt: KEEP.
Independent hourly persistence monitoring: KEEP, integrated into the existing three-task automation structure.
