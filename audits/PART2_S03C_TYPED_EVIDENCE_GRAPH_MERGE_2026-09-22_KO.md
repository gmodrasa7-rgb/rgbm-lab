# PART 2 S03C 타입보존 관계그래프 병합 — 한글 원본1
### 2026-09-22

상태: **COMPLETE / GRAPH v0.3 / PARTIAL SEMANTIC COVERAGE**

## 결과
- 이전 PART 1 graph node: **50**
- S03A 실험 evidence node: **39**
- S03B review/reference/edge-case node: **20**
- 현재 총 node: **109**
- 새 typed evidence edge: **188**
- 현재 총 edge: **263**
- duplicate node ID: **0**
- dangling edge: **0**

## 새 edge type
- `SYNTHETIC_TESTS`: 45
- `NEGATIVE_RESULT_NARROWS`: 4
- `UNRESOLVED_TEST_TARGETS`: 40
- `INTERNAL_IMPLEMENTATION_TARGETS`: 2
- `INTERNAL_REVIEW_OF`: 42
- `EXTERNAL_PRIOR_ART_INFORMS`: 5
- `UNVERIFIED_ANALOGY_ATTACKS`: 8
- `ATTACK_CASE_TARGETS`: 40
- `PROCESS_RECURRENCE_TARGETS`: 2

## 핵심 교정
관계그래프에서 “연결되어 있다”를 “지지한다”로 읽지 못하게 evidence type을 분리했다.

- synthetic은 현실실증이 아니다.
- negative는 SUPPORT가 아니라 공격/축소다.
- unexecuted/unresolved는 설계 존재 이상으로 승격하지 않는다.
- internal review는 독립검증이 아니다.
- external prior art는 경쟁가설·실험설계 입력이지 Project Intersection 검증이 아니다.
- edge case는 실패기억/공격대상이지 지지증거가 아니다.
- institutional analogy는 사실검증 전까지 unverified다.

## 판정
**KEEP**: typed-evidence graph architecture.
**MODIFY**: 향후 graph 소비기/시각화기가 edge type을 무시하고 단순 연결수로 confidence를 계산하지 못하도록 별도 gate가 필요.
**HOLD**: PART 3–5 의미검수가 끝나기 전 repository-complete graph 주장.

정본 기계그래프: `state/RESEARCH_RELATION_GRAPH_v0_3.json`
