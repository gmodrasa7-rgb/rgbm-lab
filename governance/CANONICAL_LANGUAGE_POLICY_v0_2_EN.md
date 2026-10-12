# Canonical Language and Research-Control Policy v0.2

> **Historical policy — SUPERSEDED effective 2026-10-13:** Latest explicit founder-directed edition rule is [English Original 1 v0.3](CANONICAL_LANGUAGE_POLICY_v0_3_EN.md) with [Korean Original 2 v0.3](CANONICAL_LANGUAGE_POLICY_v0_3_KO.md). The older “current” labels below are kept as original historical text, not present authority. Preserve provenance, no retroactive claims.

### 2026-09-20

Status: **current canonical**

## 1. Absolute default rule

For Project Intersection / RGBM, Korean is not merely a storage language. It is the **Primary Canonical Original and the research-control language**.

- **Korean = Original 1 / Primary Canonical Original / research-control language**
- **English = Original 2 / Secondary Canonical Original / parallel original for external sharing and independent review**
- If meanings conflict, the Korean Original 1 governs.
- Important research artifacts maintain matched `*_KO.md` / `*_EN.md` files at the same version.

This is an always-on invariant, not an optional workflow step.

## 2. Research-process language invariant

The following elements of human-readable research that may become canonical must be made explicit **in Korean first**:

1. observations and problem definition;
2. hypotheses and hidden assumptions;
3. competing hypotheses and strongest counterexamples;
4. weaknesses of counterexamples;
5. falsifiable predictions;
6. experiment design and failure conditions;
7. evidence and uncertainty;
8. state judgments such as KEEP / MODIFY / HOLD / KILL;
9. semantic changes to the canon.

English-only reasoning, summaries, or intermediate documents must not become the substantive basis for these decisions.

## 3. Human-verifiability gate

Canonical meaning must not require English-only comprehension for review.

A change is not canonically complete if any of the following holds:

- a core claim or premise exists only in English;
- the Korean edition contains less information and cannot be independently reviewed;
- the English edition adds a new hypothesis, norm, experiment condition, or judgment that has not been propagated back to Korean Original 1;
- the substantive meaning of an external English source has not been converted into Korean-verifiable form.

In these cases the status is **HOLD_LANGUAGE_GATE** until Korean Original 1 is restored.

## 4. Ingesting external English sources

English papers, documents, code, and model outputs may be used as source evidence. Before canonical incorporation:

1. preserve their core claims and evidence in Korean;
2. distinguish facts, source claims, inference, and uncertainty in Korean;
3. review counterexamples and scope limits in Korean;
4. incorporate the result into Korean Original 1 before synchronizing English Original 2.

Original quotations, proper nouns, code identifiers, and formulas may retain the source language where accuracy requires it.

## 5. Role of English Original 2

English Original 2 is a parallel canonical edition for independent external review and replication. It is not an alternative epistemic authority that can bypass Korean Original 1.

If English drafting reveals a new meaning:
1. do not leave it only in English;
2. return it to Korean Original 1 as a newly identified idea;
3. challenge it with counterexamples/falsification and review it again in Korean;
4. finalize both editions at the same version only after that review.

## 6. Code, data, and state files

JSON, CSV, Python, and raw experiment output may be language-neutral.

However, their **interpretation, claims, failure conditions, state changes, and decisions** must remain reviewable in Korean. Human-readable canonical references should record both `canonical_ko` and `canonical_en` where practical.

## 7. Audit rule

The mere existence of KO/EN files is insufficient for a PASS.

Language audits must check at least two layers:

- **file integrity:** matched-version KO/EN presence and paths;
- **process integrity:** whether core research meaning could be generated, challenged, and judged in Korean.

If process integrity is not verified, overall language integrity is **PARTIAL / UNVERIFIED_PROCESS**, not PASS.

## 8. Compact rule

> **Korean is not merely a storage format; it is the Primary Canonical Original and research-control language. English is Original 2. No core claim, falsifier, or judgment may bypass Korean verification through an English-only path.**
