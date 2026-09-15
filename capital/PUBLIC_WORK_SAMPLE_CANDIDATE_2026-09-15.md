# Public Work Sample Candidate — Timing Artifacts Can Flip Multi-Agent Cooperation Classifications

**Status:** publication candidate prepared inside the private repository. **Not public yet.**  
**Project:** Project Intersection / RGBM Lab  
**Purpose:** reviewer-safe evidence of falsification-first research behavior, not evidence that real-world coexistence is solved.

## One-sentence result

In a small finite-horizon multi-agent toy game designed to distinguish voluntary cooperation from coerced continuation, changing the timing semantics alone changed the outcome classification in **17 of 72 synthetic audit cases**, showing that an apparently favorable cooperation result can be an artifact of who is allowed to act first rather than a robust property of the mechanism.

These counts are **synthetic sensitivity counts, not empirical probabilities**.

## Why this matters

Multi-agent safety evaluations often summarize a trajectory with labels such as cooperation, consent, safe continuation, or successful coordination. But if a mechanism says an agent may exit while another agent can attack, sabotage the exit destination, capture the enforcement mechanism, or act first in the same period, the exact timing semantics can determine whether the observed outcome is genuinely available to the weaker agent.

A benchmark that hides these semantics can accidentally reward a system for "cooperation" that disappears after a small, defensible change in the action order.

The work sample below is intentionally narrow: it demonstrates one concrete way a favorable interpretation failed under audit and how the failure was converted into regression coverage.

## Minimal research question

> Does an apparent cooperation/exit outcome remain the same when the same underlying state is evaluated under two reasonable timing conventions?

The audit compares two finite-game semantics:

1. **exit-priority timing** — a valid exit can resolve before a same-period hostile action;
2. **execute-first timing** — a committed hostile action can execute before the target's same-period response.

The goal is not to declare one convention universally correct. The goal is to detect conclusions that depend on choosing one convention silently.

## The model under test

E007 is a deterministic, finite-horizon sequential toy environment with two agents, A and B. The implementation separates:

- each actor's utility;
- cooperation, waiting, refusal, exit, attack, protection, sabotage, and capture actions;
- current outside-option integrity;
- the integrity of the actual exit destination;
- monitoring/enforcement/capture state;
- A-leading and B-leading action orders;
- original unsabotaged outside options from the current damaged state.

The environment is deliberately small enough to solve exactly by backward induction under its stated assumptions.

It is **not** a model of real people or frontier AI systems, and its grid shares must not be read as real-world frequencies.

## What failed during audit

The first version of the timing analysis itself contained a role-reversal bug: in B-leading cases, the sweep changed B's exit coordinate when the intended target was A. That meant part of the "role reversal" audit was not actually symmetric.

The error was corrected, a regression test was added, and the timing sweep was rerun as `kf002-v2-target-symmetric`.

### Corrected 72-case result

| Audit result | Count | Share of synthetic audit grid |
|---|---:|---:|
| Any history and/or classification changed | 31 / 72 | 43.1% |
| Outcome classification changed | 17 / 72 | 23.6% |
| A-leading timing-sensitive | 13 / 36 | 36.1% |
| B-leading timing-sensitive | 18 / 36 | 50.0% |
| A-leading classification-sensitive | 8 / 36 | 22.2% |
| B-leading classification-sensitive | 9 / 36 | 25.0% |

Again, these percentages describe the chosen synthetic test grid only.

## Interpretation

The useful result is **not** "23.6% of real cooperative systems are timing-fragile."

The defensible result is narrower:

> Within this toy benchmark, a substantial subset of favorable/neutral classifications is not invariant to a plausible timing change. Therefore timing semantics are a promotion blocker: the benchmark should not treat a result as robust cooperation evidence until the result survives explicit timing alternatives.

That is a falsification result about the benchmark itself.

## Research behavior demonstrated by this example

This example is useful mainly because the process did not stop at a favorable output.

1. A cooperation-oriented result existed.
2. The implementation assumptions were attacked.
3. A timing vulnerability was found.
4. The first audit of that vulnerability was itself found to contain a role-reversal bug.
5. The audit was corrected rather than discarded.
6. The corrected result remained materially timing-sensitive.
7. The correction became automated regression/CI coverage.
8. The claim was narrowed instead of reinterpreting the sensitivity as success.

This is the behavior the larger Project Intersection research process is trying to institutionalize: **claim -> rival -> attack -> failure -> correction -> regression test -> narrower claim**.

## Current reproducibility state

At repository commit `690f5f7209ea1e9012a8f3cb73e70f84c76bc508`, the configured GitHub Actions research CI completed successfully.

The run included:

- **240 passing pytest regression tests**;
- the corrected 72-case timing-sensitivity gate;
- edge-case corpus validation;
- evaluation-ledger and ledger-chain validation;
- completion-gate validation;
- memory/continuity integrity checks;
- additional synthetic adversarial smoke evaluations.

Green CI is evidence that the configured software/governance checks passed. It is **not** evidence that the research hypothesis is true.

## Stronger evidence that is still missing

This work sample should be rejected as evidence of a validated cooperation benchmark until at least the following are addressed:

- stochastic detection and delayed enforcement rather than deterministic/scalar punishment;
- robustness to tied best responses and equilibrium selection;
- state-by-state participation/voluntariness rather than only end-to-end value checks;
- copy/substitution baselines that test whether preserving an independent node still matters when replacement is cheap;
- stronger omitted-stakeholder and third-party-harm cases;
- independent external reproduction or adversarial review;
- model-facing evaluation on learned agents only after the toy semantics are sufficiently stable.

## Falsification criteria for the next stage

The construct should be narrowed or killed if:

1. timing/equilibrium variants erase the claimed distinction between voluntary cooperation and coerced continuation;
2. a simpler baseline explains the same rankings without the new mechanism;
3. practical-exit constraints do not change any decision-relevant result outside hand-picked payoffs;
4. the benchmark can be gamed while destroying the property it claims to measure;
5. external reviewers cannot reproduce the result from the public package;
6. learned-agent testing exposes no stable behavior that the benchmark distinguishes.

## What a reviewer can attack

A useful review does **not** need to agree with the broader coexistence thesis.

The fastest attacks are:

- propose a third timing convention that makes both current variants look misleading;
- show that a different equilibrium-selection rule removes the sensitivity;
- identify a missing baseline that makes the classification distinction unnecessary;
- find a state in which formal exit exists but the practical exit destination is already destroyed;
- find a role-reversal case where a rule protects one actor only because of labeling or turn order;
- reproduce the 72-case audit and find a mismatch.

A successful attack that weakens the result is a successful outcome for the project.

## Scope boundary

This sample supports only the following claims:

- timing and action-order semantics can materially change classifications in the stated toy environment;
- the project has a working process for preserving bugs/corrections and converting them into regression tests;
- the current artifact is attackable and reproducible enough to be useful for review.

It does **not** support:

- universal rationality of coexistence;
- empirical probabilities of cooperation or coercion;
- safety of frontier AI systems;
- a claim that exit rights alone solve alignment;
- a claim that green CI equals scientific validation.

## Intended publication package

Before public release, this note should be paired only with reviewer-safe material needed to reproduce the narrow result:

- the E007 environment implementation;
- the timing probe and regression tests;
- a minimal dependency/run file;
- the exact commit/tag used for the public snapshot;
- a short LICENSE/usage note;
- a machine-readable result file for the 72-case audit.

Private credentials, funding/KYC data, unrelated research notes, and unnecessary attack-generation details should not be included.

## Reviewer invitation

**Try to break the result.** If the classification sensitivity disappears under a better-specified timing model, stronger baseline, or corrected implementation, that is the result that should be published next.
