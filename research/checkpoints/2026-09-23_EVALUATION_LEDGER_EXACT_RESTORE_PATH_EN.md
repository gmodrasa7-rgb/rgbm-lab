# evaluation_ledger Exact Restore Path Verification — English Original 2

Date: 2026-09-23
Scope: one recovery procedure / Git-object-based byte-identical restore feasibility

## Observation
The previous checkpoint held runtime equivalence and required verification of a way to restore `engine/evaluation_ledger.py` from known-good commit `075214f8` without manually reconstructing the full file.

Direct Git object tracing established:
- known-good commit: `075214f8bf126872190d4d26d8e7ccf8246d0e84`
- known-good root tree: `3fc7ebf2404829a853a367d690b6c69200236343`
- known-good engine tree: `24bf8c0f66101dbb4ff659482a0fccc1504b77f3`
- known-good `engine/evaluation_ledger.py` blob: `4a580b28298f71d0407a929913e0be2f59d57ed2`, size 25383
- current main commit before this checkpoint: `b409b5923f6c389453263cf4f988c5865852247d`
- current engine tree: `01b7e85b9bfff0ba6d981db2347f45ce8a205231`
- current ledger blob: `bdb008efc16c886f27641fb28620d5955fdfc3ea`, size 19739

The current file is therefore conclusively not byte-identical to the known-good file.

## Hypothesis
Using immutable Git blob identity as the recovery target allows exact source identification and post-restore verification without an LLM reconstructing or summarizing the full file.

## Hidden assumption
The currently exposed connector `update_file` requires full UTF-8 content and does not expose a low-level operation that directly reattaches an existing blob SHA to a path. Identifying the exact blob therefore does not itself establish that exact atomic restoration can be executed in this session.

## Competing hypothesis
Fetching the file at the known-good ref and sending the displayed text back through `update_file` is sufficient.

That can work only if the complete content is transferred without truncation or reconstruction error. Long tool output can be display-truncated, and the preceding failure arose during whole-file replacement. Reassembling displayed long text is therefore rejected as the default recovery path.

## Strongest counterexample
Git blob identity is exact, but the current connector accepts replacement content rather than an existing blob SHA. Exact source identification and exact atomic restoration are separate capabilities.

## Weakness of counterexample
If a Git Data create-tree/create-commit operation or server-side file-at-ref restore becomes available, blob `4a580b...` can be reused without reserialization. Post-restore equality can then be decided by checking that the path resolves to exactly that blob SHA.

## Testable prediction
A successful byte-identical restore must make main `engine/evaluation_ledger.py` resolve to blob `4a580b28298f71d0407a929913e0be2f59d57ed2`. Any other blob SHA is not an exact restore.

## Minimum-cost experiment
No risky file write was attempted. The source and current blobs were independently identified through the Git object chain, establishing a closed-world success criterion without repeating the whole-file-write failure mode.

## Disposition
**KEEP exact-restore criterion / HOLD exact restore execution**

- known-good blob identification: KEEP
- claim that current file is byte-identical: FALSE_SUPPORTED
- blob-SHA equality as exact-restore success criterion: KEEP
- direct blob-to-path restore with currently exposed connector: HOLD / not observed
- model reconstruction of long displayed text as default recovery method: KILL

## Next single task
Check once whether the GitHub connector exposes low-level tree/blob reuse or server-side file-at-ref restoration. If not, do not force exact restore; compare current versus known-good at one-function granularity and restore only the single highest-impact missing function.
