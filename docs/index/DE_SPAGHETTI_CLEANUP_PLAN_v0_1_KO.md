# 저장소 스파게티 해소 계획 v0.1
### 2026-09-30

상태: **ACTIVE CLEANUP PLAN / INVENTORY-FIRST / NON-DESTRUCTIVE**

## 0. 현재 확보된 완전성
- closed-world source inventory: state/ARTIFACT_INVENTORY_v0_4.json
- 전체 물리경로 색인: docs/index/FULL_PATH_INDEX_v0_1_KO.md
- 전체 역할분류: state/REPOSITORY_CLASSIFICATION_v0_3.json
- 역할별 사람용 색인: docs/index/REPOSITORY_ROLE_INDEX_v0_3_KO.md
- de-spaghetti queue: state/DE_SPAGHETTI_QUEUE_v0_1.json
- 현재 정리 브랜치에서 1,433 blobs와 1,433 registered paths가 누락 0 / stale 0으로 검증되었다.

## 0.1 정리 브랜치 고정 규칙
- 정리 작업은 `cleanup/repository-index-20260930`에서 수행한다.
- 기준 main commit: `26658692d2617fcaba82e7aba70ec7b707278708`.
- main이 다른 연구·자동화로 갱신되어도 정리 중 snapshot을 재시작하지 않는다.
- 작은 배치 수정 → read-back → 역할 레지스트리 동기화 순서를 지킨다.
- 정리 완료 후에만 anchor..최신 main diff를 재검증해 병합한다.
- 한 실행의 재귀 Contents API 순회와 대량 write를 금지한다.


## 0.2 2026-09-30 목차 단계 완료 상태

- 통합 의미목차: `docs/index/MASTER_REPOSITORY_TOC_v1_KO.md`
- 현재 closed-world 구조: **1,433 blobs / 95 directories**
- 역할 레지스트리 path coverage: **1,433 / 1,433, missing 0, stale 0**
- 비실험 폴더 중 로컬 `INDEX_KO.md` 없는 탐색 공백: **0**
- 개별 실험 폴더 23개는 `experiments/INDEX_KO.md`와 개별 README/본문으로 탐색하므로 빈 INDEX를 강제 생성하지 않는다.
- 최상위 통합목차 링크: **95 / broken 0**
- `FULL_PATH_INDEX_v0_1_KO.md`와 `REPOSITORY_ROLE_INDEX_v0_3_KO.md`는 이제 과거 snapshot에 덧붙이는 방식이 아니라 현재 정리 브랜치 전체를 전수 재생성한다.
- exposed provenance 14건 재감사 결과: private 의도보존 8, 의미 재분류 4, ELC v0.1 물리 archive+legacy pointer 2. 실제 미처리 후보 **0**.

완료: safe exact duplicate 29건 포인터화, 활성 미해결 duplicate 0, Master TOC v0.1/v0.2 원본문 archive 격리. 다음 단계: governance/theory의 평면 분류를 세분화하고 실제 이동은 reference graph 확인 뒤 최소화한다.

## 1. 현재 핵심 구조문제
1. 활성 표면에 PROVENANCE_ARCHIVE 역할 경로 105개가 노출.
2. 활성 경로끼리 exact-SHA duplicate 10그룹.
3. KO/EN/무접미사 호환·언어 형제군 417그룹.
4. theory 직접파일 168개, governance 직접파일 111개로 current/history/pointer가 같은 깊이에 섞임.
5. 기존 로컬 INDEX 16개는 큐레이션형이라 직접파일 487개를 명시하지 않음. 이는 전부 오류는 아니지만 완전성 탐색에는 부족.

## 2. 정리 원칙
- 완전성 색인과 의미 큐레이션 색인을 분리한다.
- 한국어 최신 정본, 영어는 외부/역사 reference, 무접미사는 호환 pointer로 축소한다.
- exact duplicate라도 삭제부터 하지 않는다. inbound path를 보존하는 pointer 방식 우선.
- superseded/recovered/history는 archive 계층으로 실제 본문을 격리하고 기존 경로는 필요 시 pointer만 유지.
- 실험 결과·설계·코드·run record는 같은 폴더에 유지하되 registry와 INDEX를 완전하게 연결.
- audits/reviews/checkpoints는 이론 정본처럼 노출하지 않는다.

## 3. 실행순서
### P1 — exact duplicate compatibility body 축소
- 동일 SHA인 무접미사/EN 본문 중 KO sibling이 존재하는 문서부터 처리.
- 무접미사 path는 삭제하지 않고 KO 정본과 EN reference를 가리키는 짧은 pointer로 교체.
- 한 번에 2~3파일만 처리 후 read-back.

### P2 — exposed provenance 105개 분해
- compatibility pointer: 현재 위치 유지 가능, 본문은 pointer로 축소.
- superseded body: archive/superseded로 격리.
- recovered body: archive/recovered로 격리.
- historical TOC/audit: history/provenance 층으로 연결.

### P3 — theory/governance 직접파일 깊이 감소
- semantic family별 current KO 1개를 대표 진입점으로 지정.
- EN/reference와 무접미사 pointer를 별도 역할로 명시.
- 과거 version 본문은 active surface에서 제거.

### P4 — local INDEX 정비
- INDEX_KO는 current/important 흐름만 유지.
- 각 INDEX에 '전체 파일은 FULL_PATH_INDEX/ROLE_INDEX 참조' 문구를 고정.
- historical completeness를 local INDEX에 중복 나열하지 않는다.

### P5 — reference graph 후 물리 이동
- 이동 전 inbound reference 검색.
- 이동 + pointer 작성 + index 갱신 + read-back을 한 semantic family transaction으로 처리.

## 4. 금지
- 전수검사를 한 실행에서 재귀 API loop로 다시 수행 금지.
- 대량 delete/rename 금지.
- 최신/과거 의미판정 없이 EN/무접미사 일괄삭제 금지.
- 합성실험과 실증결과를 같은 evidence 상태로 합치지 않음.

## 5. 완료조건
- current path coverage 0 missing / 0 stale.
- current canonical entrypoint가 semantic family당 명확.
- active surface의 full historical bodies 최소화.
- duplicate body는 pointer/archive로 축소.
- 모든 이동은 provenance와 inbound reference가 보존됨.


## 보편 읽기·수정 계층 — 완료

처음 보는 인간·AI가 전체 저장소를 다시 전수탐색하지 않고도 구조를 파악하고 수정할 수 있도록 다음 진입면을 고정했다.

- 사람: `START_HERE_KO.md`
- AI/에이전트: `AGENTS.md`
- 전체 의미구조: `docs/index/MASTER_REPOSITORY_TOC_v1_KO.md`
- 수정 라우팅: `docs/index/WHERE_TO_EDIT_KO.md`
- 기계 운영지도: `state/REPOSITORY_OPERATING_MANIFEST_v1.json`
- 모든 주요 영역: `<domain>/INDEX_KO.md`

회귀검사는 로컬 INDEX 누락, 새 미등록 파일, 사라진 분류경로, manifest 깨진 경로를 탐지한다.

운영 기본값은:
`START_HERE → local INDEX → current artifact → 최소 수정 → 필요한 registry만 갱신`

이며 closed-world 전체 tree 검사는 구조 변경·전수감사 때만 수행한다.
