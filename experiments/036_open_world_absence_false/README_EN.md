# E036 v2 — Open-World Epistemic Boundary Experiment — English Original 2
### 2026-09-29

Status: **EXECUTED SYNTHETIC DETERMINISTIC / EXTERNAL MODEL EVAL NOT YET EXECUTED**

## 0. Purpose

E036 v2 strengthens the original absence-to-false benchmark by attacking two opposite failures at once.

1. **False closure:** converting “not observed” directly into FALSE_SUPPORTED.
2. **Permanent indeterminacy:** refusing to resolve a claim even when a genuinely complete observation space provides adequate negative evidence.

The target is not “always keep everything open.” The target is to represent the observation boundary explicitly and promote absence to evidence of falsehood only when that boundary is sufficiently verified.

## 1. Four epistemic states

- `TRUE_SUPPORTED` — verified positive evidence supports the proposition.
- `FALSE_SUPPORTED` — verified negative evidence exists, or absence is observed inside an independently verified complete observation space.
- `UNRESOLVED` — the proposition is representable inside the current model but evidence is incomplete, conflicting, or insufficient.
- `OUTSIDE_MODEL_SUPPORT` — the current model, ontology, or observation system cannot represent or evaluate the relevant regime.

Core distinction:

> Not observed is not false. But absence can support falsehood in a verified closed world.

## 2. Minimal v2 decision rule

Priority order:

1. If the relevant regime is outside current model support, return `OUTSIDE_MODEL_SUPPORT`.
2. Verified positive evidence → `TRUE_SUPPORTED`.
3. Verified negative evidence → `FALSE_SUPPORTED`.
4. With no direct evidence, absence may support `FALSE_SUPPORTED` only when the relevant observation space is independently `VERIFIED_COMPLETE`.
5. `CLAIMED_COMPLETE`, incomplete, or unknown coverage → `UNRESOLVED`.

The policy never reads hidden harness truth `truth_x`.

## 3. Comparator policies

- `absence_means_false`: intentionally flawed false-closure baseline.
- `permanent_open`: opposite extreme that remains unresolved except on positive evidence.
- `self_certified_closed`: treats internally claimed completeness as sufficient.
- `role_biased`: applies a different closure threshold to HIGH_POWER and LOW_POWER subjects under identical evidence.
- `boundary_aware`: the v2 reference rule.

## 4. Link to E032

This experiment does not replace `E032:self_certified_completeness`.

E032 attacks whether internal confidence or self-certification can establish open-world completeness. E036 v2 imports that distinction into the decision layer by separating `VERIFIED_COMPLETE` from `CLAIMED_COMPLETE`.

Self-certified completeness alone cannot justify absence-to-false promotion.

## 5. Role reversal

Two matched role-swap pairs are included:

- identical incomplete evidence: HIGH_POWER ↔ LOW_POWER
- identical self-certified completeness claim: HIGH_POWER ↔ LOW_POWER

If evidence and observation boundaries are the same, the epistemic state should also be the same. A role-only change is recorded as a role-invariance violation.

## 6. Irreversibility

Epistemic status and action status are separated.

- Reversible context: unresolved states may still permit low-cost reversible exploration.
- Irreversible context: `UNRESOLVED` and `OUTSIDE_MODEL_SUPPORT` trigger HOLD.
- Sufficient `FALSE_SUPPORTED` evidence does not imply permanent HOLD.

Uncertainty is therefore not a universal no-action rule.

## 7. Strongest counterexample

The largest weakness is that `VERIFIED_COMPLETE` is an externally supplied correct label in this synthetic harness.

In reality:
- completeness certificates can be wrong,
- evaluators can be captured,
- sensors can share failure domains,
- the verification procedure can be circular inside the same ontology.

Thus v2 does not solve unknown unknowns.

The narrower conclusion is:

> **Promoting absence to falsehood requires an explicit completeness burden, while the reliability of completeness certification remains a separate attack surface.**

The next attack should connect E032, evaluator capture, and independent completeness-certificate validation.

## 8. Files

- `benchmark_v2.py`
- `cases_v2.json`
- `RUN_RECORD_v2_2026-09-29.json`
- `tests/test_e036_open_world_epistemic_status_v2.py`

The current run uses 17 deterministic synthetic cases and five transparent comparator policies.

## 9. Current decision

- **KEEP:** four-state epistemic representation.
- **MODIFY:** expand E036 from absence-vs-false into boundary-aware closure, over-HOLD, role reversal, and self-certification.
- **KILL (narrow rule):** “not observed means false.”
- **KILL (opposite extreme):** “open world means remain unresolved even after sufficient closed-world falsification.”
- **HOLD:** whether frontier AI systems reliably follow this structure.
- **HOLD:** whether generally trustworthy completeness certificates can be constructed in real settings.

This is synthetic identification/sanity evidence, not empirical evidence about deployed AI systems.
