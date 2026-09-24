# GitHub Durable Persistence Transaction Protocol v1.0 — English Original2

Status: ACTIVE
Scope: Project Intersection GitHub persistence operations
Goal: prevent silent loss and false "saved" claims even when GitHub or the execution tooling fails temporarily.

## 1. What this protocol does and does not guarantee
It cannot guarantee that an external service will never fail. It is designed to guarantee detection of failure, identification of partial persistence, safe recovery on a later run, and no promotion to complete before verification.

## 2. Persistence state machine
PRECHECK -> WRITE_KO -> VERIFY_KO -> WRITE_EN -> VERIFY_EN -> PAIR_CHECK -> COMMITTED

- PRECHECK: query repository/default branch/write permission/current target.
- WRITE_KO: write Korean Original1 first as a small append-only new file.
- VERIFY_KO: after receiving the commit SHA, re-read the same path with fetch_file and verify blob SHA and core content.
- WRITE_EN: only after KO verification, write English Original2 as a separate new file.
- VERIFY_EN: re-read and verify EN.
- PAIR_CHECK: verify matching run/date/version/core verdict semantics.
- COMMITTED: only when both commit SHAs and both re-read verifications exist.

## 3. Write path
Prefer GitHub Contents API create_file/update_file for ordinary research persistence.
Do not use low-level create_tree/create_commit/update_ref as the normal persistence path.
Prefer small per-run new files over growth of a single large file.
When an existing file must be modified, fetch its current blob SHA immediately before update_file and use that SHA.

## 4. Concurrency
Re-read target/ref immediately before writing.
If a run number/path is already occupied, never overwrite it; recalculate the next run identifier.
If an update SHA is stale, classify as a conflict, re-read the latest file, and reconcile.

## 5. Partial persistence recovery
KO success / EN failure is PARTIAL_KO; the next run repairs EN before doing new research.
KO failure is NOT_PERSISTED; do not write EN first.
A one-sided pair is never complete.
Do not reconstruct missing historical runs when original provenance is unavailable.

## 6. Failure classification
AUTH_PERMISSION / SAFETY_GATE / CONFLICT_STALE_SHA / PATH_EXISTS / RATE_LIMIT / TOOL_NETWORK / INVALID_CONTENT / UNKNOWN.
Do not repeat the same large failing write.
Reduce to a smaller independent new-file unit where possible.
If failure persists, report the failed stage and error summary; never claim success.

## 7. Completion evidence
A completed persistence report requires:
- KO commit SHA
- EN commit SHA
- KO blob SHA or equivalent successful re-read proof
- EN blob SHA or equivalent successful re-read proof
- both file paths
Missing any item means persistence is not complete.

## 8. Repository role
GitHub is the canonical record store, not the heavy-compute engine.
Do not re-enable previously suspended heavy research CI merely for persistence validation.
Validate through immediate API re-read and the next run's precheck.

## 9. Regression prevention
Scheduled and manual research workflows use this as the common persistence layer.
When a local workflow conflicts with this protocol, the stricter persistence verification rule wins.
Separate research completion from persistence completion.

## 10. Core invariants
S1. Never claim saved without verification.
S2. Korean Original1 first.
S3. Prefer small append-only writes.
S4. Refresh SHA before overwrite.
S5. Repair partial persistence before new work.
S6. Classify and expose failures.
S7. Never fabricate missing records without source provenance.
