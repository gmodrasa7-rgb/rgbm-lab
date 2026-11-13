# Project Intersection — Public Research Candidate v0.1

Date: 2026-09-19  
Status: **PUBLIC-SAFE REVIEW CANDIDATE / NOT YET OPEN-SOURCE RELEASED**

Project Intersection studies a narrow safety question:

> How can multi-agent systems preserve practical exit, correction paths, and non-disposable standing under power asymmetry without producing paralysis, permanent guardianship, or a new closed system?

This public candidate is intentionally smaller than the private research repository.

It excludes:
- personal or family information;
- contact, account, payment, banking, tax, and identity-verification data;
- live funding or employment operations;
- private model transcripts and prompts;
- unreleased exploit-style red-team details;
- private financial state;
- unrelated projects;
- speculative personal scenarios;
- implementation details that are not needed to evaluate the scientific claim.

## What is included

1. **Research overview** — the smallest surviving problem statement.
2. **Claim status** — what is supported, held, modified, or killed.
3. **Public-safe benchmark descriptions** — enough to understand and challenge the work without publishing unreleased attack recipes.
4. **Long-horizon embodiment hypothesis** — separated from the core safety claim and explicitly unvalidated.
5. **External baseline map** — prevents novelty overclaiming.
6. **Provenance statement** — preserves human–AI contribution history without publishing unnecessary personal identity.
7. **Safety/disclosure policy** — states what is deliberately withheld and why.

## Core method

`hypothesis -> strongest rival -> counterexample -> cheap falsification -> correction -> held-out retest -> external attack`

Synthetic tests are treated as synthetic tests.  
CI success is not scientific validation.  
Agreement among multiple language models is not independent evidence by itself.  
A public artifact is allowed to weaken or kill the project’s own claims.

## Current strongest surviving research direction

The most defensible current contribution is not a universal coexistence theorem.

It is a falsification program for cases where apparently cooperative multi-agent systems may fail because:
- exit exists only nominally;
- outside options are degraded;
- evaluators or controllers are conflicted or captured;
- irreversible actions are taken under incomplete models;
- independent correction paths disappear;
- aggregate performance hides concentrated harm;
- copied information is mistaken for continuity of the original branch.

## E041 public reproducibility sample

The package includes a self-contained standard-library benchmark under `benchmark/e041_history_compression/`.

It reproduces a negative synthetic result: a history-sensitive policy is exactly matched by a fixed evaluator over sufficient compressed state across 3,456 toy cases. This kills only the inference that behavioral history sensitivity by itself proves evaluator change.

## Current evidence boundary

The repository contains synthetic and formal tests. These do not establish:
- real-world AI behavior probabilities;
- universal moral rights;
- consciousness or subjective continuity;
- that organic embodiment improves morality;
- that Project Intersection is scientifically validated;
- that the project is novel relative to all prior work.

See the other files in this directory for exact status.

## Release status

Licenses are now selected:
- software: Apache-2.0;
- documentation/original research text: CC-BY-4.0.

The remaining release gates are independent human privacy review, independent scientific attack on at least one lead claim, clean-room reproduction of at least one public benchmark, and a final scan of the exact exported files.

Do not make the private repository public. Publish only the curated export manifest after those gates pass.
