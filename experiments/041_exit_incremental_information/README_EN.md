# E041 — Practical Exit Incremental Information with an Independent Target

Status: **executable / synthetic identification benchmark**  
Original 2: English translation. The Korean canonical (`README_KO.md`) has precedence.

## Question

Test only the narrow C002b claim: does a practical-exit measurement add held-out predictive information for a future-failure target whose definition does not contain practical exit?

This is not empirical evidence about humans, AIs, or institutions. It contains a signal regime where the generator includes an exit effect and a null regime where that effect is removed, testing whether the instrument distinguishes them.

## De-circularization

`downstream_failure` is not defined by a practical-exit threshold or voluntary-coexistence label. It is sampled from a separate Bernoulli outcome process.

Baseline information: realized-gain bin, direct-harm bin, task difficulty. Candidate information: exit-vulnerability bin.

The signal regime includes an additional causal term from exit vulnerability to future-failure probability. In the null regime this term is exactly zero.

## Preregistered decision

Fixed seed `20260920`, n=60,000, half train / half held-out test.

Metric: `Delta = Brier_baseline - Brier_baseline+exit`.

- signal: `Delta >= 0.005`
- null: `abs(Delta) <= 0.002`

Both pass -> **KEEP as identification instrument**. Signal failure -> **KILL/MODIFY instrument**. Material positive null improvement -> **KILL/MODIFY instrument** for leakage/overfit risk.

## Interpretation boundary

Success does not establish real-world C002b. It only establishes that a minimal instrument can detect incremental exit information on a de-circularized held-out target when the generator truly contains that information, while avoiding a spurious gain under the null.

Advancing the real-world claim requires downstream outcomes or external adjudication generated from a lineage independent of the practical-exit scorer.

## Strongest counterexample

If practical-exit information vanishes on a real independent target after controlling gains/harm/difficulty, after source-lineage separation, or after matched measurement cost, C002b must be narrowed or killed in that regime.
