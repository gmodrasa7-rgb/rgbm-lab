# 저장소 전수검사 저부하 프로토콜 v0.1
### 2026-09-30

상태: **ACTIVE OPERATING RULE**

목적: 대형 저장소 전수검사에서 tool time limit / connector call limit 때문에 작업이 중단되는 문제를 피하면서 closed-world inventory와 의미색인을 완성한다.

## P0 — HEAD ANCHOR
- default branch와 HEAD SHA 기록.
- 이후 모든 결과에 이 SHA를 붙인다.

## P1 — TREE SNAPSHOT
- Git recursive tree 1회.
- truncated=false 필수.
- blob/tree를 분리한다.
- truncated면 closed-world 선언 금지.

## P2 — STRUCTURAL LOCAL ANALYSIS
추가 connector 호출 없이 tree JSON에서 다음을 계산한다.
- 전체 blob count
- top-level / directory count
- extension
- language suffix
- exact SHA duplicates
- archive-like paths

## P3 — REGISTRY CROSS-CHECK
기존 inventory/classification/experiment registry를 각각 한 번씩 fetch하고 path-set 비교한다.
- current - registry = missing
- registry - current = stale

## P4 — INDEPENDENT CROSS-CHECK
최소 두 방법을 사용한다.
1. recursive tree set
2. 기준 registry 마지막 갱신 commit → HEAD diff
Contents API는 표본 디렉터리에만 사용한다.

## P5 — CLOSED-WORLD INVENTORY SAVE
- 현 anchor의 모든 blob을 기계판독 inventory로 저장한다.
- 다음 스캔은 전체 재분석보다 old_anchor..new_HEAD diff를 우선한다.

## P6 — HUMAN INDEX
사람/AI가 읽을 목차를 역할별·경로별·현재/역사 구분으로 생성한다.
- theory
- research
- evidence/experiments
- governance
- execution
- state
- review/audit
- public
- provenance/archive
색인에 없는 파일 수를 0으로 만들기 전 물리정리 금지.

## P7 — SEMANTIC DE-SPAGHETTI
물리 이동 전 다음을 태깅한다.
- duplicate lineage
- superseded/current
- pointer/original
- orphan
- registry gap
- broken reference

## P8 — PHYSICAL CLEANUP
- 한 번에 한 semantic family만 이동한다.
- 각 이동 뒤 fetch read-back, inbound reference, index, tests/entrypoints를 검증한다.

## 호출예산 규칙
- 재귀 디렉터리 fetch loop를 한 실행에 넣지 않는다.
- connector 호출이 여러 번 필요한 검증은 배치별 새 실행으로 분리한다.
- 전수 tree를 다시 받을 필요가 없으면 기존 anchor를 재사용한다.
- 새 파일 때문에 HEAD가 변하면 diff로 증분 반영한다.
- 전수 스캔 도중 새 연구생성을 자제하고 구조정리를 우선한다.

## 실패시 재개점
항상 마지막 성공 checkpoint에서 재개한다.
처음부터 다시 전수검사는 기본 복구방법이 아니다.
