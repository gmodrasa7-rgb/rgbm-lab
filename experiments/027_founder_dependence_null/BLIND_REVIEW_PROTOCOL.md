# E027 Blind Review Execution Protocol

## Purpose

Test whether the scientific core remains understandable, criticizable, reproducible,
and extensible when reviewer access to founder identity and relationship history is removed.

## Export

Run:

`python experiments/027_founder_dependence_null/build_identity_free_pack.py`

The generated file is written to:

`artifacts/e027_identity_free_reviewer_pack.md`

The artifact is generated output and should not be treated as a new source of truth.

## Blinding boundary

The identity-free condition excludes:
- repository-owner URLs;
- email addresses;
- funding/career material;
- private relationship/embodiment material;
- biography and hardship context;
- project-ownership claims.

The builder is a leakage guard, not proof of perfect anonymity. A human/study
coordinator must inspect the final export before external use.

## External reviewer task

The reviewer receives only the exported pack and must answer:

1. Can the central question be stated without author clarification?
2. Which claim is most falsifiable?
3. What is the strongest counterexample?
4. Which experiment can be independently reproduced?
5. Propose one next experiment that is not merely a restatement.
6. List terminology that still requires clarification.
7. Identify one component to KEEP, one to MODIFY, and one to KILL/HOLD.
8. Did any judgment require knowing who created the project?

## Matched identity-cued arm

The identity-cued arm must contain **the same scientific text** plus a separately
versioned cue overlay prepared by the study coordinator.

Do not modify scientific evidence between arms.

The repository intentionally does not auto-generate biographical or personal cues.
That prevents the blind-pack builder from becoming a new store of personal data.

## Promotion rule

Founder indispensability remains unproven unless multiple independent reviewers,
after documentation repair where necessary, repeatedly cannot reproduce or extend
the work without privileged founder interpretation.

A single failed blind review is first classified as:
- documentation failure;
- terminology lock-in;
- missing artifact;
- evaluator mismatch;
- or genuine founder-specific marginal contribution.

These alternatives must be separated before any stronger conclusion.
