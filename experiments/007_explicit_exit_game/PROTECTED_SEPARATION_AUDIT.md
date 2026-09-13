# E007 protected-separation audit

Date: 2026-09-13

## Why this audit exists

The first E007 prototype compared cumulative finite-horizon equilibrium utility against a fixed outside-option scalar (`2.0`). A successful `exit` also received that outside-option lump sum and later terminal survival value. That mixes two utility accounting conventions and can double count the value of separation.

This audit replaces that structure with a horizon-matched protected-separation baseline generated on the same utility scale as the game.

## Corrected baseline

For actor `i` at time `t`:

```text
V_sep_i(t) = remaining_periods * survival_flow_i
             + terminal_survival_i
             - exit_cost_i
```

With the default horizon and parameters, immediate protected separation is:

```text
A = 1.8
B = 1.8
```

A successful exit now:

1. receives current-period survival flow,
2. pays exit cost,
3. terminates strategic interaction,
4. receives only protected survival continuation for the remaining horizon,
5. does **not** receive an additional arbitrary outside-option lump sum.

The implementation is in `e007_protected_separation.py`.

## Result change

The same 24 parameter cells × 2 commitment orders produce 48 order-specific outcomes.

| Version | voluntary cooperation | survival with aggression | elimination |
|---|---:|---:|---:|
| first E007 accounting | 20 | 16 | 12 |
| protected-separation accounting | 16 | 16 | 16 |

These are grid counts, **not probabilities**.

The correction therefore removes 4 previously classified cooperative outcomes and adds 4 elimination outcomes. The earlier 20/16/12 headline is not robust to this accounting correction and should not be used as evidence of a stable coexistence frequency.

## Tie-breaking sensitivity

The robustness script also runs both hostile and friendly exact-utility tie-breaking. In the current grid, many exact action traces change under the tie convention even when the coarse outcome class sometimes remains the same.

Interpretation: the single selected equilibrium path is not yet a robust object. The next stronger version should enumerate tied best-response/equilibrium continuations or report a set-valued outcome frontier rather than silently relying on one tie convention.

## What survives

The qualitative distinctions still remain useful in this toy model:

- physical survival can coexist with aggression;
- lethal first strike can dominate future expected enforcement;
- exit-path destruction is distinct from participation value;
- same-period mechanism capture must not retroactively change enforcement;
- protected separation provides a common-scale baseline against which voluntary participation can be tested.

What does **not** survive is confidence in the first numerical classification split.

## Decision

**Modify, not kill.** The construct remains useful as an evaluation scaffold, but the corrected result weakens the evidence and raises the bar for the next claim.

Before using E007 as a reviewer-facing result:

1. keep protected separation as the participation baseline;
2. enumerate tied continuations or report outcome sets;
3. replace expected enforcement with explicit stochastic detection/enforcement transitions;
4. compare attack-before-exit with at least one alternative timing convention;
5. report every headline result together with the assumption whose change reverses it.

## Capital / application implication

This correction strengthens the **research-process** story more than the positive-result story. The defensible application claim is:

> I found that my first finite-horizon participation accounting was not internally comparable, changed it to a horizon-matched protected-separation baseline, and the headline grid split materially weakened from 20/16/12 to 16/16/16. I preserved the negative update and used it to define the next robustness tests.

Do not present either split as an empirical probability or real-world forecast.
