# 어디를 수정할 것인가 — 인간·AI 공통 라우팅 가이드

상태: **ACTIVE MAINTAINER / AGENT ROUTING GUIDE**

목적: 새 정보가 들어왔을 때 “어느 파일을 고쳐야 하는가”를 빠르게 결정하고, 같은 내용을 여러 위치에 중복 저장하는 일을 막는다.

## 1. 작업별 라우팅

| 하고 싶은 일 | 먼저 읽기 | 주 수정 위치 | 같이 갱신할 것 |
|---|---|---|---|
| 연구 목적·불변조건 변경 | `theory/INDEX_KO.md` | current theory family | theory INDEX, version registry, 영향받는 research/experiment |
| 기존 이론 내용 보정 | 해당 current theory | 같은 파일 또는 새 semantic version | 상태/버전이 바뀔 때만 INDEX·registry |
| 새 이론 family | master TOC + theory INDEX | `theory/*_KO.md` | theory INDEX, classification, role/path index |
| 연구 프로그램·사례 추가 | `research/INDEX_KO.md` | `research/` 적절한 하위폴더 | local INDEX; 새 경로면 classification |
| 새 실험 | `experiments/INDEX_KO.md` | `experiments/<id_name>/` | experiment registry, experiments INDEX, classification |
| 기존 실험 프로토콜 보정 | 해당 실험 README/프로토콜 | 같은 실험 폴더 | 의미/상태가 바뀔 때만 registry |
| 실험 결과 추가 | 해당 실험 폴더 | RESULT/RUN_RECORD 등 | evidence state·review/audit가 필요할 때만 추가 |
| 반례·경계사례 추가 | edge case INDEX | `edge_cases/` | 관련 theory/research 링크 |
| 외부 문헌 정리 | docs literature INDEX | `docs/literature/` 또는 `references/` | 관련 claim에 cross-link |
| 연구운영 규칙 변경 | governance INDEX | `governance/` | 관련 state/manifest |
| 코드·검증기 구현 | engine/runtime/tools | 해당 코드영역 | tests, 실행증거 |
| 특정 주장 비판 | reviews INDEX | `reviews/` | 필요 시 theory 상태 갱신 |
| 저장소·과정 전수감사 | audits INDEX | `audits/` | state registry |
| 구조/경로 변경 | START_HERE + 이 문서 | 해당 family | classification + path/role index + alias/pointer |
| 과거본 격리 | 해당 family INDEX | 같은 영역의 `archive/` | 기존 경로 pointer, INDEX, classification |
| 기계상태 변경 | state INDEX | `state/` | 사람용 INDEX는 구조가 달라질 때만 |
| 공개 산출물 | public INDEX | `public/` | 내부 정본을 복제하지 말고 링크 |

## 2. 변경 크기별 최소 갱신

### A. 내용만 수정
조건:
- 파일 경로 동일
- 역할 동일
- current/superseded 상태 동일
- 새 artifact 없음

필수:
1. 정본 파일 수정
2. read-back

선택:
- 관련 claim/result가 실제로 달라질 때만 review/state 수정

**전체 tree·FULL_PATH_INDEX·classification 재생성 금지.**

### B. 의미상태 변경
예:
- HOLD → KEEP/MODIFY
- current version 교체
- evidence class 변화

필수:
1. 본문 상태·근거 수정
2. 해당 local INDEX 또는 version/evidence registry 수정
3. 영향을 받는 참조만 검증

### C. 구조 변경
예:
- 새 파일
- 파일 이동
- archive 이동
- 역할 변경
- pointer 생성

필수:
1. 새/이동 위치 결정
2. 기존 inbound link 보존 여부 확인
3. 필요하면 old path를 pointer로 유지
4. local INDEX 갱신
5. `state/REPOSITORY_CLASSIFICATION_v0_3.json` path/role 갱신
6. `docs/index/FULL_PATH_INDEX_v0_1_KO.md` 재생성
7. `docs/index/REPOSITORY_ROLE_INDEX_v0_3_KO.md` 재생성
8. 링크·registry path-set 검증

### D. 대규모 구조정리
필수:
- 별도 정리 branch
- main HEAD를 anchor로 고정
- recursive tree 1회
- semantic family 소배치
- 각 배치 read-back
- 완료 후 latest main과 diff/merge 검토

## 3. 새 파일 이름

기본:
- 한국어 현재 정본: `<DESCRIPTIVE_NAME>_vX_Y_KO.md`
- JSON 상태: `<DESCRIPTIVE_NAME>_vX_Y.json`
- 날짜가 핵심인 감사/사고기록: `<NAME>_YYYY-MM-DD_KO.md`

영어:
- 외부 제출·협업·재현에 실제 필요할 때만 `_EN` 생성
- 새 무접미사 본문은 만들지 않는다.
- 특수 런타임 경로가 필요하면 무접미사 파일은 짧은 pointer/mirror로 유지한다.

## 4. current와 history를 구분하는 법

current:
- local `INDEX_KO.md`가 현재 진입점으로 지목
- version registry가 current로 표시
- 본문 상태가 ACTIVE/CURRENT 계열

history:
- `archive/`, `history/`, `recovery/`
- SUPERSEDED / RECOVERED / HISTORICAL
- LEGACY_COMPATIBILITY_POINTER

모호하면 이동·삭제하지 말고 먼저 classification을 수정하거나 audit로 남긴다.

## 5. AI 작업 시작 프롬프트에 필요한 최소 상태

AI는 전체 대화를 몰라도 다음 4개면 저장소 작업을 시작할 수 있어야 한다.

1. `START_HERE_KO.md`
2. `state/REPOSITORY_OPERATING_MANIFEST_v1.json`
3. `state/REPOSITORY_CLASSIFICATION_v0_3.json`
4. 작업 대상 영역의 `INDEX_KO.md`

그 뒤 실제 관련 파일만 읽는다. 전체 1,000+ 파일을 본문 fetch하지 않는다.

## 6. 완료 판정

내용수정:
- 요청한 의미가 정본에 반영됨
- read-back 일치

구조수정:
- tree `truncated=false`
- 실제 path set = classification path set
- 깨진 새 링크 0
- local INDEX에서 새 current path 발견 가능
- legacy inbound path가 필요한 경우 pointer 존재
- archive/current가 동시에 정본으로 노출되지 않음

## 7. 핵심 원칙

**하나의 의미에는 하나의 정본 위치, 하나의 수정에는 필요한 최소 색인만 갱신, 구조가 바뀔 때만 전수 구조검증.**
