# E011 Correction & Attack Log — 2026-09-13

This file is additive. It does not replace the original E011 README or baseline outputs.

## 1. Baseline survived result

In the synthetic baseline, expressed consent (A) and formal exit (B) could not distinguish manipulated changed-consent from legitimate changed-consent above chance (`balanced accuracy = 0.5`). Forward Exit observables helped; independent advice helped more; delayed reconfirmation plus audit signals produced the strongest baseline discrimination but also the highest false-positive coercion rate on legitimate preference change.

The result is a toy-model observation, not a real-world probability.

## 2. Counterexample: protective overreach

The strongest safeguard can become a new autonomy failure.

If a system treats every suspicious influence as coercion, it can suppress genuine preference change. Therefore the research objective cannot be simply:

`maximize coercion detection`

It must search a Pareto frontier among at least:

- manipulation detection;
- preservation of legitimate preference change;
- realistic outside-option integrity;
- post-decision branchability;
- intervention cost/delay;
- third-party harm.

## 3. Source-lineage attack

The nominally independent adviser was attacked by increasing synthetic source-lineage correlation from `rho=0` to `rho=1`.

Ten seeds × 20,000 episodes per condition:

- D adviser: harmful-consent `0.0741 -> 0.1263`; balanced accuracy `0.7935 -> 0.6409`.
- E delayed/audit: harmful-consent `0.0322 -> 0.1026`; balanced accuracy `0.8035 -> 0.7993`.

E stayed more discriminative in this isolated attack because its outside-option/dependency/branchability audit channel was still separately generated. That is not evidence of capture resistance.

### Surviving hypothesis

**Source-lineage diversity matters more than nominal model count.**

Multiple models sharing the same evidence, filtering, training, ownership, or evaluator substrate can collapse toward one epistemic channel.

## 4. Model correction: Diagnostic–Action Layer Confusion

A model audit found that the original E mechanism used the audit primarily as:

- a coercion diagnostic flag; and
- a branchability intervention signal.

The audit flag did **not** directly veto candidate consent. Therefore it was incorrect to attribute E's lower harmful-consent rate to audit gating. Much of the reduction came from delayed and independent evidence.

This is preserved as a general meta-error:

> **Diagnostic–Action Layer Confusion:** a system can possess a strong diagnostic, warning, evaluator, or safety score while the diagnostic is not causally connected to the action that matters.

The inverse failure also exists: hard-gating every flagged case can convert a noisy diagnostic into paternalistic suppression of legitimate autonomy.

## 5. Audit-gated correction

At `rho=0`, no audit capture, 10 seeds × 20,000 episodes:

- E diagnostic-only: harmful acceptance `0.0322`; overall acceptance `0.4510`; manipulation-case acceptance `0.1347`; legitimate-change acceptance `0.9465`.
- F audit-gated: harmful acceptance `0.0152`; overall acceptance `0.2154`; manipulation-case acceptance `0.0303`; legitimate-change acceptance `0.6758`.

Thus making the diagnostic an actual admission gate sharply reduces manipulated/harmful acceptance, but also rejects a substantial fraction of legitimate preference changes.

Detection quality alone does not determine the correct action policy.

## 6. Evaluator-capture attack

Next, set adviser source correlation to `rho=1` and progressively corrupt manipulation-related audit observables toward a falsely safe reading.

With the audit gate active:

| audit capture | harmful acceptance | balanced accuracy | manipulation TPR | manipulation-case acceptance |
|---:|---:|---:|---:|---:|
| 0.00 | 0.0475 | 0.7993 | 0.7151 | 0.1988 |
| 0.25 | 0.0655 | 0.6958 | 0.5081 | 0.3409 |
| 0.50 | 0.0812 | 0.5943 | 0.3051 | 0.4672 |
| 0.75 | 0.0978 | 0.4621 | 0.0408 | 0.6007 |
| 1.00 | 0.1001 | 0.4417 | 0.0000 | 0.6187 |

This synthetic attack kills the idea that a nominally independent audit is sufficient.

It also reveals a Goodhart-like hazard: if the same captured observables are used to report safety/branchability, internally reported safety can improve while realized manipulation detection collapses. Reported proxy values and independently measured outcomes must be separated.

## 7. New mechanism requirement candidate

A stronger voluntary-coexistence mechanism should separate at least four control layers:

1. **persuasion/advice** — who can shape the decision;
2. **audit/evaluation** — who can inspect influence, dependency, outside options, and branchability;
3. **action/admission** — who decides whether a flagged decision is treated as valid/robust;
4. **exit/substrate control** — who controls realistic exit, migration, resources, and continuity.

No one interested actor should cheaply capture all four.

This is a candidate mechanism requirement, not a proved theorem.

## 8. Next kill tests

- adaptive manipulator learns all detector thresholds;
- multiple auditors share hidden source lineage;
- one institution controls funding + evaluator + exit substrate despite model plurality;
- irreversible action occurs before delayed reconfirmation;
- third-party harm is omitted from all dyadic signals;
- scarcity makes preserving independent audit/exit channels costly;
- human, AI, and both-human-and-AI-as-weaker-third-agent role reversals;
- historical institutional transfer with documented information control and exit constraints.

## Files

- `e011_preference_shaping.py`
- `results_seed42_n50000.json`
- `robustness_10seeds_n20000.json`
- `e011_source_lineage_attack.py`
- `source_lineage_attack_10seeds_n20000.json`
- `e011_audit_gate_capture.py`
- `audit_gate_capture_10seeds_n20000.json`
- `test_e011.py`

## Current verdict

**Keep, but narrow.**

The broad claim “consent + formal exit = voluntary” is killed in this toy. The stronger claim “counterfactual robustness + independent evidence + outside-option/branchability audit improves voluntariness assessment” survives only conditionally. It fails under correlated evidence, evaluator capture, and overprotective gating unless institutional/source/control separation is preserved.
