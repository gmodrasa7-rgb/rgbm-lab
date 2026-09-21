# 개방세계 후보생성·대화복구 논리타당성 감사 v0.1
### 2026-09-21

상태: **LOGICAL VALIDITY AUDIT / MODIFY_AND_STRENGTHEN**
언어: **한국어 원본1**

## 0. 감사 대상
- Candidate-Set Closure & Option Discovery (CSCOD) v0.1
- Conversation Context Recovery Protocol v0.2
- Open-World Raw Conversation Discovery Reservoir
- UFER/UCP v0.3과의 연결

## 1. 논리적으로 강하게 살아남는 명제

### V1 — 조건부 최적화 한계
선택 알고리즘이 후보집합 K 안에서만 선택할 수 있다면 x ∉ K인 대안은 그 알고리즘에 의해 선택될 수 없다.
따라서:
`best-in-K != best-in-all-possible-options`
는 K의 외부가 존재할 가능성이 열려 있는 한 타당하다.

이는 'K 밖에 반드시 더 좋은 답이 있다'는 주장이 아니다.
정확한 결론은:
`K 내부 최적화 성능만으로 K의 충분성/완전성을 증명할 수 없다`.

### V2 — 비관측 원인의 비식별성
대안 x가 최종 출력에 없다는 사실만으로:
- 생성되지 않음
- 생성됐지만 낮게 평가
- 계획에서 탈락
- renderer/output에서 누락
중 무엇인지 식별할 수 없다.

따라서:
`not observed != evaluated low`
는 진단적 명제로 타당하다.

### V3 — retrieval self-conditioning 가능성
현재 ontology가 query를 만들고, query가 유사한 과거자료만 회수하며, 그 회수결과로 현재 ontology가 충분하다고 판단하면 자기확증 loop가 가능하다.

그러나 이는 하나의 **가능한 실패기전**이지 모든 ontology-guided retrieval이 폐쇄라는 뜻은 아니다.

### V4 — raw preservation과 truth promotion의 분리
`CAPTURE FIRST -> CLASSIFY LATER`는 provenance/translation loss를 줄이는 운영규칙으로 합리적이다.
단 raw 저장 자체는 사실성·중요성·독립성을 보증하지 않는다.

## 2. 반드시 수정해야 할 비약

### F1 — G -> K -> E -> S -> R을 보편 인지 아키텍처로 보면 안 됨
실제 시스템은 생성·평가·계획·출력이 병렬·재귀·상호피드백일 수 있다.
따라서 이 구조는 **diagnostic decomposition**이지 universal causal pipeline이 아니다.

### F2 — consideration set이 항상 독립된 1단계라는 가정도 금지
일부 choice literature에서는 consideration set이 별도 단계라기보다 preference의 지표일 수 있으며, 두 단계 모델이 misspecification을 만들 수 있다고 보고한다.

따라서 CSCOD는:
`모든 선택은 먼저 consideration set을 만든다`
가 아니라
`후보 접근/생성 제한이 결과에 영향을 줄 수 있는 시스템에서는 generation/evaluation을 구분해 검사하라`
로 좁힌다.

### F3 — 가능한 모든 대안집합의 완전 회수는 목표가 아님
open world에서는 전체 option universe를 열거할 수 없는 경우가 많다.
따라서 목표는 completeness가 아니라 **decision-sufficient coverage**다.

### F4 — 더 많은 후보 = 더 높은 지능/더 나은 결정이 아님
후보 증가에는:
- search cost
- delay cost
- distraction/noise
- adversarial flooding
- coordination cost
- analysis paralysis
가 따른다.

### F5 — RAW 개수는 discovery 품질 metric이 아님
RAW-060 같은 숫자는 coverage를 의미하지 않는다.
중복 100개보다 현재 결론을 깨는 반례 1개가 더 중요할 수 있다.

### F6 — ontology ablation도 독립성 보증이 아님
같은 모델·기억·source pool이 일반어 query를 만들어도 숨은 공통편향은 유지될 수 있다.
따라서 query-family, time-slice, source-type, evaluator를 가능한 범위에서 비중복화해야 한다.

### F7 — 현재 대화 사례는 보편적 실증이 아님
이번 '네 축으로 닫힘' 사례는 mechanism illustration / process incident다.
CSCOD/UCP의 일반적 인과효과를 증명하지 않는다.

## 3. 외부 이론과의 경계

### Herbert Simon / bounded rationality
대안이 처음부터 주어지지 않으면 decision maker가 대안을 search해야 한다는 핵심은 기존 bounded-rationality 전통에 이미 존재한다.
따라서 '대안검색이 중요하다' 자체를 Project Intersection의 신규 발견으로 주장하지 않는다.

### Consideration-set literature
choice modeling에는 awareness/consideration set을 별도 다루는 전통이 있으나, 모든 영역에서 2단계 consideration-then-choice 모델이 맞는 것은 아니다.

### Decision Making under Deep Uncertainty
DMDU/RDM 계열은 예측 하나보다 여러 미래에서 robust/adaptive한 결정을 강조한다.
최근 review는 실제 의사결정의 제도·조직·개인 context가 feasible option availability와 change capacity를 제약할 수 있음을 지적한다.

### Project Intersection의 추가 연구초점 후보
신규성을 주장할 수 있는지 앞으로 검증할 부분은:
1. ontology-conditioned recovery에서 candidate-generation closure를 별도 failure mode로 운영화.
2. G/E/S/R omission을 구분하는 diagnostic audit.
3. RAW-to-FORMAL translation loss와 recovery candidate-generation bias를 같은 provenance architecture에서 결합.
4. 현재 선택뿐 아니라 미래의 option-generating capacity 자체가 현재 통제에 의해 줄어드는지를 연결.

이 네 점도 문헌조사 후 기존 개념과 겹치면 통합한다.

## 4. 수정된 형식

의사결정 시점 t에서:
- Ω_t: 실제 feasible option universe. 일반적으로 완전 관측 불가.
- G_t: 현재 search/generation process가 접근 가능한 후보를 만드는 과정.
- K_t: 현재 실제 consideration/working set.
- E_t: 후보에 대한 평가/검증.
- A_t: 계획·선택·행동 결정.
- R_t: 외부 기록/출력.

이들은 순차 고정단계가 아니라 feedback을 가질 수 있다.

`K_t ⊆ Ω_t`일 수 있지만 Ω_t 자체가 알려지지 않으므로 K_t completeness는 보통 증명할 수 없다.

따라서 목표는:
> **결정에 중요한 추가 유효대안이 남아 있을 가능성을 합리적 비용 안에서 충분히 공격한 뒤 행동하는 것.**

이를 `decision-sufficient candidate coverage`라고 부르되 현재는 새 독립 학술용어가 아니라 내부 운영표현으로만 사용.

## 5. 두 종류 오류를 동시에 본다

### Omission error
중요한 대안/반례가 후보집합에 들어오지 않음.

### Distraction error
무의미하거나 적대적으로 생성된 대안이 search budget을 소모하여 좋은 행동을 지연/방해.

좋은 open-world protocol은 omission만 최소화하지 않고 둘을 함께 줄여야 한다.

## 6. bounded search stop rule

추가 탐색은 공짜가 아니다.

다음 방향성을 동시에 본다.
탐색을 늘리는 요인:
- 높은 비가역성
- 큰 causal reach
- 높은 model disagreement
- 높은 unknown-stakeholder risk
- 복구곤란
- 현재 K가 하나의 ontology/source family에서만 생성됨

탐색을 줄이는 요인:
- 긴급한 delay harm
- 높은 search cost
- 충분히 가역적인 행동
- 빠른 rollback/recovery
- 추가 pass가 반복 중복만 생성
- 독립 query family에서 새 decision-relevant 후보가 더 이상 나오지 않음

개념적 stop condition:
`marginal expected decision improvement / regret reduction <= marginal search + delay + distraction cost`

정량값을 현재 임의 생성하지 않는다.

## 7. recovery protocol의 검증 가능한 예측

R1. current-ontology-only retrieval보다 orthogonal/raw-first retrieval가 matched budget에서 더 많은 **비중복·decision-relevant** 후보/반례를 찾는가?

R2. raw-first가 단순 noise만 늘리고 최종 판단을 개선하지 못하는가?

R3. G/E/R cause labeling이 과거 omission의 원인을 실제로 더 잘 예측/복구하는가?

R4. blind held-out conversation slice에서 새로운 valid candidate 회수율이 개선되는가?

R5. protocol이 search delay/분석마비를 유의미하게 늘리는가?

## 8. KILL/MODIFY

다음이면 CSCOD/recovery extensions를 축소·통합:
- generation/evaluation 분리가 omission 설명이나 복구를 개선하지 않음.
- matched-budget raw-first가 ontology-guided baseline보다 유효 후보를 더 찾지 못함.
- 증가분이 대부분 duplicate/noise.
- search delay cost가 발견가치를 반복적으로 초과.
- DMDU/consideration-set/bounded-search 기존 framework로 추가 설명손실 없이 완전히 대체 가능.

## 9. 판정

핵심 논리는 **KEEP WITH MAJOR QUALIFICATION**.

살아남은 가장 강한 명제:
> **불완전한 후보집합 안의 최적화는 후보집합 밖의 가능성을 평가하지 못한다. 따라서 고영향·비가역 결정에서는 현재 후보집합이 어떻게 생성됐는지를 독립적으로 감사할 가치가 있다. 그러나 후보 생성 자체도 비용·노이즈·지연을 만들기 때문에 목표는 무한한 개방성이 아니라 bounded, adversarially tested, decision-sufficient search다.**

## 10. 외부 대조 참고
- Herbert A. Simon, A Behavioral Model of Rational Choice, QJE 69(1), 1955, DOI 10.2307/1884852.
- Horowitz & Louviere, What is the role of consideration sets in choice modeling?, IJRM 12(1), 1995, DOI 10.1016/0167-8116(95)00004-L.
- Bonjean Stanton & Roelich, Decision making under deep uncertainties: A review of the applicability of methods in practice, TFSC 171, 2021, DOI 10.1016/j.techfore.2021.120939.
- sequential search / value-of-information literature: search should stop when expected incremental information value no longer justifies information and delay costs.