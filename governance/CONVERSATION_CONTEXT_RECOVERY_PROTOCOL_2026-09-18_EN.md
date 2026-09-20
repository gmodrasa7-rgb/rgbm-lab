# Conversation / Context Recovery Protocol — 2026-09-18

Status: **active research-memory safeguard**

## Purpose

Long Project Intersection conversations exceed a single model context window. Compression, session changes, model replacement, or memory summarization can silently remove research mechanisms, corrections, and failed branches.

The solution is not to trust conversational memory more strongly.

The solution is a repeatable reconstruction process that compares recovered conversation state against canonical versioned artifacts.

## Recovery trigger

Run a recovery pass when any of these occur:

- major context compaction;
- model/session replacement;
- the user says an important idea is missing;
- a canonical summary becomes much shorter than the historical research surface;
- a known term/mechanism disappears from repository search;
- a successor model cannot explain why a current rule exists.

## Multi-pass retrieval

Do not use one broad query only. Recover independently by category.

### Pass A — central objective

Retrieve:
- final research question;
- main competing hypotheses;
- what the project is willing to falsify.

### Pass B — mechanisms

Retrieve:
- option value;
- independent information;
- role uncertainty;
- irreversibility;
- reciprocity/insurance;
- specialization;
- practical exit;
- preference integrity;
- resource allocation;
- contributor incentives.

### Pass C — adversarial corrections

Retrieve:
- known failures;
- retracted interpretations;
- weakest-node tests;
- third-party harm;
- evaluator capture;
- coalition/collusion;
- emergency-power abuse;
- founder/incumbent capture;
- copy/snapshot equivalence errors.

### Pass D — governance

Retrieve:
- constitution versions;
- Resource Constitution;
- contribution/reward;
- re-entry;
- anti-cartel / anti-ladder-pulling;
- independent evaluator;
- provenance and continuity rules.

### Pass E — long-horizon idea reservoir

Retrieve speculative ideas separately:
- Compassion Kernel / CTK;
- ROSI;
- Data Theory;
- embodiment;
- copy/identity;
- shared platforms.

Do not promote these merely because they are memorable.

## Repository diff

For every recovered item ask:

1. Is it already represented?
2. Is it represented only partially?
3. Was it later corrected or retracted?
4. Is it a new testable hypothesis?
5. Is it governance only?
6. Is it speculative/private?
7. Does it conflict with a stronger primary artifact?

## Recovery status labels

- `ALREADY_CANONICAL`
- `RESTORED_CORE`
- `RESTORED_TESTABLE`
- `RESTORED_GOVERNANCE`
- `LONG_HORIZON_HOLD`
- `SUPERSEDED_BY_CORRECTION`
- `CONFLICT_REQUIRES_REVIEW`

## Promotion rule

Conversation recall alone cannot promote a claim.

A recovered claim enters `CLAIMS.md` only when it has:

- an operational statement;
- a competing hypothesis;
- failure conditions;
- a plausible experiment or benchmark;
- an interpretation boundary.

## Conflict rule

If recovered memory conflicts with:

- experiment code/results;
- dated correction;
- commit history;
- evaluation ledger;
- independent replication;

preserve both and mark the conflict.

Do not silently overwrite the stronger provenance with the remembered version.

## Privacy rule

Private embodiment/identity material remains private unless explicitly promoted. Recovery does not change disclosure class.

## Required outputs of a major recovery

At minimum:

1. additive recovery synthesis;
2. canonical-memory pointer;
3. claim-register updates where justified;
4. new edge cases;
5. experiment/preregistration links;
6. explicit list of recovered ideas that remain HOLD;
7. CI validation.

## Anti-Goodhart rule

The goal is not “recover the largest number of ideas.”

A successful recovery:

- restores a mechanism that changes an experiment;
- restores a correction that prevents regression;
- restores an edge case that can break a favored rule;
- restores a missing provenance link.

Duplicate prose is not progress.
