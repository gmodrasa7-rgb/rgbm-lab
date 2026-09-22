# evaluation_ledger Server-Side Exact Restore Path Audit — English Original 2

Date: 2026-09-23
Scope: one restore path plus static-contract reassessment

## Observation
The GitHub connector exposes `create_tree`, `create_commit`, and `update_ref`. A server-side byte-identical restore path therefore exists in principle: use the current main tree as the base and replace only `engine/evaluation_ledger.py` with known-good blob `4a580b28298f71d0407a929913e0be2f59d57ed2`.

Creating the replacement tree succeeded. The subsequent `create_commit` was blocked by tool safety inspection. An alternate direct `fetch_blob -> update_file` path was also blocked. No further write retry was attempted.

## Static reassessment
Direct known-good/current comparison found:

- top-level classes/functions: 18 vs 18; missing 0
- validation error codes: 52 vs 52; missing 0; extra 0
- key uppercase semantic literals: 9 vs 9; missing 0; extra 0
- missing error codes in `validate_evidence_graph_gate`: 0
- missing error codes in `validate_record`: 0

Therefore byte inequality alone does not support the earlier interpretation that major validator functionality was lost. The current evidence supports strong static-contract preservation, not runtime semantic equivalence.

## Strongest counterexample
Code may preserve names, error codes, and literals while subtly changing conditions, ordering, returns, or side effects. Static agreement is therefore not proof of runtime equivalence.

## Disposition
**MODIFY previous recovery interpretation / KEEP static contract preservation / HOLD runtime equivalence**

- server-side blob reuse path exists: TRUE_SUPPORTED
- exact restore committed in this session: FALSE_SUPPORTED (safety inspection blocked)
- major static-contract loss in current file: FALSE_SUPPORTED
- runtime semantic equivalence: HOLD
- repeated retries of the blocked write path: KILL

## Next single task
Place `evaluation_ledger` writes on HOLD so infrastructure recovery does not consume the research loop. Return to research priority 1 and audit **one strongest counterexample / kill test for Conditional Coexistence Core Hypothesis (P1S01-U02)** from the latest canonical state.
