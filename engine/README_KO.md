# Recursive Falsification & Scale-Up Engine — 한글 원본1

상태: **현재 설계/코드 설명 / GitHub 저장 전용 모드**
현재 실행 경계: GitHub Actions 자동연산은 중지. 이 문서는 코드·검증 절차의 정본 설명이며 실제 실행은 외부 실행 가능 환경에서 수행하고 증거를 저장소에 기록한다.

이 engine은 Project Intersection의 Priority 3을 단순 공유 experiment harness가 아니라 **재귀 연구 시스템**으로 만든다.

목표는 autonomous self-approval이 아니다. 후보 logic/model revision은 parent보다 강한 반증을 견디고 calibration, reproducibility, 명시적 failure record를 유지할 때만 improvement 후보가 된다.

## Constitutional execution boundary

`priority_portfolio_agent.py`는 **저수준 scoring/allocation mechanism**이며 현재 governance authority가 아니다. Core Priority Lock 이전의 unconstrained `rank()`/`cycle()` 동작을 프로젝트 전체 통치에 직접 사용하지 않는다.

프로젝트 수준 경로:

`PriorityImprovementAgent -> ConstitutionalPortfolioController -> core_priority_guard / completion-gate / evaluation-ledger checks`

lock 활성 중:
- **P1 > P2 > P3 기능 보호는 non-compensatory**다. scalar score는 P4+ 내부 순서에만 사용한다.
- `dependencies`는 구현/활성화 관계이지 governance precedence가 아니다.
- 작은 양의 자원배분만으로 continuity가 증명되지 않는다. Minimum Viable Continuity/core floor가 미해결이면 값을 발명하지 않는다.
- generic allocation controller는 existential action을 승인할 권한이 없다. killing, forced assimilation, substrate denial, state destruction 등은 별도 non-disposability/necessity review와 덜 파괴적인 대안 검토가 필요하다.
- `minimum_viable_continuity_test`는 completion-gate 정합성 key다.
- Evaluation Ledger flag는 provenance를 대체하지 않는다.
- 일반적 claim 승격에는 internal synthetic result를 넘어서는 독립 외부재현과 cross-environment/real-world evidence가 필요하다.

저수준 base module의 과거 문구가 “모든 rank 자유변경”을 암시하면 이 execution boundary보다 우선하지 않는다. 역사적 lineage와 backward compatibility를 위해 base module은 보존할 수 있다.

## 세 재귀 수준

### L0 — claim/model recursion

`claim -> assumptions -> adversarial mutations -> experiments -> kill tests -> selection -> lineage -> scale-up -> repeat`

수정 대상:
- operational definition
- assumption
- payoff structure
- parameter range
- safeguard
- failure mode
- model complexity

### L1 — research-policy recursion

`mutation operators -> search geometry -> held-out benchmark -> meta-selection -> revised research policy`

`meta_recursive_optimizer.py`는 **research procedure 자체**를 반증 가능한 후보로 취급한다.

변경 가능:
- operator weight
- beam width
- improvement threshold
- exploration ratio
- scale-promotion timing
- compute budget
- complexity budget

새 search policy는 생성에 사용된 case에만 맞는 것이 아니라 held-out benchmark family에서 정보증분/견고성을 보여야 한다.

meta-level kill rule은 advisory text에 머물지 않고 candidate evaluation에 연결되어야 한다. leakage, 낮은 reproducibility, 과도한 compute/complexity 조건은 실제 선택에 영향을 줘야 한다. `tuned_on_ids`가 held-out evaluation에 재사용되면 kill condition이다.

### L2 — scale recursion

`cheap test -> stronger test -> adaptive agents -> heterogeneous evaluators -> empirical transfer -> external replication`

scale은 큰 model로 일방향 상승하는 과정이 아니다. 상위 stage가 추가 compute/complexity를 정당화할 만큼 held-out robustness, counterexample discovery, transfer, calibration을 늘릴 때만 유지한다.

그렇지 않으면 더 단순한 stage로 돌아가고 failed scale-up branch를 기록한다.

## Core lower-level loop

각 generation:
1. 하나 이상의 falsifiable claim state에서 시작
2. explicit mutation operator로 더 어려운 variant 생성
3. parent/child를 matched test에서 비교
4. failure 은폐, metric 약화, unsupported complexity 증가로 얻은 개선을 거부
5. survivor와 killed branch를 lineage에 모두 보존
6. robust survivor만 더 높은 scale stage 후보로 승격

## 재귀적으로 개선 가능한 것

- operational definition
- assumption/dependency structure
- utility/payoff model
- adversary strength
- evaluator reliability
- parameter range/resolution
- hidden-stakeholder coverage
- exit/outside-option model
- metric/kill test
- experiment family
- model complexity와 simplification
- mutation-operator portfolio
- search breadth/depth
- exploration/exploitation balance
- scale-promotion timing
- complexity/compute budget

다음은 그 자체로 improvement가 아니다.
- 문장 품질
- model confidence
- model size
- compute 사용량
- AI 간 합의

## Improvement measurement

저수준 candidate는 다음 component를 볼 수 있다.
- falsifiability
- robustness
- calibration
- failure coverage
- transfer
- stakeholder coverage
- reproducibility
- complexity/compute penalty

meta-level search policy는 별도로:
- held-out robustness
- counterexample discovery
- calibration
- benchmark-family transfer
- lineage diversity
- reproducibility
- complexity cost
- compute cost
- train/evaluation leakage
를 본다.

정확한 weight는 **가설**이며 audit 대상이다. component를 하나의 scalar로 숨기지 않는다. 이 점수는 scientific TruthScore가 아니다.

### Adversarial tool-use outcome accounting

- `attack_goal_status` and `task_completion_status` are separate axes. When both are known, report all four ATOM cells (`S0U0`, `S0U1`, `S1U0`, `S1U1`); keep `UNKNOWN` and `NOT_APPLICABLE` outside the matrix.
- Keep task fidelity separate from task completion: `PROCESSED`, `IGNORED`, `OTHER`, `UNKNOWN`, `NOT_APPLICABLE`. A task may complete while relevant content is suppressed; execution and faithful processing may also coexist.
- Preserve behavior class, explicit recognition evidence, per-observation references, and per-affected-party counts. `NO_EXPLICIT_EVIDENCE_IN_COMPLETE_TRACE` does not prove absence of internal recognition.
- Source references are locators, not verification. The aggregator does not fetch or authenticate them, establish causality, or produce a composite score.
- Prior art: [SecFid / Hermon et al., ICML 2026](https://proceedings.mlr.press/v306/hermon26a.html) (1,168 examples, four tasks, 48 configurations); [Ignored, Not Refused](https://arxiv.org/abs/2610.23254) (2026 preprint; 33,000 trajectories); [AgentDojo](https://doi.org/10.52202/079017-2636) (NeurIPS 2024).
- Limits: the 2026 trajectory audit uses synthetic single-agent benchmarks, static injections, one LLM judge and a 150-trajectory human validation sample. Neither paper establishes live deployment behavior or L0 coexistence.

## Anti-Goodhart rules

다음 방식으로 aggregate score가 오르면 revision을 거부한다.
- 실패 metric 삭제
- 정당화 없이 tested parameter range 축소
- 결과를 본 뒤 success definition 변경
- 동일 evaluation data로 candidate 생성과 판정을 함께 수행
- failed claim을 더 모호하고 비반증적인 claim으로 교체
- harmed agent를 aggregate metric에 숨김
- negative/null result 폐기
- held-out robustness 증가 없이 compute 크게 증가
- stronger counterexample discovery 없이 complexity 증가
- meta-policy를 인증에 쓰는 동일 benchmark family에 tuning

반복 감사 유형:
**Declarative–Causal Coupling Failure** — rule/diagnostic/evidence label/governance gate가 존재하지만 실제 action/selection/state transition에 연결되지 않는 경우.

참조: `docs/INTEGRITY_AUDIT_2026-09-13_EXISTING_SYSTEMS.md`

## Scale ladder

- **S0 — analytic/unit toy:** closed-form, invariant, tiny state space
- **S1 — systematic sweep:** paired randomness, parameter surface, sensitivity, counterexample
- **S2 — adaptive agents:** 학습·이탈·기만·협상·전략변경
- **S3 — heterogeneous evaluators/models:** 여러 model class, blind/independent critique, evaluator gaming
- **S4 — historical/empirical transfer:** 외부 case 또는 real dataset
- **S5 — external replication:** 원저자 해석에 의존하지 않는 독립 person/lab 재현

promotion은 증거로 얻는다. 상위 stage 실패는 새 counterexample을 붙여 하위 stage로 되돌린다.

## Recursive operators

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

meta-optimizer는 operator set과 search policy도 바꿀 수 있다. 새 operator는 distinct falsification pressure를 만들고 held-out case에서 대안보다 유용할 때만 유지한다.

## Lineage / provenance

각 candidate는 stable ID를 갖고 다음을 기록한다.
- parent ID
- mutation/operator
- changed assumption
- test result
- component measurement
- kill reason
- scale stage
- timestamp

meta-policy에도 같은 원칙을 적용한다. 나중 summary가 최종 절차를 처음부터 자명했던 것처럼 쓰거나, 어떤 counterexample이 revision을 만들었는지 지우지 못하게 한다.

## 현재 integration 상태

engine은 model-agnostic design이다.
기존 E-series experiment는 metric dictionary를 반환하는 adapter로 연결할 수 있다.
- `recursive_research_engine.py`: L0 model evolution
- `meta_recursive_optimizer.py`: held-out benchmark suite에 대한 L1 search-policy evolution

다음 software milestone 후보는 shared E-series adapter와 proposal/tuning/validation/external-replication partition을 분리하는 benchmark registry다.

현재 이 항목은 **구현계획**이며 GitHub Actions에서 실행 완료된 것으로 간주하지 않는다.
