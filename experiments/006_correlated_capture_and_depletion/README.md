# E006 — Correlated capture and repeated depletion

Date: 2026-09-13 UTC

## Status

Finite-grid falsification scaffold. It is not empirical evidence, a probability
forecast, a learned-agent result, or a universal coexistence theorem.

## Why E005 is insufficient

E005 treats protection, monitoring, and decentralization as distinct controls,
but it does not directly test a shared capture channel that can degrade several
controls at once. It also checks a single strike rather than cumulative attacks.
This can make nominally separate defenses look more independent than they are.

## Test

E006 adds:

- `common_coupling`: one capture action can reduce monitoring, effective
  protection, and usable exit reserve together;
- `rounds`: a stationary attack can repeat and cumulatively consume resources;
- `reserve`: independently held exit resources, part of which can still be
  exposed by common capture;
- separate extrema for incentive failure and physical survival failure.

The last point corrects a subtle aggregation error: the attack with the largest
deviation payoff need not be the attack causing the smallest survival margin.
E006 therefore quantifies over both separately.

## Baseline result

The committed baseline searches 36 scenario cells: hostile gain in
`{0.5, 1.0, 1.5, 3.0}`, common coupling in `{0, .5, 1}`, and repeated attacks in
`{1, 2, 3}`. Five targeted assertions pass.

- 27/36 cells retain at least one passing defense on the chosen grid.
- 9/36 cells fail; all are the hand-set `hostile_gain=3.0` cases.
- At `hostile_gain=1.0`, moving from one uncoupled attack to three fully coupled
  attacks raises the cheapest defense cost from `0.0275` to `0.2825`—over tenfold.
- The cheapest robust point changes from `[.25, .25, 0, 0]` to
  `[.75, .25, .75, .25]` for `[protection, monitoring, decentralization, reserve]`.

The result does **not** prove that these investments work outside this toy model.
It shows that E005's cheap passing point is not stable under one explicit,
plausible change in dependency structure and attack repetition.

## Provisional inference

“Several defenses exist” is not enough. A coexistence architecture needs evidence
that the defenses do not share the same capture root. Independence is a tested
property, not a label.

This motivates a new necessary audit question, not a universal claim:

> What is the maximum joint loss of protection, detection, enforcement, and exit
> capacity under one actor, coalition, credential, supplier, model, or institution?

## Run

```bash
python3 e006_correlated_capture.py > results.json
```

## Next attacks

1. Replace stationary repeated attacks with adaptive policies.
2. Give attacker and defender explicit budgets rather than hand-set costs.
3. Model false accusations and capture of the adjudicator against the weaker side.
4. Add hidden fourth parties and coalition formation.
5. Sample parameter families and report sensitivity, not a single threshold.
6. Compare real separation against nominal exit whose infrastructure shares the
   same operator, credential, power supply, or compute substrate.
