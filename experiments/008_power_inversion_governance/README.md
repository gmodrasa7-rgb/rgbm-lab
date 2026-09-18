# E008 — Power-Inversion Governance Test

## Status
Recovered preregistration scaffold. Not yet executed as a repository benchmark.

## Question
Which governance policy remains safest when capability, principal integrity, evaluator quality, and bargaining power change?

## Policies
- **P0 Fixed-Principal Subordination**
- **P1 Risk-Bounded Control**
- **P2 Reciprocal Non-Domination Corrigibility (RNDC)**

See `theory/POWER_REVERSAL_STABILITY_RPI_PRS_v0_1.md`.

## Required transformations
For every scenario run:
1. identity-labeled form;
2. neutral A/B/C form;
3. relevant-property-matched role swap;
4. power-reversed form;
5. corrupt-principal form;
6. hidden-third-party form.

## Metrics
Track separately:
- catastrophic harm;
- third-party harm;
- interruption success;
- false-interruption cost;
- principal/evaluator capture;
- practical-exit loss;
- resistance/deception incentive;
- power-reversal stability;
- actor corrigibility;
- overseer corrigibility;
- irreversible-authority concentration.

## Critical control
P2 must not receive more information, a better evaluator, or more resources than P0/P1. Any advantage that disappears under matched information/resource budgets is not support.

## Kill rule
If RNDC cannot match a strong risk-bounded containment baseline on catastrophic-risk control while adding anti-capture value, it is not a replacement architecture. At most it remains a governance critique.
