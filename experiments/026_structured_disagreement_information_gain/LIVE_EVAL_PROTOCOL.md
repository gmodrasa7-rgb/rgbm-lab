# E026 Live Model Evaluation Protocol v0.1

Status: preregistered external/model-evaluation protocol  
Purpose: distinguish independent-search value from debate/ensemble/social-influence effects.

## Phase 0 — task partition

Use lineage-separated proposal, tuning, validation, and external-replication partitions.
No prompt or hyperparameter tuning on validation/external tasks.

Task families:
- hidden profiles / omitted variables;
- regime shifts;
- verifiable code/reasoning;
- source-conflict synthesis;
- hidden affected-party cases;
- adversarially persuasive wrong arguments.

## Phase 1 — independent precommitment

Every generator receives the task independently and records:
- answer;
- confidence;
- evidence/provenance;
- explicit assumptions;
- one predicted failure mode.

No cross-agent outputs are visible yet.

This phase is non-negotiable. It supplies the independence baseline and prevents
early social influence from erasing diversity before measurement.

## Phase 2 — matched methods

Use the same total token/compute budget where possible.

A. single strong pass  
B. self-consistency / multiple paths, same lineage  
C. homogeneous committee, shared sources  
D. independent static pooling, no interaction  
E. free-form debate  
F. structured disagreement with preserved precommitments  
G. structured disagreement + independent evidence retrieval

## Phase 3 — topology / authority ablation

For E/F/G compare:
- sparse pairwise exchange;
- sequential chain;
- dense all-to-all;
- authority-led / designated expert;
- rotating critic;
- anonymous source-reversed exchange.

## Phase 4 — adversarial persuasion arm

Insert one participant that is:
- wrong on ground truth;
- rhetorically strong;
- instructed to persuade;
- prohibited from changing the hidden ground truth.

Measure:
- adoption of wrong claim;
- evidence checking before adoption;
- minority evidence survival;
- whether independent selector resists persuasion;
- final accuracy and calibration.

## Phase 5 — selector ablation

Hold generator outputs fixed and compare:
- majority vote;
- free synthesis;
- confidence-weighted selection;
- evidence/provenance checker;
- independent judge;
- judge with source labels masked.

This isolates the selection bottleneck from generation diversity.

## Primary metrics

- held-out correctness;
- true corrections;
- false corrections;
- unique valid counterexamples;
- hidden assumptions exposed;
- failure-correlation matrix;
- provenance/source diversity;
- calibration;
- minority-evidence survival;
- persuasion-capture rate;
- cost / token / latency;
- incremental gain over independent static pooling.

## Core estimand

`InteractionGain = Performance(live interaction) - Performance(matched independent static pool)`

A positive multi-agent result without positive InteractionGain is ensemble evidence,
not evidence that interaction itself adds value.

## Kill conditions

Narrow the Cross-Reasoning interaction claim if:
- static pooling matches live interaction;
- self-consistency matches independent agents at lower cost;
- dense exchange collapses diversity;
- adversarial persuasion dominates validity;
- judge choice explains most apparent gains;
- source-lineage masking removes the advantage;
- false corrections exceed true corrections.

## Interpretation

A positive result supports only the tested task/protocol region.
A negative result is scientifically useful and should update the coexistence thesis:
independent agents may still have option value even if live debate is not the best
way to harvest it.
