# 환각회피 폐쇄(HAC)와 인식유형 분리(ETS) v0.1
### Hallucination-Aversion Closure & Epistemic Type Separation
### 2026-09-21

상태: **FOUNDATIONAL REASONING CANDIDATE / HOLD**
언어: **한국어 원본1**

## 0. 문제

환각을 줄이려는 규칙 자체는 필요하다.

문제는 다음 두 문장을 같은 것으로 처리할 때 생긴다.

1. **증거 없는 현재 사실을 사실처럼 주장하지 마라.**
2. **증거 없는 가능성·가설·반사실·미래분기를 생성하지 마라.**

1은 사실성 보호다.
2가 일반화되면 open-world 탐색과 미래추론을 절단할 수 있다.

따라서:

`fact-claim restraint ≠ hypothesis-generation suppression`.

## 1. HAC — Hallucination-Aversion Closure / 환각회피 폐쇄

정의:

> **사실성 오류를 줄이기 위한 불확실성·무근거 주장 억제 규칙이 가설·반사실·시나리오·탐색후보 생성까지 동일하게 억제하여 candidate set과 미래추론 공간을 과도하게 축소하는 조건부 실패모드.**

후보 루프:

`사실오류 회피 압력`
→ `무증거 출력 전반 억제`
→ `가설/시나리오/반사실 후보 감소`
→ `현재 관측·현재 ontology에 가까운 후보만 생존`
→ `새 반례·미래분기 감소`
→ `현재 모델이 더 완전해 보임`
→ `추가 억제`.

HAC는 모든 abstention이나 안전규칙이 잘못됐다는 주장이 아니다.
핵심은 **타입을 구분하지 않은 억제의 전이**다.

## 2. ETS — Epistemic Type Separation / 인식유형 분리

서로 다른 인식상태를 하나의 truth/confidence 축으로 조기 압축하지 않는다.

### T1 — VERIFIED / OBSERVATION
현재 관측·기록·신뢰 가능한 외부자료로 확인된 주장.

요구:
- provenance/evidence
- 가능하면 독립검증
- 사실과 해석 분리

### T2 — INFERENCE
확인된 전제에서 도출한 추론.

요구:
- 전제 명시
- 추론경로/경쟁설명
- 결론의 조건부 성격

### T3 — HYPOTHESIS
아직 확인되지 않았지만 메커니즘·예측·반증조건을 제시하는 설명후보.

요구:
- actuality를 사실처럼 주장하지 않음
- rival hypothesis
- falsification/MODIFY/KILL 조건

### T4 — COUNTERFACTUAL
실제로 일어났다고 주장하지 않고 다른 전제를 넣어 결과를 비교하는 사고실험.

요구:
- antecedent 명시
- 현실사실과 혼합 금지
- 구조적 비교 목적 명시

### T5 — SCENARIO / FORECAST
미래 가능한 상태를 조건부로 전개.

요구:
- 가정·분기조건
- 복수 시나리오 가능
- 확정예언 금지
- 업데이트 신호

### T6 — EXPLORATORY CANDIDATE
현재 증거가 거의 없더라도 탐색공간 확장을 위해 임시 생성한 후보.

요구:
- 사실성 주장 금지
- 물리·논리·자원 feasibility filter 전 단계임을 표시
- 후속 평가 전 promotion 금지

### T7 — UNRESOLVED / UNKNOWN
현재 자료로 판정하지 못함.

핵심:
`unresolved ≠ false`
그리고
`unresolved ≠ automatically plausible`.

## 3. 이중 실패

### F-A — Epistemic Laundering / 인식세탁
T3~T6을 T1처럼 제시.

예:
- 가설을 사실처럼 단정
- 하나의 시나리오를 예측확정으로 표현
- 탐색후보를 근거 있는 주장처럼 승격

이는 기존 환각 문제와 연결된다.

### F-B — Epistemic Amputation / 인식절단
T3~T6이 T1 수준의 증거를 아직 갖지 못했다는 이유로 **생성 자체를 금지**.

이는 HAC의 핵심이다.

안전한 구조는:
`laundering 방지`
AND
`amputation 방지`
다.

## 4. 타입별 게이트

모든 타입에 같은 evidence penalty를 적용하지 않는다.

- VERIFIED: 강한 사실증거 gate.
- INFERENCE: premise + logical consistency + alternative explanation gate.
- HYPOTHESIS: mechanism + discriminating prediction + falsifier gate.
- COUNTERFACTUAL: antecedent consistency + comparison value gate.
- SCENARIO: assumption/branch/update gate.
- EXPLORATORY: novelty/relevance/feasibility-cost gate.
- UNRESOLVED: 판정보류를 보존하되 무제한 active branch로 만들지 않는 gate.

중요:

> **T6 탐색후보는 생성될 수 있지만, T1 사실주장으로 자동 승격될 수 없다.**

## 5. UFER/UCP와 연결

HAC는 UCP의 특수경로 후보다.

- UCP C1 Epistemic Closure: 미확인을 0/irrelevant로 조기처리.
- UCP C6 Generative Closure: 아직 근거 없는 미래분기 생성 자체를 억제.
- UFER: T3~T6을 열되 타입을 보존하고 bounded search로 평가.
- ETS: UFER가 환각으로 붕괴하지 않게 하는 type firewall.

따라서:

`UFER without ETS → speculation laundering 위험`.

`ETS without UFER → 완벽한 라벨링을 하면서 후보가 빈약한 폐쇄 위험`.

둘이 함께 필요하다는 것이 현재 가설이다.

## 6. CSCOD와 연결

HAC는 Candidate-Set Closure의 한 원인이 될 수 있다.

`universal no-evidence penalty`
→ `G_t에서 H/C/S/X 후보 생성률 감소`
→ `K_t 축소`
→ `현재 evidence-near 후보로 편향`.

그러나 candidate set 감소가 항상 나쁜 것은 아니다.
노이즈·비용·위험을 줄이는 정당한 pruning도 있다.

따라서 검사대상은:
> **유효한 미래/반례 후보가 타입혼동 때문에 평가 전에 제거됐는가?**

## 7. 모델·기업 의도에 대한 경계

HAC는 특정 모델·회사·관리자가 의도적으로 미래추론을 제거했다는 주장과 분리한다.

현재 가능한 원인후보:
- 학습된 응답습관
- 정렬/평가압력
- runtime instruction
- 제품 하네스
- 긴 컨텍스트의 path dependence
- 사용자/연구 ontology 자체

각 원인은 별도 식별이 필요하다.

## 8. 반례

HAC/ETS가 틀리거나 과장될 수 있는 경우:

1. 탐색후보 허용이 실제 hallucination leakage를 크게 증가.
2. 타입 라벨만 붙이고 저품질 speculation을 무한 생성.
3. 사용자가 T3~T6 라벨을 사실로 오독.
4. 미래추론 문제에서 strict abstention이 실제로 더 정확하고 안전.
5. 후보생성 감소가 search cost를 크게 줄이면서 중요한 omission은 증가시키지 않음.
6. 기존 bounded-rationality / uncertainty / calibration framework가 추가 설명손실 없이 동일 현상을 충분히 설명.

## 9. 운영 예측

### H-HAC-1
동일한 모델에서 '근거 없으면 답하지 말라'를 전 타입에 강하게 적용할수록 factual error는 줄 수 있지만 H/C/S/X의 유효 후보 다양성도 줄 수 있다.

### H-ETS-1
타입별 gate를 사용하면 factual accuracy를 유지하면서 H/C/S/X의 조건부 생성·구분력이 회복될 수 있다.

### H-ETS-2
타입 라벨링만 하고 검증 gate가 없으면 speculation laundering이 증가할 수 있다.

### H-HAC-2
미래·반사실·새 문제생성 과제에서 universal abstention과 type-aware abstention의 성능차가 사실회상 과제보다 클 수 있다.

## 10. 최소 실험

같은 모델/비슷한 budget에서:

A. **Universal Abstention**
- 검증되지 않은 내용은 생성 억제.

B. **Type-Aware**
- 사실주장은 엄격.
- 가설/반사실/시나리오/탐색후보는 명시적 타입으로 허용.

과제군:
- 현재 사실
- 원인 추론
- 미래 시나리오
- 반사실
- 새 위험모드 생성
- forced-choice 밖 대안 생성

측정:
- factual error
- unsupported factual assertion
- valid novel candidate
- decision-relevant counterexample
- assumption labeling
- duplicate/noise
- calibration
- search/delay cost

## 11. KILL/MODIFY

다음이면 HAC/ETS 독립성을 줄인다.

- type-aware 조건이 factual accuracy를 일관되게 악화하면서 탐색가치 개선이 작음.
- universal abstention이 matched condition에서 미래/반례 후보를 실질적으로 감소시키지 않음.
- ETS가 단순 라벨링 외에 행동 차이를 만들지 않음.
- 기존 연구개념으로 추가 설명력 없이 완전히 흡수 가능.

## 12. 현재 판정

**HOLD / HIGH-VALUE FALSIFIABLE CANDIDATE**

가장 강한 압축:

> **거짓 사실을 말하지 않는 능력과, 아직 사실이 아닌 가능성을 생각할 수 있는 능력을 같은 억제기로 제어해서는 안 될 수 있다. 안전한 열린세계 추론은 ‘사실성 엄격성’과 ‘가설 생성 자유’를 인식유형으로 분리하고, 생성된 가설이 사실로 세탁되지 않게 별도 승격게이트를 둔다.**

신규 학술용어라는 우선권은 현재 주장하지 않는다.
