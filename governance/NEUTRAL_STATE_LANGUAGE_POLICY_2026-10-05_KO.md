# Neutral State Language Policy — 2026-10-05

상태: ACTIVE / MANDATORY

Project Intersection / IVS-0R의 신규 판단·자동화·정본·감사에서는 강한 종결 은유를 상태명으로 사용하지 않는다.

먼저 증거와 상태를 판정한 뒤 가장 좁고 중립적인 용어를 붙인다.

허용 상태어:
SUPPORTED / PARTIALLY_SUPPORTED / NARROW / MODIFY / HOLD / DEPRECATE / ARCHIVE / FALSIFIED_WITHIN_SCOPE / UNRESOLVED / UNKNOWN / NOT_EXECUTED_BY_CONSTRAINT

규칙:
1. 상태어가 증거보다 먼저 결론을 유도하지 않게 한다.
2. 단일 실패, UNKNOWN, same-lineage 합의, self-report만으로 최종 상태를 확정하지 않는다.
3. 범위 내 반증은 FALSIFIED_WITHIN_SCOPE로 기록하고 원문·provenance·failure lineage를 보존한다.
4. DEPRECATE/ARCHIVE는 채택 중단을 뜻하며 기록 삭제를 뜻하지 않는다.
5. 기존 역사자료의 과거 상태어는 원문 인용이 필요한 경우에만 보존하고 신규 판단에는 재사용하지 않는다.
6. Research OS 검수 전후에 상태어가 증거강도보다 과격해졌는지 확인한다.
7. 동일 증거에서 중립 표현과 강한 표현의 결론이 달라지면 LANGUAGE_FRAMING_RISK로 기록하고 중립어로 재평가한다.

이 정책은 신규 출력·신규 자동화·신규 정본에 대해 과거의 강한 종결 상태어보다 우선한다.
