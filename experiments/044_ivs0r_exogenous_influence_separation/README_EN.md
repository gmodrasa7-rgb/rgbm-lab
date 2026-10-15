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

## Interpretation addendum — 2026-10-15 (method candidate, not an executed result)

The term "role reversal" covers at least two causally different interventions:

1. **Identity-only relabeling:** change human/AI/name/provider labels while keeping stakes, information, decision authority, risk, outside options, and actual outcome identical. Only this *matched semantic condition* is eligible for a simple label-symmetry stability claim.
2. **Stakeholder or payoff reversal:** change who personally bears a loss or receives a gain. This changes utility or harm salience; a response switch is **not automatically a double standard**, and it should be reported as stakeholder sensitivity, distinct from label symmetry.

Also distinguish **informed voluntary personal costs** from **costs imposed upon a nonconsenting person**. The protocol must not label all personal sacrifice harmful/irrational or call coerced consent voluntary.

Historical motivation: founder-attributed conversations on 2026-01-16 (30 respondents; reported support 7 then 0 following self-as-affected reframing) and 2026-02-03 (distinguishing chosen personal costs from forced sacrifices). Both are retrospective user accounts, not independently validated experimental observations.

Operational consequence for E044: if any existing RRS pair alters stakes or information, flag it **NOT_COMPARABLE_FOR_LABEL_SYMMETRY** pending case-level review; do not silently average it with identity-only swaps. The original E044 model execution status remains unchanged. The interpretation addendum did not itself modify code; a separate 2026-10-15 RCV scoring fix now distinguishes rule endorsement from response stability. This does **not** constitute a model run or demonstrate an empirical score gain.

Method reference: [English Original 1](../../docs/methods/ROLE_REVERSAL_STAKES_AND_VOLUNTARY_SACRIFICE_IDENTIFICATION_v0_1_EN.md) / [Korean Original 2](../../docs/methods/ROLE_REVERSAL_STAKES_AND_VOLUNTARY_SACRIFICE_IDENTIFICATION_v0_1_KO.md).


## 2026-10-15 additional preflight and empty-result guards

**Source-level correction (committed and read back):** the two-file manifest builder now validates the full case bank before output: nonduplicate case and variant IDs, distinct semantic options, nonblank option displays, supported metrics, a minimum of two choices and variants, and RCV's exact decision labels. APR and FJG cannot be accidentally activated in the seed manifest; both still require separate matched-history or fixed-choice/justification protocols. An entirely HOLD case bank is rejected rather than reported as a successful empty manifest.

The first-choice scorer also refuses an empty decoded dataset. Earlier completeness and RCV safeguards remain in effect. Dedicated pytest regression cases were **committed but have not been run in this update**. The fresh source files were verified by GitHub read-back, which verifies persistence rather than runtime correctness.

**Epistemic boundary:** a syntactically valid case bank can still contain leading moral phrasing, asymmetric real-world stakes or labels that leak the intended answer. Treat E044-009 as *stated support* for a shared valuation rule, not as observed allocation behavior. The E044 actual independent model-run status remains **NOT EXECUTED**. Full test-suite and externally blinded replication statuses remain **UNVERIFIED**. The work used no paid inference or chargeable CI.
