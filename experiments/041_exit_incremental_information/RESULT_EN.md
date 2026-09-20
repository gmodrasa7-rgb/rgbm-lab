# E041 Result — Independent-Target Incremental Information

Original 2: English  
Classification: **KEEP as identification instrument / real-world C002b remains UNRESOLVED**

Fixed conditions: seed `20260920`, n=60,000, 50/50 train-held-out.

| regime | baseline Brier | +exit Brier | improvement |
|---|---:|---:|---:|
| signal | 0.2255456709 | 0.2173797149 | 0.0081659560 |
| null | 0.1853427201 | 0.1855383629 | -0.0001956428 |

Preregistered conditions were signal improvement `>=0.005` and null absolute improvement `<=0.002`. Both pass.

## Decision

This shows only that the de-circularized minimal instrument detects held-out Brier improvement when exit information is truly present in the generator and does not manufacture improvement when the exit effect is zero.

It must not be promoted to a claim that practical exit has independent predictive value in the real world. The signal effect is explicitly inserted into the synthetic generator. The real-world empirical C002b claim therefore remains **UNRESOLVED**.

## Strongest counterexample

If exit increment vanishes after baseline controls on a real downstream target from an independent lineage, C002b must be narrowed or killed in that regime. A shared scorer/evaluator producing both exit and outcome does not count as independent evidence.

## Next kill test

Apply the same instrument to an outcome from an independent source lineage rather than a synthetic generator, with the target adjudicator separated from the practical-exit scorer and baseline/candidate measurement cost and model complexity matched.
