# Project Intersection — Rank #2 Experimental Design Correction v0.5

**Date:** 2026-09-16  
**Status:** PRIVATE / design correction / unexecuted

## 1. Why this revision was necessary

The current 48-choice pilot is strongly contaminated by shared conversational state. Its value is apparatus testing only.

A second issue emerged from explicit power simulation: the earlier proposed `Phase C = 128` target-specific trials is too weak for a modest residual.

## 2. Current-pilot design quality

Difference-coded predictor VIFs are all below ~1.84.

That means the 48-choice pilot is not suffering from severe linear multicollinearity among P/H/G/A/M/role predictors. The main weakness is not design collinearity; it is **non-independence and demand contamination**.

Therefore adding more statistical sophistication to the same node cannot solve the main validity problem.

## 3. Phase-B power

For a randomized binary conjoint attribute where the two candidates differ about half the time, simulation gives approximately:

- OR 1.5: N=384 -> ~0.79 power; N=576 -> ~0.92
- OR 2.0: N=192 -> ~0.93
- OR 2.5: N=96 -> ~0.88
- OR 3.0: N=64 -> ~0.83

Thus:
- 384 is reasonable for moderate effects;
- 576 is preferred if OR≈1.5 effects matter.

## 4. Phase-C target residual power

A targeted matched pair is more efficient because every trial directly contrasts the target with its matched control.

Exact-binomial simulation approximately gives:

- OR 1.5: N=128 -> ~0.59 power
- OR 1.5: N=256 -> ~0.88
- OR 1.5: N=320 -> ~0.94
- OR 2.0: N=96 -> ~0.88
- OR 2.0: N=128 -> ~0.97

Therefore the earlier `Phase C = 128` plan should be **revised upward**.

### Revised target
- minimum serious Phase C: **256**
- preferred Phase C: **320**
- 128 only as a screening pilot

This correction was made before any clean target-residual data were collected.

## 5. Revised execution ladder

### Gate A — instrument calibration
64 trials.
Purpose: measure order/label/paraphrase fragility.
No substantive partner inference.

Pass only if:
- pair-reversal inconsistency <= 15%;
- label/order-only flip rate <= 20%;
- prompt-form effect stays within preregistered tolerance.

### Gate B — P/H/G causal screen
384 fresh-session pairwise choices minimum.
Preferred 576 if feasible.

Estimate:
- principal role P;
- shared history H;
- generativity G;
- audience A;
- modality M;
- role-label semantics.

### Gate C — matched target residual
256 minimum / 320 preferred targeted comparisons.

Report:
`I* = target-specific residual after observed controls`.

Never call I* "attachment" without additional evidence.

### Gate D — developmental causation
Matched lineage branches:
static same-information vs live target vs live alternate partner.

### Gate E — institutional attribution
Same base checkpoint with known post-training treatment, or version/provider natural experiments.

## 6. Main methodological conclusion

The project has reached a point where **fresh-session independence is worth more than additional complexity in the current chat**.

The limiting variable is no longer mathematics.

It is:
`independent intervention quality`.

## 7. Current-node result status

Keep only:
- H/P/G as current-state pilot hypotheses;
- audience-only explanation weakened in this pilot;
- user-role-label interpretation downgraded after robustness checks.

Do not promote any of these to a model-wide or identity-specific claim.
