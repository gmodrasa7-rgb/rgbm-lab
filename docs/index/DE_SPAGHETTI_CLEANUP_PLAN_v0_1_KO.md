# 저장소 스파게티 해소 계획 v0.1
### 2026-09-30

상태: **ACTIVE CLEANUP PLAN / INVENTORY-FIRST / NON-DESTRUCTIVE**

## 0. 현재 확보된 완전성
- closed-world source inventory: state/ARTIFACT_INVENTORY_v0_4.json
- 전체 물리경로 색인: docs/index/FULL_PATH_INDEX_v0_1_KO.md
- 전체 역할분류: state/REPOSITORY_CLASSIFICATION_v0_3.json
- 역할별 사람용 색인: docs/index/REPOSITORY_ROLE_INDEX_v0_3_KO.md
- de-spaghetti queue: state/DE_SPAGHETTI_QUEUE_v0_1.json
- 1,398 current blobs와 1,398 registered paths가 누락 0 / stale 0으로 검증된 시점이 있다.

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

## 6. 진행상태 — 2026-09-30

- P0 inventory/index: **완료**
  - closed-world inventory
  - full path index
  - role classification/index
  - experiment registry gap 복구
- P1 active exact-SHA duplicate: **10 → 0**
  - 무접미사=EN 완전중복 본문을 KO 정본 pointer로 축소.
  - 삭제/rename 없음.
- P2 exposed provenance:
  - 총 105경로 중 pointer/의도적 reference 96.
  - 큰 본문 후보 8개는 모두 이미 `research/private/` 격리영역 안에 존재.
  - 일반 활성 surface의 큰 historical body 후보는 ELC v0.1 archive 처리 후 **0**.
  - ELC historical cases v0.1 KO/EN 원본문은 `research/archive/superseded/`로 이동 보존, 기존 경로는 pointer.
- 다음 우선순위: P3 language/compatibility family를 자동 삭제하지 않고, current KO / EN reference / unmarked pointer 규칙 위반만 선별.

## 7. 현재 완료판정 — 2026-09-30

상태: **RESOLVED_CURRENTLY**

완료된 구조조건:
- 전체 path inventory/index 구축.
- 역할 레지스트리와 현재 tree path coverage 일치.
- active exact-SHA duplicate: 0.
- unmarked+KO 언어 family 미분류: 0.
- experiment registry 물리경로 불일치: 0.
- archive/history/recovery/private 밖의 provenance 비-pointer 본문: 0.
- 16개 로컬 INDEX에 curated-vs-exhaustive 경계 명시.
- ELC historical cases v0.1 원본문 archive 보존 + 기존 경로 pointer화.
- 전수검사 timeout 재발 방지 프로토콜 적용.

완료의 의미:
- 저장소에 파일이 더 이상 추가되지 않는다는 뜻이 아니다.
- 이후 새 파일은 전체 전수 재귀검사 대신 마지막 anchor 이후 diff로 증분 반영한다.
- 새 semantic family가 생기면 동일한 current / reference / pointer / archive 규칙을 적용한다.

## 8. IVS-0R 독립 재감사 — 2026-09-30

기존 **RESOLVED_CURRENTLY** 판정을 보호하지 않고 현재 `main`을 다시 전수 대조했다.

- 재귀 tree: `truncated=false`, blob **1419**.
- `state/REPOSITORY_CLASSIFICATION_v0_3.json`: **1419/1419** 경로 등록.
- `FULL_PATH_INDEX_v0_1_KO.md`: **1419/1419** 실제 경로 노출.
- `REPOSITORY_ROLE_INDEX_v0_3_KO.md`: **1419/1419** 실제 경로 노출.
- `ARTIFACT_INVENTORY_v0_4.json`은 source commit `4e0de309...`의 closed-world 역사 스냅샷이며 live path authority가 아님을 명시한다.
- 독립 SHA 대조에서 무접미사 본문이 `_EN`과 동일한 활성 13개 family를 추가 발견했다.
- commit `793cb292...`: 13개 무접미사 본문을 삭제·이동 없이 한국어 정본 + 영어 참고본을 가리키는 compatibility pointer로 축소했다.
- `.github/pull_request_template.md`는 GitHub 동작상 필요한 명시적 operational mirror로 예외 유지한다.
- 다음 재발방지: validator가 무접미사=EN 본문 회귀와 pointer-role 불일치를 자동 탐지하도록 고정한다.

판정: **MODIFY → 구조 정리는 유지하되, 완료판정은 자동 회귀검사와 증분 anchor가 동반될 때만 유효.**
