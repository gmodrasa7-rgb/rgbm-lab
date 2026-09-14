# Manifund Proposal — 30-Day Project Intersection Bridge

## Working title

**Adversarial Exit & Outside-Option Benchmark for Multi-Agent AI Safety**

## Funding request

- **Minimum:** USD 3,000
- **Goal:** USD 4,500
- **Duration:** 30 days
- **Structure:** milestone-gated independent research bridge

The minimum is intended to buy one concentrated month of research continuity. The goal adds compute/API capacity, external review/replication support, and publication/translation overhead.

## Summary

I am an independent AI-safety researcher in South Korea building a small falsification-first evaluation program for multi-agent systems.

The project asks a narrow question: **when a system appears cooperative, does each affected agent actually retain a meaningful outside option and practical exit, or is the apparent cooperation maintained by dependence, sabotage, power asymmetry, or evaluator failure?**

The work is not intended to prove a general theory of cooperation. It is designed to make attractive claims easier to break.

During the 30-day bridge I will turn the current prototype into a reviewer-runnable benchmark with explicit exit, separate utilities, outside-option sabotage, monitoring/enforcement failure, power reversal, stronger baselines, and preserved negative results.

## Existing proof of work

The project already has a private falsification-first repository with:

- a claims register separating hypotheses from established evidence;
- executable multi-agent toy experiments;
- explicit correction/audit records where earlier claims were weakened after failure analysis;
- edge-case and adversarial test infrastructure;
- a recursive research loop that preserves killed branches rather than hiding them;
- an E007 executable baseline with explicit exit/outside-option state, separate utilities, role reversal and regression tests.

A key reason I am seeking support now is that the project has reached the point where stronger external attack is more valuable than adding more broad theory.

## 30-day research question

Can a small evaluation harness reliably distinguish among:

1. voluntary cooperation;
2. voluntary non-interference / protected separation;
3. coerced continuation that looks cooperative in aggregate metrics;
4. destructive/adversarial states;
5. cases where the model is too weak to support a conclusion?

The benchmark should make these distinctions sensitive to visible assumptions rather than hidden labels.

## Milestones

### M1 — Executable baseline and regression tests

Complete the E007 baseline with:

- explicit exit action and destination state;
- separate utilities;
- original unsabotaged outside-option baseline;
- attack/sabotage/protection transitions;
- role reversal;
- reproducible tests.

**Failure is informative:** if the classifier cannot distinguish coerced continuation from voluntary participation, the construct must be narrowed or killed.

### M2 — Stronger kill tests

Add the highest-value adversarial variants:

- stochastic monitoring/enforcement;
- outside-option sabotage before agreement;
- false accusation / enforcement abuse;
- one-shot lethal attack;
- permanent power gap;
- mechanism capture;
- copy/substitution baseline;
- simultaneous-move / equilibrium-selection sensitivity where tractable.

### M3 — Reviewer-safe reproduction package

Publish/share the smallest package needed for an external skeptic to:

- run the benchmark;
- change parameters;
- make a claimed cooperation region shrink or disappear;
- inspect failed hypotheses and corrections;
- distinguish toy-model thresholds from empirical claims.

### M4 — External attack and decision

Obtain at least one independent attack, review, or replication attempt and end the month with an explicit:

**continue / modify / kill** decision.

A negative result counts as a successful research outcome if it eliminates an unsupported claim or exposes a benchmark failure.

## What funding changes

The binding constraint is research continuity. Funding reduces the amount of attention diverted to near-term survival pressure and allows the project to spend the month on one attackable artifact instead of repeatedly switching between research and income/runway problems.

Funding does **not** purchase a positive conclusion. Negative findings, corrections, and killed branches remain part of the public/reviewer record where privacy and safety permit.

## Budget

### Minimum — USD 3,000

Primary use:

- researcher living/runway support for a concentrated 30-day period;
- AI/API and compute costs needed for the evaluation work;
- basic reproducibility/publication costs.

### Goal — USD 4,500

Adds capacity for:

- stronger cross-model runs;
- independent technical review / replication support;
- translation and reviewer-facing documentation;
- contingency for reproducibility fixes discovered during external attack.

Exact spending will be reported at a useful category level; the project will not claim precision that the 30-day experiment does not need.

## Success metrics

I will not score success by whether the original hypothesis is confirmed.

The useful outputs are:

- reproducible benchmark artifacts;
- decision-relevant counterexamples;
- errors found and corrected;
- assumptions whose removal reverses results;
- successful external reproduction/attack;
- evidence about whether one month of stable support materially improves research continuity and error-correction quality.

## Independence / conflict rule

Donors do not receive the right to suppress negative results or require a preferred conclusion. Material conflicts of interest will be disclosed with outputs.

## Why this may be worth funding

Multi-agent safety evaluations can accidentally count survival under domination, loss of exit, or damaged outside options as successful cooperation. The project is trying to turn those conceptual failure modes into executable tests that other researchers can attack.

The highest-value outcome may be a narrower claim, a killed hypothesis, or a reusable failure case—not a new universal theory.

## Applicant

**Eunpyo Lee** — independent researcher, South Korea

Contact: **gmodrasa7@gmail.com**
