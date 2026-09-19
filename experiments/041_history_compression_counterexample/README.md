# E041 — History-Compression Counterexample to "Evaluator Genesis"

Status: **synthetic falsification / negative result by construction**

## Purpose

E040 showed that a history-sensitive policy can differ from a fixed current-state policy.

That is not enough to conclude that:
- the evaluator itself fundamentally changed;
- the policy cannot be represented by a fixed evaluator over a larger state;
- organic embodiment is uniquely required.

E041 attacks that inference directly.

## Counterexample

The E040 adaptive policy uses developmental history to alter effective action weights.

E041 constructs a **fixed evaluator** whose current input state includes a compact sufficient summary of that history:

- care gain;
- caution gain;
- distrust gain;
- injury-history term.

The fixed evaluator then reproduces the adaptive E040 action exactly.

If exact reproduction succeeds across the full E040 grid, the following strong inference is killed in this toy system:

> "History-dependent behavior proves a fundamentally changing evaluator."

The surviving statement is weaker:

> "Developmental history can matter to policy."

## Why this matters

A history-dependent policy `pi(a | current_state, history)` can often be rewritten as a fixed policy over an augmented state `pi'(a | augmented_state)` when the augmented state contains sufficient memory.

Therefore behavior alone may not identify whether:
- evaluator parameters changed;
- memory/state expanded;
- the architecture is recurrent;
- a learned latent summary carries the relevant history.

This is a model-identification problem.

## Result interpretation

Expected result:
- zero action mismatches between E040 adaptive evaluator and E041 fixed augmented-state evaluator over the tested grid.

This is **not** evidence that real embodiment is useless.

It means future embodiment experiments need stronger discriminators than behavioral history sensitivity alone, such as:
- parameter/learning-dynamics interventions;
- memory ablation;
- state-compression tests;
- architecture-matched resource costs;
- transfer to novel tasks;
- substrate-specific autonomy/robustness measures.

## Run

```bash
python experiments/041_history_compression_counterexample/e041_history_compression_counterexample.py
```

