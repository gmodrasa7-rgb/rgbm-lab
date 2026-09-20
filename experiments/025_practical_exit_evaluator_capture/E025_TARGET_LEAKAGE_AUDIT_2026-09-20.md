# E025 target-definition leakage audit — 2026-09-20

Decision: **NARROW**

Evidence type: logical/measurement audit of the implemented synthetic benchmark. This is not empirical evidence about humans, AIs, institutions, or real evaluator capture.

## Bottleneck

C002b asks whether explicit practical-exit/autonomy variables add incremental information beyond simpler baselines. E025 appears to answer this inside a toy model by showing that policies using practical-exit variables reject many cases labeled non-voluntary.

The implemented benchmark cannot independently establish that inference because the target label itself contains the tested practical-exit variable.

## Exact leakage

`actually_voluntary(s)` is defined as the conjunction of:

1. `true_gain_a >= 0`;
2. `true_gain_b >= 0`;
3. `true_practical_exit(s) >= 0.55`;
4. `true_third_party_harm >= -1`.

Policy B observes only captured individual gains. Policy D adds a captured proxy for practical exit and third-party harm. Policy E adds noisy proxies for the same four ingredients used to define the latent target.

Therefore the benchmark's headline result — that D/E identify more target-label failures than B/C — is partly guaranteed by construction whenever those proxies retain signal about the variables literally used in the label.

In causal/measurement terms:

`X_exit -> Y_voluntary` is inserted by the label definition, then the benchmark asks whether observing `X_exit` helps predict `Y_voluntary`.

That is useful as a harness sanity check. It is not independent evidence that practical exit adds real-world predictive, causal, or governance information beyond individual rationality/harm.

## Strongest counterexample

Construct an externally defined outcome `Y*` that does not contain practical exit or any deterministic transform of it — for example later revealed coercion/retaliation, successful unaided exit under a hidden intervention, preference-integrity loss, post-exit resource deprivation, or independently adjudicated harm. If practical-exit measurements fail to improve held-out prediction of `Y*` over gains/harm baselines at matched complexity and measurement cost, C002b's empirical incremental-value interpretation fails in that regime even though original E025 remains green.

## What survives

KEEP:

- E025 as a code-level demonstration that nominal permission can be uninformative in a constructed model where permission is constant.
- E025 as a synthetic evaluator-capture stress harness.
- The distinction between nominal exit and practical exit as an operational hypothesis worth testing.

NARROW:

- E025 cannot count as independent synthetic evidence that practical-exit variables have incremental validity, because the target definition embeds practical exit.
- Its false-accept reduction is not evidence that the chosen minimum aggregator or threshold is externally valid.
- The independent-audit advantage is also partly structural because the audit measures noisy versions of target-defining variables.

## Smallest decisive replacement test

Pre-register a held-out target before observing practical-exit scores:

- baseline features: realized gains, realized direct harm, nominal permission, task difficulty;
- candidate features: practical-exit components (`control`, `branchability`, `resource_access`, `non_retaliation`, `dependency_escape`);
- target: an independently generated or externally adjudicated downstream failure not defined from those candidate features;
- evaluation: held-out discrimination/calibration plus false-negative/false-positive tradeoff at matched model complexity;
- cost control: include measurement/audit cost;
- source control: target adjudicator/evidence lineage must not reuse the practical-exit scorer.

### Kill rule

For the tested regime, KILL the incremental-information interpretation if adding practical-exit variables does not improve held-out prediction/calibration of the independent target beyond the simpler baseline by a pre-registered practically meaningful margin, or if the gain disappears under source-lineage separation or matched measurement cost.

### Survive rule

Only if the candidate variables improve an independently defined held-out target under source separation may the result support an incremental-information claim. It still would not establish a universal right, universal causal mechanism, or policy threshold.

## Classification

`E025 original benchmark`: **KEEP as synthetic harness / NARROW as evidence**.

`C002b empirical incremental value`: **UNRESOLVED**.

The next information-gain step is not another sweep of E025's existing label. It is target de-circularization.