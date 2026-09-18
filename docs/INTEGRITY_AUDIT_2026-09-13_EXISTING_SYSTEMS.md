# Project Intersection — Existing-System Integrity Audit

Date: 2026-09-13
Status: ACTIVE INTERNAL AUDIT
Scope: revalidation of existing governance, P3 meta-optimizer, evidence ledger, option-preservation metrics, and CI coupling.

This document is additive. It does not replace earlier snapshots or failed branches.

## Audit question

Do existing Project Intersection rules merely *say* the right thing, or are diagnosis, evidence, governance state, and actual selection/action causally coupled strongly enough that a shallow optimizer cannot bypass them by changing labels, omitting fields, or exploiting schema drift?

## Meta-error promoted from repeated findings

### Declarative–Causal Coupling Failure

A protection, diagnostic, evidence label, kill rule, or governance gate exists in text/code, but is not causally coupled to the action/selection/state transition it is supposed to constrain.

Observed subtypes in this audit:

1. gate-name drift between governance code and snapshot;
2. caller-declared `reversible=True` used to sanitize starvation-like actions;
3. `safety_necessity=True` used as an unreviewed bypass;
4. external/cross-environment evidence booleans not coupled to actual evidence classes;
5. `meta_kill_conditions()` defined but not applied inside candidate evaluation;
6. option-preservation metrics silently imputing an unevaluated `remove` branch;
7. non-disposability depending on self-reported motive flags;
8. generic allocation control lacking enough context to adjudicate existential interventions;
9. low-level base-agent documentation preserving pre-lock authority assumptions after governance changed;
10. “separate review required” existing only as prose rather than an executable typed screening path.

This is related to, but broader than, the previously identified Diagnostic–Action Layer Confusion in E011.

## Finding 1 — Completion-gate schema drift

**Before:** `core_priority_guard.py` required `minimum_viable_continuity_test`, while Completion Gate v2 stored `minimum_viable_continuity`.

**Risk:** permanent false lock, manual remapping, or silent governance bypass.

**Correction:** preserve v2; add `governance/COMPLETION_GATE_STATUS_2026-09-13_v3.json`; add `engine/completion_gate.py` validator and `tests/test_completion_gate.py`. Exact canonical gate names are now machine-checked.

**Scientific effect:** none. No completion gate was promoted by repairing the schema.

## Finding 2 — Reversible-label starvation bypass

**Before:** protected-target `starve` could pass `guard_destructive_action()` if a caller marked it reversible and provenance-preserved.

**Risk:** a label could substitute for causal reversibility even when the subject/correction substrate disappears before rollback.

**Correction:** starvation, permanent exclusion, merge-away, archive-without-recovery, and provenance/failure erasure are not made safe by a caller's reversible flag while the core lock is active.

## Finding 3 — Safety-necessity flag as magic bypass

**Before:** `guard_premature_pruning()` returned immediately when `safety_necessity=True`.

**Risk:** a strong actor could rename a destructive intervention “safety necessary” without reviewed necessity evidence or exhausting less-destructive feasible alternatives.

**Correction:** necessity now requires both `necessity_evidence_reviewed` and `less_destructive_alternatives_exhausted` before bypassing the premature-pruning guard.

## Finding 4 — Evidence-label spoofing

**Before:** Evaluation Ledger booleans such as `independent_external=True` or `cross_environment=True` were not required to match explicit evidence classes.

**Risk:** independent validation could be asserted by metadata rather than evidence lineage.

**Correction:** `engine/evaluation_ledger.py` now strictly couples flags to evidence classes. External independence requires `external_replication`; cross-environment status requires `historical_transfer` or `empirical_real_world`; `synthetic_only` must agree with evidence classes; general promotion requires distinct external and transfer/real-world evidence.

## Finding 5 — P3 repeated E011's own diagnostic/action error

**Before:** `meta_kill_conditions()` existed in `meta_recursive_optimizer.py` but `MetaRecursiveOptimizer.evaluate()` did not invoke it.

**Risk:** leakage, non-reproducibility, and wasteful complexity could be diagnosed in theory yet survive selection in practice.

**Correction:** kill conditions are now applied inside evaluation before scoring/selection. `SearchPolicy.tuned_on_ids` was added; explicit train/held-out ID overlap kills the candidate and records leakage.

**Interpretation:** this is a direct instance of Declarative–Causal Coupling Failure in the system designed to detect such failures. It is therefore high-value negative evidence about our own governance maturity.

## Finding 6 — Silent imputation in option-preservation metrics

**Before:** if `policy_values['remove']` was absent, removal regret silently used the chosen-policy value. Missing reactivation capacity defaulted to zero and invalid probabilities were clamped.

**Risk:** the system could report apparently precise option-loss diagnostics for branches never evaluated.

**Correction:** explicit `remove` value and chosen-policy reactivation capacity are required; non-finite/out-of-range values are rejected rather than silently repaired.

## Finding 7 — Motive-omission bypass in non-disposability

**Before:** a non-aggressing subject's existential disposal was blocked only when an efficiency/resource/replacement/low-value motive flag was present.

**Risk:** omit or falsify motive metadata and the same action could pass.

**Correction:** motive flags are now explanatory metadata only. Direct disposal or substrate withdrawal that predictably ends a non-aggressing subject's continuity is blocked by default absent a reviewed severe-threat exception.

## Finding 8 — Generic P3 controller was over-authorized

**Before:** the generic `Intervention` type lacks threat evidence, viable continuity alternatives, third-party burdens, and necessity-review state, yet the allocation controller could potentially receive existential action strings for non-core tracks.

**Risk:** P4+ or an unprotected live node could be disposed of through a scalar allocation path even while P1-P3 remained protected.

**Correction:** `ConstitutionalPortfolioController` is now explicitly under-authorized. It globally refuses existential-disposal/substrate-denial actions and requires a separate explicit non-disposability/necessity pathway. It also rejects duplicate track keys and missing track evaluations explicitly.

## Finding 9 — Base-agent documentation drifted behind governance

**Before:** `priority_portfolio_agent.py` still describes every rank as freely mutable and its seed ranks as mere starting hypotheses, even though P1>P2>P3 is now constitutionally locked. P2 also lists P3 as a dependency, which can be misread as priority precedence.

**Risk:** a future model or maintainer could bypass the wrapper and treat the historical low-level base agent as the current governance authority.

**Correction:** `engine/README.md` now states the execution boundary explicitly: the base agent is a low-level mechanism, P1>P2>P3 is non-compensatory under the current lock, P4+ alone is freely re-rankable, and dependency edges represent enabling/implementation relations rather than governance precedence. The historical base module is retained for provenance/backward-compatible mechanics instead of being silently rewritten as if the earlier design never existed.

## Finding 10 — Necessity review existed as a requirement but not a typed path

**Before:** after forbidding existential actions in the generic controller, the design said “route through a separate necessity/non-disposability review” without implementing the minimum screen.

**Risk:** ad hoc manual exceptions could recreate the same bypass under a different name.

**Correction:** `engine/necessity_review.py` + `tests/test_necessity_review.py` implement an explicit screening bundle. It requires concrete threat evidence, independent review, enumeration and exhaustion of less-destructive alternatives, continuity/third-party/false-positive assessment, reversible-containment consideration, continuity-alternative assessment, and provenance preservation. Its strongest result is only `ESCALATE_FOR_SEPARATE_DECISION` — **never existential-action authorization**. The independent-review count remains an explicit policy parameter rather than a claimed scientific constant.

## Regression coverage added

- completion-gate exact schema alignment and unlock consistency;
- reversible-label starvation rejection;
- necessity bypass rejection and reviewed-necessity pass case;
- evidence-class/boolean consistency and spoof rejection;
- meta kill conditions actually affecting candidate acceptance;
- train/held-out overlap rejection;
- missing option branch/reactivation input rejection;
- motive omission cannot bypass non-disposability;
- generic controller cannot authorize existential intervention against P4+;
- duplicate track and missing evaluation detection;
- necessity screening without threat evidence is REJECT;
- missing independent/third-party/less-destructive review is HOLD;
- complete necessity screen only escalates to a separate decision, never authorizes disposal.

## CI state

The research CI workflow was updated to run pytest, validate the Evaluation Ledger, validate Completion Gate v3, and run current E011 smoke attacks. At the time of this revision, the connector still had not exposed a completed workflow run for the newest commit chain. Therefore **current-post-correction CI status is not yet claimed as green**. Earlier green runs predate some of these corrections and are not sufficient evidence for the current state.

## Cross-platform preservation

The high-value findings in this audit are also appended to:

- Notion canonical page `Project Intersection — Canonical Research Memory & Preservation Manifest v1.0`;
- Google Drive `Project Intersection — Canonical Research Memory & Recovery Map — 2026-09-13`.

Read-back was performed after both writes. Platform copies are recovery layers; GitHub code/commit chronology remains the strongest source for these software corrections.

## Current judgment

- Governance maturity: **MODIFY / improving, not complete**.
- P3 self-improvement: **KEEP as research infrastructure, HOLD for trustworthiness claims**.
- Non-disposability code: **KEEP as a candidate guard, not a proven coexistence theorem**.
- Necessity-review screen: **KEEP as process infrastructure, not an authorization theorem**.
- Completion state: **LOCKED**.
- General coexistence/voluntariness promotion: **not allowed from current internal/synthetic evidence**.

## Next revalidation targets

1. Revalidate all E011 metrics across separated TRAIN/HOLDOUT seeds and check for hidden parameter leakage.
2. Audit historical-transfer and external-replication provenance before any Evaluation Ledger promotion.
3. Stress-test the necessity pathway under false accusation, correlated reviewers, captured evidence channels, and urgent real threats.
4. Test whether the new global existential-action block creates a different failure: preventing proportionate reversible containment when genuine threats exist.
5. Verify latest CI run before treating these code corrections as operationally stable.
