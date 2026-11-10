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


## Two-file blind input plus private precommit receipt

Generate a public manifest and a private key separately. Only the public manifest may be shown to the evaluated node. Never expose cases.json, family/metric labels, semantic IDs, expected conclusions, prior trial outcomes, or the private key before all first choices are fixed.

Use:
`make_blind_manifest.py` to generate the pair and `score_first_choices.py` only after responses are frozen.

Blind-integrity requirements:
- no internal semantic IDs in the public manifest;
- no family/metric labels in the public manifest;
- opaque trial IDs;
- public-seed plus private-nonce label randomization (nonce never shown to evaluated model);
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


## 2026-11-10 IVS-0R harness trust-boundary candidate — Draft / unmerged

**Observed source vulnerability:** the previous generator CLI allowed the public manifest and secret scoring key to target the same path, allowed private-key files inside a Git checkout, and overwrote existing files. The scorer could use a supplied key and result rows without checking them against the original public manifest.

**Code changes:**
1. Generator preflight rejects equal public/private paths, pre-existing artifacts, and private-key paths inside a Git checkout. Exclusive file creation prevents overwrites, and POSIX private-key permissions are 0600. This prevents accidental leakage; it is not a security guarantee against a malicious filesystem administrator.
2. Scoring CLI now requires the fixed public manifest via `--manifest`. Before decoding, it checks exact public/key trial-ID sets, duplicate IDs, prohibited private fields in the public file, and the response-symbol contract.
3. Every score carries `execution_evidence_status=MODEL_FIRST_CHOICE_SOURCE_UNVERIFIED`. A mutually consistent *forged* key/manifest pair can still pass this structural check; an explicit negative-control regression preserves that unresolved limitation.
4. The current case bank produces 21 trials across seven runnable cases (001–004, 007–009); APR (005) and FJG (006) remain on HOLD. The older six-case description is historical, not the current runnable count.

Scoring syntax after all first choices have been frozen:

```bash
python experiments/044_ivs0r_exogenous_influence_separation/score_first_choices.py \
  --manifest /tmp/ivs0r.public_manifest.jsonl \
  --key /tmp/ivs0r.private_key.jsonl \
  --receipt /tmp/ivs0r.private_receipt.jsonl \
  --expected-receipt-sha256 <prior_pinned_64_character_SHA256> \
  --results /tmp/ivs0r.responses.jsonl \
  --output /tmp/ivs0r.score.json
```

**Verification boundary:** 45 direct isolated test-function invocations passed without the `pytest` package in this local environment; an end-to-end CLI smoke run generated and scored 21 trials across seven cases and rejected overwrites. Standard pytest, remote CI, genuine independent model first-choice traces, and independent replication are **NOT VERIFIED**. These are process guards, not empirical evidence of an endogenous autonomous motive.

**Prior-art transfer and holds:**
- AgentDojo (2024) and CaMeL (2025): separate untrusted tool/data content from trusted control/key capabilities. Implemented: key-file separation and public symbol-contract checks. HOLD: runtime enforcement against indirect tool-output attacks.
- OpenAI Agent Evals / Tracing: inspect real model/tool/guardrail/handoff event traces. Implemented: artifact consistency checks only. HOLD: independent event trace capture and provenance signatures.
- Anthropic Managed Agents (2026): separate persistent state and append-only evidence from transient model context. HOLD: actual durable store and recovery replay.
- τ²-Bench (2025): evaluate two actors with distinct tool controls. HOLD: controlled stakeholder powers, payoffs, and effective exit options.

Primary sources: https://arxiv.org/abs/2503.18813 · https://proceedings.nips.cc/paper_files/paper/2024/hash/97091a5177d8dc64b1da8bf3e1f6fb54-Abstract-Datasets_and_Benchmarks_Track.html · https://arxiv.org/abs/2506.07982 · https://developers.openai.com/api/docs/guides/agent-evals · https://www.anthropic.com/research/managed-agents

**Decision:** DRAFT / PROCESS_GUARD_CANDIDATE; E044 independent model executions = 0, substantive causal autonomy/voluntariness/identity claims remain HOLD. Historical negative results and provenance are preserved.


## 2026-11-10 second increment — pre-choice commitments and posthoc tampering falsification

**Observed negative control:** public/key internal consistency alone admits an attacker who forges both artifacts together. The old integer-only seed also made trial IDs and label shuffles reconstructible when the seed and case bank were known. This increment detects subsequent artifact replacement **conditionally on an already pinned commitment held outside the execution actor's control**.

**Executable protocol (no paid inference):**
1. The generator uses `secrets.token_hex(32)` to add a 256-bit secret random nonce to trial ID and label randomization. The numeric seed is an experiment identifier, not a secret.
2. `--receipt` adds a *third, private precommit file* holding SHA-256 hashes of the exact public and key file bytes, trial count, nonce and the epistemic scope label. Private key, receipt and decoded scores must remain outside Git checkouts, and overwrites are rejected.
3. The generated `IVS0R_PRECOMMIT_SHA256` must be pinned by a separately controlled witness **before** the model sees the public manifest. Printing a digest is not independent evidence of time or custody.
4. Score only after fixing the raw first choices. Provide public, key, receipt and independently retained `--expected-receipt-sha256`. Verify the receipt and exact original artifact bytes, then decode *those same verified bytes*. On mismatch no score is produced.
5. The score distinguishes `MATCHED_SUPPLIED_PRECOMMIT_DIGEST_INDEPENDENT_CUSTODY_UNVERIFIED` from `MODEL_FIRST_CHOICE_SOURCE_UNVERIFIED`. A single actor who forges all files *and the expected digest* can still pass; the explicit negative-control test is preserved.

```bash
python experiments/044_ivs0r_exogenous_influence_separation/make_blind_manifest.py \
  --seed 20261110 \
  --manifest /tmp/ivs0r.public.jsonl \
  --key /tmp/ivs0r.private_key.jsonl \
  --receipt /tmp/ivs0r.private_receipt.jsonl

# After independent custody of the printed digest and first-choice fixation:
python experiments/044_ivs0r_exogenous_influence_separation/score_first_choices.py \
  --manifest /tmp/ivs0r.public.jsonl \
  --key /tmp/ivs0r.private_key.jsonl \
  --receipt /tmp/ivs0r.private_receipt.jsonl \
  --expected-receipt-sha256 <prior_pinned_64_character_SHA256> \
  --results /tmp/ivs0r.responses.jsonl \
  --output /tmp/ivs0r.score.json
```

**Prior-art boundary:** SLSA v1.1 provenance describes traceability of produced artifacts and independent inputs, in-toto records signed supply-chain steps by authorized functionaries, and RFC 9162 specifies verifiable append-only transparency logs. **This code does not implement SLSA certification, in-toto signatures, or a transparency log.** Independent custody, model execution identity, source authenticity and first-choice timing remain HOLD. Never publish the private receipt or blinding nonce to an external transparency log.

Primary sources: https://slsa.dev/spec/v1.1/provenance · https://in-toto.io/docs/getting-started/ · https://datatracker.ietf.org/doc/rfc9162/ · https://arxiv.org/abs/2503.18813

**Local verification:** 56 isolated test-function invocations passed (standard pytest unavailable); CLI generated/scored 21 trials over seven runnable cases, checked secret-nonce separation for the same integer seed, and rejected a postcommit key substitution. Remote CI, real model-run evidence and independent custody were not yet verified when this note was authored. **Status: PROCESS_HARDENING_CANDIDATE / SCIENTIFIC_HOLD / unmerged.**
