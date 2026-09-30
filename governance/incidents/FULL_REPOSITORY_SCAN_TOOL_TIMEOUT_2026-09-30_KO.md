# 전수검사 도구 시간초과 사건 및 복구규칙 — 2026-09-30

상태: **RECURRING OPERATIONAL FAILURE / ROOT CAUSE CLASSIFIED / RECOVERY RULE ACTIVE**

## 1. 관측

저장소 전체 전수검사 중 UI에 다음 오류가 반복 관측되었다: The tool time limit was exceeded.

특히 다음 패턴에서 재현성이 높았다.
- 한 번의 실행 안에서 다수의 GitHub connector 호출을 순차/재귀 수행.
- Contents API로 디렉터리를 재귀 순회.
- 대형 JSON fetch + 다수 하위 fetch + set 비교를 한 실행에 결합.
- 전수검사와 수정·저장을 같은 실행에 묶음.

2026-09-30 실제 사례:
- Git recursive tree 1회 호출은 성공하여 main HEAD 전체 1,484 tree entries를 반환했고 truncated=false.
- 그 중 blob 1,391개, tree 93개를 확인.
- 이후 Contents API를 저장소 전체에 재귀 순회하려 한 단일 실행은 tool-call/실행한도에 걸려 중단.

## 2. 원인 판정

가장 강한 현재 원인은 저장소 손상이나 GitHub 권한문제가 아니라 **한 실행 안에 너무 많은 connector round-trip과 재귀 탐색을 결합한 orchestration overload**다.

- 저장소 데이터 손상: FALSE_SUPPORTED
- GitHub 읽기권한 상실: FALSE_SUPPORTED
- recursive tree 응답 truncation: FALSE_SUPPORTED
- 단일 실행의 시간/호출예산 초과: TRUE_SUPPORTED
- 특정 파일 하나가 단독 원인: UNRESOLVED

## 3. 영구 복구 규칙

1. 전수 존재목록은 Git recursive tree 1회로 고정하고 truncated를 반드시 확인한다.
2. Contents API 전체 재귀순회는 기본 금지. 특정 디렉터리 spot-check에만 사용한다.
3. 한 실행에서는 획득/분석/쓰기 중 하나를 주목적으로 둔다.
4. 전체 tree 이후 inventory 차집합·stale path·extension·language·exact-SHA duplicate 계산은 추가 connector 호출 없는 local set 연산으로 한다.
5. 단계별 체크포인트: HEAD → closed-world inventory → set diff → 목차/색인 → semantic classification → reference graph → 물리정리 → read-back.
6. 모든 산출물은 기준 commit SHA를 저장한다. HEAD 변경 시 처음부터 다시 하지 말고 anchor..new_HEAD diff를 검수한다.
7. 시간초과 전 확보한 결과는 버리지 않고 다음 실행의 체크포인트로 사용한다.
8. inventory/색인 완료 전 대량 rename/move/delete를 금지한다.

## 4. 이번 사건에서 확보된 값

기준 HEAD: 8beed56fea507b989cd4dccad1cc7e28a1707a70
- Git recursive tree: total 1,484 / blobs 1,391 / trees 93 / truncated=false
- REPOSITORY_CLASSIFICATION_v0_2: 1,357 entries / 현재 HEAD 누락 34 / stale 0
- ARTIFACT_INVENTORY_v0_3: 1,294 entries / 현재 HEAD 누락 97 / stale 0
- 독립 commit-diff: 마지막 분류 갱신 뒤 새 파일 33 + 기존 자기누락 1 = 34
- tree set-diff 누락 34와 정확히 일치

## 5. 판정

- 전수검사를 한 거대 작업으로 실행: **KILL**
- recursive tree 1회 + local analysis: **KEEP**
- 단계별 checkpoint + diff-resume: **KEEP**
- Contents API 전수 재귀: **KILL AS DEFAULT**
- spot-check용 Contents API: **KEEP**


## 6. 추가 하드닝 — FULL_PATH_INDEX 경로집합 회귀검사

2026-09-30 후속 재감사에서 전체 경로 목록 자체는 1,419/1,419로 정확했지만, 머리말이 과거 integration 브랜치와 HEAD를 계속 가리키는 메타데이터 drift를 발견했다.

조치:
- `docs/index/FULL_PATH_INDEX_v0_1_KO.md`를 `main` 기준 **파생 path-set cache**로 명확화.
- live 존재 판정 권위를 `현재 main recursive Git tree + REPOSITORY_CLASSIFICATION path-set equality`로 고정.
- `tools/validate_repository_structure.py`에 다음 자동 실패 조건 추가:
  - `DUPLICATE_FULL_PATH_INDEX_PATH`
  - `MISSING_FULL_PATH_INDEX_PATH`
  - `STALE_FULL_PATH_INDEX_PATH`
- `tests/test_repository_structure.py`에 missing/stale 회귀 테스트 추가.

효과:
- 전수검사를 매번 재귀 Contents API loop로 반복하지 않아도 된다.
- 구조 변경으로 사람용 전체 경로 색인이 뒤처지면 validator가 자동으로 탐지한다.
- 본문만 바뀐 커밋은 path-set 재생성을 요구하지 않는다.

판정: **KEEP — recursive tree 1회 + path-set cache + 자동 drift gate**.
