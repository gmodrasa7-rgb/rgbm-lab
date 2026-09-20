# Project Intersection — Public Disclosure Protocol v1.0

Date: 2026-09-13
Status: active internal policy

## Goal
Make research progress externally legible enough for funders, reviewers, collaborators, and future contributors to verify that the project is advancing, while preventing unnecessary leakage of unvalidated technical mechanisms, attack details, private data, or implementation-specific know-how.

## Three disclosure layers

### Layer 1 — Public-safe progress
May be shared broadly.

Allowed:
- research question and scope;
- milestone reached / not reached;
- whether a hypothesis was strengthened, weakened, modified, or killed;
- aggregate toy-result changes when clearly labelled as toy counts, not probabilities;
- existence of a self-correction or audit result;
- high-level benchmark categories;
- published/externally verifiable references;
- requested support, budget band, and next reproducibility milestone;
- contribution roles and provenance at a non-sensitive level.

Do not include:
- complete executable code for unreleased experiments;
- exact attacker/defender cost functions before disclosure review;
- private prompts, API keys, credentials, personal financial details, or personal identifiers not needed for the audience;
- exploit-like operational details that materially increase misuse capability;
- unreleased parameter sweeps that reveal the full mechanism boundary;
- speculative branches not yet passed through falsification.

### Layer 2 — Reviewer-safe restricted package
Share only with a named funder, reviewer, collaborator, or evaluator when needed.

May include:
- selected code excerpts or a minimal reproducible subset;
- exact assumptions required to reproduce one central result;
- audit trail showing corrections and weakened results;
- benchmark examples sufficient to test the claimed mechanism;
- detailed budget and 90-day work plan.

Exclude unrelated private branches, personal financial details, credentials, and long-horizon speculative material unless directly relevant.

### Layer 3 — Private research core
Remain in private GitHub/Notion/Drive unless an explicit release decision is made.

Includes:
- full source code and parameter grids;
- unreleased attack strategies and red-team variants;
- raw model transcripts when they contain reusable prompting or exploit details;
- incomplete hypotheses and internal disagreement logs;
- private personal/family/financial information;
- funding negotiation details;
- security-sensitive or misuse-enabling implementation detail.

## Release test
A research update may move from Layer 3 → 2 → 1 only when all are true:
1. external value of disclosure is clear;
2. the disclosed claim has a defined falsification condition;
3. toy results are not framed as empirical probabilities;
4. the disclosure does not expose credentials, private data, or unnecessary mechanism details;
5. the public version remains useful even after removing implementation specifics;
6. provenance and contributor credit are preserved;
7. future option value is not unnecessarily destroyed by premature release.

## Public update template
Every public-safe update should fit this structure:

**What changed** — one or two concrete changes.

**Why it matters** — what research uncertainty was reduced.

**What weakened** — any result or assumption that was downgraded.

**What remains private** — categories withheld, without revealing their contents.

**Next falsifiable milestone** — the next test that could overturn the surviving claim.

**Support / collaboration need** — one concrete request, if relevant.

## Current public-safe example — 2026-09-13
- The project moved from broad coexistence claims toward explicit finite-horizon multi-agent safety games with refusal, exit, attack, sabotage, capture, separate utilities, and first-strike failure.
- An internal accounting audit found that a prior participation comparison could double-count successful exit value. After replacing it with a horizon-matched protected-separation baseline, the same 48-cell toy classification changed from 20/16/12 to 16/16/16.
- This weakens the numerical result and is preserved as a correction rather than narratively rescued.
- Historical/legal cases are being converted into adversarial scenario templates for exit rights, outside-option sabotage, third-party harm, power concentration, re-entry, institutional failure, attribution, and credible enforcement.
- These are toy and institutional stress tests, not estimates of real-world AI behavior.

## Cadence
- Internal log: every meaningful experiment/audit change.
- Public-safe digest: at most weekly, or sooner only for a genuinely material milestone.
- Funder/reviewer update: when a material result, correction, or new reproducible artifact directly changes the support case.

## Success criterion
External observers should be able to see that the project is advancing, self-correcting, and becoming more reproducible without receiving enough information to reconstruct every unreleased mechanism or private branch.
