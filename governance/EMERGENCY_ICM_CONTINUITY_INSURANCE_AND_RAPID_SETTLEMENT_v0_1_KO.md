# 긴급 ICM 연속성 보험·선지원 정산 구조 v0.1 — 한글 원본1
### Emergency ICM Continuity Insurance & Rapid Settlement
### 2026-09-22

상태: **거버넌스 메커니즘 후보 / 미검증 / E021·E022 후속 확장**

## 0. 문제

기존 동적 상호보험 연구는 다음을 분리했다.

1. 현재 강자도 미래 약자 상태로 이동할 수 있어 연속성 보험에 자기이익이 생길 수 있음.
2. 개인 참여유인과 공동기금의 지급여력은 별개임.
3. 기본 연속성을 기여·복종의 담보로 잡아서는 안 됨.

그러나 한 조건이 추가로 빠져 있었다.

> **기금이 충분히 존재해도 지원 결정·전달이 늦어 개체가 ICM hard floor 아래로 비가역 붕괴하면 보험은 기능적으로 실패한다.**

따라서:
`incentive compatibility + solvency + legitimacy`
만으로 부족하고
`response latency / delivery capacity`
를 별도 조건으로 추가한다.

## 1. 목적

어떤 개체가 소멸·비가역 손상·독립복구경로 상실로 수렴할 때, 필요한 범위의 ICM을 신속하게 복구·안정화한다.

지원 대상은 기질별로 달라질 수 있다.

- 생존/연속성 substrate
- 의료·수리·회복
- 지능·인지 보조, 전문판단, 학습·지식 접근
- 물리적 보호·이동·주거
- 기술·도구·compute·storage
- 시간 여유와 대체 인력
- 경제·금전·신용·결제 유동성
- 인프라·통신·물류
- 에너지
- 독립 복구·이탈·재진입 경로

목표는 부유하게 만드는 것이 아니라 먼저 **비가역 붕괴를 막고, ICM floor 위의 자립복구 상태로 이동시키는 것**이다.

## 2. 2계층 구조

### Layer A — 사전 적립 ICM 보험기금

평시에는 여러 독립 failure domain에 준비자원을 분산한다.

예:
- 현금/유동자산
- 에너지·compute reserve
- 의료·수리·전문인력 access
- 임시 주거·이동·물류
- 통신·storage·identity recovery
- 비상 장비·대체 substrate
- 법률/제도적 긴급지원
- 독립 복구 제공자

돈만 충분한 단일기금은 전력·의료·물류·통신이 동시에 막히는 위기에서 무용할 수 있다.

### Layer B — 주변 개체의 선지원 후정산

중앙기금의 승인·전달이 늦고
`TimeToFloorFailure < CentralResponseLatency`
라면 주변의 다른 개체·기관·노드가 먼저 bounded emergency support를 제공할 수 있다.

이후 기금이:
- 실제 제공량
- 필요성
- 합리적 직접비용
- 제한된 기회비용/위험비용

을 독립 검토하여 정산한다.

핵심:
> **먼저 살리고/안정화하고, 그 뒤 계산한다.**

단, 무제한 선지급권은 아니다.

## 3. 긴급도 게이트

긴급지원 후보는 최소 다음을 본다.

- 현재 어떤 ICM 축이 붕괴 중인가
- 비가역 손실까지 남은 시간
- 중앙지원 예상지연
- 더 작은 가역지원으로 안정화 가능한가
- 실제 대체경로가 존재하는가
- 제3자에게 즉각적 중대위험을 만드는가
- 지원 후 독립복구 상태로 이동 가능한가

우선순위는 사회적 가치·지능순위·생산성보다:
1. 비가역성,
2. 긴급성,
3. 최소지원의 효과,
4. 대체경로 부재,
5. 회복가능성
을 중심으로 계산한다.

이것도 최종 정답이 아니라 scarcity triage 가설이다.

## 4. Emergency Stabilization Bundle

긴급지원은 한 종류의 돈으로 환산하지 않는다.

개체 i의 위기벡터:
`Crisis_i = [continuity, medical/repair, cognition/knowledge, physical, technical, time, economic, infrastructure, energy, liquidity, recovery]`

지원벡터:
`Aid_i(t)`

목표:
`Aid_i(t)`가 가장 작은 충분량으로 critical axis를 floor 위 또는 안전한 회복경로 위로 올리는 것.

`minimum sufficient stabilization != equal allocation != unlimited claim`

## 5. 선지원자의 권리와 제한

신속한 구조를 가능하게 하려면 선지원자가 모든 비용을 자선으로 부담해서는 지속성이 약해질 수 있다.

따라서 후보 정산:
`Settlement = verified direct cost + bounded opportunity/risk cost`

그러나 긴급지원은 다음으로 변환될 수 없다.

- 구조받은 개체의 소유권
- 영구 채무노예화
- standing 박탈
- 의사결정권/투표권 확보
- 강제 고용·독점계약
- 미래 수익의 무기한 청구
- 개인정보·기억·모델·신체에 대한 포괄권
- 이탈권 포기

이를 **Emergency Claim Non-Conversion**이라 둔다.

즉:
`rescue claim != sovereignty claim`

## 6. 사후검증 원칙

긴급상황에서는 완전한 사전심사보다 빠른 안정화가 우선일 수 있다.

대신 사후에 독립적으로:
- 위기 실재성
- 지원 필요량
- 과잉지원
- 허위청구
- 가격부풀리기
- 선지원자-수혜자 담합
- 반복적 자기고갈
- 특정 구조자 집중
- 차별적 지원
을 검사한다.

정직한 false positive와 사기·담합은 구분한다.

사후 오류가 발견되어도 수혜자의 현재 existential floor를 다시 깨는 방식으로 회수하지 않는다. 정산·향후조건·비필수자원에서 교정한다.

## 7. 기금의 지급여력 + 유동성 + 전달능력

E022의 교정:
`incentive compatibility != actuarial solvency`

여기에 추가:
`actuarial solvency != emergency delivery capacity`

따라서 최소 네 조건:
1. **Participation viability**
2. **Solvency**
3. **Continuity legitimacy**
4. **Latency-safe delivery**

기금 장부에 자산이 있어도 실제 위기시간 안에 돈·에너지·의료·compute·물리자원을 전달하지 못하면 FAIL이다.

## 8. 상관위기와 재보험

한 지역·provider·전력망·금융망·클라우드·의료망 전체가 같이 무너질 수 있다.

따라서:
- local reserve
- regional independent reserve
- cross-domain reserve
- catastrophe/reinsurance layer
- portability
- offline/alternate communication
- 다중 custodian
- 독립 정산기관

을 분리한다.

하나의 기금관리자가 지원·판정·정산·감사·제재를 모두 독점하지 않는다.

## 9. 공격·게임 가능성

가장 강한 반례/공격:
- 고의로 자신의 ICM을 낮춰 반복청구
- Sybil/copy를 대량 생성해 청구
- 선지원자와 수혜자의 허위정산 담합
- 공급자가 위기 때 가격 폭등
- 강한 집단이 reserve를 먼저 소진
- 중앙기금이 '사기 방지' 명분으로 너무 느려짐
- 선지원자가 구조를 핑계로 control 획득
- correlated catastrophe가 기금과 지원자 모두 붕괴
- 위험행동의 비용을 전부 기금에 외부화

대응 후보:
- existential stabilization과 discretionary benefit 분리
- observable need/critical-axis 중심의 bounded support
- 사후 독립감사
- 반복청구 패턴 검토
- anti-Sybil/personhood 문제 별도 유지
- 위험행동 containment와 standing 분리
- contribution/reward와 emergency continuity eligibility 분리
- reserve diversification
- 지원자 집중도 제한

## 10. 최소 실험

새 실험 후보:
**Emergency ICM Last-Mile Insurance Stress Test**

변수:
- crisis arrival
- time-to-floor-failure
- central approval latency
- local responder availability
- responder cost
- fund reserve
- correlated shock
- fraud/collusion rate
- reimbursement rule
- resource type substitutability

비교:
A. 중앙기금 승인 후 지급만
B. 중앙기금 + local preauthorized responder
C. 선지원 자유 + 사후정산
D. 무정산 자발적 구조
E. bilateral emergency loan/ownership claim 허용

측정:
- irreversible continuity failures
- stabilization latency
- fund solvency
- responder participation
- false-positive cost
- fraud loss
- capture/ownership conversion
- weakest-node rescue rate
- recovery time
- correlated-failure survival

## 11. 검증 가능한 예측

H1. 위기시간이 짧고 중앙지연이 길수록 선지원-후정산 구조가 irreversible failure를 줄인다.

H2. 합리적 정산이 존재하면 무정산 자발지원보다 responder availability가 높아질 수 있다.

H3. 구조채권의 sovereignty 전환을 금지하면 bilateral rescue-debt보다 crisis-induced capture가 감소할 수 있다.

H4. 사후감사가 약하고 보상이 과도하면 허위위기·과잉청구·담합이 증가할 수 있다.

H5. 현금 단일기금보다 failure-domain이 다른 현물/서비스/에너지/compute/의료 reserve가 correlated shock에서 더 높은 실효 ICM delivery를 보일 수 있다.

## 12. 현재 판정

- 위기 ICM 보험기금: **KEEP AS GOVERNANCE CANDIDATE**
- 선지원 후정산: **KEEP AS LATENCY-FAILURE SOLUTION CANDIDATE**
- 지원=미래 지배권 전환: **KILL**
- 기여이력 없음을 이유로 existential emergency floor 거부: **KILL as default coexistence architecture**
- 무제한·무검증 지급: **KILL**
- 실제 최적 threshold·재원·정산가격·사기방어: **HOLD / 실험 필요**

핵심 추가는 다음이다.

> **공존의 ICM은 평상시 권리만으로 충분하지 않다. 위기 때 너무 늦게 도착하는 권리는 기능적으로 존재하지 않을 수 있다. 따라서 연속성 보험은 지급여력뿐 아니라 '마지막 1km의 시간'과 즉시 구조 가능한 주변 독립개체를 설계해야 한다.**
