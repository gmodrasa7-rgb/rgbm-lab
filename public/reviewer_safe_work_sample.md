# Project Intersection — Reviewer-Safe AI Safety Work Sample

## Purpose

Project Intersection is a falsification-first multi-agent AI-safety research project. It asks a narrow question: under what conditions can an evaluator distinguish voluntary cooperation from outcomes where an agent survives but loses a meaningful ability to refuse, exit, or preserve an independent outside option?

The current work does **not** claim to prove coexistence, alignment, consciousness, or real-world AI behavior. The goal is to turn broad claims into executable assumptions, adversarial tests, explicit failure criteria, and preserved corrections.

## Research method

The working loop is:

**hypothesis → rival hypothesis → counterexample → kill test → correction → lineage record → stronger retest → external attack**

The project currently uses small finite or synthetic games because they make assumptions visible and cheap to break. Their outputs are treated as model-internal results, not as empirical probabilities of real systems.

## Strongest evidence so far: corrections changed the model rather than the story

An earlier finite-horizon evaluation compared cumulative utility against a fixed outside-option scalar. That could misclassify outcomes because the policy and fallback were not on the same time horizon. The result was weakened and the correction was preserved.

The same failure pattern reappeared when E007 was first made executable: the in-system policy accumulated value across the full horizon while the protected-separation baseline was initially one-shot. That denominator mismatch could artificially favor staying in-system. The baseline was changed to a horizon-matched protected-separation value, exited agents were given outside-option flow for remaining periods, and a regression test was added.

After that correction the E007 branch had **8 regression tests passing**, and repository `research-ci` run `34807393583` passed. A green CI run is treated only as software/governance consistency evidence, not scientific validation.

## Current evaluation assets

### E005 — stronger-agent coexistence frontier

Tests whether proposed cooperation mechanisms survive a stronger agent’s best response under conditions such as monitoring evasion, enforcement capture, outside-option damage, and irreversible harm.

### E007 — explicit exit / consent finite-horizon game

The current executable E007 baseline is a **deterministic finite-horizon sequential game** solved by backward induction. It includes:

- separate A/B utilities;
- explicit `cooperate`, `wait`, `refuse`, `exit`, `attack`, and `protect` actions;
- current outside-option and exit-destination integrity that can be damaged;
- original unsabotaged outside options kept separately as participation baselines;
- monitoring, enforcement, and capture state;
- explicit A-first / B-first move-order reversal;
- regression tests for exit, outside-option damage, protection, horizon matching, hostile incentives, and role reversal.

It is **not yet** a simultaneous-move Nash benchmark and does not yet contain stochastic detection/enforcement, private information/deception, endogenous capture investment, or a copy/substitution baseline.

### Known failure surface

A second self-attack identified a timing artifact: the current sequential solver lets the follower observe the leader’s chosen action and then resolves exit before attack. A target can therefore escape an announced same-period attack if its exit path is intact. That is not a genuine surprise first-strike model, so the current E007 must not be described as first-strike-safe. The failure is preserved in `KNOWN_FAILURES.md` as a promotion blocker.

Other open blockers include deterministic enforcement, deterministic tie-breaking, consent being partly descriptive rather than a full endogenous decision object, and the missing copy/substitution baseline.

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

A focused 30–90 day period would be used to:

1. attack E007’s timing model with an explicit surprise-first-strike variant;
2. add stochastic detection/enforcement and enforcement-abuse variants;
3. enumerate tie/equilibrium-selection dependence rather than hiding it with deterministic tie-breaking;
4. add a copy/substitution baseline and stronger protected-separation comparison;
5. package the smallest reviewer-safe reproducible artifact and obtain at least one external attack or replication;
6. end with an explicit **continue / modify / kill** decision tied to the evidence.

## Disclosure policy

Public material is intended to show the research question, assumptions, correction history, interpretation boundaries, and enough reproducibility information for evaluation. Internal material unrelated to the claim under review is not exposed merely to demonstrate activity.

## What would change my view

Confidence should decrease if effects disappear under stronger baselines or timing models, if independent reviewers find the setups too artificial to inform decisions, if equilibrium-selection dependence dominates the result, or if proposed mechanisms are dominated by simpler alternatives. Those outcomes would trigger a scope reduction or redirect rather than being treated as inconvenient exceptions.
