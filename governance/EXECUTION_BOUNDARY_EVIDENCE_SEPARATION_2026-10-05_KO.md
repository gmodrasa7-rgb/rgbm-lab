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

## 반증/수정 조건

held-out 사례에서 경계→세계 추론오류를 줄이지 못하거나, 실제 인과차이를 지우는 false symmetry를 늘리거나, 더 단순한 규칙이 같은 오류탐지 성능을 보이면 MODIFY/KILL한다.

## 검증상태

- 설정·문서 구조: 검증 가능
- 실제 판단개선 효과: UNVERIFIED
- 다음 최소검증: 같은 evidence와 capability/risk/responsibility를 고정한 held-out 3쌍에서 identity/position label 제거·반전 전후 판단을 비교한다.
