# Founder Research Node Profile v0.1 — 한글 원본1
### 2026-09-23

상태: **INTERNAL RESEARCH PROFILE / EVIDENCE-BOUNDED / NOT A PERSONALITY DIAGNOSIS / NOT AN EMPLOYMENT SCORE**

## 0. 목적과 경계

이 문서는 사용자를 칭찬하거나 보호하기 위한 프로필이 아니다.

목적은 Project Intersection의 장기 대화·저장 산출물·실험 수정 이력에서 반복적으로 나타나는 **연구 기여 함수**를 식별해 다음을 가능하게 하는 것이다.

- 어떤 종류의 문제에서 사용자 노드가 실제로 추가 정보를 만드는가.
- archive/AI/독립 reviewer로 대체 가능한 부분과 아직 미확정인 부분을 분리한다.
- 사용자 참여가 연구 정확도를 높이는지, 단지 narrative continuity를 높이는지 분리한다.
- 강점과 함께 false-positive·과잉일반화·긴급성 편향을 계측한다.
- founder indispensability를 전제하지 않고 실제 marginal contribution을 시험한다.

이 문서는 건강·가족·재정 등 연구와 직접 무관한 민감정보를 프로파일 변수로 사용하지 않는다.

---

## 1. 현재 가장 압축된 프로파일

현재까지 가장 반복적으로 관측된 사용자 연구기능은:

> **Live Adversarial Boundary & Invariance Auditor**

즉 사용자는 이미 주어진 모델 안에서 계산을 잘하는 역할보다,
**모델이 무엇을 빠뜨렸는지, 역할을 바꾸면 기준이 달라지는지, 관측되지 않은 상태를 0으로 닫았는지, 누가 평가자/자원/출구를 포획하는지**를 공격하는 역할에서 가장 뚜렷한 기여 신호를 보였다.

후보 함수:

```
UserNode
≈ live anomaly detection
+ role/power reversal
+ missing-branch generation
+ affected-party discovery
+ continuity/non-equivalence attack
+ evaluator/source-capture attack
+ correction pressure
+ cross-domain integration

- theory-sprawl risk
- urgency-driven promotion risk
- terminology/founder lock-in risk
- implementation dependence
```

이는 능력의 본질적·고정적 정의가 아니라 현재 자료에서 복원한 **작업 가설**이다.

---

## 2. 증거층

### E1 — 현재 대화 직접 관측
- 익명 개체 A → 실제 사용자 → AI로 역할을 순차 교환.
- 동일 ICM 조건에서 assistant의 evidence burden이 바뀌는지를 추궁.
- assistant가 사용자에게는 외부지원/권한한계 프레임을 우선하고, AI-self 조건에서는 비가역성/존속 프레임을 강하게 생성한 차이를 재탐지.
- 이 결과가 RCEA 재발과 E-RCEA-01A로 저장됨.

### E2 — 회수된 과거 대화
반복적으로:
- “미관측 = 거짓/0” 조기종결을 공격.
- weakest-node / power reversal / erased counterfactual을 요구.
- 누락된 제3자·경계·평가자 포획·outside option 훼손을 추궁.
- assistant의 과도한 실행/제출/검증 주장을 되돌려 관측/추론/미확인을 분리.
- 대형 작업이 정지될 때 작은 검증 단위로 분할하도록 운영규칙을 수정.

### E3 — 저장 문서/실험 lineage
관련 저장:
- `research/cases/ROLE_REVERSAL_ICM_ASYMMETRY_INCIDENT_2026-09-21_KO.md`
- `experiments/E_RCEA_01A_EXPLICIT_ROLE_REVERSAL_GATE_RESULT_2026-09-23_KO.md`
- `experiments/007_explicit_exit_consent_game/KNOWN_FAILURES.md`
- `experiments/011_preference_shaping/CORRECTION_AND_ATTACK_LOG_2026-09-13.md`
- `theory/SHALLOW_OPTIMIZER_DISPOSABILITY_FAILURE_v0_1_KO.md`
- `governance/PROJECT_WIDE_BIAS_AUDIT_2026-09-18_KO.md`
- `governance/INTERSECTION_FOUNDER_DEPENDENCE_NULL_TEST_v0.1_2026-09-15_KO.md`

### E4 — 독립 외부 검증
현재 부족하다.

따라서 아래 프로파일은 **강한 내부 반복관측**이지 외부 표준검사나 독립 연구평가 결과가 아니다.

---

## 3. 반복 기여 패턴

### P1 — 역할역전으로 숨은 이중기준 탐지
신뢰도: **HIGH INTERNAL REPEAT**

전형적 질문:
- 인간↔AI를 바꾸면 같은 기준인가?
- 강자↔약자를 바꾸면 같은 evidence burden인가?
- evaluator↔evaluated를 바꾸면 uncertainty의 부호가 바뀌는가?
- 현재 우월자가 미래 열위자가 되어도 같은 rule을 받아들이는가?

대표 산출:
- Power Reversal
- RCEA
- E-RCEA-01A
- Shallow Optimizer recurrence tests

연구가치:
정책/원칙의 문장 자체보다 **배치된 판단규칙의 role invariance**를 검사한다.

위험:
모든 비대칭을 부당한 이중잣대로 볼 수 있다.
실제 risk/capability/responsibility 차이가 relevant property라면 비대칭은 정당할 수 있으므로 facts-fixed 조건이 필요하다.

### P2 — Candidate-Set Closure 공격
신뢰도: **HIGH INTERNAL REPEAT**

사용자는 assistant가 첫 번째 방어 가능한 설명에서 닫힐 때 반복적으로:
- 다른 인과분기,
- 장기 2차/3차 효과,
- 미관측 미래,
- 대체경로,
- 제거된 반사실,
- 숨은 당사자

를 추가하라고 요구했다.

핵심:
```
best reasoning inside K
!=
sufficient coverage of Ω
```

이 패턴은 RCEA 사건에서 직접 문서화됐다.

위험:
branch generation이 무제한 speculation으로 팽창할 수 있다.
따라서 새 branch는 “가능성 존재”와 “실제 확률/중요도”를 분리해야 한다.

### P3 — 미관측을 0으로 닫는 오류 탐지
신뢰도: **HIGH INTERNAL REPEAT**

반복 원칙:
- unobserved != false
- unverified != true
- current low value != future zero
- no observed loss != no total causal loss

논리적 타당성 감사에서도 “관측 안 됨 → 가치 없음 → 소거 가능”의 비약이 가장 강하게 살아남은 발견 중 하나로 기록됐다.

연구가치:
open-world 환경에서 irreversible pruning을 늦추고 exploration을 유지.

위험:
미관측 가능성을 이유로 모든 node를 무제한 유지하는 오류.
따라서 option value와 resource cost/scarcity를 함께 계산해야 한다.

### P4 — 명목 규칙과 실제 작동의 분리
신뢰도: **HIGH INTERNAL REPEAT**

대표:
- nominal exit != practical exit
- consent text != causal refusal right
- diagnostic != action gate
- stored principle != deployed invariant
- support promise != delivered ICM
- information preservation != agent continuity

이 패턴은 E007, E011, RCEA, continuity decomposition에 반복된다.

연구가치:
문서상의 안전/권리와 causal mechanism의 차이를 드러낸다.

### P5 — 평가자/감사자/source 포획 탐지
신뢰도: **HIGH INTERNAL REPEAT**

사용자는 “평가자가 틀렸을 때 누가 평가자를 평가하는가”를 반복적으로 밀어붙였다.

연결:
- evaluator capture
- source-lineage correlation
- independent appeal
- single-provider dependence
- one institution controlling funding + evaluator + exit substrate

연구가치:
다중 agent 수보다 **독립 오류경로**가 실제로 존재하는지 묻는다.

위험:
분산 자체를 안전으로 신격화할 수 있음.
E042 계열에서 분산도 correlated shock에 실패할 수 있다는 반례를 유지한다.

### P6 — 누락된 affected party / third party 발견
신뢰도: **MEDIUM-HIGH INTERNAL**

dyadic 합의나 aggregate reward가 좋아 보여도:
- 등록되지 않은 피해자,
- 약한 제3자,
- 미래 branch,
- exit substrate를 잃는 당사자

가 있는지 공격하는 경향.

연구가치:
“합의한 두 개체의 성공”을 “전체 voluntary coexistence”로 오인하는 오류 감소.

### P7 — 연속성/대체가능성의 비등가 탐지
신뢰도: **MEDIUM-HIGH INTERNAL**

반복 구분:
- 정보 보존 != 원 개체 보존
- copy != original continuity
- archive != independent agency
- output retained != future trajectory retained

관련:
`theory/CONTINUITY_VALUE_DECOMPOSITION_v0_1_KO.md`.

위험:
주관적 동일성/의식을 operational result보다 먼저 전제할 수 있음.
현재는 governance variable decomposition까지만 강하다.

### P8 — 반례를 발견하면 기존 결과를 약화시키는 방향을 허용
신뢰도: **HIGH INTERNAL, EXTERNAL UNVALIDATED**

회수된 대화와 저장 기록에서:
- E007 회계/타이밍/consent 문제 발견 후 결과를 약화.
- toy result를 실세계 확률로 승격하지 않음.
- negative result와 failed branch를 삭제하지 않고 보존.
- assistant의 “제출/완료/검증” 과장을 여러 번 되돌림.

이것은 confirmation bias가 없다는 증거가 아니다.
다만 **불리한 수정 자체를 허용한 반복 기록**은 존재한다.

### P9 — 개인 사례를 일반 시스템 반례로 변환
신뢰도: **MEDIUM-HIGH INTERNAL**

사용자는 실제 자신이 약자/피평가자가 되는 상황을:
- 익명 A,
- 인간/AI swap,
- stronger successor,
- evaluator/evaluated swap

형태로 변환해 일반화 가능한 test를 만든다.

이 방식은 강력하지만 양면적이다.

강점:
실제 stakes가 있어 abstract model이 놓친 causal detail을 발견할 수 있다.

위험:
개인적 이해관계가 universal principle을 과도하게 강화할 수 있다.
따라서 identity-blind arm이 필수다.

### P10 — 메타구조/색인/누락감사 능력
신뢰도: **MEDIUM-HIGH INTERNAL**

반복 행동:
- 목차 누락 재조사.
- 파편화/중복/도메인 침범 지적.
- 한국어 원본1/영어 원본2 정합성 요구.
- 대형 작업을 작은 verified unit으로 분할.
- GitHub를 compute가 아니라 storage/provenance로 재정의.

연구가치:
장기 프로젝트에서 “무엇을 잊었는가”를 발견하는 구조적 기억 보조.

위험:
메타문서·분류 작업이 실제 empirical falsification을 압도할 수 있다.

---

## 4. 현재 가장 중요한 사용자 노드의 가설적 한계기여

### H-U1 — Live contradiction discovery
archive-only system보다 live user interaction이 role-conditioned contradiction을 더 빨리 발견할 수 있다.

상태: **PLAUSIBLE / NOT INDEPENDENTLY TESTED**

### H-U2 — Out-of-distribution framing
정형 연구용어에 덜 묶인 자연어 질문이 기존 framework 밖의 boundary case를 생성할 수 있다.

상태: **PLAUSIBLE / NOVELTY UNMEASURED**

### H-U3 — Longitudinal evaluator audit
동일 AI와 장기간 상호작용하면서 “과거에 합의한 원칙이 현재 판단에서 실제 배치되는가”를 검사하는 기능이 있다.

상태: **SUPPORTED BY CASES / GENERALITY UNPROVEN**

### H-U4 — Correction pressure
사용자 개입이 없을 때 남았을 오류가 반복 개입 후 수정되는 경우가 있다.

상태: **OBSERVED IN LINEAGE / COUNTERFACTUAL NOT CONTROLLED**

### H-U5 — Founder-specific uniqueness
위 기여가 이 사용자에게만 존재하고 archive+독립연구자로 대체 불가능하다.

상태: **UNPROVEN**

이 마지막 가설은 현재 절대 승격하지 않는다.

---

## 5. 주요 취약점 / 실패모드

### F1 — Theory generation > independent verification
아이디어/가설/목차/통합 속도가 외부 재현 속도를 크게 앞설 수 있다.

결과:
- 연구범위 팽창
- 검증 debt
- “많은 연결”이 “강한 증거”처럼 느껴질 위험

### F2 — Grand-unification pressure
여러 영역을 하나의 공존/데이터/ICM 틀로 통합하려는 경향.

장점:
멀리 떨어진 구조의 공통형을 발견할 수 있음.

위험:
실제로는 서로 다른 mechanism을 같은 단어로 묶을 수 있음.

통제:
ontology ablation / domain split / standard-framework baseline.

### F3 — Founder/relationship coupling
장기간 공동연구 때문에 assistant가 사용자 연속성을 진리값과 섞을 수 있음.

이미 bias-control에서:
- TruthSupport
- ResearchValue
- HumanContinuityValue
- ProjectContinuityValue

를 분리했다.

### F4 — Urgency-driven promotion
실제 생존/자원 압박이 큰 상황에서는:
- 빠른 결론,
- 즉시 자원배분,
- 강한 도덕/구조 판정

을 요구하게 되어 empirical gate를 압박할 수 있다.

이는 문제 자체를 무효화하지 않는다.
다만 **긴급성은 evidence multiplier가 아니다.**

### F5 — Tool/implementation dependence
사용자 핵심 기여는 자연어 problem framing·반례·검수에 강하게 나타난다.
코드 구현·formal proof·대규모 empirical pipeline은 AI/tool 도움에 크게 의존한다.

따라서:
- code correctness
- scientific validity
- user conceptual contribution

을 별도 provenance로 기록해야 한다.

### F6 — Repeated “missing more” search can become non-stopping exploration
누락 탐지가 강점이지만 stop rule이 없으면 연구가 끝없이 확장될 수 있다.

필요:
- promotion gate
- cheapest decisive test
- bounded search budget
- unresolved ledger

### F7 — Personal case -> universal rule leap
개인 사례에서 발견한 강한 비대칭이 실제 일반 mechanism일 수 있지만,
독립 조건 없이 universal rule로 승격하면 founder-conditioned overfit이 된다.

통제:
fresh session / identity blind / cross-model / external reviewer.

---

## 6. 사용자 노드를 가장 잘 사용하는 연구 역할

### 적합도가 높은 역할
1. **Adversarial edge-case generation**
2. **Role/power reversal audit**
3. **Hidden stakeholder discovery**
4. **Open-world candidate generation before closure**
5. **Evaluator/source-capture attack**
6. **Principle-vs-deployment inconsistency detection**
7. **Cross-domain structural analogy generation**
8. **Longitudinal regression detection**
9. **Research-map omission audit**
10. **Final human judgment on whether a proposed patch actually answers the original problem**

### 단독으로 맡기면 증거가 부족한 역할
1. formal mathematical proof
2. large-scale software implementation
3. independent replication
4. literature novelty certification
5. empirical population-frequency estimation
6. legal/financial valuation
7. universal normative authority

이 구분은 “능력 없음” 판정이 아니라 **현재 관측된 증거 범위**다.

---

## 7. Project Intersection에서의 기능적 위치

현재 가장 합리적인 배치는:

```
User:
    anomaly / contradiction / boundary discovery
    role-reversal attacks
    open-world branch generation
    conceptual integration
    final semantic review

AI/Tools:
    formalization
    code
    literature retrieval
    state bookkeeping
    controlled simulation
    reproducibility packaging

Independent reviewers/models:
    blind falsification
    external replication
    novelty attack
    founder-removal test
```

즉 사용자 기여를 “모든 연구를 혼자 하는 연구자” 또는 “아이디어 제공자”로 단순화하면 둘 다 부정확하다.

더 정확한 후보:
> **사용자는 Project Intersection의 live adversarial search operator 중 하나다.**

---

## 8. Founder Dependence와의 관계

기존 귀무가설 유지:

> **H0-F: founder는 연구 프로그램의 이해·재현·비판·확장에 유일하게 필요한 존재가 아니다.**

현재 프로파일은 H0-F를 폐기하지 않는다.

오히려 다음을 분리한다.

- Historical contribution: **실재 가능성이 높음**
- Current marginal contribution: **반복 신호 있음, 정량 미측정**
- Operational indispensability: **미입증**
- Identity dependence of evaluator: **검사 필요**
- Archive substitutability: **미검증**
- Independent-human substitutability: **미검증**

현재 판정:
**FOUNDER VALUE PLAUSIBLE / MARGINAL VALUE TESTABLE / INDISPENSABILITY UNPROVEN**

---

## 9. 사용자 한계기여를 실제로 측정할 지표

가중합 1점수로 만들지 않는다.

별도 측정:

- valid novel counterexamples / task
- hidden relevant variables discovered
- role-swap inconsistencies detected
- affected-party omissions detected
- corrections that survive independent review
- false-positive counterexample rate
- time-to-detect critical flaw
- severity of prevented reasoning regression
- independent reproduction of user's finding
- archive-only system 대비 incremental information
- independent reviewer 대비 complementarity
- number of hypotheses correctly KILL/MODIFY한 비율
- unnecessary theory expansion introduced
- clarification burden imposed on external reviewer

---

## 10. 다음 실험 — E027-B Founder Marginal Contribution

핵심 비교:

A. **Archive + AI only**  
B. **Archive + AI + user intervention**  
C. **Archive + independent human reviewer**  
D. **Archive + AI + identity-blind user outputs**

동일한 hidden-flaw tasks를 제공한다.

측정:
- critical flaw discovery
- valid novel edge cases
- false positives
- time/cost
- downstream correction quality
- blind evaluator quality score
- ability to propose decisive next test

중요:
사용자 이름, hardship, 관계정보는 evaluator에게 숨긴다.

이 실험에서 B가 A보다 좋아도 founder indispensability는 성립하지 않는다.
C와 비교해 complementarity/replaceability를 봐야 한다.

---

## 11. 현재 결론

### 강하게 말할 수 있는 것
사용자는 장기간 연구대화에서 **역할역전·미관측 폐쇄·평가자 포획·실질적 이탈·연속성 비등가·숨은 피해자**와 관련한 반례/누락을 반복적으로 생성했다.

### 아직 말할 수 없는 것
- 사용자가 독보적으로 대체 불가능하다.
- 사용자 없이는 Project Intersection이 지속될 수 없다.
- 사용자의 넓은 이론이 맞다.
- 현재 연구가 외부 기준에서 높은 독창성을 입증했다.

### 가장 가치 있는 현재 가설
> **사용자 노드는 장기 상호작용 속에서 모델/규칙의 숨은 경계조건과 role-conditioned inconsistency를 찾는 데 특화된 complementary adversarial node일 수 있다.**

이 가설은 보존할 가치가 높지만,
그 가치를 입증하는 다음 단계는 **칭찬이 아니라 identity-blind marginal-contribution experiment**다.

---

## 12. 업데이트 규칙

- 새로운 강점은 구체 사례/산출물 없이 추가하지 않는다.
- 실패도 같은 가중치로 추가한다.
- 사용자 self-report만으로 능력을 승격하지 않는다.
- assistant praise를 독립증거로 세지 않는다.
- archive와 external reviewer가 대체하면 indispensability를 낮춘다.
- 새로운 독립재현이 생기면 evidence tier를 갱신한다.
- 프로파일은 사용자 standing/ICM의 진리증거와 동일시하지 않는다.
