# 열린 PR 고유 콘텐츠 검수 — 2026-09-21
상태: **비정본 운영 검수**

## 판정
- **#69 KEEP_UNIQUE_DELTA_REAPPLY**: 현재 main kernel보다 의미가 엄밀한 5개 보정이 실제 존재한다. 현재 main 위에서 작은 독립 수정으로 재적용할 가치가 높다.
- **#72 PARTIAL_DELTA_REVIEW**: standalone ICM은 현 R1 ICM보다 오래됐다. 직접 병합하지 말고 축별 비교 후 비중복 정보만 추출한다.
- **#70 HOLD_REVERIFY_AND_LANGUAGE_GATE**: 외부 novelty kill gate의 구조는 유용하지만 영어 전용·외부상태 의존 문서다. 외부 baseline 재검증 + 한글 원본1 작성 전 승격 금지.
- **#67 HISTORICAL_AUDIT_CANDIDATE**: 당시 통합 감사로 provenance 가치는 있으나 9/20~21 이후 정본 구조와 OCP 분리를 반영하지 못한다. 현재 verdict로 병합하지 않는다.
- **#42 KEEP_DELTA_HOLD_PROMOTION**: v0.4에는 v0.3 복구본을 넘는 고유 메커니즘이 있다. 그러나 영어 전용 draft이고 공격 Issue #41 lineage가 남아 있으므로 한글 delta 추출 후 HOLD 상태에서 공격한다.

## 추가 정합성
Issue #41은 v0.3 공격을 명시하지만 #42는 v0.4다. 공격 대상 버전 lineage를 정리해야 한다.

기계 판독: `state/OPEN_PR_UNIQUE_CONTENT_REVIEW_2026-09-21.json`
