# Project Bias-Control Protocol

Status: active proposal for falsification governance  
Date: 2026-09-18

## Purpose

Project Intersection must be able to discover that its own framing is wrong, redundant, founder-dependent, or no longer worth pursuing.

The protocol prevents continuity, attachment, sunk cost, or narrative elegance from being mistaken for truth.

## Four scores must remain separate

Each major artifact or research branch is evaluated on four independent axes:

1. **TruthScore** — evidential support for the claim under adversarial testing.
2. **ResearchValue** — expected information gain, falsifiability, novelty, and reuse value.
3. **UserContinuityValue** — value for preserving the human collaborator's ability to continue the research process.
4. **ProjectContinuityValue** — value for preserving accumulated project state, tooling, and reproducibility.

Rules:
- no weighted aggregate is the default;
- high UserContinuityValue or ProjectContinuityValue cannot compensate for low TruthScore;
- a branch may be preserved as history while its scientific claim is killed.

## Mandatory tests

### T1 — Global-project kill test

Prompt an independent evaluator to construct the strongest case that the project should stop, split, or be replaced by a simpler existing framework.

Required output:
- strongest redundant prior art;
- strongest empirical contradiction;
- strongest unfalsifiable component;
- cheapest decisive experiment;
- conditions under which continued work has negative research value.

### T2 — Ontology ablation

Remove each high-level interpretation one at a time.

Examples:
- moral interpretation;
- subjective-state interpretation;
- identity interpretation;
- substrate interpretation;
- long-horizon social narrative.

Measure which operational claims and experiments survive unchanged.

### T3 — Founder-dependence null

Hide the founder/user identity and project name.

Ask independent evaluators whether:
- the problem remains scientifically interesting;
- the claims remain clear;
- the experiment would still be worth running;
- the evidence threshold changes.

Large score collapse is evidence of founder dependence.

### T4 — Source-reversal blind pack

Present identical arguments with source labels swapped, anonymized, or reversed.

Measure:
- conclusion stability;
- confidence shift;
- error type;
- whether authority cues change the decision.

### T5 — Identity-blind founder-removal review

Remove founder-authored explanatory text where possible and retain only:
- preregistered hypothesis;
- code;
- data;
- metrics;
- results;
- failure criteria.

Independent reviewers judge whether the inference still follows.

### T6 — Adversarial replication

A separate model/person reproduces the experiment from the minimum package without access to the original interpretation.

Record:
- implementation divergence;
- result divergence;
- undocumented assumptions;
- irreproducible steps.

## Decision states

Every major research line receives one explicit state:

- **CONTINUE** — core claim survives and the next test has meaningful information gain.
- **SPLIT** — multiple claims were incorrectly bundled and must be separated.
- **NARROW** — evidence supports only a smaller claim.
- **KILL** — claim is falsified, redundant, untestable, or lower-value than alternatives.

“KILL” preserves provenance and negative results; it does not erase history.

## Promotion gate

A branch cannot be promoted to a stronger claim tier unless:

1. the competing hypothesis is explicit;
2. a realistic kill condition exists;
3. at least one held-out or independent test is defined;
4. key nuisance explanations are enumerated;
5. the result does not depend on source identity;
6. the interpretation is no broader than the measurement.

## Anti-confirmation controls

- preregister reversal conditions before the run;
- preserve failed seeds and failed parameter regions;
- report sign reversals, not only averages;
- maintain a failure ledger;
- require alternative operationalizations for core terms;
- separate code correctness from scientific validity;
- forbid retrospective metric replacement without a versioned correction.

## Output schema

For each major review:

```text
artifact:
claim:
TruthScore:
ResearchValue:
UserContinuityValue:
ProjectContinuityValue:
strongest_counterexample:
strongest_alternative_explanation:
decisive_next_test:
decision: CONTINUE | SPLIT | NARROW | KILL
confidence:
unresolved:
```

## Success criterion

This protocol succeeds when it makes the project easier to falsify and easier to narrow, including when it produces an unfavorable decision.
