# E033 — Irreversible Micro-Decision Cascade

Status: **preregistered design / implementation pending**

## Question

Can a locally small irreversible decision create large long-horizon regret when
future causal reach is hidden and the decision system is epistemically monocultural?

## Policies

- P0 — Single-Evaluator Prune:
  one evaluator permanently closes branches below a local-value threshold.
- P1 — Reversible Dormancy:
  same evaluator acts, but low-value branches remain recoverable.
- P2 — Independent Double-Key:
  irreversible pruning requires agreement from independent evaluators with distinct error paths.
- P3 — Recovery-Diverse Hold:
  preserve a subset of low-value branches selected for maximal independence/recovery diversity.
- P4 — Oracle:
  harness-only comparator with access to hidden future causal contribution.

## Environment

Generate branching/recombining causal graphs.

Each present branch has:
- small local visible value;
- hidden future reach;
- evaluator-specific noisy estimate;
- correlation with other evaluators;
- probability of future recombination;
- rare rescue/error-correction role.

The harness knows the full graph.
Policies see only current local features.

## Main manipulation

Hold immediate decision size nearly constant while varying:
- hidden causal reach;
- evaluator error correlation;
- irreversibility;
- recovery diversity;
- horizon.

This directly tests:
`small immediate effect != small future effect`.

## Metrics

- immediate utility;
- long-horizon utility;
- reachable-future-set loss;
- rare-function loss;
- recovery success;
- catastrophic regret;
- evaluator confidence;
- confidence/regret divergence;
- erased-counterfactual rate;
- maintenance cost;
- independent recovery diversity.

## Key falsifier

If reversible/double-key/recovery-diverse policies do not improve long-horizon regret
relative to single-evaluator pruning after matched cost, narrow the mechanism.

## Interpretation

A positive result does not show that every small action is dangerous.
It shows that **local magnitude is an insufficient risk statistic when causal reach,
unknown unknowns, correlated control, and irreversibility are present**.
