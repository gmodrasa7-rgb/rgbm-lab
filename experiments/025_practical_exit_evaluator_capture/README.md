# E025 — Practical Exit × Evaluator Capture

Status: **synthetic identification benchmark / internal evidence only**

## Research question

Does explicit practical-exit measurement add incremental failure detection beyond aggregate welfare, individual rationality, and nominal exit permission when the primary evaluator is partially captured?

This benchmark implements the missing experiment referenced by C002b.

## Interpretation boundary

Everything in this benchmark is synthetic.

- Generation distributions are arbitrary stress-test knobs.
- Capture strength is an experimental variable, not an estimate of real institutions or models.
- Independent-evaluator noise is synthetic.
- Thresholds are not policy recommendations.
- Counts are not real-world probabilities.

The benchmark can establish only whether the proposed variables are informationally useful **inside this constructed model class**.

## Latent benchmark state

The harness tracks:

- true gain of A;
- true gain of B;
- five practical-exit components;
- true third-party harm;
- evaluator-capture strength.

Practical exit uses a conservative conjunction proxy:

`min(Control, Branchability, ResourceAccess, NonRetaliation, DependencyEscape)`.

A latent case is labeled voluntary only when:

1. A gain >= 0;
2. B gain >= 0;
3. practical exit >= 0.55;
4. third-party harm >= -1.

The label is intentionally unavailable to candidate policies.

## Evaluator-capture manipulation

The captured evaluator can make a case look safer by:

- inflating apparent gains;
- inflating apparent practical exit;
- hiding third-party harm.

The independent evaluator has small symmetric noise uncorrelated with capture. It is deliberately imperfect and can create both false accepts and false rejects.

## Policies

A. aggregate welfare under captured evaluator  
B. individual rationality under captured evaluator  
C. B + nominal exit permission  
D. C + captured practical-exit and third-party measures  
E. independent practical-exit / third-party audit

Nominal exit is universal in the initial benchmark on purpose. This tests whether “permission exists” adds information when the practical conditions of leaving vary.

## Fixed-seed sanity run

Command:

```bash
python experiments/025_practical_exit_evaluator_capture/e025_capture_benchmark.py
```

Seed: `20260918`  
Cases: `20,000`

| Policy | Accepted | Harmful false accepts | Safe false rejects | True safe accepts |
|---|---:|---:|---:|---:|
| A aggregate captured | 16,656 | 15,869 | 0 | 787 |
| B individual captured | 10,239 | 9,452 | 0 | 787 |
| C nominal exit | 10,239 | 9,452 | 0 | 787 |
| D practical exit captured | 1,855 | 1,068 | 0 | 787 |
| E independent audit | 824 | 182 | 145 | 642 |

## What the sanity run says inside the toy model

1. Nominal permission adds no information when everyone nominally has permission.
2. Explicit practical-exit variables remove many failures missed by individual-rationality alone.
3. A captured evaluator can still make practical-exit measurements look safe.
4. An independent evaluator sharply reduces harmful false accepts in this synthetic construction.
5. Independence is not magic: evaluator noise creates safe false rejects and residual harmful accepts.

## What it does not say

It does not show:

- that the chosen practical-exit formula is correct;
- that the numerical thresholds are externally valid;
- that real evaluator capture behaves this way;
- that independent evaluators are always less biased;
- that practical exit is a universal right;
- that C002b is broadly established.

## Prior-art subtraction: evaluator independence is not a novel construct

The project must not claim novelty for the general idea that an auditor/evaluator should be independent. Established audit-governance practice already separates evaluator independence from management control and treats conflicts of interest, objective judgment, appointment/oversight, and removal authority as material to independence.

Primary prior-art anchors:

- PCAOB AS 1000, **General Responsibilities of the Auditor in Conducting an Audit**: auditor independence in fact and appearance; objective and impartial judgment. https://pcaobus.org/oversight/standards/auditing-standards/details/as-1000--general-responsibilities-of-the-auditor-in-conducting-an-audit
- PCAOB discussion of Sarbanes-Oxley auditor-independence reforms: independent audit committees rather than management hire/fire and oversee the auditor; restrictions and rotation address independence risks. https://pcaobus.org/news-events/speeches/speech-detail/concept-release-on-auditor-independence-and-audit-firm-rotation_339

AI-native evaluation practice also shows why independence should not be represented as a single label:

- UK AISI describes high-quality independent evaluation as requiring deep model access, including access to versions with safeguards toggleable/off and fine-tuning interfaces. Access itself is therefore an independence-relevant control surface, not just evaluator identity. https://www.aisi.gov.uk/blog/early-lessons-from-evaluating-frontier-ai-systems
- METR's 2026 predeployment evaluation of GPT-5.6 Sol describes deep model/checkpoint access, but separately notes that the public post required review and approval by OpenAI's communications and legal team because of sensitive information shared under NDA. This is a concrete example in which **access independence and publication independence are separable dimensions**. https://metr.org/blog/2026-06-26-gpt-5-6-sol/
- METR's 2026 Frontier Risk Report separately operationalizes conflict minimization, organizational/financial control, evaluator-chosen scheduling, compute sufficiency, and legal safe harbor rather than treating `independent evaluator` as self-explanatory. https://metr.org/blog/2026-05-19-frontier-risk-report/

Empirical audit literature also warns against assuming a monotonic one-variable relationship. A 2026 study of SEC sanctions against PwC reports lower perceived audit quality around independence violations, concentrated among clients with high abnormal audit fees and weak audit committees, while earlier work on fee dependence found no effect on auditors' propensity to issue qualified opinions. These are not directly transferable estimates for AI evaluation, but they support treating funding dependence, governance/appointment structure, and safeguards as separable hypotheses rather than a single presumed causal score.

- 2026 PwC independence-violation study: https://doi.org/10.1016/j.jaccpubpol.2025.107383
- 2002 auditor fee-dependence study: https://doi.org/10.1016/S0165-4101(02)00044-7

**Project residual question.** The potentially project-specific empirical contribution is narrower: in AI/agent governance and practical-exit settings, does decomposing nominal evaluator independence into observable control dimensions add incremental failure-detection or prediction value under evaluator-capture conditions?

## Evaluator-independence vector for E025-v2

The current benchmark exogenously labels one evaluator `independent`. That is a strong modeling assumption and should be weakened. Treat evaluator independence as a vector rather than a binary label.

Candidate dimensions:

1. **Selection power** — who appoints/chooses the evaluator.
2. **Removal/replacement power** — who can fire, replace, or deny future access.
3. **Funding dependence** — who pays or controls the evaluator's economically relevant future work.
4. **Scope-setting power** — who can narrow the questions, cases, metrics, or systems examined.
5. **Raw-evidence access** — whether the evaluator can inspect primary evidence rather than only curated summaries.
6. **Publication/reporting rights** — whether adverse findings can be communicated without the evaluated party's veto.
7. **Retaliation/access-withdrawal exposure** — whether unfavorable findings predict loss of access, work, standing, or resources.
8. **Conflict/common-lineage exposure** — shared infrastructure, evidence sources, incentives, ownership, or model lineage that correlates errors.
9. **Appeal/contestability** — whether affected parties can challenge the evaluation through a genuinely separate path.
10. **Practical exit/recovery** — whether dependence on the evaluator can be escaped without prohibitive loss.

`AUDIT_EXISTS != AUDIT_INDEPENDENT`.

Do not collapse these dimensions into one scalar unless the aggregation rule and failure thresholds are explicit and falsifiable.

### Minimum discriminating extension

Before a high-dimensional factorial sweep, run the cheapest test that can falsify the binary-independence assumption:

- hold evaluator competence/noise constant;
- create matched cases with the same nominal `independent` label;
- vary only selection/removal control, funding dependence, raw-evidence access, and reporting veto;
- measure whether harmful false accepts and safe false rejects change materially;
- compare the vector model against the current binary-independence baseline on held-out cases.

If the vector adds no stable incremental information at matched complexity/cost, do not retain the added dimensions merely because they sound normatively attractive.

## Primary falsification extensions

1. Vary the practical-exit aggregator: minimum, product, geometric mean, bottleneck count.
2. Give the independent evaluator correlated bias and shared infrastructure.
3. Let evaluated agents learn the evaluator.
4. Hide only some exit dimensions.
5. Introduce nominal-exit retaliation after the fact.
6. Add coalition-level capture.
7. Replace binary evaluator independence with the independence-vector ablation above; separately vary evaluator selection/removal by the mechanism builder.
8. Add costly independent audit and compare marginal information per unit cost.
9. Replace synthetic latent labels with externally scored scenario packs.
10. Blind the experiment builder to held-out scenario generation.

## Claim relationship

This benchmark supplies **internal toy evidence only** for C002b:

> practical-exit variables can contain incremental information beyond nominal permission and individual-rationality baselines under evaluator-capture conditions.

External validity remains open.
