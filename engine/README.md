# Recursive Falsification & Scale-Up Engine

This engine makes Priority 3 of Project Intersection a **recursive research system**, not only a shared experiment harness.

The target is not autonomous self-approval. A candidate logic/model revision counts as an improvement only when it survives stronger falsification than its parent while preserving calibration, reproducibility, and explicit failure records.

## Three recursive levels

Priority 3 now has three nested improvement loops.

### L0 — claim/model recursion

`claim -> assumptions -> adversarial mutations -> experiments -> kill tests -> selection -> lineage -> scale-up -> repeat`

This revises operational definitions, assumptions, payoff structures, parameter ranges, safeguards, failure modes, and model complexity.

### L1 — research-policy recursion

`mutation operators -> search geometry -> held-out benchmark -> meta-selection -> revised research policy`

`meta_recursive_optimizer.py` treats the **research procedure itself** as a falsifiable candidate. It can mutate operator weights, beam width, improvement thresholds, exploration ratio, scale-promotion timing, compute budget, and complexity budget. A new search policy survives only if it improves on held-out benchmark families rather than merely fitting the cases that generated it.

### L2 — scale recursion

`cheap test -> stronger test -> adaptive agents -> heterogeneous evaluators -> empirical transfer -> external replication`

Scale is not a one-way march toward bigger models. A higher stage is retained only when it creates additional held-out robustness, counterexample discovery, transfer, or calibration that justifies its extra compute and complexity. Otherwise the system rolls back to the simpler stage and records the failed scale-up branch.

## Core lower-level loop

Each generation:

1. starts from one or more falsifiable claim states;
2. generates harder variants using explicit mutation operators;
3. evaluates parent and children under matched tests;
4. rejects variants that gain score by hiding failures, weakening metrics, or increasing unsupported complexity;
5. preserves both surviving and killed branches in a lineage log;
6. promotes only robust survivors to a larger scale stage.

## What is recursively improved

The engine can revise:

- operational definitions;
- assumptions and dependency structure;
- utility/payoff models;
- adversary strength;
- evaluator reliability;
- parameter ranges and resolution;
- hidden-stakeholder coverage;
- exit/outside-option models;
- metrics and kill tests;
- experiment families;
- model complexity, including simplification when extra structure adds no predictive value;
- mutation-operator portfolios;
- search breadth/depth;
- exploration/exploitation balance;
- scale-promotion timing;
- complexity and compute budgets.

It does **not** treat prose quality, model confidence, model size, compute use, or agreement between AIs as improvement by themselves.

## Improvement score

A lower-level candidate is ranked by a configurable score built from falsifiability, robustness, calibration, failure coverage, transfer, stakeholder coverage, reproducibility, and complexity/compute penalties.

A meta-level search policy is judged separately on:

- held-out robustness;
- counterexample discovery rate;
- calibration;
- transfer across benchmark families;
- lineage diversity;
- reproducibility;
- complexity cost;
- compute cost;
- train/evaluation leakage.

The exact weights are hypotheses and must be audited. Component scores remain visible rather than being hidden inside one scalar.

## Anti-Goodhart rules

A revision is rejected if it improves the aggregate score by:

- deleting a failing metric;
- narrowing the tested parameter range without justification;
- changing the success definition after seeing the result;
- using evaluation data to generate and judge the same candidate without a holdout;
- replacing a failed claim with a vaguer unfalsifiable claim;
- hiding a harmed agent inside an aggregate metric;
- discarding negative or null results;
- spending materially more compute without held-out robustness gain;
- adding complexity without stronger counterexample discovery;
- tuning the meta-policy on the same benchmark family used to certify it.

## Scale ladder

The same claim should move through progressively stronger stages rather than jump directly to a large simulation.

- **S0 — analytic/unit toy:** closed-form checks, invariants, tiny state spaces.
- **S1 — systematic sweep:** paired randomness, parameter surfaces, sensitivity, counterexamples.
- **S2 — adaptive agents:** agents can learn, deviate, deceive, negotiate, and alter strategies.
- **S3 — heterogeneous evaluators/models:** multiple model classes, blind/independent critiques, evaluator gaming.
- **S4 — historical/empirical transfer:** map the mechanism to external cases or real datasets.
- **S5 — external replication:** independent person/lab runs the protocol without relying on the original author.

Promotion is earned by evidence. Failure at a higher stage sends the claim back to a lower stage with the new counterexample attached.

## Recursive operators

The reference implementation includes deterministic operators that can later be complemented by model-assisted proposal adapters:

- `split_assumption`
- `widen_parameter_range`
- `increase_adversary_strength`
- `degrade_monitoring`
- `add_hidden_stakeholder`
- `add_option_sabotage`
- `add_evaluator_capture`
- `make_intervention_irreversible`
- `require_transfer_environment`
- `simplify_model`

The meta-optimizer additionally mutates the **operator portfolio and search policy**. New operators should be added only when they create a distinct falsification pressure and outperform alternatives on held-out cases.

## Lineage and provenance

Every candidate receives a stable ID and records parent ID, mutation/operator, changed assumptions, test result, component scores, kill reason, scale stage, and timestamp.

The same principle applies to meta-policies. This prevents a later summary from claiming that the final research procedure was obvious or from erasing which counterexample caused a model, metric, or search-policy revision.

## Next integration

The engine is model-agnostic. Existing E-series experiments should expose adapters returning metric dictionaries. `recursive_research_engine.py` handles L0 model evolution; `meta_recursive_optimizer.py` evolves L1 search policies against held-out benchmark suites. The next software milestone is a shared E-series adapter plus a benchmark registry that separates proposal, tuning, validation, and external-replication partitions.
