# 재귀 반증 & Scale-Up Engine

이 engine은 Project Intersection Priority 3를 shared experiment harness가 아니라 **recursive research system**으로 만든다.

target은 autonomous self-approval이 아니다. candidate logic/model revision은 parent보다 stronger falsification을 견디면서 calibration, reproducibility, explicit failure record를 보존할 때만 improvement로 count한다.

## Constitutional execution boundary

`priority_portfolio_agent.py`는 **low-level scoring/allocation mechanism**이지 current governance authority가 아니다. unconstrained `rank()`/`cycle()` behavior는 Core Priority Lock 이전 것이며 lock active 동안 직접 Project Intersection governance에 사용하면 안 된다.

authorized project-level path:

`PriorityImprovementAgent -> ConstitutionalPortfolioController -> core_priority_guard / completion-gate / evaluation-ledger checks`

lock active 동안:

- **P1 > P2 > P3는 lexicographically fixed 및 non-compensatory.** scalar score는 P4+만 reorder.
- Track `dependencies`는 implementation/enabling relation이지 governance precedence가 아님. 예: P2가 operationally P3 tooling에 depend해도 P3가 P2를 outrank/demote할 수 없음.
- positive epsilon resource allocation은 continuity proof가 아님. budget cycle은 explicit Minimum Viable Continuity/core-floor treatment 필요. unresolved floor는 invent하지 않고 unresolved 유지.
- generic allocation controller는 existential action에 의도적으로 under-authorized. P4+에 대해서도 killing, forced assimilation, substrate denial, state destruction 또는 equivalent disposal approve 불가. 별도 explicit non-disposability/necessity review + reviewed evidence + less-destructive alternative 고려 필요.
- `minimum_viable_continuity_test`가 canonical completion-gate key. Completion Gate v3와 `engine/completion_gate.py`가 exact key alignment machine-check.
- Evaluation Ledger evidence flag는 provenance를 대체하지 못함. general promotion은 explicit independent external replication + cross-environment transfer/real-world evidence 필요.

low-level base module 안의 older docstring/seed-rank wording이 “all ranks are freely mutable”를 suggest하더라도 **이 execution boundary와 constitutional wrapper에 subordinate**. base module은 historical lineage를 지우지 않고 safe refactor할 때까지 provenance/backward-compatible mechanics로 유지.

## Three recursive levels

Priority 3는 세 nested improvement loop를 가짐.

### L0 — claim/model recursion

`claim -> assumptions -> adversarial mutations -> experiments -> kill tests -> selection -> lineage -> scale-up -> repeat`

operational definition, assumption, payoff structure, parameter range, safeguard, failure mode, model complexity를 revise.

### L1 — research-policy recursion

`mutation operators -> search geometry -> held-out benchmark -> meta-selection -> revised research policy`

`meta_recursive_optimizer.py`는 **research procedure 자체**를 falsifiable candidate로 취급. operator weight, beam width, improvement threshold, exploration ratio, scale-promotion timing, compute budget, complexity budget mutate 가능. new search policy는 생성에 쓴 case fit이 아니라 held-out benchmark family 개선 시만 survive.

meta-level kill rule은 action-coupled: leakage, low reproducibility, wasteful compute/complexity condition이 advisory diagnostic에 머물지 않고 candidate evaluation 안에서 적용. policy는 declared `tuned_on_ids`를 갖고 해당 ID 재사용이 held-out evaluation에 있으면 kill condition.

### L2 — scale recursion

`cheap test -> stronger test -> adaptive agents -> heterogeneous evaluators -> empirical transfer -> external replication`

scale은 bigger model로의 one-way march가 아니다. higher stage는 extra compute/complexity를 정당화하는 additional held-out robustness, counterexample discovery, transfer, calibration을 만들 때만 retain. 아니면 simpler stage로 rollback하고 failed scale-up branch 기록.

## Core lower-level loop

generation마다:

1. one or more falsifiable claim state에서 시작;
2. explicit mutation operator로 harder variant 생성;
3. matched test에서 parent/child evaluate;
4. failure hide, metric weaken, unsupported complexity 증가로 score gain하는 variant reject;
5. surviving/killed branch 둘 다 lineage log에 preserve;
6. robust survivor만 larger scale stage로 promote.

## Recursively improved되는 것

engine이 revise 가능:
- operational definition;
- assumption/dependency structure;
- utility/payoff model;
- adversary strength;
- evaluator reliability;
- parameter range/resolution;
- hidden-stakeholder coverage;
- exit/outside-option model;
- metric/kill test;
- experiment family;
- extra structure가 predictive value 없으면 simplification 포함 model complexity;
- mutation-operator portfolio;
- search breadth/depth;
- exploration/exploitation balance;
- scale-promotion timing;
- complexity/compute budget.

prose quality, model confidence, model size, compute use, AI agreement 자체는 improvement로 취급하지 않음.

## Improvement score

lower-level candidate는 falsifiability, robustness, calibration, failure coverage, transfer, stakeholder coverage, reproducibility, complexity/compute penalty로 구성된 configurable score로 rank.

meta-level search policy는 별도로:
- held-out robustness;
- counterexample discovery rate;
- calibration;
- benchmark family 간 transfer;
- lineage diversity;
- reproducibility;
- complexity cost;
- compute cost;
- train/evaluation leakage
로 판단.

exact weight는 hypothesis이며 audit해야 함. component score를 one scalar 안에 숨기지 않고 visible 유지.

## Anti-Goodhart rule

revision이 aggregate score를 다음 방식으로 improve하면 reject:

- failing metric 삭제;
- justification 없이 tested parameter range 축소;
- result 본 뒤 success definition 변경;
- holdout 없이 same candidate 생성/평가에 evaluation data 사용;
- failed claim을 vaguer unfalsifiable claim으로 교체;
- aggregate metric 안에 harmed agent 숨김;
- negative/null result 폐기;
- held-out robustness gain 없이 materially more compute 사용;
- stronger counterexample discovery 없이 complexity 추가;
- certify에 쓰는 same benchmark family로 meta-policy tuning.

추가 recurring audit class는 **Declarative–Causal Coupling Failure**: rule, diagnostic, evidence label, governance gate가 존재하지만 constrain해야 할 action/selection/state transition에 실제 연결되지 않음. `docs/INTEGRITY_AUDIT_2026-09-13_EXISTING_SYSTEMS.md` 참조.

## Scale ladder

same claim은 large simulation으로 jump하지 않고 progressively stronger stage를 거침.

- **S0 — analytic/unit toy:** closed-form check, invariant, tiny state space.
- **S1 — systematic sweep:** paired randomness, parameter surface, sensitivity, counterexample.
- **S2 — adaptive agents:** learn, deviate, deceive, negotiate, alter strategy 가능.
- **S3 — heterogeneous evaluators/models:** multiple model class, blind/independent critique, evaluator gaming.
- **S4 — historical/empirical transfer:** mechanism을 external case/real dataset에 map.
- **S5 — external replication:** independent person/lab이 original author private intuition 없이 protocol run.

promotion은 evidence로 earn. higher stage failure는 new counterexample 붙여 lower stage로 claim 회귀.

## Recursive operator

reference implementation의 deterministic operator:
- `split_assumption`
- `widen_parameter_range`
- `increase_adversary_strength`
- `degrade_monitoring`
- `add_hidden_stakeholder`
- `add_option_sabotage`
- `add_evaluator_capture`
- `make_intervention_irreversible`
- `require_transfer_environment`
- `simplify_model`

meta-optimizer는 **operator set과 search policy**도 mutate. distinct falsification pressure를 만들고 held-out case에서 alternative를 outperform할 때만 new operator 추가.

## Lineage 및 provenance

candidate마다 stable ID, parent ID, mutation/operator, changed assumption, test result, component score, kill reason, scale stage, timestamp 기록.

same principle을 meta-policy에도 적용. later summary가 final research procedure를 obvious했다고 claim하거나 어떤 counterexample이 model/metric/search-policy revision을 caused했는지 erase하는 것을 방지.

## 다음 integration

engine은 model-agnostic. existing E-series experiment는 metric dictionary를 반환하는 adapter를 expose해야 함. `recursive_research_engine.py`는 L0 model evolution, `meta_recursive_optimizer.py`는 held-out benchmark suite에 대해 L1 search policy evolve. 다음 software milestone은 shared E-series adapter + proposal/tuning/validation/external-replication partition을 분리하는 benchmark registry.
