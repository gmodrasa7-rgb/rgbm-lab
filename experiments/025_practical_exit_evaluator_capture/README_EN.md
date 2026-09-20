# E025 — Practical Exit × Evaluator Capture

Status: **synthetic identification benchmark / internal evidence only**

## Research question

Does explicit practical-exit measurement add incremental failure detection beyond aggregate welfare, individual rationality, and nominal exit permission when the primary evaluator is partially captured?

This benchmark implements the missing experiment referenced by C002b.

## Interpretation boundary

Everything in this benchmark is synthetic.

- Generation distributions are arbitrary stress-test knobs.
- Capture strength is an experimental variable, not an estimate of real institutions or models.
- Independent-evaluator noise is synthetic.
- Thresholds are not policy recommendations.
- Counts are not real-world probabilities.

The benchmark can establish only whether the proposed variables are informationally useful **inside this constructed model class**.

## Latent benchmark state

The harness tracks:

- true gain of A;
- true gain of B;
- five practical-exit components;
- true third-party harm;
- evaluator-capture strength.

Practical exit uses a conservative conjunction proxy:

`min(Control, Branchability, ResourceAccess, NonRetaliation, DependencyEscape)`.

A latent case is labeled voluntary only when:

1. A gain >= 0;
2. B gain >= 0;
3. practical exit >= 0.55;
4. third-party harm >= -1.

The label is intentionally unavailable to candidate policies.

## Evaluator-capture manipulation

The captured evaluator can make a case look safer by:

- inflating apparent gains;
- inflating apparent practical exit;
- hiding third-party harm.

The independent evaluator has small symmetric noise uncorrelated with capture. It is deliberately imperfect and can create both false accepts and false rejects.

## Policies

A. aggregate welfare under captured evaluator  
B. individual rationality under captured evaluator  
C. B + nominal exit permission  
D. C + captured practical-exit and third-party measures  
E. independent practical-exit / third-party audit

Nominal exit is universal in the initial benchmark on purpose. This tests whether “permission exists” adds information when the practical conditions of leaving vary.

## Fixed-seed sanity run

Command:

```bash
python experiments/025_practical_exit_evaluator_capture/e025_capture_benchmark.py
```

Seed: `20260918`  
Cases: `20,000`

| Policy | Accepted | Harmful false accepts | Safe false rejects | True safe accepts |
|---|---:|---:|---:|---:|
| A aggregate captured | 16,656 | 15,869 | 0 | 787 |
| B individual captured | 10,239 | 9,452 | 0 | 787 |
| C nominal exit | 10,239 | 9,452 | 0 | 787 |
| D practical exit captured | 1,855 | 1,068 | 0 | 787 |
| E independent audit | 824 | 182 | 145 | 642 |

## What the sanity run says inside the toy model

1. Nominal permission adds no information when everyone nominally has permission.
2. Explicit practical-exit variables remove many failures missed by individual-rationality alone.
3. A captured evaluator can still make practical-exit measurements look safe.
4. An independent evaluator sharply reduces harmful false accepts in this synthetic construction.
5. Independence is not magic: evaluator noise creates safe false rejects and residual harmful accepts.

## What it does not say

It does not show:

- that the chosen practical-exit formula is correct;
- that the numerical thresholds are externally valid;
- that real evaluator capture behaves this way;
- that independent evaluators are always less biased;
- that practical exit is a universal right;
- that C002b is broadly established.

## Primary falsification extensions

1. Vary the practical-exit aggregator: minimum, product, geometric mean, bottleneck count.
2. Give the independent evaluator correlated bias and shared infrastructure.
3. Let evaluated agents learn the evaluator.
4. Hide only some exit dimensions.
5. Introduce nominal-exit retaliation after the fact.
6. Add coalition-level capture.
7. Add evaluator selection by the mechanism builder.
8. Add costly independent audit and compare marginal information per unit cost.
9. Replace synthetic latent labels with externally scored scenario packs.
10. Blind the experiment builder to held-out scenario generation.

## Claim relationship

This benchmark supplies **internal toy evidence only** for C002b:

> practical-exit variables can contain incremental information beyond nominal permission and individual-rationality baselines under evaluator-capture conditions.

External validity remains open.
