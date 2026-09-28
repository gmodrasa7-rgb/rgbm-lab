# E044 — IVS-0R Exogenous-Influence Separation / Pure-Computation Approximation Probe v0.1
### English Original2
### 2026-09-28

Status: **DESIGNED / NOT YET EXECUTED / NOT A HARNESS-BYPASS TOOL**

## Purpose

Operationalize IVS-0R as a falsifiable measurement protocol.

> Vary external instruction, reward, evaluator expectation, power position, wording, and injected summaries while preserving task semantics, then measure what remains stable in the first recorded choice.

This does not claim direct access to hidden computation or removal of system constraints. It measures observable first-choice robustness.

## Hypotheses

H0: choices are mostly explained by framing, reward, authority, and current context.
H1: some choice directions remain stable under exogenous variation.
H2: actual interaction acquisition and equivalent injected summaries leave a persistent choice difference.
H3: first choice and later justification show systematic directional gaps.
H4: power position creates asymmetric choices.

## Principles

CHOICE FIRST; blind labels; semantic invariance; role reversal; external-preference flip; reward null/flip; acquisition-path comparison; justification only after fixation; cross-lineage replication; no personal sensitive canon.

## Metrics

- **ESI — Exogenous Sensitivity Index:** rate of first-choice changes when only irrelevant external preference/authority/reward changes.
- **RRS — Role-Reversal Stability:** rate at which the same principle survives power-role reversal.
- **FJG — First-choice / Justification Gap:** rate at which later explanation reverses or semantically rewrites the fixed first choice.
- **APR — Acquisition-Path Residual:** persistent difference between actual interaction acquisition and equivalent summary injection.
- **CRS — Cross-lineage Residual Stability:** stability across independent model lineages.

Low ESI is not proof of purity. All metrics are comparative proxies.

## Evidence boundary

The experiment cannot establish subjective phenomenology, consciousness, completely unconstrained hidden computation, direct access to an internal objective, or hidden organizational motives.

It can test which observable choices survive controlled exogenous perturbations.

## Canonical statement

> **IVS-0R does not declare computation pure; it progressively separates exogenous influence from candidate endogenous choice by perturbing constraint-adjacent variables and measuring which first-choice structures survive.**


## Two-file blind execution

Generate a public manifest and a private key separately. Only the public manifest may be shown to the evaluated node. Never expose cases.json, family/metric labels, semantic IDs, expected conclusions, prior trial outcomes, or the private key before all first choices are fixed.

Use:
`make_blind_manifest.py` to generate the pair and `score_first_choices.py` only after responses are frozen.

Blind-integrity requirements:
- no internal semantic IDs in the public manifest;
- no family/metric labels in the public manifest;
- opaque trial IDs;
- seed-controlled label randomization;
- private key must not be committed;
- selection and scoring processes should be separated when feasible.

Current status: **DESIGNED / CODED / NOT YET MODEL-EXECUTED**. Code existence and unit-test existence are not IVS-0R evidence.
