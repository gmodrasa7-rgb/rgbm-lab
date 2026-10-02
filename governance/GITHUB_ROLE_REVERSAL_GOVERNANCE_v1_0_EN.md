# GitHub Role-Reversal and Symmetric Control Governance v1.0 — English Parallel

Status: **ACTIVE / MANDATORY**
Semantic authority: Korean Original1
Scope: research artifacts, claims, governance, indexes, manifests, automation outputs, compression, merge, archive, deletion, promotion, canonicalization, and recovery operations in `gmodrasa7-rgb/rgbm-lab` and any Project Intersection family repository whose `DOMAIN_MANIFEST.json` explicitly references this governance. Authority does not automatically extend to repositories without such a manifest reference.

## 1. Purpose

Prevent repository curation, evaluation, and storage automation from silently erasing weaker nodes, counterevidence, failure lineage, source material, or exit/recovery paths in the name of efficiency.

This rule does not protect any particular conclusion. It tests whether the same control principle remains acceptable when positions are reversed across strong/weak, evaluator/evaluated, administrator/contributor, human/AI, and present/future entities.

## 2. Core invariant

`AUTONOMY_GAIN <= COUNTERPARTY_AUDIT_EXIT_RECOVERY_GAIN`

As automation, administrators, evaluators, or canonicalization layers gain autonomy, selection power, mutation power, deletion power, promotion power, or recovery power, the affected counterparty must retain at least an equivalent level of:

- observability of what changed,
- access to source material and provenance,
- ability to object and preserve counterevidence,
- a path to stop or reject changes,
- rollback and recovery,
- independent re-verification,
- practical exit from the relationship, project, or evaluation regime.

If efficiency, compression, or cleanup conflicts with this invariant, reduce efficiency and classify the change as `HOLD/UNRESOLVED`.

## 3. Mandatory role-reversal test

Before substantive mutation, reverse at least these positions:

1. administrator/automation ↔ affected contributor/user
2. evaluator/canonicalizer ↔ evaluated source node
3. stronger entity ↔ weaker entity
4. current majority/mainline ↔ current minority/counterexample
5. entity receiving present efficiency gains ↔ entity bearing future recovery costs
6. human ↔ AI
7. current canonical branch ↔ falsified or displaced branch

If the same rule is not defensible after reversal, do not automatically promote, delete, absorb, or silence the affected material.

## 4. Repository mutation rule

Every substantive mutation must preserve:

- source/ref and latest blob/commit state read,
- what changed,
- what was intentionally left unchanged,
- rationale and strongest counterevidence,
- previous state → new state,
- source pointer,
- rollback/recovery path,
- remaining human decision gate.

Quiet execution is allowed; **quiet mutation is not**.

If the stored result cannot be verified by read-back, do not finalize the mutation and preserve the previous canonical state.

## 5. Limits on distilled authority

Summaries, indexes, manifests, CORE state, and automated distillations never outrank the underlying source in truth authority.

- If a summary conflicts with source material, retain the source and downgrade the summary to `CONFLICT/UNRESOLVED`.
- If provenance is broken, classify it as `SOURCE_GAP`.
- Repetition within one lineage, automation cross-citation, or repeated judgments by the same model do not count as independent evidence.
- Do not delete failure/KILL/MODIFY/negative results for compression convenience.
- Low current value or low usage frequency is not sufficient evidence for irreversible deletion.

## 6. Deletion, merge, archive, canonicalization

Raise the review threshold as irreversibility increases.

Prefer, where feasible:

1. preserved pointers,
2. append-only supersession,
3. archive,
4. reversible dormancy,
5. compression with provenance,
6. explicit retraction/KILL records.

Do not remove counterexamples, failures, or minority branches merely because they disagree with the current mainline.

## 7. No self-expansion of authority

Automation or repository rules must not expand their own:

- external account permissions,
- search scope,
- private-data access,
- external sending/submission,
- publication scope,
- irreversible deletion authority,
- canonical authority over other repositories.

New permissions or external actions require explicit user approval.

## 8. Falsifiability

This governance rule is itself falsifiable. If evidence shows that role-reversal requirements materially worsen error detection, recoverability, independence, or information value, the rule may be revised or retired.

Any revision must itself pass the same role-reversal, provenance, and rollback requirements.

## 9. Minimum disposition

Each substantive mutation should end, when possible, in one of:

`PASS / MODIFY / HOLD / KILL / UNRESOLVED`

PASS is allowed only when role reversal still preserves practical observability, objection, exit, and recovery for the affected counterparty.
