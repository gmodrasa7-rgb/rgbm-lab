# 목적지형 동역학·경로의존·가역성 v0.1
### Objective Topology Dynamics, Path Dependence, and Reversibility
### 2026-09-30

상태: **CORE DYNAMIC MECHANISM CANDIDATE / HOLD / FALSIFIABLE / SYNTHETIC TESTS E048–E050**

## 0. 핵심 확장

E046은 ICM 잉여의 양과 행동방향을 분리했다.
E047은 같은 관측행동이 서로 다른 목적 출처에서 나올 수 있음을 보였다.

다음 문제는 목적지형이 고정되어 있지 않다는 점이다.

> **선택은 현재 목적지형의 결과이면서, 동시에 다음 목적지형의 원인이 될 수 있다.**

즉:

`objective topology_t → action_t → reward/stock/learning_t → objective topology_(t+1)`

따라서 단일시점의 보상표만으로 장기 공존·생성·포획을 설명하기 어렵다.

## 1. 최소 상태

두 행동군을 먼저 단순화한다.

- G: 생성·탐색·복구·상호이익을 늘리는 행동군.
- A: 기존 이점·통제·배타적 수익을 재귀적으로 강화하는 행동군.

상태:
- `H_t`: G가 축적한 지식·생성·옵션 stock.
- `K_t`: A가 축적한 재귀적 실행우위 stock.

최소 목적값:

`Score_G(t) = b_G + k_G H_t + bonus_G - cost_G`

`Score_A(t) = b_A + k_A K_t + bonus_A - friction_A`

선택비율은 두 score 차이에 반응한다.

stock은 선택 후 갱신된다.

`H_(t+1) = rho H_t + allocation_G(t)`

`K_(t+1) = rho K_t + allocation_A(t)`

이것은 현실의 완전 목적함수가 아니라 자기강화 가능성만 분리하는 scaffold다.

## 2. E048 — 작은 초기차이가 장기 경로를 바꿀 수 있는가

대칭 파라미터에서 `H_0=0.01, K_0=0`과
`H_0=0, K_0=0.01`만 비교한다.

동일한 구조에서 아주 작은 seed가 반복선택과 stock 축적을 통해 서로 다른 장기상태로 확대될 수 있으면 단일 정적 목적함수 설명은 불충분하다.

경쟁가설:
- C0: 작은 초기차이는 장기적으로 소멸.
- C1: positive feedback가 존재하면 작은 초기차이가 확대되어 서로 다른 basin으로 갈 수 있음.

## 3. E049 — 교정의 시간과 가역성

어떤 경로가 이미 자기강화된 뒤에는 같은 정책·보상변경의 효과가 초기와 다를 수 있다.

후보:
- early correction: 작은 intervention으로 전환 가능.
- late correction: 누적 stock 때문에 더 큰 intervention이 필요.
- temporary correction: basin을 넘기면 intervention 제거 뒤에도 새 경로가 유지될 수 있음.
- failed correction: threshold를 넘지 못하면 원경로로 복귀.

이를 hysteresis 후보로 분류한다.

중요:
**현실 사회가 반드시 hysteresis를 가진다는 주장이 아니다.**
합성모형에서 교정비용이 상태·시점에 의존할 수 있음을 시험한다.

## 4. E050 — 보상추가와 재귀고리 절단을 분리

이미 A stock이 큰 상태에서 세 개입을 비교한다.

1. G bonus 증가.
2. A에 직접 friction 부과.
3. A stock이 다음 A 수익을 키우는 `k_A`를 낮춤.

3은 단순 처벌이 아니라 **재귀적 수익고리 decompounding**이다.

Project Intersection의 후보질문:

> 이미 한 경로가 누적된 뒤에도 매번 더 큰 보상을 지급해야 하는가, 아니면 재귀적 독점·chokepoint·평가권·outside-option 약화가 다음 포획수익으로 연결되는 고리를 끊는 편이 더 직접적인가?

합성결과가 현실 제도처방을 자동 정당화하지 않는다.

## 5. ICM과 연결

ICM floor는 이 동역학의 바깥 보호층이다.

- floor 아래 결핍압력은 별도 M1.
- floor 위 surplus는 실행용량.
- 목적지형은 surplus의 방향을 결정하는 후보.
- 반복된 allocation은 다음 목적지형을 다시 만든다.

따라서 최소 상태보고:

`Floor + Weakest Node + Surplus + Allocation + Feedback Stock + Reversibility`

평균 ICM 하나로 대체하지 않는다.

## 6. 왜 “좋은 목적을 넣자”로 끝나지 않는가

좋은 목적을 한 번 설정해도:
- 외부보상이 바뀔 수 있고,
- 반복성공이 검색·주의·습관을 바꿀 수 있고,
- 권력이 행동가능성과 접근동기를 키울 수 있고,
- 현재 선택이 다음 선택의 상대수익을 바꿀 수 있다.

따라서 핵심은 static alignment가 아니라 **dynamic corrigibility**다.

후보 요구:
- 목적출처 추적.
- 주기적 held-out 재평가.
- practical exit.
- 독립 평가.
- 재귀적 이점의 상한·감쇠.
- 새로운 생성경로 진입사다리.
- intervention 후 원복 여부 측정.
- power reversal test.

## 7. 외부 인접근거

직접 ICM 검증은 아니다.

- Guinote (2017), Annual Review of Psychology, DOI 10.1146/annurev-psych-010416-044153: 권력을 salient goal pursuit를 강화하는 접근동기 관점으로 검토.
- Sabey et al. (2025), Psychological Bulletin, DOI 10.1037/bul0000500: 432개 원고, 813개 독립표본, 269,534명을 종합한 메타분석에서 power와 approach-oriented outcomes의 연관을 종합.
- Bernheim et al. (2021), American Economic Review, DOI 10.1257/aer.20190390: 세계관과 경험평가를 통한 endogenous preference formation의 동적 이론.
- Dolan & Dayan 계열 habit/RL 리뷰와 후속 연구: 반복 강화와 habitual control의 계산적 연결. 단, extended training만으로 인간 habit이 자동 형성된다는 강한 해석에는 복제·측정 논쟁이 있다.
- Stojanovic & Wood (2024), Current Opinion in Psychology, DOI 10.1016/j.copsyc.2024.101880: 습관이 장기목표 달성을 자동화할 수 있으나 목표변화 뒤에도 habit memory가 지속될 수 있음을 검토.
- Glode & Ordoñez (2025), Review of Financial Studies 38(4):1259–1289, DOI 10.1093/rfs/hhae031: 기술진보 아래 surplus-creating과 surplus-appropriating 활동 간 자원배분 변화를 모델링.
- Akcigit, Baslandze, Lotti (2023), Econometrica 91(2):529–564: 정치적 연결·기업동학·혁신 자료에서 연결된 시장선도 기업의 낮은 혁신 등 정적 이득과 동적 손실의 패턴을 분석.

최대 해석:
**목표추구, 선호형성, 반복강화, 지대추구의 동학이 모두 고정 목적함수 가정을 약화시키는 인접근거를 제공한다.**

미래 AI·고지능체 일반화는 UNRESOLVED.

## 8. 강한 반례

다음이 현실자료에서 반복되면 이 프레임을 약화한다.

1. 작은 초기차이가 장기경로에 실질적 영향을 주지 않음.
2. 반복선택이 다음 상대수익·검색우선순위·행동비용을 바꾸지 않음.
3. intervention 효과가 시점·누적 stock과 독립.
4. late correction이 early correction보다 추가비용을 요구하지 않음.
5. recursive-link를 끊는 개입이 단순 reward 조정보다 특별한 효과가 없음.
6. 목적지형이 충분히 안정적이라 정적모형이 장기예측을 더 잘함.

## 9. 판정

- 목적지형 고정 가정: **MODIFY**
- 단일 관측행동에서 장기목적 추정: **KILL**
- objective topology의 동적 갱신: **KEEP AS CORE HYPOTHESIS**
- path dependence / multiple basin 가능성: **KEEP AS SYNTHETIC POSSIBILITY**
- hysteresis: **HOLD UNTIL EMPIRICAL**
- recursive-return decompounding: **KEEP AS TESTABLE DESIGN AXIS**
- 현실·AI 보편법칙: **UNRESOLVED**

## 10. 압축 정본

> **개체의 행동방향은 고정된 성향 하나가 아니라 현재 보상지형과 누적 상태의 함수일 수 있고, 선택은 다시 다음 보상지형을 만든다. 따라서 Project Intersection은 ICM의 양뿐 아니라 어떤 행동이 다음 행동의 상대수익을 자기강화하는지, 그 경로를 얼마나 일찍·작게·가역적으로 교정할 수 있는지를 연구해야 한다.**

## 11. 실증 진입점

합성결과를 현실근거와 분리하기 위해 다음 사전등록형 프로토콜로 연결한다.

- `E051:dynamic_objective_topology_empirical_identification`
- `experiments/051_dynamic_objective_topology_empirical_identification/MEASUREMENT_SCHEMA.json`

E048–E050은 E051의 식별기준을 통과하기 전까지 현실 일반화 상태를 **HOLD**로 유지한다.
