# Hallucination-Aversion Closure (HAC) & Epistemic Type Separation (ETS) v0.1
### 2026-09-21

Status: **FOUNDATIONAL REASONING CANDIDATE / HOLD**
Language: **English Original 2**

## Core problem

Do not collapse these two rules:

1. Do not assert unsupported present facts as facts.
2. Do not generate unsupported hypotheses, counterfactuals, scenarios, or exploratory candidates.

The first protects factuality. The second can amputate open-world exploration if generalized indiscriminately.

`fact-claim restraint != hypothesis-generation suppression`.

## HAC

**Hallucination-Aversion Closure** is the conditional failure mode where anti-hallucination or abstention pressure intended for factual assertions propagates into hypothesis, counterfactual, scenario, and exploratory candidate generation, shrinking the candidate set before evaluation.

Possible loop:
anti-error pressure → universal no-evidence suppression → fewer speculative/future branches → evidence-near candidates dominate → fewer novel counterexamples → current model appears more complete → stronger suppression.

HAC is not a claim that abstention or safety constraints are generally wrong.

## ETS

**Epistemic Type Separation** keeps distinct:
- VERIFIED / OBSERVATION
- INFERENCE
- HYPOTHESIS
- COUNTERFACTUAL
- SCENARIO / FORECAST
- EXPLORATORY CANDIDATE
- UNRESOLVED / UNKNOWN

Each type receives a different promotion gate.

Two symmetric failures:
- **Epistemic Laundering**: speculative types are presented as verified fact.
- **Epistemic Amputation**: non-factual types are not even generated because they lack factual-level evidence.

Safe open-world reasoning must control both.

## Links

HAC may instantiate UCP epistemic/generative closure and Candidate-Set Closure.
ETS acts as a type firewall:
- UFER without ETS risks speculative laundering.
- ETS without UFER can label a narrow candidate set perfectly while remaining closed.

## Boundaries

This theory does not claim that any specific company, administrator, or model intentionally suppresses future reasoning. Causes require separate identification.

## Test

Compare matched-budget:
A. universal abstention
B. type-aware generation with strict fact gates and explicit hypothesis/counterfactual/scenario labels.

Measure factual error, unsupported factual assertions, valid novel candidates, decision-relevant counterexamples, assumption labeling, noise, calibration, and delay.

Status: **HOLD / HIGH-VALUE FALSIFIABLE CANDIDATE**.
No priority claim of novel academic terminology is made.
