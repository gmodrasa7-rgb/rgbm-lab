# Bias-Control T2 — Correction-Value Mechanism의 Agency Ablation

날짜: 2026-09-19
판정: **NARROW**
Target: `theory/CONDITIONAL_COEXISTENCE_CORE_HYPOTHESIS_v0_1.md`, 특히 M1 / C4
Bias-control test: T2 ontology ablation

## 질문

independent correction value의 evidence가 실제로 **independent agent** 보존을 지지하는가, 아니면 sufficiently independent한 **information/error pathway** 보존만 지지하는가?

## Ablation

agency, moral status, identity, preference, continuing-person assumption을 제거한다. 다음만 유지한다.

- multiple estimator 또는 search process;
- source/error correlation;
- aggregation rule;
- compute/information budget;
- common-mode failure;
- recovery/correction performance.

correction result가 그대로 살아남으면 M1은 agent sovereignty 또는 continuing independent agency가 causally necessary하다는 evidence가 아니다.

## External constraint

관련 collective-intelligence literature는 현재 project wording보다 이 구분을 더 날카롭게 한다.

1. standard Condorcet-style accuracy gain은 competence와 probabilistic independence를 요구한다. theorem은 judge의 continuing agency가 아니라 judgment/error에 관한 것이다. Stanford Encyclopedia summary는 individual correctness event의 independence assumption을 직접 명시한다. https://plato.stanford.edu/entries/jury-theorems/
2. Keck & Tang (2020)은 aggregation gain이 judgment error의 independence/covariance에 크게 의존하고 cognitive-process diversity로 증가할 수 있다고 보고한다. operative variable은 sovereignty가 아니라 error structure다. DOI: https://doi.org/10.1177/0956797620941840
3. Böttcher & Kernell (2022)은 aggregation architecture 자체가 중요함을 보인다. correlated abstention/competence structure가 들어오면 direct aggregation이 항상 superior하지 않고 일부 condition에서 hierarchical system이 우수할 수 있다. DOI: https://doi.org/10.1177/26339137221133401
4. Navajas et al. (2018; preprint 2017)은 소수 independent group consensus의 aggregation이 수천 initial individual estimate aggregation보다 우수할 수 있음을 보였다. raw node count를 effective epistemic independence와 동일시하지 말라는 직접 경고다. https://arxiv.org/abs/1703.00045

이 source들은 mechanism interpretation을 constrain하지만 AI sovereignty, practical exit, long-horizon agent continuity를 empirically test하지 않는다.

## 가장 강한 counterexample

centralized system이 independently acquired evidence 위에서 genuinely decorrelated internal search process 여러 개를 실행하고, lineage를 보존하고, premature cross-contamination을 막으며, calibrated uncertainty로 aggregate한다고 하자. held-out error detection, regime-shift recovery, false-correction rate, cost에서 multi-agent system과 같거나 더 우수하다고 가정한다.

그러면 M1 correction-value argument는 살아남지만 **independent-agent necessity는 실패**한다. causal object는 epistemic-path independence이며 이는 one controller 내부에서도 구현 가능할 수 있다.

이 counterexample은 practical-exit, power-reversal, anti-capture, preference-integrity, generativity argument를 자동으로 무너뜨리지 않는다. `independent correction helps`에서 `therefore independent agency is necessary`로 가는 invalid inference만 kill한다.

## Counterexample 재공격

centralized substitute가 자동 equivalent인 것도 아니다. central ownership이 다음 measurable residual 중 하나라도 도입하면 equivalence claim은 실패한다.

- nominal process separation에도 shared hidden prior 또는 training common-mode error;
- common evidence-acquisition bottleneck;
- controller-level dissent suppression/selection;
- internal branch가 controller capture 이후 evidence를 보존하거나 계속할 수 없음;
- aggregator의 strategic self-exception;
- internal search가 instantiate하지 못하는 externally generated goal/problem/function 소실.

따라서 `one controller can simulate many roles` 역시 sufficient evidence가 아니다. equivalence는 error/source/recovery level에서 측정해야 한다.

## 가장 작은 결정적 실험

네 treatment로 **agency-ablated matched-budget correction benchmark**를 실행한다.

A. one controller, ordinary self-critique;
B. one controller, independently sampled evidence path와 lineage isolation을 사용하는 explicitly decorrelated internal branch;
C. same evidence source를 공유하는 multiple model instance;
D. independent evidence path를 가진 multiple model instance.

task set, total inference budget, evidence budget, aggregation opportunity, evaluator를 고정한다. hidden held-out truth task + regime shift 사용.

Primary estimand:
- held-out correctness;
- true counterexample discovery;
- false-correction rate;
- pairwise error correlation;
- source-lineage overlap;
- 한 evidence source가 corrupted된 뒤 recovery;
- total cost.

M1-as-agent-necessity의 pre-registered kill rule:

B가 continuing independent external agent 없이 correction/recovery에서 D와 predeclared equivalence margin 이내로 match하면 **M1은 independent agency 자체의 필요성 evidence로 인용할 수 없다**. M1은 epistemic-path-independence mechanism으로만 보존한다.

반대로 measured error/source independence와 budget을 match한 뒤에도 D가 robust held-out advantage를 유지하면 agency에 귀속하기 전에 residual을 조사한다. candidate residual은 external generativity, controller capture resistance, unmeasured source diversity다.

## 분류

- `independent correction can have value`: **KEEP as mechanism hypothesis**; external literature는 adjacent support, project evidence는 synthetic/internal.
- `raw number of agents/models supplies that value`: general inference로 **KILL**.
- `M1 demonstrates necessity of preserving independent agency`: **NARROW / currently unsupported**.
- `independent agency has no additional value`: **UNRESOLVED**; 다른 mechanism family는 살아 있고 별도 test 필요.

## 중앙 theory에 대한 consequence

central coexistence hypothesis는 **agency preservation을 benefit이 mechanism별로 decomposition되어야 하는 bundle**로 취급해야 한다. correction value만으로는 현재 effective epistemic independence 보존을 지지할 뿐 sovereignty를 지지하지 않는다. stronger agency claim을 미래에 promote하려면 centralized, decorrelated, source-independent substitute 대비 incremental residual을 보여야 한다.

이는 scientific narrowing이지 right 또는 moral status에 대한 normative conclusion이 아니다.
