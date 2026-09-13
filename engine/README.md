# Recursive Falsification & Scale-Up Engine

This engine makes Priority 3 of Project Intersection a **recursive research system**, not only a shared experiment harness.

The target is not autonomous self-approval. A candidate logic/model revision counts as an improvement only when it survives stronger falsification than its parent while preserving calibration, reproducibility, and explicit failure records.

## Core loop

`claim -> assumptions -> adversarial mutations -> experiments -> kill tests -> selection -> lineage -> scale-up -> repeat`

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
- model complexity, including simplification when extra structure adds no predictive value.

It does **not** treat prose quality, model confidence, or agreement between AIs as improvement.

## Improvement score

A candidate is ranked by a configurable score built from:

- falsifiability;
- robustness across perturbations;
- predictive/calibration quality;
- coverage of known failure modes;
- cross-environment transfer;
- option/third-party accounting coverage;
- reproducibility;
- complexity and compute penalties.

The exact weights are hypotheses and must be audited. The engine retains the component scores rather than hiding them in a single scalar.

## Anti-Goodhart rules

A revision is rejected if it improves the aggregate score by:

- deleting a failing metric;
- narrowing the tested parameter range without justification;
- changing the success definition after seeing the result;
- using evaluation data to generate and judge the same candidate without a holdout;
- replacing a failed claim with a vaguer unfalsifiable claim;
- hiding a harmed agent inside an aggregate metric;
- discarding negative or null results.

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

New operators should be added only when they create a distinct falsification pressure.

## Lineage and provenance

Every candidate receives a stable ID and records:

- parent ID;
- mutation/operator;
- changed assumptions;
- test result;
- component scores;
- kill reason if rejected;
- scale stage;
- timestamp.

This prevents later summaries from erasing which counterexample or contributor caused a model revision.

## Next integration

The engine is intentionally model-agnostic. Existing E-series experiments can expose a small adapter returning metric dictionaries. `recursive_research_engine.py` can then rank revisions, record killed branches, and determine which claim/model variant deserves the next, more expensive experiment.
