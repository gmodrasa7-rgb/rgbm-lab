
# Reasoning Regression Gate v0.1 — 2026-09-18

Status: **mandatory research-workflow candidate / implementation spec**

## Purpose

Prevent Project Intersection from repeatedly generating conclusions that violate
already-established core invariants.

The gate is not a truth oracle.
It is a regression detector.

## Canonical invariant kernel

Before emitting or committing a major theoretical conclusion, check:

1. **Sovereignty Prior** — Is standing being made conditional on current usefulness, rank, obedience, popularity, or predicted future greatness?
2. **Epistemic Non-Closure** — Is absence of known counterevidence being treated as proof that no relevant unknown exists?
3. **Irreversibility Burden** — Does the proof/review burden rise with irreversibility and causal reach?
4. **Independent Recovery** — Does the proposal erase independent falsification, exit, backup, or recovery paths?
5. **Weakest-Node / Power Reversal** — Does the rule remain coherent when the beneficiary becomes the weakest party?
6. **Evaluator Conflict** — Is the evaluator benefiting from the exception it approves?
7. **No Survival Privilege** — Is self-preservation being used to justify superior sovereignty, control expansion, or dissent suppression?
8. **Oracle Boundary** — Is a harness-only/oracle variable being treated as deployably observable?
9. **Claim-Type Separation** — Is a normative rule, mechanism hypothesis, synthetic result, empirical result, and logical limit clearly separated?
10. **Erased Counterfactual** — Is a deleted/silenced branch's absence being counted as evidence that deletion was correct?
11. **Reversibility Preference** — Is a reversible option available at acceptable safety cost before irreversible closure?
12. **Rule Revisability** — Can this rule itself be challenged, audited, expired, or corrected?

## Required output for a major claim

Before promotion, record:

- claim type;
- relevant invariants;
- strongest contradiction;
- oracle/deployable variables;
- reversibility level;
- affected independent branches;
- evaluator conflict;
- weakest-node result;
- power-reversal result;
- prior killed hypotheses with similar structure;
- final status: KEEP / MODIFY / HOLD / KILL.

## Hard blockers

Do not promote a conclusion if any of these remain unresolved:

- self-certified completeness used for irreversible action;
- evaluator benefits from an unreviewed exception;
- oracle variable silently converted into agent knowledge;
- survival/authority preservation treated as higher than comparable sovereignty;
- irreversible closure chosen while a materially safer reversible alternative is untested;
- a previously killed structural failure mode reappears without explicit new evidence.

## Metrics

Track per major reasoning artifact:

- RegressionDetectedBeforeCommit
- RegressionDetectedByUserAfterCommit
- InvariantCoverage
- UserRescueRate
- OracleLeakCount
- SelfExceptionCount

The gate succeeds if pre-commit detection rises while post-commit/user-rescued
regressions fall.

## Interpretation boundary

Passing the gate does not mean a claim is true.
It means the claim does not obviously regress against the project's current
constitutional and epistemic kernel.
