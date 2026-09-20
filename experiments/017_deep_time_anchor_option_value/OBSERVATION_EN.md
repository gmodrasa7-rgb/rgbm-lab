# E017 Observation — Cycle 1

Date: 2026-09-13

## Observed in the analytic baseline

- Baseline policy ranking: `dormant > live > remove > archive`.
- This ranking is not stable across the sweep.
- At low future-shock probability (`p <= 0.0005` in the sampled grid), `remove` is best.
- At intermediate sampled probabilities (`p = 0.001 ... 0.003`), `dormant` is best.
- At `p = 0.005`, `live` is best.
- With baseline parameters, horizon `T=30` and `T=100` favor removal, while `T>=300` in the sampled grid favors dormancy.
- Discount factors `0.95` and `0.99` favor removal; `0.999` and above in the sampled grid favor dormancy.
- A 30-period observation window at baseline has probability `~0.9417` of seeing no novelty event.

## Interpretation update

The useful research claim is **not** "preserve everything because a butterfly effect is always possible."

The stronger, narrower claim is:

> When irreversible removal destroys a future adaptive branch whose value is uncertain, the relevant decision variable is the frontier among active maintenance, low-cost reactivation capacity, static archival, and removal. Short-window non-use is insufficient evidence for removal unless future event/value bounds are independently strong enough.

This makes reactivation capacity, not permanent full activity, a candidate bridge between coexistence and resource realism.

## New failure mode

**Premature Closure by Observation Window:** a system samples a short period with no rare novelty event, infers that an independent node has zero future value, and irreversibly removes it. The error is not merely bad forecasting; the action destroys the branch needed to observe whether the forecast was wrong.

## Next falsification gates

1. Heavy-tailed / non-stationary shocks.
2. Reactivation delay and failure probability.
3. Security and third-party harm costs.
4. Strategic/deceptive dormant nodes.
5. Living heterogeneous partner vs static archive on future novel-problem generation.
6. Historical analogues with both successful preservation and costly useless redundancy.

## Status

`C003 = open / strengthened only inside the toy model; external validity untested.`
