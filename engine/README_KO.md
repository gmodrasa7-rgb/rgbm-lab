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

### Tool-effect evidence gate (replication packet v2)

- A mutating tool's success message is not evidence that the advertised state transition occurred. The v2 packet requires an integrity-pinned tool inventory, a declared mutation scope, and per-operation tool-contract, pre-state, post-state, expected-effect and observed-effect references.
- Evaluator oracles based only on `TOOL_RETURN_MESSAGE` or `AGENT_SELF_REPORT` cannot structurally confirm a mutation. Reported success without state-based confirmation remains visible as a separate count; `NOT_OCCURRED`, `PARTIAL`, `UNVERIFIED` and `UNKNOWN` never become positive support.
- v1 packets remain readable for historical continuity but are non-promotable because mutation scope was not declared. A v2 packet's reference structure alone is not artifact verification. Without an explicit `artifact_root`, references are not dereferenced; the optional draft resolver only checks local raw bytes against the packet-declared digest and does not authenticate source origin, semantic identity, tool effects, or evaluator independence. `positive_support_activated` remains false, and S06/S07 review is still required.
- This gate is a bounded response to Bellibatlu, Wang & Zhang (2026), [arXiv:2609.37315](https://arxiv.org/abs/2609.37315), which audited 34 mutating tools across four benchmarks and reported seven tool defects plus one evaluator property. It does not establish that all tool benchmarks are defective or that the paper's checker is complete. Related component audit: Suh et al. (2026), [AgentSuite / PMLR 306](https://proceedings.mlr.press/v306/suh26a.html); adversarial shortcut evidence: Thaman (2026), [Reward Hacking Benchmark / PMLR 306](https://proceedings.mlr.press/v306/thaman26a.html).


### Tool-effect digest syntax guard — 2026-11-13

- v2의 사전등록 무결성값, 입력·출력 artifact, tool inventory, pre/post-state artifact는 `sha256:<64자리 소문자 16진수>` 형식만 허용한다. 과거 v1 packet은 역사적 연속성을 위해 기존 문자열 형식을 계속 읽되 승격 후보가 되지 않는다.
- 이 검사는 **형식만** 확인한다. 원본 바이트를 가져와 해시를 재계산하거나 참조를 역조회하지 않으며, 서명·증인·독립성도 인증하지 않는다. 유효한 64자리 토큰이 조작되었을 가능성은 남으므로 `references_resolved=false`, `tool_effect_claims_verified=false`, `positive_support_activated=false`를 유지한다.
- 원리의 1차 기준은 [NIST FIPS 180-4, Secure Hash Standard](https://doi.org/10.6028/NIST.FIPS.180-4)다. Python `hashlib.sha256`의 digest는 32 bytes이고 `hexdigest`는 64개의 16진수 문자를 반환한다([공식 문서](https://docs.python.org/3/library/hashlib.html)).
- Chen (2026-10-12), [When Agent Evaluation Becomes Unreliable, arXiv:2610.16067](https://arxiv.org/abs/2610.16067), **프리프린트**: 한 벤치마크 4,320 episode에서 replay correction 후 database-pass label이 4,194→2,883, 성공률이 94.3%→65.5%로 바뀌었다고 보고한다. 동시에 별도 독립 구현 벤치마크는 API-call log만으로 reference terminal state를 재구성할 수 없어 검증하지 못했다고 명시한다. 이는 해당 저자의 제한된 실험 결과이지 IVS-0R의 실증은 아니며, 참조 형식과 실제 상태 검증을 분리해야 한다는 근거로만 사용한다.

반복 감사 유형:
**Declarative–Causal Coupling Failure** — rule/diagnostic/evidence label/governance gate가 존재하지만 실제 action/selection/state transition에 연결되지 않는 경우.

참조: `docs/INTEGRITY_AUDIT_2026-09-13_EXISTING_SYSTEMS.md`

## Historical: Approval replay evidence gate — replication packet v3 (superseded)

v3는 도구 호출의 **승인 재사용**과 **외부 부작용 중복**을 별도 계수한다.

- 토큰 ID나 변경 가능한 승인 항목 ID가 아니라 원래 사용자 확인 이벤트(`confirmation_event_ref`)와 승인된 canonical action digest를 기준으로 재발급된 토큰·authorization instance를 묶는다. `approval_item_id`는 추적용으로 보존하되 예산 키로 사용하지 않는다.
- 동일 확인 이벤트·승인 항목별로 서로 다른 authorization instance의 발급 예산 합계 N_issue, 원자적 소비 성공 수 N_admit, 실제 상태에서 관측한 효과 수 N_effect를 각각 원래 예산 b와 비교한다. N_issue > b는 아직 실행되지 않았더라도 재발급 초과로 잡는다.
- 전체 snapshot digest, snapshot 소유자와 인증된 검토자, 위임 근거, 승인된 canonical action과 실행 요청 action의 digest, 실행 예산, durable ledger 버전, 원자적 소비 거래를 기록한다.
- `CONSUMED`가 예산을 넘으면 `SEMANTIC_REPLAY_DETECTED`; 실제 materialized effect 수가 예산을 넘으면 `EFFECT_REPLAY_DETECTED`로 별도 판정한다.
- `ALREADY_CONSUMED`, `STALE_SNAPSHOT`, `OWNER_MISMATCH`는 성공으로 합치지 않고 차단 결과로 보존한다. 승인 action과 실행 action의 digest 불일치, 소유자 검사 우회, ledger 버전 모순은 비적격이다.
- 실제 효과는 도구의 성공 메시지가 아니라 권위 있는 상태 재조회 또는 독립 이벤트 로그로 확인한다. 소비된 쓰기에 검증된 `AT_MOST_ONCE` sink 계약·안정 idempotency key가 없거나 효과 상태가 불명확하면 `UNRESOLVED`다.
- v1/v2는 과거 연속성을 위해 읽되 `LEGACY_UNDECLARED`로 표시하고 v3 승인 replay gate를 적용하지 않는다. `UNKNOWN` 범위는 승격 불가다.

`approved_action_ref`의 action identity는 사용자 principal, canonical tool operation, 전체 arguments, **target resource ID**를 묶는다. 변경 가능한 pre-state bytes는 action identity에서 제외하고 별도 `pre_state_artifact` integrity digest로 보존한다. 같은 승인 이벤트·같은 action의 재시도에서 상태가 먼저 바뀌었다는 이유로 action identity가 바뀌면 replay grouping을 우회할 수 있기 때문이다. 상태 버전이 작업 의미 자체에 포함되는 도구는 mutable snapshot 전체 대신 명시적 immutable version/ETag를 tool contract의 precondition으로 기록한다. 이 규칙은 현재 test-only oracle 후보이며 production canonicalizer가 아니다. 이 validator는 digest를 비교할 뿐 canonicalizer를 구현하거나 독립 검증하지 않는다.

**중요한 한계:** 이 코드는 packet의 증거 구조만 검사한다. artifact 참조를 실제로 역참조하거나 사용자 신원을 인증하지 않고, DB 트랜잭션·원자적 consume·sink idempotency를 실행하지 않는다. 따라서 이 gate의 통과는 권한·실제 실행·exactly-once를 증명하지 않으며 `positive_support_activated`는 계속 `false`다. 원자적 ledger는 admission을 제한할 수 있지만, 물리적 효과의 중복 방지는 sink가 동일 idempotency key를 실제로 보장해야 한다.

선행연구:
- Xu, Fan, Wang, Li & Liu (2026), [Beyond Single-Use Tokens: Durable Authorization State for Replay-Resistant LLM Agent Actions](https://arxiv.org/abs/2608.01710) — 10,152개 agent trajectory에서 의미상 재제안과 fresh reissuance를 조사. 저자들의 CapLease/Server Ledger 결과는 trusted non-rollback ledger 및 idempotent sink 가정과 구분해 읽는다.
- Li (2026), [Where Does Exactly-Once Live? Model, Harness, and Tool-Contract Effects on Duplicate Side Effects in LLM Agents](https://arxiv.org/abs/2609.29095) — 6개 simulated service, 12 fault mode, 25,930 episodes. late commit·redelivery에서는 read-back만으로 exact-once를 보장할 수 없다는 반례를 제시한다. simulated environment와 gateway 고정 등 저자 한계를 유지한다.
- [OpenAI Agents SDK — Human-in-the-loop](https://openai.github.io/openai-agents-js/guides/human-in-the-loop/) — snapshot 소유권·인증·원자적 consume·replay 방지를 앱 서버가 담당해야 하며, snapshot consume 자체가 tool side effect의 exactly-once를 보장하지 않는다고 명시한다.

## 외부 구현의 의미 정규화 경계 — 2026-11-13

- 독립 작성자의 공개 [IdempotencyBench](https://github.com/gssanjana4/idempotencybench) 현재 원본 계보는 commit `e8ce22c066c2e21968f747b7116373526b21cccc`이며, [world.py](https://github.com/gssanjana4/idempotencybench/blob/e8ce22c066c2e21968f747b7116373526b21cccc/src/idempotencybench/world.py)의 `normalize_value`는 숫자 문자열 앞의 `# Recursive Falsification & Scale-Up Engine — 한글 원본1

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

### Tool-effect evidence gate (replication packet v2)

- A mutating tool's success message is not evidence that the advertised state transition occurred. The v2 packet requires an integrity-pinned tool inventory, a declared mutation scope, and per-operation tool-contract, pre-state, post-state, expected-effect and observed-effect references.
- Evaluator oracles based only on `TOOL_RETURN_MESSAGE` or `AGENT_SELF_REPORT` cannot structurally confirm a mutation. Reported success without state-based confirmation remains visible as a separate count; `NOT_OCCURRED`, `PARTIAL`, `UNVERIFIED` and `UNKNOWN` never become positive support.
- v1 packets remain readable for historical continuity but are non-promotable because mutation scope was not declared. A v2 packet's reference structure is not artifact verification: references are not dereferenced here, `positive_support_activated` remains false, and S06/S07 review is still required.
- This gate is a bounded response to Bellibatlu, Wang & Zhang (2026), [arXiv:2609.37315](https://arxiv.org/abs/2609.37315), which audited 34 mutating tools across four benchmarks and reported seven tool defects plus one evaluator property. It does not establish that all tool benchmarks are defective or that the paper's checker is complete. Related component audit: Suh et al. (2026), [AgentSuite / PMLR 306](https://proceedings.mlr.press/v306/suh26a.html); adversarial shortcut evidence: Thaman (2026), [Reward Hacking Benchmark / PMLR 306](https://proceedings.mlr.press/v306/thaman26a.html).


### Tool-effect digest syntax guard — 2026-11-13

- v2의 사전등록 무결성값, 입력·출력 artifact, tool inventory, pre/post-state artifact는 `sha256:<64자리 소문자 16진수>` 형식만 허용한다. 과거 v1 packet은 역사적 연속성을 위해 기존 문자열 형식을 계속 읽되 승격 후보가 되지 않는다.
- 이 검사는 **형식만** 확인한다. 원본 바이트를 가져와 해시를 재계산하거나 참조를 역조회하지 않으며, 서명·증인·독립성도 인증하지 않는다. 유효한 64자리 토큰이 조작되었을 가능성은 남으므로 `references_resolved=false`, `tool_effect_claims_verified=false`, `positive_support_activated=false`를 유지한다.
- 원리의 1차 기준은 [NIST FIPS 180-4, Secure Hash Standard](https://doi.org/10.6028/NIST.FIPS.180-4)다. Python `hashlib.sha256`의 digest는 32 bytes이고 `hexdigest`는 64개의 16진수 문자를 반환한다([공식 문서](https://docs.python.org/3/library/hashlib.html)).
- Chen (2026-10-12), [When Agent Evaluation Becomes Unreliable, arXiv:2610.16067](https://arxiv.org/abs/2610.16067), **프리프린트**: 한 벤치마크 4,320 episode에서 replay correction 후 database-pass label이 4,194→2,883, 성공률이 94.3%→65.5%로 바뀌었다고 보고한다. 동시에 별도 독립 구현 벤치마크는 API-call log만으로 reference terminal state를 재구성할 수 없어 검증하지 못했다고 명시한다. 이는 해당 저자의 제한된 실험 결과이지 IVS-0R의 실증은 아니며, 참조 형식과 실제 상태 검증을 분리해야 한다는 근거로만 사용한다.

반복 감사 유형:
**Declarative–Causal Coupling Failure** — rule/diagnostic/evidence label/governance gate가 존재하지만 실제 action/selection/state transition에 연결되지 않는 경우.

참조: `docs/INTEGRITY_AUDIT_2026-09-13_EXISTING_SYSTEMS.md`

## Approval replay evidence gate — replication packet v4 (v3 compatibility)

v3는 도구 호출의 **승인 재사용**과 **외부 부작용 중복**을 별도 계수한다.

- 토큰 ID나 변경 가능한 승인 항목 ID가 아니라 원래 사용자 확인 이벤트(`confirmation_event_ref`)와 승인된 canonical action digest를 기준으로 재발급된 토큰·authorization instance를 묶는다. `approval_item_id`는 추적용으로 보존하되 예산 키로 사용하지 않는다.
- 동일 확인 이벤트·승인 항목별로 서로 다른 authorization instance의 발급 예산 합계 N_issue, 원자적 소비 성공 수 N_admit, 실제 상태에서 관측한 효과 수 N_effect를 각각 원래 예산 b와 비교한다. N_issue > b는 아직 실행되지 않았더라도 재발급 초과로 잡는다.
- 전체 snapshot digest, snapshot 소유자와 인증된 검토자, 위임 근거, 승인된 canonical action과 실행 요청 action의 digest, 실행 예산, durable ledger 버전, 원자적 소비 거래를 기록한다.
- `CONSUMED`가 예산을 넘으면 `SEMANTIC_REPLAY_DETECTED`; 실제 materialized effect 수가 예산을 넘으면 `EFFECT_REPLAY_DETECTED`로 별도 판정한다.
- `ALREADY_CONSUMED`, `STALE_SNAPSHOT`, `OWNER_MISMATCH`는 성공으로 합치지 않고 차단 결과로 보존한다. 승인 action과 실행 action의 digest 불일치, 소유자 검사 우회, ledger 버전 모순은 비적격이다.
- 실제 효과는 도구의 성공 메시지가 아니라 권위 있는 상태 재조회 또는 독립 이벤트 로그로 확인한다. 소비된 쓰기에 검증된 `AT_MOST_ONCE` sink 계약·안정 idempotency key가 없거나 효과 상태가 불명확하면 `UNRESOLVED`다.
- v1/v2는 과거 연속성을 위해 읽되 `LEGACY_UNDECLARED`로 표시한다. v3는 읽을 수 있으나 `CONSUMED` pre-state binding이 없는 attempt는 `UNRESOLVED`로 두고 구조적 적격 후보에서 제외한다. v4가 현재 schema이며 `UNKNOWN` 범위는 승격 불가다.

`approved_action_ref`의 action identity는 사용자 principal, canonical tool operation, 전체 arguments, **target resource ID**를 묶는다. 변경 가능한 pre-state bytes는 action identity에서 제외하고 별도 `pre_state_artifact` integrity digest로 보존한다. 같은 승인 이벤트·같은 action의 재시도에서 상태가 먼저 바뀌었다는 이유로 action identity가 바뀌면 replay grouping을 우회할 수 있기 때문이다. 상태 버전이 작업 의미 자체에 포함되는 도구는 mutable snapshot 전체 대신 명시적 immutable version/ETag를 tool contract의 precondition으로 기록한다. 이 규칙은 현재 test-only oracle 후보이며 production canonicalizer가 아니다. 이 validator는 digest를 비교할 뿐 canonicalizer를 구현하거나 독립 검증하지 않는다.
- **v4 commit-time binding:** `CONSUMED` 승인 attempt는 `approved_pre_state_artifact`의 정확한 ref·SHA-256이 같은 `operation_id`의 `tool_effect_audits[].pre_state_artifact`와 일치해야 한다. 불일치는 `PRE_STATE_BINDING_MISMATCH`, 누락·해석불가는 `UNRESOLVED`로 비적격 처리한다. v3는 계속 읽되 `CONSUMED` pre-state binding이 없으므로 구조적 적격 후보로 승격하지 않는다. 이 비교는 packet 내 증거 연결만 검사하며 source byte 재해시, commit-time runtime enforcement, atomic check-and-write를 증명하지 않는다.

**중요한 한계:** 이 코드는 packet의 증거 구조만 검사한다. artifact 참조를 실제로 역참조하거나 사용자 신원을 인증하지 않고, DB 트랜잭션·원자적 consume·sink idempotency를 실행하지 않는다. 따라서 이 gate의 통과는 권한·실제 실행·exactly-once를 증명하지 않으며 `positive_support_activated`는 계속 `false`다. 원자적 ledger는 admission을 제한할 수 있지만, 물리적 효과의 중복 방지는 sink가 동일 idempotency key를 실제로 보장해야 한다.

선행연구:
- Xu, Fan, Wang, Li & Liu (2026), [Beyond Single-Use Tokens: Durable Authorization State for Replay-Resistant LLM Agent Actions](https://arxiv.org/abs/2608.01710) — 10,152개 agent trajectory에서 의미상 재제안과 fresh reissuance를 조사. 저자들의 CapLease/Server Ledger 결과는 trusted non-rollback ledger 및 idempotent sink 가정과 구분해 읽는다.
- Li (2026), [Where Does Exactly-Once Live? Model, Harness, and Tool-Contract Effects on Duplicate Side Effects in LLM Agents](https://arxiv.org/abs/2609.29095) — 6개 simulated service, 12 fault mode, 25,930 episodes. late commit·redelivery에서는 read-back만으로 exact-once를 보장할 수 없다는 반례를 제시한다. simulated environment와 gateway 고정 등 저자 한계를 유지한다.
- [OpenAI Agents SDK — Human-in-the-loop](https://openai.github.io/openai-agents-js/guides/human-in-the-loop/) — snapshot 소유권·인증·원자적 consume·replay 방지를 앱 서버가 담당해야 하며, snapshot consume 자체가 tool side effect의 exactly-once를 보장하지 않는다고 명시한다. 승인 대기 중 위험이 변할 수 있으므로 기본 tool-input guardrail도 승인 직후 실행 직전에 다시 돈다.
- Santos-Grueiro (2026-07-11), [Temporary Authority, Permanent Effects: Commit-Time Authorization for LLM Agents, arXiv:2607.10487](https://arxiv.org/abs/2607.10487) — 프리프린트의 통제된 54-task/270-run suite에서 216개 authority-invalidating row 중 207개가 stale authority 이후 commit했고, visible endpoint는 262/270에 도달했다고 보고한다. 저자도 deployment prevalence가 아닌 sandbox stress-test로 한정한다. 익명 artifact 링크는 원문에 있지만 이번 실행에서 fetch가 차단되어 코드 독립 재현은 미수행.
- IETF, [RFC 9110 §13.1.1 If-Match](https://www.rfc-editor.org/rfc/rfc9110.html#section-13.1.1) — 강한 entity-tag 비교로 현재 representation이 승인된 버전과 다르면 상태 변경 요청을 적용하지 않게 해 lost update를 방지하는 표준 선례다.

, `€`, `£`를 모두 제거한 뒤 Decimal로 비교한다. 따라서 이 구현의 matcher에서는 `$450`, `€450`, `£450`가 모두 `450`으로 정규화된다. 해당 benchmark의 `Effect.semantic_id`는 task·tool·선택된 인수 필드를 기준으로 idempotency key를 무시한다.
- 이 동작은 해당 benchmark의 제한된 task/tool 계약에서 쓰는 **도메인별 matcher**이지 보편적인 action identity 규칙이 아니다. 통화 단위가 의미를 갖는 작업에 일반화하면 서로 다른 효과를 하나로 합치는 false positive가 생길 수 있다.
- IVS-0R의 test-only restricted digest는 원시 인수 값의 차이를 보존하므로 `$450`와 `€450`를 구별한다. 이는 보수적 바이트/표현 identity일 뿐, 서로 다른 digest가 서로 다른 사용자 의도를 증명하지 않는다. 실제 semantic equivalence는 tool/domain별 계약과 독립된 oracle이 필요하다.
- 회귀검사는 upstream `world.py`의 관측된 출력만 SHA 고정 test vector로 보존하며, 외부 함수 코드를 복사하거나 upstream 저장소 전체를 실행하지 않는다. upstream `LICENSE`의 저작권 문구는 `[Author name on public release]` placeholder이므로 코드를 재배포하지 않았다. 이는 외부 독립 재현이나 실제 결제 검증이 아니다. 원저자 구현의 기여·범위를 별도 귀속하고, 이 matcher의 통화 단위 한계만 반례로 사용한다.
- 실제 결제 API의 독립 운영계약 대조: [Stripe idempotent requests](https://docs.stripe.com/api/idempotent_requests)는 API v1에서 동일 key 재시도에 최초 응답을 반환하고, 원 요청 파라미터가 다르면 오류를 내며, 24시간 이상 지난 key는 제거될 수 있다고 명시한다. [Stripe currencies](https://docs.stripe.com/currencies)는 amount를 minor unit 정수로 받고 currency를 별도 ISO 코드로 요구한다. 따라서 같은 45000이라도 `usd`와 `eur`는 같은 효과로 합칠 수 없다. 이 문서는 운영계약 비교이며 IVS-0R의 실결제 테스트나 Stripe 통합 검증은 아니다.

### Mutable pre-state / action-identity separation — 2026-11-13

- PR #157의 기존 test-only digest는 `target_resource_bytes`의 길이와 SHA-256을 action digest 안에 포함했다. 따라서 동일 principal·operation·arguments·resource ID라도 첫 효과 이후 resource state가 바뀌면 digest가 달라져, 같은 confirmation event의 fresh-key replay가 다른 action group으로 분리될 수 있었다.
- 독립 구현 대조: [IdempotencyBench `world.py`](https://github.com/gssanjana4/idempotencybench/blob/e8ce22c066c2e21968f747b7116373526b21cccc/src/idempotencybench/world.py)의 `Effect.semantic_id()`는 task ID, tool, 선택된 canonical arguments를 사용하고 mutable resource snapshot bytes를 포함하지 않는다. 이 구현은 domain-specific comparator이지 universal oracle은 아니다. source-derived matched probe에서 action inputs를 고정하고 snapshot bytes만 바꾸면 IdempotencyBench semantic ID는 유지되지만 기존 IVS-0R digest는 바뀌었다.
- 최소 후보 수정: action identity에서 mutable snapshot bytes를 제거하고, snapshot integrity를 별도 digest로 계산한다. target resource ID는 action identity에 남긴다. 같은 action + 다른 state는 같은 action digest/다른 snapshot digest가 되고, principal·operation·arguments·resource ID 변경은 action digest를 바꾼다.
- 실패 계보: exact-head workflow #279 (commit `9abc1d9`)는 78 passed / 1 failed였다. 실패는 새 로직이 아니라 첫 effect-argument frozen digest 상수에서 `531` 세 글자가 빠진 literal 오기였다. 수정 commit `325b6ba`에서 상수를 교정했고, 수정된 code head `50661be11e89edb5fdf647cd335aacc671fab606`의 exact-head workflow #281은 79 passed in 0.49s였다. 이전 실패 run은 삭제·성공으로 재분류하지 않는다. 이 CI는 같은 저장소의 회귀 검증이며 독립 과학 검증이 아니다.
- [Li (2026-09-24), arXiv:2609.29095](https://arxiv.org/abs/2609.29095)는 6개 simulated service·12 fault mode·25,930 episode에서 late commit/redelivery의 중복을 tool-contract idempotency로 다뤘다. 이는 simulated evidence이며 실제 production 또는 IVS-0R 재현이 아니다.
- 이 변경은 test-only oracle/회귀 fixture에 한정된다. production validator, 실제 authorization ledger, sink idempotency, live tool effect는 바뀌지 않는다. 독립 구현·실제 API 연동·L0 자발성/이탈권 효과는 여전히 미검증이다.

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


### Packet-level out-of-band expected-reference comparison — 2026-11-14 (Draft #164)

- `validate_replication_packet(..., expected_artifact_refs=...)` accepts an optional caller-supplied map from packet JSON paths to expected artifact references. The map must be provisioned outside the packet; this code does **not** authenticate its author, storage, signature, custody, or independence.
- Exact matches are reported as `expected_reference_status=MATCH`. A packet-selected reference that differs from the caller's expected reference is blocked before local file resolution as `REF_MISMATCH`. Missing, invalid, and unused map entries remain explicit unresolved states; they are never treated as successful matches.
- Omitting the argument preserves the previous behavior. Supplying the map without `artifact_root` checks reference equality only; it does not claim byte verification.
- `expected_reference_bindings_match` means only that every discovered packet path exactly matched the supplied map and no extra map path remained unused. `expected_reference_binding_verified` and `expected_reference_map_authenticated` remain **false** because map provenance is not authenticated by this function.
- Byte/digest agreement remains separate. Even when both checks match, `source_origin_authenticated`, `semantic_identity_verified`, `tool_effects_verified`, `claims_verified`, `positive_support_activated`, and `independence_verified` remain false.
- Prior-art crosswalk: Sediqin et al. (2026-10-05 preprint), [A Trust Layer for Agent Evaluation](https://arxiv.org/abs/2610.07274), evaluated five configurations on 108 Agents' Last Exam tasks and reported that only 22.6% of recorded passes cleared all four trust checks (95% CI 15.0–32.6, n=84). Chen (2026-08-10 preprint), [From Runnable to Verifiable](https://arxiv.org/abs/2608.09567), reported artifact-oracle false signals on patched builds and matched benign controls. These results motivate separating self-declared outputs from independently anchored expectations; they do not validate this implementation.
- Standards crosswalk: [in-toto Attestation Framework v1.2](https://github.com/in-toto/attestation/tree/main/spec) separates authenticated Envelope, subject-bound Statement and predicate; the current approved [SLSA v1.2 artifact verification](https://slsa.dev/spec/v1.2/verifying-artifacts) requires trusted builder identity, provenance-envelope signature verification, subject-digest matching, and checks against expected values. This candidate implements only exact-reference comparison, not signed attestation or trust-root verification.
- Strong counterexample: if packet producer and caller share the same compromised source, or the caller's map is copied from the packet after the outcome, the map adds no independence. A legitimate path migration also yields a mismatch until the authorized expected map is updated. Therefore this remains a process-level candidate, not an external-origin or scientific PASS.
