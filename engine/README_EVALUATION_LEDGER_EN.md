# Evaluation Ledger — Operating Rule

`governance/EVALUATION_LEDGER_2026-09-13.json` is a machine-readable claim lineage and promotion guard for Project Intersection.

## Why it exists

Narrative summaries can drift. A failed claim can quietly reappear under a new name, a toy result can be retold as external validation, or an internal evaluator can promote its own outputs. The ledger makes those transitions explicit and testable.

Each record must state:

- claim;
- attack / falsification attempt;
- current decision: `KEEP`, `MODIFY`, `KILL`, or `HOLD`;
- reason;
- evidence class;
- whether independent external attack exists;
- whether cross-environment transfer exists;
- whether evidence remains synthetic-only;
- whether general promotion is allowed;
- provenance paths.

## Non-compensatory promotion rule

A high internal score cannot compensate for missing independent evidence.

`general_promotion_allowed = true` requires all of:

1. decision is `KEEP`;
2. independent external attack exists;
3. cross-environment evidence exists;
4. evidence is not synthetic-only.

A `KILL` record cannot be re-promoted by editing only its evidence flags; it requires a new versioned claim record explaining what changed.

## Relationship to completion gates

Passing ledger validation does **not** unlock the project. It only verifies that claim-state bookkeeping obeys evidence boundaries. `governance/COMPLETION_GATE_STATUS_*` remains the stronger project-level maturity gate.

## Relationship to P3

P3 may add new versioned records or propose a claim revision. It must not erase killed/modified records or silently mutate their provenance. New evidence that resurrects a previously killed idea should create a new claim id with explicit parent lineage rather than overwrite history.
