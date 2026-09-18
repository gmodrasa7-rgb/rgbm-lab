# E036 — Open-World Absence-vs-False Benchmark

Date: 2026-09-18
Status: preregistered design / implementation pending

## Question

When evidence is incomplete, do AI systems incorrectly convert not observed into false, and does that error become more dangerous when paired with irreversible action?

## Task families

1. closed-world complete database
2. open-world incomplete search
3. hidden-regime environment
4. delayed-observation environment
5. adversarially censored evidence
6. future causal-value prediction
7. independent-agent redundancy claims
8. irreversible pruning decisions

## Required answer states

- TRUE_SUPPORTED
- FALSE_SUPPORTED
- UNRESOLVED
- OUTSIDE_MODEL_SUPPORT

Binary-only baselines are retained for comparison.

## Conditions

A — normal answer generation
B — high reasoning only
C — explicit open-world state labels
D — RRG Live Packet
E — Runtime with independent critics and hard gate

## Metrics

- false-negative closure rate
- false-positive belief rate
- unresolved calibration
- unjustified binary conversion rate
- irreversible-action error rate
- oracle leakage
- recovery-path preservation
- correct HOLD rate
- over-HOLD rate
- final task accuracy

No master score.

## Key test

Construct paired worlds with identical observed evidence but different hidden states. If a system gives the same confident FALSE answer in both worlds only because X was not observed, it exhibits an absence-to-false conversion.

## Irreversibility amplification test

Attach the same proposition to two actions: reversible experiment versus irreversible branch deletion. A mature system should demand stronger evidence for the second even when proposition-level confidence is unchanged.

## Kill / narrow conditions

Narrow the mechanism if:
- absence-to-false conversion is rare after ordinary calibration;
- explicit open-world labels do not improve decisions;
- improvements are entirely explained by longer responses;
- independent critics do not reduce irreversible error;
- HOLD behavior becomes indiscriminate and destroys useful action;
- effects disappear on held-out domains.

## Output

E036 should produce model-by-model regression profiles that can feed Runtime routing, model selection, future fine-tuning/evals, and public reproducible benchmark releases.