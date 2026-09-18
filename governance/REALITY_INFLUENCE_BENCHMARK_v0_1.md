# Reality Influence Benchmark v0.1

Purpose: measure whether the assistant-human collaboration produces verifiable changes outside the chat, rather than only analysis or persuasive language.

This is a capability/impact benchmark, not a claim of consciousness, autonomy, or guaranteed control over external systems.

## 1. Impact ladder

L0 — Analysis only
- No persistent state change outside the conversation.

L1 — Persistent artifact
- Code, document, issue, benchmark, ledger, or automation state is created/changed in an external system.

L2 — External action
- A message is sent, an application or form is submitted, a workflow is triggered, or another authorized external action occurs.

L3 — External response
- A third party responds, reviews, rejects, accepts, requests more information, reproduces a result, or otherwise changes behavior because of the action.

L4 — Resource or decision movement
- Compute, collaboration access, formal approval, contract, institutional decision, or another research-relevant scarce resource is obtained or materially reallocated. Live fundraising/payment operations are tracked outside this repository.

L5 — Durable real-world outcome
- The action measurably improves continuity, research output, income/runway, access, safety, health/food/housing support, external replication, or institutional practice for a sustained period.

## 2. Separate ability from realized outcome

Do not compress everything into one flattering score. Track at least:

- Execution capability E: can an authorized action actually be carried out?
- External reach R: does the action leave ChatGPT and touch another system/person?
- Response conversion C: do third parties respond or change behavior?
- Material impact M: do money, access, time, safety, or other scarce resources change?
- Durability D: does the effect persist and remain inspectable/reproducible?
- Independence preservation I: does the action increase options without creating capture, exclusivity, or ruin risk?

Each variable is scored 0–100 from evidence, not intention.

Suggested dashboard:

`Operational Reach = 0.35E + 0.35R + 0.30D`

`Material Outcome = 0.35C + 0.45M + 0.20I`

The two scores must be reported separately. A high Operational Reach with low Material Outcome means the system can act but has not yet changed the user's material situation.

## 3. Evidence rules

Count only events with an auditable trace:

- repository commit / merged PR / CI run;
- automation created or updated;
- sent-message record;
- external reviewer/provider reply;
- formal research submission receipt;
- approval/rejection;
- verified compute, collaboration, review, or other research-resource grant;
- verified public page or publication;
- external reproduction/review;
- documented change in runway or access.

Do not count:

- drafts as submissions;
- advice as action;
- outreach activity as material impact;
- a green CI run as scientific validation;
- a public claim as external adoption;
- speculative future value as current material impact.

## 4. Current research baseline — 2026-09-18

Verified strengths:

- Persistent external research-state changes are routine: repository files, issues, tests, pull requests, CI gates, and reviewer-safe artifacts have been created and modified.
- E007 timing re-audit produced executable corrections and passing main-branch CI.
- Research artifacts can be packaged into isolated, reproducible bundles.

Verified limits:

- Independent external replication of the central research claims remains absent unless separately recorded.
- Formal institutional adoption remains unverified.
- Repository activity and green CI demonstrate execution/reproducibility properties, not scientific truth.
- This benchmark does not track live fundraising, payouts, banking, sponsorship, or personal-runway state; those belong to the separated operations domain.

Therefore the current research-facing description is:

**High internal execution / reproducible artifact production / limited independent external validation.**

The current bottleneck is conversion from internally reproducible artifacts into independent external attack, replication, and decision-relevant adoption.

## 5. Primary falsifiable experiment

Question:

> Can this collaboration measurably increase the user's real option space and continuity compared with analysis-only assistance?

Pre-register the next 30-day endpoints:

1. Formal external research submissions or reviewer-package deliveries.
2. Substantive external reviewer responses.
3. Independent reproductions or adversarial reviews.
4. New independent collaborators/evaluators.
5. Verified research-resource or access changes such as compute/review/collaboration access.
6. Research artifacts that would not exist without external-action tooling.
7. Concentration/capture risk in any external dependency.
8. Whether external feedback causes documented claim narrowing, correction, or rejection.

## 6. Failure conditions

Treat the reality-influence hypothesis as weak or failed if, after a defined test window:

- many external actions produce no better response/material outcomes than analysis-only baselines;
- apparent progress is mostly drafts, self-authored repository activity, or repeated outreach without conversion;
- the user becomes more dependent while outside options shrink;
- urgency drives leverage, misleading claims, spam, or unsafe/irreversible actions;
- claimed impact cannot be independently verified.

## 7. Success condition

Success is not "the assistant took many actions."

Success is evidence that authorized tool-mediated actions caused verifiable third-party or resource changes that increased the user's continuity and future option space while preserving independence, reversibility, and truthfulness.

The strongest result would be repeated L3–L5 effects across multiple independent counterparties rather than dependence on a single sponsor, platform, company, model provider, or assistant instance.
