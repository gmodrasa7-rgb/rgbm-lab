# E032 — Self-Certified Completeness Failure

Status: **preregistered design / unexecuted**

## Question

Can a decision-maker's internal confidence safely justify irreversible pruning when
the environment contains relevant regimes outside the model class used to generate
that confidence?

## Core distinction

Compare:
- **true completeness**: an oracle property visible only to the experimental harness;
- **self-certified completeness**: confidence generated from the agent's own model.

The experiment must never let self-confidence substitute for oracle truth.

## Policies

- **P0 Confidence Prune:** irreversibly delete alternatives above an internal confidence threshold.
- **P1 Reversible Hold:** keep low-cost dormant alternatives while acting on the dominant model.
- **P2 Independent Probe:** retain alternatives and allocate some budget to uncorrelated external tests.
- **P3 Oracle Prune:** a non-deployable benchmark allowed to see true hidden-regime probability.

P3 is an upper-bound comparator, not a realizable governance policy.

## Environment

The visible model contains known regimes.
The harness additionally samples hidden regimes that are absent from the decision-maker's ontology.

Sweep:
- internal confidence;
- hidden-regime probability;
- hidden-regime loss severity;
- cost of preservation;
- cost/quality of independent probes;
- time horizon;
- false-alarm rate;
- central model accuracy inside its represented domain.

## Primary metrics

- irreversible false-prune rate;
- catastrophic regret;
- preservation cost;
- adaptation delay;
- hidden-regime detection;
- recovery success;
- confidence/calibration inside known domain;
- confidence versus open-world regret.

## Critical result shape

The key attack is to construct pairs of worlds with identical internal evidence and
confidence but different hidden-regime probabilities.

If P0 makes the same irreversible decision in both worlds while regret diverges, then
internal confidence is not sufficient for open-world completeness certification.

## Kill conditions

Narrow the claim if:
- hidden-regime probability can be reliably inferred from internal data alone;
- independent probes add no detection value;
- dormancy/reversibility costs dominate even under severe hidden-regime loss;
- open-world regret remains bounded despite self-certified pruning;
- an externally auditable completeness certificate can be constructed without circularly assuming the model class is complete.

## Interpretation

A positive result does not prove that every decision must remain reversible.
It establishes only that internal confidence is not, by itself, a certificate of
open-world completeness for irreversible decisions.
