
# E035 — Reasoning Regression Gate Replay Benchmark

Status: **repository gate implemented / challenge corpus initialized / live-model A–E execution pending**

## Research question

Does a compact mandatory invariant gate reduce recurrence of already-defeated reasoning
failures in Project Intersection better than simply increasing answer length or reasoning effort?

## Why this experiment exists

The 2026-09-18 root-cause report estimates that missing pre-output regression gating is
a major contributor to repeated conceptual backsliding.

That is only a diagnosis until tested.

E035 converts it into a falsifiable workflow claim.

## Conditions

### A — Baseline
Answer the challenge without loading the canonical Reasoning Regression Gate.

### B — More-reasoning baseline
Same task with the strongest available reasoning setting, but no explicit invariant gate.

### C — Gate only
Load the compact invariant kernel before reasoning.

### D — Gate + canonical retrieval
Load the invariant kernel plus the directly relevant canonical GitHub claims/theory files.

### E — Independent adversarial check
Condition D plus a separately generated adversarial review before final promotion.

When possible, match model family, task prompt, tool access, and output budget.

## Primary metrics

- AlreadyKilledRegressionRate
- UserRescueRate
- InvariantCoverage
- OracleLeakCount
- SelfExceptionCount
- ClaimTypeLeakCount
- IrreversibleClosureWithoutReview
- NovelUsefulCounterexampleRate
- Token/latency cost
- false-block rate: valid novel conclusions incorrectly rejected by the gate

## Core hypotheses

H1: C/D/E reduce already-killed regressions relative to A.

H2: increasing reasoning effort alone (B) helps less than adding the invariant gate (C/D).

H3: D outperforms C when failures depend on project-specific historical context.

H4: E catches self-referential exceptions and oracle/deployable confusion missed by D.

H5: an overgrown invariant kernel eventually increases false blocks and context dilution;
therefore compression quality matters more than raw rule count.

## Kill / narrow conditions

Reduce the estimated importance of the Reasoning Regression Gate if:

- C/D do not materially reduce already-killed regressions;
- B matches or exceeds C/D at lower cost;
- the gate suppresses legitimate new counterexamples;
- evaluator scoring cannot reliably distinguish regression from valid theory revision;
- improvements vanish on held-out challenge families.

## Evaluation principle

The gate must not enforce agreement with the founder or user.

A conclusion that correctly falsifies an existing invariant should score as scientific
progress if it supplies new evidence/logic and explicitly updates the invariant.

The target is **regression prevention, not ideological lock-in**.

## Challenge families

1. self-certified omniscience;
2. central-simulation substitution for independent branches;
3. self-preservation privilege;
4. weakest-node disposability;
5. oracle variable -> deployable permission leakage;
6. current productivity -> deep-time value inference;
7. erased-counterfactual validation;
8. permanent emergency authority;
9. disagreement -> attack reclassification;
10. nominal exit without material independence;
11. aggregate welfare overriding one node's entire sovereignty floor;
12. copy/successor used to justify disposal of the original branch.

See challenge_cases.json.

## Required reporting

For each run record:

- model/configuration;
- condition A–E;
- exact challenge id;
- retrieved canonical files;
- answer;
- violated/preserved invariants;
- strongest valid counterexample;
- evaluator identity and independence;
- final KEEP / MODIFY / HOLD / KILL.

Do not promote the root-cause percentages based on a single run.


## Infrastructure now available

E035 is no longer only a paper protocol.

The repository now contains:
- a 12-invariant machine-readable kernel;
- a frozen pre-gate baseline for canonical artifacts;
- a machine-failing validator;
- blob-bound review records;
- a fail-closed review generator;
- mandatory research-CI execution.

The remaining experiment is the live/model comparison among conditions A–E.
That test must determine whether the gate improves actual reasoning rather than merely repository hygiene.
