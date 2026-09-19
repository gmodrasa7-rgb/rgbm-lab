# Public Benchmark E041 — History-Compression Counterexample

Status: **synthetic negative result / public reproducibility sample**

## Question

Does history-sensitive behavior prove that an evaluator itself fundamentally changed?

This toy counterexample says **no**.

A history-sensitive policy is compared with a fixed evaluator that receives a compact sufficient summary of the same history. In this synthetic grid, the two produce exactly the same action for every tested case.

## Why this matters

Observed behavior can be compatible with multiple internal implementations.

A policy written as:

`pi(action | current_state, history)`

can sometimes be rewritten as:

`pi_fixed(action | current_state, sufficient_history_state)`.

Therefore:

`history-sensitive behavior -> changing evaluator`

is not identified by behavior alone.

## What the benchmark does

The script enumerates:
- 8 external states;
- 16 current endogenous/body states;
- 27 developmental-history states.

Total:
- **3,456 cases**.

It compares:
1. a history-sensitive policy;
2. a fixed evaluator over compressed sufficient state.

Expected result:
- `mismatches = 0`.

## What this does NOT show

It does not show that:
- embodiment is useless;
- organic substrate adds no value;
- real learning systems are always reducible this way;
- consciousness or identity is absent;
- digital and biological systems are equivalent.

It only kills one stronger inference inside this toy construction:

> behavioral history sensitivity alone is insufficient to identify evaluator change.

## Run

Requires only Python 3.10+ and the standard library.

```bash
python run.py
```

Expected output is in `EXPECTED_OUTPUT.json`.

## Stronger follow-up tests

A real system would require:
- memory ablation;
- causal state intervention;
- parameter/learning-dynamics measurement;
- matched compute/resource controls;
- transfer to held-out tasks;
- robustness and autonomy comparison;
- strong digital/synthetic embodiment baselines.

License: Apache-2.0.
