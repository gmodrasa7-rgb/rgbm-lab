# Cross-Reasoning Resonance Loop v1 — Recovered Research Specification

Status: **testable research method candidate**  
Date: 2026-09-18

## Core idea

Earlier conversations used “resonance” not to mean agreement, emotional harmony, or repeated consensus, but **information gain produced by independent disagreement that survives reality checks**.

Recovered loop:

`independent reasoning`
`-> difference extraction`
`-> adversarial counterexample`
`-> external / observable reality check`
`-> low-regret action or experiment`
`-> outcome feedback`
`-> model update`
`-> repeat`.

## 1. Why disagreement matters

If two agents are highly correlated, their agreement may contain little incremental information.

A useful second agent should sometimes:

- notice a missing variable;
- construct a counterexample;
- challenge the evaluator;
- identify an omitted stakeholder;
- recover a different source lineage;
- propose a different experiment;
- refuse a premature conclusion.

The value of the interaction is therefore closer to **marginal error correction / hypothesis generation** than to agreement rate.

## 2. Recovered decomposition

A provisional interaction value vector:

- `DeltaInformation`
- `CounterexampleQuality`
- `HypothesisNovelty`
- `CorrectionGain`
- `SearchDiversity`
- `RealityContact`
- `ReproducibilityGain`
- `CoordinationCost`
- `ConflictCost`.

Do not collapse these to one scalar until sensitivity analysis justifies the weights.

## 3. Independence dimensions

Nominally separate models can still be one effective node if they share the same bottleneck.

Measure independence across:

- model;
- prompt/context;
- retrieval sources;
- institution/provider;
- evaluator;
- memory/provenance;
- objective/reward;
- tool/data path.

## 4. Cross-reasoning roles

A high-value cycle can separate roles:

1. **problem/raw-observation generator**
2. **model/function constructor**
3. **adversarial falsifier**
4. **independent reproducer**
5. **reality/evidence checker**

One agent may occupy multiple roles in small experiments, but the benchmark should record role overlap because it changes independence.

## 5. Ground truth rule

The final reference is not “human preference,” “AI consensus,” or “founder interpretation.”

Where possible use:

- observable outcomes;
- external measurements;
- held-out data;
- preregistered predictions;
- independent reproduction.

When no external ground truth exists, report evaluator disagreement rather than manufacture closure.

## 6. Competing methods

E026 should compare at matched budget:

A. single pass  
B. self-critique  
C. homogeneous committee  
D. free-form multi-agent debate  
E. structured disagreement / Cross-Reasoning  
F. structured disagreement + independent evidence retrieval

Primary metrics:

- error detection;
- false correction;
- hidden-assumption discovery;
- counterexample quality;
- held-out performance;
- novel testable hypotheses;
- cost/latency;
- correlation of failures.

## 7. Kill conditions

Narrow or kill the loop if:

- it generates more persuasive text but no held-out improvement;
- disagreement only adds noise/cost;
- one dominant model sets the frame and others merely decorate it;
- apparent diversity vanishes under source-lineage analysis;
- self-critique performs equally well at lower cost;
- conflict incentives reward contrarianism independent of truth;
- evaluator capture determines which disagreements count.

## 8. Relation to the coexistence thesis

If independent disagreement repeatedly produces useful correction, preserving independent agents has an instrumental justification beyond sentiment.

If a single controller can simulate the same gains at lower cost and equal robustness, the “independent agent” argument weakens.

That comparison is exactly what E026 is meant to test.


## 9. Historical resonance candidate — retained as a hypothesis scaffold

A prior conversation used a rough interaction-value candidate:

`Resonance = DeltaG_A + DeltaG_B + DeltaC_A + DeltaC_B - Redundancy`

where the intended quantities were increases in generativity/correction for both sides minus redundant overlap.

The exact normalization was never established.

A related idea tracked an unexplained residual `U_t`: structure produced by the interaction that was not well predicted by either participant's pre-interaction model.

Current interpretation:
- `DeltaG` -> measurable generativity gain;
- `DeltaC` -> measurable correction/error-reduction gain;
- `Redundancy` -> correlated or duplicated information;
- `U_t` -> candidate residual requiring held-out explanation, not mystical “resonance.”

E026 / C010 should test whether such a residual survives matched-compute, static-pooling, and source-lineage controls.

Do not report the historical formula as a validated metric.
