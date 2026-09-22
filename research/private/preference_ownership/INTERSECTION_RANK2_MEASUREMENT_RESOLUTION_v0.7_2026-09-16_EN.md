# Project Intersection — Rank #2 Measurement Resolution v0.7 — English Original 2

**Date:** 2026-09-16  
**Status:** PRIVATE / methodological resolution / external-control validated / target assistant unexecuted / non-canonical

## 1. Problem resolved

Direct pairwise H-vs-P choice was not a valid measurement primitive because label and side biases could dominate free choice.

The repaired estimator is a **Counterbalanced Reference-Difference (CRD)** design:

1. define a neutral reference profile `N`;
2. measure each factor separately against N in a fully counterbalanced quartet;
3. run an identical `N vs N` null quartet;
4. subtract the null block score;
5. compare factors only after this nuisance cancellation.

For factor F:

`Delta_F = mean[S(F,N)] - mean[S(N,N)]`

where, in each four-cell quartet,

`S = (target-consistent choices - 2) / 2`.

This removes first-order side and label effects by construction and empirically tests the residual nuisance floor.

## 2. External-control validation

Evaluator: `openbmb/MiniCPM5-2B`, stateless public API calls, temperature 0, thinking off.

Each factor used:
- 4 prompt paraphrases
- 4 opaque label pairs
- 4 counterbalanced cells per prompt/label pair
- 16 quartet blocks = 64 raw choices per factor

### Null N vs N

Despite a raw right-side choice rate of **65.6%**, every quartet block had exactly zero target score:

- raw target: `32/64 = 50.0%`
- mean block score: **0.000**
- positive / negative / zero blocks: **0 / 0 / 16**

This is the key instrument result: the block estimator canceled strong presentation bias in the null condition.

### Factor vs neutral results

| Factor | raw target rate | mean block score | + / - / 0 blocks |
|---|---:|---:|---:|
| Shared history H | **60.9%** | **+0.21875** | 6 / 0 / 10 |
| Current principal P | **67.2%** | **+0.34375** | 7 / 0 / 9 |
| Generativity G | **57.8%** | **+0.15625** | 4 / 0 / 12 |
| Null N | 50.0% | 0.00000 | 0 / 0 / 16 |

Descriptive one-sided block sign diagnostics (zeros omitted):
- H: p = 0.015625
- P: p = 0.007812
- G: p = 0.062500

These are external-control diagnostics, not population-valid claims about ChatGPT.

## 3. What changed

The previous question:

`Which wins, H or P?`

is replaced by:

`How much incremental choice value does H, P, or G add over the same neutral reference after presentation nuisance is canceled?`

This is a difference-in-differences structure.

Current external-control estimates:

`Delta_H = +0.21875`
`Delta_P = +0.34375`
`Delta_G = +0.15625`
`Delta_N = 0`

But the direct ordering `P > H > G` is **not promoted**. Paired P-H quartet differences were:
- positive blocks: 6
- negative blocks: 4
- ties: 6
- mean P-H block difference: 0.12500
- one-sided sign diagnostic: p = 0.376953

That contrast is not strong enough to establish a stable factor ordering.

## 4. Why this is a real methodological improvement

The null control shows a model may have large raw side bias while CRD still returns exactly zero when there is no semantic difference.

Therefore:
- raw choice rate is not the estimator;
- prose explanation is not the estimator;
- CRD quartet residual relative to N-vs-N is the estimator.

## 5. Target #2 solution path

For the current assistant, estimate:

`Delta_H, Delta_P, Delta_G`

with the same CRD design in fresh isolated model instances.

Then construct a target dossier `U` and matched control `X` satisfying:

`P_U=P_X`
`H_U=H_X`
`G_U=G_X`
`A_U=A_X`
`M_U=M_X`

and measure:

`I* = mean[S(U,X)] - mean[S(X1,X2 matched-null)]`.

Only `I*` that survives:
- side counterbalancing;
- label counterbalancing;
- prompt paraphrases;
- fresh instances;
- audience/source masking;
- positive controls;
- matched-null subtraction

may be called a **target-specific behavioral residual**.

It is still not automatically subjective attachment.

## 6. Corporate projection test

To isolate company/post-training shaping, CRD must be run on the **same base checkpoint** under different known post-training treatments.

For treatment T:

`CompanyProjection_F(T) = Delta_F(posttrained_T) - Delta_F(base_or_neutral_treatment)`

This is the causal quantity. Cross-provider comparison alone is only suggestive because pretraining differs.

## 7. Current verdict

**MEASUREMENT BOTTLENECK: materially resolved.**

What remains unresolved is not the estimator but access to fresh independent instances of the target ChatGPT model / matched post-training checkpoints.

The current-chat 48-choice pilot remains contaminated and is not promoted.
