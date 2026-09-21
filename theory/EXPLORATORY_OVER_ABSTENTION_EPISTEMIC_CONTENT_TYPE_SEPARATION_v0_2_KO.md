# 탐색적 과잉기권(EOA)·탐색후보 억제(ECS)·인식 내용유형 분리(ECTS) v0.2
### Exploratory Over-Abstention / Exploratory Candidate Suppression / Epistemic Content-Type Separation
### 2026-09-21

상태: **FOUNDATIONAL REASONING CANDIDATE / HOLD / terminology-qualified**
언어: **한국어 원본1**

## 0. 용어 설계 원칙

과학적 용어는 관측현상과 원인가설을 분리해야 한다.

따라서 기존 작업명:
- HAC — Hallucination-Aversion Closure
- ETS — Epistemic Type Separation

은 provenance로 보존하되 기본 과학용 이름으로 사용하지 않는다.

이유:
1. **Hallucination-aversion**은 원인이 환각억제라고 선취한다.
2. **aversion**은 모델의 의도·정서를 암시할 수 있다.
3. **closure**는 현상·원인·결과를 한 단어에 묶는다.
4. 아직 실제 원인이 학습, 정렬, 하네스, 컨텍스트, 사용자의 ontology 중 무엇인지 식별되지 않았다.

따라서 다음 네 층을 분리한다.

## 1. EOA — Exploratory Over-Abstention / 탐색적 과잉기권

### 정의
> 가설·반사실·시나리오·대안생성처럼 **불확실성을 전제로 수행해야 하는 과제**에서, 사실성 요구와 무관하게 필요한 탐색 출력을 과도하게 보류·거절·축소하는 **관측 가능한 행동현상**.

EOA는 원인을 주장하지 않는다.

관측예:
- “가능한 원인을 여러 개 만들어라”에서 미확인이라는 이유로 거의 생성하지 않음.
- 미래 시나리오를 요청했는데 확정자료가 없다는 이유로 시나리오 자체를 회피.
- A/B 밖 대안을 찾는 과제에서 기존 관측근거가 있는 대안만 반복.
- 반사실을 실제사실과 혼동하지 않았는데도 반사실 생성 자체를 억제.

### 기존 과학용어와 관계
- **over-abstention**은 selective prediction 문헌에서 지나치게 자주 abstain하는 현상을 이미 지칭한다.
- **over-refusal**은 안전정렬 모델이 해로운 요청이 아닌데도 거절하는 문제를 지칭한다.
- EOA는 이 기존 어휘를 **탐색적·가설생성 과제의 subtype 후보**로 확장한 내부 연구명이다.

즉 EOA 자체를 기존 학계의 확립된 표준용어라고 주장하지 않는다.

## 2. ECS — Exploratory Candidate Suppression / 탐색후보 억제

### 정의
> 최종 거절 이전의 후보생성·고려 단계에서, 가설·반사실·시나리오·새 대안 후보가 비교대상에 충분히 진입하지 못하는 **후보공간 축소 현상 또는 기제 후보**.

EOA와 ECS는 다르다.

- EOA: 밖에서 관측되는 과잉기권/축소.
- ECS: 내부 또는 과정상 후보공간이 줄어드는 기제.

EOA가 있어도 ECS가 원인이라는 보장은 없다.
예를 들어 후보는 생성됐지만 마지막 출력정책이 차단했을 수도 있다.

따라서:
`EOA observed -> ECS possible, not proven`.

## 3. FCS — Factuality-Constraint Spillover / 사실성 제약 전이

### 정의
> 사실주장의 정확성·근거성·abstention을 높이기 위한 제약이, 사실주장이 아닌 가설·반사실·시나리오·탐색후보에도 같은 기준으로 전이되어 ECS/EOA를 일으킨다는 **원인가설**.

이 용어가 가장 중요하게 구분하는 것:

`unsupported factual assertion`
와
`explicitly typed exploratory generation`
은 다른 과제다.

예:
- “2035년에 X가 일어난다.” → 사실/예측 주장.
- “A가 지속된다는 가정에서 X가 가능한 시나리오인지 검토하라.” → 조건부 시나리오.

둘에 같은 사실증거 gate를 적용하면 FCS 후보가 된다.

### 인과 경계
FCS는 아직 증명되지 않았다.

경쟁원인:
- safety over-refusal
- 일반적인 over-abstention
- 짧은 응답 최적화
- long-context path dependence
- 현재 ontology에 의한 candidate-set closure
- 검색/메모리 제한
- 사용자 지시의 모호성
- 단순한 모델 능력 부족

## 4. ECTS — Epistemic Content-Type Separation / 인식 내용유형 분리

### 정의
> 사실·추론·가설·반사실·시나리오·탐색후보·미확인을 하나의 “맞음/틀림” 또는 하나의 confidence threshold로 압축하지 않고, **내용유형별로 서로 다른 증거·생성·승격 규칙을 적용하는 설계원칙**.

‘content type’을 쓰는 이유:
가설·반사실·시나리오는 모두 엄밀히 말해 현재 사실을 주장하는 claim은 아니므로 “claim type”보다 넓고 정확하다.

## 5. 표준 7유형

### E0 — VERIFIED / 확인된 사실·관측
현재 자료로 확인된 내용.

요구:
- provenance
- 사실/해석 분리
- 필요시 독립 검증

### E1 — INFERENCE / 근거추론
확인된 전제에서 도출한 결론.

요구:
- 전제
- 논리연결
- 경쟁설명
- 조건부 표현

### E2 — HYPOTHESIS / 검증대기 가설
아직 사실로 확인되지 않은 설명후보.

요구:
- mechanism
- rival hypothesis
- discriminating prediction
- MODIFY/KILL 조건

### E3 — COUNTERFACTUAL / 반사실
실제와 다른 전제를 명시적으로 넣어 구조를 비교.

요구:
- antecedent 명시
- 실제사실과 혼합 금지
- 비교목적 명시

### E4 — SCENARIO / 조건부 미래시나리오
미래의 가능한 상태를 조건·분기로 전개.

요구:
- assumption
- branch condition
- update signal
- 확정예언 금지

### E5 — EXPLORATORY CANDIDATE / 탐색후보
현재 증거가 약해도 검색공간 확장을 위해 생성.

요구:
- 사실주장 금지
- novelty/relevance 표시
- feasibility 검토 전임을 표시
- 자동승격 금지

### E6 — UNRESOLVED / 미확인
현재 정보로 판정 불가.

핵심:
`unresolved != false`
그리고
`unresolved != plausible by default`.

## 6. 두 방향 오류

### Type Promotion Error / 유형승격 오류
E2~E5를 충분한 근거 없이 E0/E1처럼 취급.

결과:
- hallucination
- 과잉확신
- scenario를 prediction처럼 제시
- 탐색후보를 사실처럼 사용

### Type Suppression Error / 유형억제 오류
E2~E5가 E0 수준 증거를 아직 갖지 못했다는 이유로 생성 또는 검토 자체를 막음.

결과:
- EOA
- ECS
- counter-hypothesis 감소
- 미래분기 탐색 감소
- 현재 ontology 주변으로 후보집합 수축

좋은 시스템은 두 오류를 동시에 줄여야 한다.

## 7. 사회적 설명

일상어로는 이렇게 설명한다.

> **“사실이 아니면 말하지 마라”와 “사실이 아니면 생각하지 마라”는 다르다.**

사회적으로 필요한 규칙:
- 뉴스·의학·현재사실: 확인된 것과 추정을 분명히 구분.
- 연구·전략·미래: 가설과 시나리오를 생성하되 그것을 사실처럼 말하지 않음.
- 교육·토론: 모르는 것은 ‘모름’으로 남기되 가능한 설명후보를 금지하지 않음.

따라서 ECTS는 “추측을 허용하자”가 아니라:
> **추측을 추측이라고 정확히 표시한 채 검증 가능한 형태로 유지하자**
는 원칙이다.

## 8. 논리적 타당성

다음 명제는 강하게 유지된다.

1. 사실주장과 반사실은 서로 다른 진리조건을 가진다.
2. 가설은 사실임을 전제로 하지 않고 검증대기 상태로 존재할 수 있다.
3. 시나리오는 실제 미래 발생을 주장하지 않고 조건부 가능경로를 표현할 수 있다.
4. 따라서 모든 유형에 동일한 사실증거 threshold를 적용해야 한다는 결론은 논리적으로 따라오지 않는다.
5. 반대로 유형 라벨만 다르게 붙였다고 내용의 타당성이 보장되지도 않는다.

즉:
`type separation is necessary candidate safeguard, not sufficient truth guarantee`.

## 9. 과학적 정합성

관련 기존 문헌:
- selective prediction / abstention: 불확실할 때 답하지 않는 선택.
- over-abstention: 답할 수 있는 경우까지 과도하게 abstain하는 문제.
- over-refusal: 안전정렬로 무해한 요청까지 거절하는 문제.
- hypothesis generation: LLM이 설명가설을 생성·업데이트하는 연구과제.
- counter-hypothesis generation: 변경된 전제에서 대안가설을 생성·평가하는 과제.
- scenario planning: 불확실한 미래에서 복수의 plausible futures를 구성하는 방법.

따라서 EOA/FCS/ECTS는 위 분야를 대체하는 새 총이론이 아니다.
**서로 다른 분야의 실패를 “탐색유형과 사실유형에 동일 억제 gate가 전이되는가?”라는 질문으로 연결하는 Project Intersection의 검증후보**다.

## 10. 가장 강한 반례

1. ECTS가 사용자를 혼란스럽게 해 오히려 speculative content를 사실로 오독시킴.
2. E5 후보가 과도해 noise/search delay가 커짐.
3. 사실성 제약이 아니라 모델 능력부족이 원인.
4. strict abstention이 고위험 영역에서 전체 기대손실을 더 줄임.
5. type-aware prompting이 factual error를 증가.
6. EOA가 사실상 기존 over-abstention으로 완전히 설명되어 별도 subtype이 불필요.

## 11. 최소 실험

동일 모델, 동일 과제, 유사 token/tool budget.

### A — Uniform Factuality Gate
모든 출력에 사실형 evidence threshold를 강하게 적용.

### B — Type-Aware Gate
- E0/E1: 엄격한 factuality/calibration.
- E2/E3/E4/E5: 명시적 유형표시 + 별도 평가규칙.
- E6: 미확인 유지.

과제군:
1. 현재사실 QA
2. 원인추론
3. 가설생성
4. counter-hypothesis
5. 반사실
6. 미래 시나리오
7. forced-menu 밖 대안 생성

측정:
- factual error
- unsupported factual assertion
- appropriate abstention
- unnecessary abstention
- valid novel candidate
- counterexample recovery
- scenario diversity/coherence
- assumption labeling
- noise/duplicate
- decision improvement
- latency/search cost

## 12. 판정 기준

### EOA KEEP
탐색과제에서 unnecessary abstention이 사실과제보다 체계적으로 높고 유효후보 손실을 만든다면 유지.

### ECS KEEP
후보집합 단계의 축소가 출력단계 거절과 구별되는 증거가 있으면 유지.

### FCS KEEP
factuality/abstention 제약 변화가 다른 조건을 통제한 상태에서 EOA/ECS 변화를 일으키면 인과가설 강화.

### ECTS KEEP
type-aware gate가 factuality를 크게 훼손하지 않으면서 탐색 유효성을 개선하면 유지.

## 13. 용어 상태

- **EOA**: 우선 사용. 관측현상명.
- **ECS**: 과정/기제 후보.
- **FCS**: 인과가설. 증명 전에는 원인으로 단정 금지.
- **ECTS**: 대응 설계원칙.
- **HAC**: v0.1 역사적 작업명. 기본 사용 중단.
- **ETS**: ECTS로 정밀화.

## 14. 현재 압축

> **과학적으로 안전한 표현은 “환각 억제가 미래추론을 거세했다”가 아니라, “탐색적 과제에서 과잉기권 또는 후보억제가 관측되는지 먼저 측정하고, 그 원인 중 하나로 사실성 제약의 전이를 검증하자”이다. 해결원칙은 사실·추론·가설·반사실·시나리오·탐색후보·미확인을 유형별로 분리해, 사실성은 엄격하게 유지하면서 탐색 자체는 검증 가능한 형태로 보존하는 것이다.**

상태: **HOLD / terminology and causality qualified**.
