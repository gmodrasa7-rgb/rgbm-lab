# 후보집합 폐쇄와 선택지발견 v0.2
### Candidate-Set Closure & Option Discovery (CSCOD)
### 2026-09-21

상태: **FOUNDATIONAL REASONING CANDIDATE / HOLD / logically qualified**
언어: **한국어 원본1**

## 0. v0.2 핵심정정

v0.1의 `G → K → E → S → R`은 보편적 순차 인지아키텍처로 해석하면 과도하다.
v0.2에서 이를 **diagnostic decomposition**으로 한정한다.

생성·평가·계획·출력은 실제 시스템에서 병렬·재귀·상호피드백일 수 있다.

## 1. 외부 이론과의 관계

대안이 처음부터 주어지지 않으면 search가 필요하다는 핵심은 Simon의 bounded-rationality 전통에 이미 존재한다.
choice/consideration-set literature도 후보 접근집합을 다뤄 왔다.
따라서 Project Intersection은 `alternative search matters` 자체의 신규성을 주장하지 않는다.

Project Intersection의 연구초점 후보는 더 좁다:
- current ontology가 candidate generation을 포획하는 recovery/search failure;
- generation/evaluation/planning/rendering omission의 진단분리;
- RAW-to-FORMAL translation loss와 retrieval closure의 결합;
- 현재 통제가 미래 option-generating capacity 자체를 줄이는지 연결.

이 차이도 추가 문헌조사에서 기존 이론과 겹치면 통합한다.

## 2. 핵심 정의

시점 t에서 개념적으로:
- `Ω_t` — 실제 feasible option universe. 보통 완전관측 불가.
- `G_t` — 후보를 찾거나 생성하는 search/generation 과정.
- `K_t` — 현재 실제 working/consideration candidate set.
- `E_t` — 후보 평가·검증 과정.
- `A_t` — 계획·선택·행동결정.
- `R_t` — 외부에 기록·표출되는 결과.

이들은 고정 순차단계가 아니라 feedback graph로 취급한다.

## 3. 가장 강한 논리

### CSC-1 — Conditional Optimum Limit
선택기가 `K_t` 안에서만 선택한다면 `x ∉ K_t`인 x는 선택될 수 없다.

따라서:
`best-in-K_t`
는
`best-in-Ω_t`
를 자동으로 증명하지 않는다.

단:
`K 밖에 반드시 더 좋은 선택지가 있다`
를 뜻하지 않는다.

정확한 결론:
> 현재 후보집합 내부의 높은 최적화 성능만으로 후보집합 자체의 충분성을 입증할 수 없다.

### CSC-2 — Non-Observation Underdetermination
최종 output에 x가 없을 때 원인은 최소:
- G-suppression
- K exclusion
- E-rejection
- A/planning omission
- R/rendering omission
중 하나 또는 혼합일 수 있다.

따라서:
`not observed != evaluated low`.

## 4. Candidate-Set Closure

다음이 함께 나타날 때 closure 후보:
1. K가 제한된 generator/source/ontology에서 만들어짐.
2. K 밖 대안의 가능성을 별도 검토하지 않음.
3. K 내부 성능을 문제공간 전체 성능으로 해석.
4. 다른 generation route가 실질적으로 차단되거나 시도되지 않음.

closure는 `K가 작다`와 동일하지 않다.
작은 K가 충분한 영역도 있다.

## 5. Option Discovery

고영향·비가역 결정에서 필요한 경우:
1. 현재 K의 생성출처를 확인.
2. 최소 하나 이상의 비중복 generation route를 사용.
3. `둘 다 아님`, HOLD, reframing을 허용.
4. ontology 밖 후보를 생성.
5. 물리·논리·자원 제약으로 feasibility filter.
6. 기존 K와 실질적 causal distinction이 없는 중복후보 제거.
7. 평가 전에 candidate origin/provenance를 보존.

## 6. 목표는 completeness가 아님

open-world에서 Ω_t 전체 열거는 보통 불가능하다.

목표는 **decision-sufficient candidate coverage**:
> 추가로 찾을 수 있는 유효대안이 현재 결정을 바꿀 위험을, 결정의 중요도와 탐색비용에 비례해 충분히 공격한 상태.

현재는 내부 운영표현이며 신규 학술용어로 주장하지 않는다.

## 7. 두 종류 실패를 동시에 본다

### Omission Error
중요한 대안·반례가 K에 진입하지 못함.

### Distraction Error
무의미·중복·적대적 후보가 search budget을 소진하여 좋은 행동을 지연.

CSCOD 성공은 branch 수 최대화가 아니라:
`omission risk ↓`
AND
`distraction/delay cost controlled`
이다.

## 8. Bounded Search

추가 search 부담을 높이는 조건:
- 높은 irreversibility
- 큰 causal reach
- 낮은 recoverability
- 높은 disagreement/model uncertainty
- unknown-stakeholder risk
- single-source/single-ontology candidate generation

search를 빨리 끝내는 조건:
- severe time pressure/delay harm
- 높은 search cost
- 높은 reversibility
- 빠른 rollback/recovery
- 여러 비중복 pass가 duplicate만 추가
- 새 candidate가 decision을 바꾸지 않음

개념적 stop rule:
`marginal expected decision improvement or regret reduction`
`<=`
`marginal search cost + delay cost + distraction cost`.

현재 수치를 임의로 만들지 않는다.

## 9. 대화복구 적용

실패루프 후보:
`current ontology → query → K → similar historical fragments → current ontology confidence`.

대응:
- chronological pass
- correction-event pass
- metaphor/non-research pass
- ontology-ablation pass
- source inversion
- blind/held-out slice
- negative/adverse search
- RAW-first capture

## 10. 검증설계

### Baseline B0
현재 ontology keywords 중심 recovery.

### Candidate B1
raw-first orthogonal multi-pass recovery.

matched 조건:
- 비슷한 시간/도구 budget
- 같은 source corpus
- 동일 privacy gate
- 독립 또는 blinded classification where feasible

관찰:
- 비중복 valid candidate 수
- 실제 claim/experiment를 바꾼 후보
- 반례 복구
- duplicate/noise
- search delay
- false novelty
- provenance quality

### Held-out test
taxonomy 설계에 쓰지 않은 conversation slice 또는 synthetic seeded corpus에서 omission recovery를 비교.

## 11. 강한 경쟁가설

H0-A: ontology-guided retrieval가 더 저렴하고 raw-first와 같은 유효 후보를 찾는다.
H0-B: G/E/A/R 분해가 실질 omission 원인 식별에 추가정보를 주지 않는다.
H0-C: raw-first는 noise와 delay만 증가한다.
H0-D: 현재 문제의 대부분은 candidate generation이 아니라 evidence/evaluation quality 문제다.

## 12. KILL/MODIFY

다음이면 별도 CSCOD 이론을 축소/통합:
- matched-budget에서 B1이 B0보다 반복적으로 추가 유효정보를 만들지 못함.
- 새 후보 대부분이 duplicate/noise.
- G/E/A/R cause labeling이 실제 recovery를 개선하지 못함.
- search cost/delay가 발견가치를 반복적으로 초과.
- 기존 bounded rationality / consideration-set / DMDU framework로 설명손실 없이 대체 가능.

## 13. 해석경계

CSCOD는:
- 모든 문제에 open brainstorming을 요구하지 않음.
- candidate set이 항상 명시적이라고 가정하지 않음.
- 모든 시스템이 동일한 G/K/E/A/R 구조를 구현한다고 주장하지 않음.
- 후보를 많이 생성하는 것이 지능이라고 정의하지 않음.
- 현재 대화사례 하나를 보편적 실증으로 사용하지 않음.

## 14. 현재 압축

> **CSCOD의 핵심은 '답을 더 많이 생각하라'가 아니다. 고영향 결정에서 현재 답 후보가 어떻게 생성되었는지, 중요한 대안이 평가되기 전에 후보집합 밖에서 사라졌을 가능성이 있는지, 그리고 그 위험을 줄이기 위한 추가 탐색의 가치가 비용보다 큰지를 별도로 감사하자는 것이다.**

상태: **HOLD / KEEP WITH QUALIFICATION**.