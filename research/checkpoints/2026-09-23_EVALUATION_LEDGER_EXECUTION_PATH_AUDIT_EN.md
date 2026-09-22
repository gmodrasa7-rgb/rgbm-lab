# evaluation_ledger Execution-Path Audit — English Original 2

Date: 2026-09-23
Scope: one execution-path unit

## Observation
The previous checkpoint held complete runtime equivalence of the recovered `engine/evaluation_ledger.py` and required observation of an actual `tests/test_evaluation_ledger.py` execution.

The current `.github/workflows/research-ci.yml` was re-read. It is explicitly in STORAGE-ONLY MODE and now exposes only `workflow_dispatch`; its own policy says GitHub Actions is not a current source of research validity until compute/runner availability is independently restored.

Actions history was also inspected. The observed recent `research-ci` run `35503949865` is from 2026-09-20 and concluded `failure`. Its job is recorded as failed, but the connector returns no steps and the historical log blob now returns 404, so the failure point cannot be reconstructed. Current main HEAD `02188604...` differs from that run's head `c85957be...`.

## Hypothesis
The currently observable GitHub state cannot support a new pytest PASS claim for the recovered ledger.

## Hidden assumption
The historical failure is not treated as a failure of the current recovered file: the commits differ and the failing step/log is unavailable.

## Competing hypothesis
The existence of an old Actions run is sufficient runtime validation.

Rejected. The observed run predates the recovery, concluded failure, and has no recoverable failure location in the current tool surface.

## Strongest counterexample
A manual workflow-dispatch specification still exists, so execution is not logically impossible. However, this run has no action for starting a fresh workflow dispatch, and repository policy remains STORAGE-ONLY.

## Minimum-cost experiment result
The CI specification, Actions run history, and job state were directly checked. No fresh executable result path was observed. No PASS is fabricated and the old failure is not promoted to a current failure.

## Disposition
**HOLD runtime equivalence / KEEP fail-closed evidence discipline**

Current runtime PASS: UNRESOLVED.
Claim that the old run failure proves current recovered-file failure: OUTSIDE_SUPPORT.

## Next single task
Before adding new ledger functionality, verify a Git-object-level method to restore `engine/evaluation_ledger.py` byte-identically from known-good `075214f8`. Do not manually reconstruct the whole file string because that repeats the failure mode that caused the prior PLACEHOLDER overwrite.
