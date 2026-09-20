# E031 — Deep-Time Butterfly Optionality

상태: **synthetic deep-time option benchmark 구현됨; empirical/external validation 없음**

## 질문

현재 contribution이 deep-future causal contribution의 poor predictor일 때, apparently low-value branch를 유지하는 maintenance, coordination, external-harm cost를 포함해도 prosperous independent branch 보존이 culling 또는 monopolizing보다 우수한가?

## Policy

- **P0 Present-Value Cull:** current contribution threshold 아래 branch 제거.
- **P1 Bare Continuity:** survival은 보존하되 exploration slack은 거의 없음.
- **P2 Sovereignty + Abundance:** continuity, education, health, information, communication, energy/resource slack, recreation/exploration, practical exit 보존.
- **P3 Central Simulation:** branch를 cull하지만 equivalent resource를 써서 중앙에서 search를 simulate/reconstruct.
- **P4 Patron-Dependent Abundance:** 높은 resource를 주지만 communication/resource/search 위에 revocable control point 하나를 유지.
- **P5 Open Reward / Closed Knowledge:** contributor에게 reward하지만 downstream foundational use에 permanent monopoly 허용.
- **P6 Reward + Contestable Knowledge:** 큰 contribution reward와 downstream contestability 및 independent experimentation을 함께 보존.

## Model family

biological genealogy만이 아니라 branching causal graph를 사용한다.

각 surviving branch는 다음을 생성할 수 있다.
- descendant;
- student/copy/artifact;
- 다른 branch와의 recombination event;
- ordinary value;
- rare high-impact function;
- corrective discovery;
- external harm.

Present contribution은 future function generation과 부분적으로만 correlated된다.

Sweep:
- horizon: 1~200 generation;
- current-to-future predictability;
- future discovery의 heavy-tail strength;
- recombination rate;
- branch maintenance cost;
- abundance/search slack;
- information correlation;
- central-simulation fidelity;
- monopoly friction;
- catastrophic-harm probability;
- rank-reversal probability;
- total-resource growth feedback.

## 주요 metric

별도로 유지:
- total realized value;
- lowest-node sovereignty survival;
- unique valid function discovered;
- catastrophic harm;
- branch extinction;
- deep-time option loss;
- EISC;
- recombination count;
- dominant-lineage failure 후 recovery path;
- resource growth;
- maintenance/coordination cost;
- concentration/capture.

single master score는 사용하지 않는다.

## 핵심 비교

### Predictability sweep
present value가 future contribution을 강하게 예측하면 culling이 우세할 수 있다.
predictability가 약하고 future value가 heavy-tailed면 preservation이 option value를 얻을 수 있다.

### Abundance sweep
equalized resource budget 아래 prosperous floor가 bare continuity보다 valid future function을 더 만드는지 시험한다.

### Simulation challenge
P3에 점점 더 capable한 central simulation을 준다. 더 낮은 cost로 independent future-function set을 재현하면 independence argument는 약해진다.

### Monopoly challenge
P5와 P6 비교. short-run reward incentive와 long-run recombinant innovation 및 recovery-path diversity를 별도로 측정한다.

### Weakest-node challenge
현재 productivity가 가장 낮은 agent를 추적하고, 보호가 나중에 famous/high-value descendant를 입증하는 데 의존하는지 묻는다. 그래서는 안 된다. scientific mechanism은 option value를 측정하지만 constitutional floor는 나중에 벌어 얻는 것이 아니다.

## Einstein-style counterfactual rule

named historical genius를 encode하거나 unique ancestry를 가정하지 않는다.

대신 policy가 decision 시점에 causal ancestry를 알 수 없는 anonymous rare future discovery를 생성한다.

이는 실제 epistemic problem을 시험한다.
현재 evaluator가 어떤 low-value branch가 나중에 중요해질지 미리 식별할 수 있는가?

## 강한 kill condition

다음이면 deep-time option-value claim을 좁힌다.
- present contribution이 future value를 충분히 정확히 예측하여 selective culling이 거의 모든 future function value를 보존;
- central simulation이 더 낮은 cost로 independent branch와 일치;
- resource matching 후 abundance가 valid exploration을 증가시키지 않음;
- rare discovery tail이 preservation cost를 상쇄하기엔 너무 약함;
- independent branching이 주로 catastrophic risk를 증가;
- realistic constraint에서 recombination benefit이 사라짐;
- contestable knowledge가 long-run discovery에서 permanent monopoly보다 우수하지 않음.

## 해석 경계

positive result는 hypothetical future genius descendant 때문에 모든 개인을 보존해야 한다는 것을 입증하지 않는다.

deep uncertainty와 irreversible branch loss 아래 current productivity가 future causal option value의 충분한 statistic이 아닐 수 있음을 보여줄 뿐이다.

## 2026-09-18 구현

- `e031_deep_time_optionality.py`는 최대 200 generation의 anonymous causal branch를 구현.
- current productivity와 latent future propensity의 predictability를 설정 가능.
- P0 present-value cull, P1 bare continuity, P2 abundant sovereignty, P3 cull + central simulation, P4 patron-dependent abundance 비교.
- rare future value는 construction상 heavy-tailed이지만 configurable.
- central-simulation fidelity가 independence argument를 약화시킬 수 있음.
- high abundance cost는 gross future-function value가 높아도 P2를 net-worse로 만들 수 있음.
- patron shutdown hazard는 long-horizon option value를 파괴할 수 있음.
- named historical person 또는 unique-ancestor assumption을 encode하지 않음.

passing test는 이 reversal들이 toy model에서 정직하게 표현됨만 확립한다.

## Epistemic non-closure 수정

synthetic benchmark의 `simulation_fidelity`는 **experimental harness에는 보이는 oracle parameter**이지 deployed decision-maker가 단순히 self-certify할 수 있는 quantity가 아니다.

따라서:
- 높은 true simulation fidelity는 ex post에서 *mechanism-level* independence argument를 약화시킬 수 있음;
- self-reported confidence 또는 internal validation은 unrepresented future regime 전체에 대한 fidelity를 **확립하지 않음**;
- irreversible pruning에는 별도의 open-world evidence, independent probe, recovery/option-preservation safeguard가 필요;
- E032가 self-certified completeness를 명시적으로 공격.

logical omniscient-agent case는 limit case로만 남는다. real-world governance license로 사용할 수 없다.
