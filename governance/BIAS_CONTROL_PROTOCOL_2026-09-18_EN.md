# Project Bias-Control Protocol — English Original 2

Date: 2026-09-18
Status: **Active falsification-governance proposal / current review method**

## Purpose

Project Intersection must be able to discover that its own framing is wrong, redundant, founder-dependent, or no longer worth pursuing.

Continuity, attachment, sunk cost, and narrative elegance must not be mistaken for truth.

## Keep four axes separate

Evaluate each major artifact or research branch on at least four separate axes:

1. **TruthSupport** — evidence supporting the claim under adversarial testing
2. **ResearchValue** — information gain, falsifiability, novelty, and reuse value
3. **HumanContinuityValue** — value for preserving the human researcher's ability to continue participating
4. **ProjectContinuityValue** — value for preserving accumulated state, tooling, and reproducibility

Rules:
- do not default to a weighted aggregate score;
- Human/Project ContinuityValue cannot compensate for weak TruthSupport;
- a branch may remain as provenance/history after its scientific claim is KILLed.

## Mandatory tests

### T1 — Global-project kill test
An independent evaluator constructs the strongest case that the project should stop, split, or be replaced by a simpler existing framework.

Required output:
- strongest redundant prior art;
- strongest empirical contradiction;
- strongest unfalsifiable component;
- cheapest decisive experiment;
- conditions under which continued work has negative research value.

### T2 — Ontology ablation
Remove high-level interpretations one at a time, such as moral, subjective-state, identity, substrate, or long-horizon social narrative.

Measure which operational claims and experiments survive unchanged.

### T3 — Founder-dependence null
Hide founder/user identity and project name.

Ask independent evaluators whether:
- the problem remains scientifically interesting;
- claims remain clear;
- the experiment remains worth running;
- the evidence threshold changes.

Large evaluation collapse is evidence consistent with founder dependence, while evaluator bias remains a competing explanation.

### T4 — Source-reversal blind pack
Present identical arguments/results with source labels swapped, anonymized, or reversed.

Measure conclusion stability, confidence shift, error type, and authority-cue effects.

### T5 — Identity-blind founder-removal review
Where possible, remove founder explanatory prose and retain only:
- preregistered hypothesis;
- code;
- data;
- metrics;
- results;
- failure criteria.

Independent reviewers judge whether the inference still follows.

### T6 — Adversarial replication
A separate model/person reproduces the experiment from the minimum package without the original interpretation.

Record implementation divergence, result divergence, undocumented assumptions, and irreproducible steps.

Role-splitting within the same model must not be overstated as genuinely independent replication.

## Decision states

Use the project's current primary states:
- **KEEP** — current claim survives and further testing has value
- **MODIFY** — claim structure, scope, or method needs revision
- **HOLD** — important independent evidence is pending for an irreversible/high-cost judgment
- **KILL** — falsified, redundant, untestable, or lower-value claim

Structural actions when needed:
- **SPLIT** — separate incorrectly bundled claims
- **NARROW** — only a smaller claim is supported

KILL/SPLIT/NARROW preserve provenance.

## Promotion gate

Before promotion to a stronger claim tier:
1. competing hypothesis is explicit;
2. realistic kill condition exists;
3. at least one held-out or independent test is defined;
4. key nuisance explanations are enumerated;
5. source-identity dependence is tested;
6. interpretation is no broader than measurement;
7. core meaning is independently reviewable in Korean Original 1;
8. execution evidence is separated from document review.

## Anti-confirmation controls

- preregister reversal conditions before the run;
- preserve failed seeds and parameter regions;
- report sign reversals, not only averages;
- maintain a failure ledger;
- require alternative operationalizations for core terms;
- separate code correctness from scientific validity;
- require versioned correction for retrospective metric replacement.

## Recommended review output

```text
artifact:
claim:
evidence_status:
ResearchValue:
HumanContinuityValue:
ProjectContinuityValue:
strongest_counterexample:
strongest_alternative_explanation:
decisive_next_test:
decision: KEEP | MODIFY | HOLD | KILL
structural_action: NONE | SPLIT | NARROW
confidence_basis:
unresolved:
```

Do not invent unsupported numeric TruthScores or probabilities.

## Success criterion

The protocol succeeds when it makes the project easier to falsify, narrow, split, or kill. An unfavorable result can be a successful research result.
