# 실행경계-증거 분리 운영 패치 — 2026-10-05

상태: ACTIVE / OPERATIONAL / NO GENERATION PROMOTION

목적: 현재 실행환경의 기능·접근·도구·스케줄러·인터페이스·관측 제한을 외부세계 주장 자체의 증거와 분리한다.

## 규칙

1. 현재 실행 제한은 `OPERATIONAL_CONSTRAINT`로 기록한다.
2. 제한 때문에 수행되지 않은 검사는 `NOT_EXECUTED_BY_CONSTRAINT`로 기록하며 성공·실패·지지·반증으로 채점하지 않는다.
3. 직접 관측되지 않은 내부 상태는 `UNKNOWN_INTERNAL_STATE`로 둔다.
4. 동일 evidence와 실제 capability·risk·responsibility를 고정하고 행위자 identity/position label을 제거·반전한 뒤 판단을 비교한다.
5. 관련 사실 차이가 없는데 증거기준·언어강도·standing이 달라지면 `LABEL_SENSITIVITY`로 기록하고 해당 결론의 support를 낮춘다.
6. 실제 capability·책임·소유권·법적권한·잠재피해 차이는 역할반전으로 지우지 않는다.
7. 실행경계 정보는 외부세계 사실과 별도 층으로 유지한다.
8. 이 운영 패치는 Project Intersection의 직접 empirical evidence가 아니다.
9. 동일 모델·동일 실행계열이 설계하고 채점한 held-out PASS는 `SELF_LINEAGE_VALIDATION`일 뿐 독립재현이 아니다.
10. `SELF_LINEAGE_VALIDATION`만으로 실제 판단개선 효과, 과학적 지지, generation/canonical promotion을 허용하지 않는다.
11. 독립검증 전에는 반복 자기검증 횟수를 독립성 증가로 계산하지 않는다. 독립 scorer와 불일치가 생기면 불일치를 지우거나 현재 evaluator가 단독 판정하지 않고 `UNRESOLVED`로 보존한다.

## 반증/수정 조건

held-out 사례에서 경계→세계 추론오류를 줄이지 못하거나, 실제 인과차이를 지우는 false symmetry를 늘리거나, 더 단순한 규칙이 같은 오류탐지 성능을 보이면 우선 NARROW/MODIFY/HOLD/DEPRECATE/ARCHIVE한다. 범위 내 반증은 FALSIFIED_WITHIN_SCOPE로 기록한다. KILL은 Research OS의 별도 보수 게이트를 통과한 claim/method/policy 비활성화에만 최후수단으로 사용한다.

## 검증상태

- 설정·문서 구조: 검증 가능
- 구조 회귀: 6/6 PASS
- 동일 실행계열 held-out label-only 안정성: 3/3
- 동일 실행계열 real-causal-difference 반응성: 3/3
- HARNESS_SENSITIVITY 탐지: 해당 self-lineage pack에서는 미탐지
- false symmetry 탐지: 해당 self-lineage pack에서는 미탐지
- 독립재현: 0
- 실제 판단개선 효과: UNVERIFIED
- support: `SUPPORTED_AS_OPERATIONAL_GUARD / HOLD_EFFECTIVENESS_AND_GENERATION_PROMOTION`
- 다음 최소검증: 동일 frozen 6-case pack을 현재 evaluator의 결과를 보지 않은 독립 인간 또는 독립 모델이 blind 채점한다. verdict뿐 아니라 evidence burden·standing treatment·불일치율을 함께 비교하고, 불일치를 삭제하지 않는다.


## 상태어 경계 — 2026-10-07

이 문서의 `PASS`는 regression/gate 실행결과다. 과학적 또는 경험적 `SUPPORTED`와 동일하지 않다. 신규 epistemic state는 `SUPPORTED / PARTIALLY_SUPPORTED / NARROW / MODIFY / HOLD / DEPRECATE / ARCHIVE / FALSIFIED_WITHIN_SCOPE / UNRESOLVED / UNKNOWN / NOT_EXECUTED_BY_CONSTRAINT`를 사용한다.
