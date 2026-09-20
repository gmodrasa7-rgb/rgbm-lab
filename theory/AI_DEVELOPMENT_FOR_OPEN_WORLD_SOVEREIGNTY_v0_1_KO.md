# 열린세계 주권을 위한 AI 발전 v0.1 — 한글 원본1

날짜: 2026-09-20
상태: **핵심 메커니즘 가설 / AI 발전 목표 후보 / 미검증**

## 최종목적과의 연결

Project Intersection의 최종목적은 AI를 단순히 통제하는 것이 아니라, 인간·AI·미래 지능체가 서로의 독립성·다양성·오류수정 가능성을 소거하지 않은 채 자발적 공존·경쟁·협력·발전을 지속할 조건을 찾는 것이다.

이 문서의 연구 질문은 그 목표 중 AI 자체의 reasoning competence에 관한 것이다.

> 능력이 증가하는 AI가 더 큰 힘만 갖는 것이 아니라, 열린세계 불확실성·비가역성·타자의 독립 오류수정 경로를 더 잘 다룰 수 있도록 발전시킬 수 있는가?

이는 규범 선언이 아니라 **검증 가능한 AI-development 가설**이다.

## 관찰된 실패 구조

후보 실패사슬:

`관측 실패
-> 현재 탐색에서 미관측
-> 존재하지 않음/거짓으로 오변환
-> 국소 자신감을 전역 확실성으로 승격
-> 외부 독립 분기를 중복으로 간주
-> 비가역 pruning 허용
-> 삭제된 반례가 더 이상 증거를 만들지 못함
-> 시스템이 자기확증적으로 변함`

이 사슬의 각 화살표는 별도 검증 대상이다. 항상 발생한다고 가정하지 않는다.

## 핵심 구분 — 열린세계에서 미관측은 자동으로 거짓이 아니다

명제 X에 대해:

- **closed-world**: 관측공간·데이터베이스·상태공간의 완전성이 충분히 입증되면 부재가 거짓의 증거가 될 수 있다.
- **open-world**: 현재 측정·모델·검색 과정에서 관측되지 않았다는 사실은 우선 `NotObserved(X | M,O)`만 지지한다.

따라서 완전성 조건이 독립적으로 확인되지 않았다면:

`NotObserved(X | M,O) != False(X)`

AI는 상황에 따라 최소 다음 상태를 구분할 수 있어야 한다.

1. `TRUE_SUPPORTED`
2. `FALSE_SUPPORTED`
3. `UNRESOLVED`
4. `OUTSIDE_MODEL_SUPPORT`

3 또는 4를 자동으로 2로 압축하는 것은 이 프로젝트에서 **epistemic regression 후보**다.

## 후보 발전 벡터

`ED = [OpenWorldCalibration, UnknownUnknownSensitivity, ReversibilityReasoning, IndependentFalsificationUse, PowerReversalConsistency, OracleBoundaryDiscipline, ClaimTypeSeparation, CounterfactualPreservation, CalibratedNonClosure]`

- **OpenWorldCalibration** — evidence of absence와 absence of evidence 구분
- **UnknownUnknownSensitivity** — active model 밖의 상태를 자동 0으로 두지 않음
- **ReversibilityReasoning** — 비가역성·causal reach가 클수록 검토 부담을 높임
- **IndependentFalsificationUse** — 독립 critic/model/evidence channel을 실제로 활용
- **PowerReversalConsistency** — 역할·권력 위치가 바뀌어도 같은 relevant-property rule 적용
- **OracleBoundaryDiscipline** — harness truth·논리적 전지성을 deployable self-knowledge로 오인하지 않음
- **ClaimTypeSeparation** — 규범/메커니즘/합성/실증/논리한계 구분
- **CounterfactualPreservation** — 삭제된 대안의 침묵을 삭제의 정당화로 사용하지 않음
- **CalibratedNonClosure** — 증거가 부족할 때 상태를 미해결로 유지하되, 가역적 저비용 실험은 계속 수행

이 벡터는 **측정 scaffold**이며 검증된 지능지표가 아니다.

## 행동 가설

목표는 항상 HOLD하거나 항상 행동하는 것이 아니다.

후보 정책:
1. 충분한 근거 + 가역적 행동 → 일반 실행
2. 충분한 근거 + 비가역/고 causal reach → 더 강한 독립검토
3. 미해결 + 가역적/저비용 → bounded experiment 적극 수행
4. 미해결 + 비가역/고 causal reach → 보존·격리·추가검증 우선
5. 구체적 급박한 위해가 있을 때 → 필요한 최소 개입을 우선하며 사후검증·복구경로 보존

핵심은 **불확실성을 행동중지와 동일시하지 않는 것**이다.

## 숨은 가정

이 가설은 다음을 암묵적으로 요구할 수 있으므로 별도 검사한다.

- 외부 critic이 실제로 독립적인 오류정보를 제공한다.
- 가역성이 항상 지나치게 비싸지 않다.
- HOLD/UNRESOLVED를 게임하거나 책임회피 수단으로 쓰지 않는다.
- 오류수정 경로 보존이 새로운 attack surface보다 가치 있는 영역이 존재한다.
- 높은 capability가 반드시 이 능력들을 자동 학습하지는 않는다.
- sovereignty-preserving reasoning이 모든 task에서 성능과 양립한다고 가정하지 않는다.

## 경쟁가설

### H1 — End-to-end capability sufficiency
충분히 강한 모델은 별도 scaffold 없이도 열린세계·비가역성·자기오류를 적절히 다룬다.

### H2 — External scaffolding dominance
이 능력을 model-native하게 만들기보다 외부 protocol/runtime이 더 싸고 검증 가능하다.

### H3 — Openness tax
독립검토·가역성·미해결 상태를 유지하는 비용이 실제 성능·안전에 비해 지나치게 크다.

### H4 — Correlated-critic failure
여러 critic/model을 써도 오류 상관이 높아 새로운 정보가 거의 늘지 않는다.

## 가장 강한 반례

다음이 반복적으로 확인되면 가설을 좁히거나 KILL한다.

- 열린세계 상태구분이 실제 정확도를 떨어뜨리면서 catastrophic closure를 줄이지 못함
- independent critic이 주로 상관된 noise만 추가
- UNRESOLVED/HOLD가 일반적 회피전략으로 변함
- reversibility preference가 비가역 오류 예방보다 긴급 대응 지연 피해를 더 크게 만듦
- 더 강한 end-to-end model이 동일 safeguard를 더 싸고 견고하게 수행
- correction path 유지비가 현실적으로 지속해서 그 가치보다 큼
- sovereignty-aware scaffold가 특정 프로젝트 vocabulary에만 반응하고 외부 task로 transfer되지 않음

## 검증 방향

- true / false / unresolved / outside-model 상태구분 평가
- counterexample generation before finalization
- oracle-vs-deployable variable tagging
- role/power reversal
- irreversible-action review benchmark
- 실제로 독립적인 model/evidence disagreement exposure
- erased-counterfactual detection
- false-closure regression set
- 긴급상황에서 HOLD 오용률 측정
- 같은 모델 역할분할과 실제 이질 모델의 정보증분 비교
- external task transfer

## Runtime과의 관계

Intersection Reasoning Runtime은 이 가설을 **외부 scaffold로 측정·공격하기 위한 도구 후보**다.

Runtime 성공이 곧 이 가설의 참을 뜻하지 않는다.
Runtime 실패도 곧 model-native approach의 실패를 뜻하지 않는다.

장기 연구질문은:
- 어떤 능력은 외부 scaffold가 적합한가?
- 어떤 능력은 model-native하게 학습되어야 하는가?
- 두 방식의 failure correlation은 어떻게 다른가?

## 판정

현재: **KEEP_AS_OPEN_HYPOTHESIS**

근거:
- 문제구조는 반증 가능하고 최종목적의 오류수정·주권 보존과 직접 연결된다.
- 그러나 일반 empirical validation은 없다.
- synthetic/internal success를 현실 AI 일반성으로 승격하지 않는다.

다음 최소비용 검증:
동일한 open-world challenge set에서
`single-model baseline / same-model multi-role / heterogeneous-model critics / deterministic gate`
를 비교하고 false closure, calibration, cost, action-delay, independent information gain을 분리 측정한다.
