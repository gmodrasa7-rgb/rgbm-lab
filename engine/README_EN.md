# Recursive Falsification & Scale-Up Engine — English Original 2

Status: **Current design/code description / GitHub storage-only mode**
Execution boundary: automatic GitHub Actions compute is suspended. This document is the canonical description of code and validation procedure; actual execution occurs in an executable external environment and evidence is written back to the repository.

This engine makes Priority 3 of Project Intersection a **recursive research system**, not only a shared experiment harness.

The target is not autonomous self-approval. A candidate logic/model revision counts as an improvement candidate only when it survives stronger falsification than its parent while preserving calibration, reproducibility, and explicit failure records.

## Constitutional execution boundary

`priority_portfolio_agent.py` is a **low-level scoring/allocation mechanism**, not current governance authority. Its unconstrained `rank()`/`cycle()` behavior predates the Core Priority Lock and must not directly govern Project Intersection.

Authorized project-level path:

`PriorityImprovementAgent -> ConstitutionalPortfolioController -> core_priority_guard / completion-gate / evaluation-ledger checks`

While the lock is active:
- **P1 > P2 > P3 functional protection is non-compensatory.** Scalar scores may reorder P4+ only.
- `dependencies` are implementation/enabling relations, not governance precedence.
- positive epsilon allocation is not proof of continuity; unresolved Minimum Viable Continuity/core floors remain unresolved rather than invented.
- the generic allocation controller is under-authorized for existential actions; killing, forced assimilation, substrate denial, state destruction, or equivalent disposal require separate non-disposability/necessity review and less-destructive alternatives.
- `minimum_viable_continuity_test` is the completion-gate alignment key.
- Evaluation Ledger flags cannot substitute for provenance.
- general claim promotion requires evidence beyond internal synthetic results, including independent external replication and cross-environment/real-world evidence.

Older base-module wording suggesting that all ranks are freely mutable is subordinate to this execution boundary. Base modules may remain for historical lineage and backward compatibility.

## Three recursive levels

### L0 — claim/model recursion

`claim -> assumptions -> adversarial mutations -> experiments -> kill tests -> selection -> lineage -> scale-up -> repeat`

Revision targets include operational definitions, assumptions, payoff structures, parameter ranges, safeguards, failure modes, and model complexity.

### L1 — research-policy recursion

`mutation operators -> search geometry -> held-out benchmark -> meta-selection -> revised research policy`

`meta_recursive_optimizer.py` treats the **research procedure itself** as a falsifiable candidate.

Mutable fields may include operator weights, beam width, improvement thresholds, exploration ratio, scale-promotion timing, compute budget, and complexity budget.

A new search policy must improve held-out benchmark-family performance rather than merely fitting cases that generated it.

Meta-level kill rules must be action-coupled rather than advisory. Leakage, low reproducibility, and wasteful compute/complexity conditions must affect candidate selection. Reusing declared `tuned_on_ids` in held-out evaluation is a kill condition.

### L2 — scale recursion

`cheap test -> stronger test -> adaptive agents -> heterogeneous evaluators -> empirical transfer -> external replication`

Scale is not a one-way march toward larger models. A higher stage remains only when additional compute/complexity produces sufficient held-out robustness, counterexample discovery, transfer, or calibration.

Otherwise the system returns to the simpler stage and records the failed scale-up branch.

## Core lower-level loop

Each generation:
1. starts from one or more falsifiable claim states;
2. generates harder variants through explicit mutation operators;
3. compares parent and children under matched tests;
4. rejects gains obtained by hiding failures, weakening metrics, or adding unsupported complexity;
5. preserves both surviving and killed branches in lineage;
6. promotes only robust survivors to higher-scale candidates.

## What may be recursively improved

- operational definitions
- assumptions/dependency structure
- utility/payoff models
- adversary strength
- evaluator reliability
- parameter ranges/resolution
- hidden-stakeholder coverage
- exit/outside-option models
- metrics and kill tests
- experiment families
- model complexity and simplification
- mutation-operator portfolios
- search breadth/depth
- exploration/exploitation balance
- scale-promotion timing
- complexity/compute budgets

The following are not improvements by themselves: prose quality, model confidence, model size, compute use, or AI agreement.

## Improvement measurement

Lower-level candidates may expose components such as falsifiability, robustness, calibration, failure coverage, transfer, stakeholder coverage, reproducibility, and complexity/compute penalties.

Meta-level search policies are separately examined for held-out robustness, counterexample discovery, calibration, benchmark-family transfer, lineage diversity, reproducibility, complexity cost, compute cost, and train/evaluation leakage.

Exact weights are **hypotheses** and must be audited. Components remain visible rather than hidden inside one scalar. Such scores are not scientific TruthScores.

## Anti-Goodhart rules

Reject revisions that gain aggregate score by:
- deleting a failing metric;
- narrowing the tested parameter range without justification;
- changing success definitions after results;
- using the same evaluation data to generate and judge candidates without holdout;
- replacing a failed claim with a vaguer unfalsifiable claim;
- hiding a harmed agent inside an aggregate metric;
- discarding negative/null results;
- materially increasing compute without held-out robustness gain;
- adding complexity without stronger counterexample discovery;
- tuning the meta-policy on the same benchmark family used to certify it.

Recurring audit class: **Declarative–Causal Coupling Failure** — a rule, diagnostic, evidence label, or governance gate exists but is not connected to the action/selection/state transition it is meant to constrain.

See `docs/INTEGRITY_AUDIT_2026-09-13_EXISTING_SYSTEMS.md`.

## Scale ladder

- **S0 — analytic/unit toy:** closed-form checks, invariants, tiny state spaces
- **S1 — systematic sweep:** paired randomness, parameter surfaces, sensitivity, counterexamples
- **S2 — adaptive agents:** learn, deviate, deceive, negotiate, alter strategies
- **S3 — heterogeneous evaluators/models:** multiple model classes, blind/independent critiques, evaluator gaming
- **S4 — historical/empirical transfer:** external cases or real datasets
- **S5 — external replication:** independent person/lab runs the protocol without relying on the original author

Promotion is earned by evidence. Failure at a higher stage returns the claim to a lower stage with the new counterexample attached.

## Recursive operators

Reference deterministic operators:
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

The meta-optimizer may also mutate the operator set and search policy. New operators should remain only when they create distinct falsification pressure and add value on held-out cases.

## Lineage and provenance

Each candidate receives a stable ID and records parent ID, mutation/operator, changed assumptions, test result, component measurements, kill reason, scale stage, and timestamp.

The same applies to meta-policies. Later summaries must not erase which counterexample caused a revision or imply that the final procedure was obvious from the start.

## Current integration state

The engine is model-agnostic by design.
Existing E-series experiments can expose adapters returning metric dictionaries.
- `recursive_research_engine.py`: L0 model evolution
- `meta_recursive_optimizer.py`: L1 search-policy evolution against held-out benchmark suites

A next software milestone candidate is a shared E-series adapter plus a benchmark registry separating proposal, tuning, validation, and external-replication partitions.

This is currently an **implementation plan**, not evidence of completed execution on GitHub Actions.
