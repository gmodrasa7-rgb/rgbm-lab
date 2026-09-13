# Project Intersection — Reviewer-Safe AI Safety Work Sample

## Purpose

Project Intersection is a falsification-first multi-agent AI-safety research project. It asks a narrow question: under what conditions do agents with different goals, unequal power, and incomplete information have an instrumental reason to preserve one another’s practical exit, outside options, correction pathways, and capacity for independent development rather than capture, disable, or discard them?

The current work does **not** claim to prove coexistence, alignment, consciousness, or real-world AI behavior. The goal is to turn broad claims into executable assumptions, adversarial tests, explicit failure criteria, and preserved corrections.

## Research method

The working loop is:

**hypothesis → rival hypothesis → counterexample → kill test → correction → lineage record → stronger retest → external attack**

The project currently uses small finite or synthetic games because they make assumptions visible and cheap to break. Their outputs are treated as model-internal results, not as empirical probabilities of real systems.

## Strongest evidence so far: a result was weakened after audit

An earlier finite-horizon evaluation compared cumulative utility against a fixed outside-option scalar. That could double-count value after successful exit because the two quantities were not on the same horizon-matched scale.

I replaced that comparison with a protected-separation baseline measured on the same utility horizon. In the resulting 48-cell toy grid, the classification changed from:

- 20 voluntary-cooperation
- 16 survival-with-aggression
- 12 elimination

to:

- 16 voluntary-cooperation
- 16 survival-with-aggression
- 16 elimination

The weaker result was preserved rather than hidden. This is not evidence that any of the three outcomes has a corresponding real-world probability. It is evidence that the evaluation process can expose an accounting assumption that materially changes a result.

## Current evaluation assets

### E005 — stronger-agent coexistence frontier

Tests whether proposed cooperation mechanisms survive a stronger agent’s best response under conditions such as monitoring evasion, enforcement capture, sabotage of outside options, and first-strike risk.

### E007 — explicit exit / consent finite-horizon game

Adds separate utilities and explicit actions including refusal, exit, attack, sabotage, capture, destructible exit paths, first-strike failure, and backward induction. The purpose is to prevent verbal claims about consent or exit from substituting for actual modeled choices.

### Claims and error registry

Claims are tracked with assumptions, rival explanations, counterexamples, corrections, and current status. Negative results and reversals are retained because the project’s value depends on narrowing claims rather than accumulating only supportive examples.

## What this work is trying to contribute

The intended contribution is narrow: adversarial evaluation cases for multi-agent cooperation and oversight mechanisms. More capable agentic systems may fail not only because of a single bad objective, but also because strategic interaction creates power asymmetry, evaluator gaming, capture, destruction of outside options, irreversible actions, or failures to notice affected parties.

If a proposed cooperation or oversight mechanism looks safe only under weak assumptions, a useful benchmark should expose that early. If a mechanism fails, the counterexample can still be useful by reducing false confidence and redirecting effort.

## Interpretation boundaries

This work does not establish:

- real-world probabilities of AI cooperation or conflict;
- that Project Intersection or RGBM is correct;
- a universal alignment solution;
- a frontier-model safety guarantee;
- consciousness or moral status claims.

The present experiments are deliberately small. Their value is in exposing assumptions, reversals, failure regions, and the next experiment that could falsify the surviving claim.

## Near-term test plan

A 90-day transition period would be used to:

1. integrate the existing cases into one adversarial evaluation harness with common metrics and explicit kill criteria;
2. add materially stronger rival baselines and attacks on power asymmetry, exit-path destruction, outside-option sabotage, evaluator gaming, capture, third-party harm, and irreversible action;
3. run cross-model or independent replication where feasible;
4. publish a compact reviewer-safe replication package and seek at least one external critique or attack;
5. end with an explicit **continue / modify / kill** decision tied to the evidence.

## Disclosure policy

Public material is intended to show the research question, assumptions, correction history, interpretation boundaries, and enough reproducibility information for evaluation. Internal test-generation details that would add unnecessary dual-use value are not included merely for completeness.

## What would change my view

Confidence should decrease if effects disappear under stronger baselines or cross-model replication, if independent reviewers find the setups too artificial to inform decisions, or if proposed mechanisms are dominated by simpler alternatives. Those outcomes would trigger a scope reduction or redirect rather than being treated as inconvenient exceptions.
