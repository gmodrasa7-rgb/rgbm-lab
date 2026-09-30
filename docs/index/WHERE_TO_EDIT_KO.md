# 어디를 수정할 것인가 — 인간·AI 공통 라우팅 가이드

상태: **ACTIVE MAINTAINER / AGENT ROUTING GUIDE**

## 작업별 라우팅

| 작업 | 주 수정 위치 | 같이 볼 것 |
|---|---|---|
| 목적·불변조건 | `theory/` current family | theory INDEX, version registry |
| 기존 이론 보정 | 해당 current theory | 상태가 바뀔 때만 INDEX/registry |
| 새 이론 | `theory/` | theory INDEX, version registry |
| 연구 프로그램·사례 | `research/` | research INDEX |
| 새 실험 | `experiments/<id_name>/` | experiments INDEX, experiment registry |
| 결과 추가 | 해당 실험 폴더 | RESULT/RUN_RECORD, 필요한 evidence state |
| 반례·경계사례 | `edge_cases/` | 관련 theory/research 링크 |
| 검토 | `reviews/` | 필요 시 이론 상태 갱신 |
| 전수·과정 감사 | `audits/` | 관련 state |
| 운영규칙 | `governance/` | 관련 manifest/state |
| 엔진·런타임 | `engine/`, `runtime/` | tests |
| 외부문헌 | `docs/` 또는 `references/` | 관련 claim 링크 |
| 공개 산출물 | `public/` | 내부 정본 복제 금지 |
| 기계상태 | `state/` | 사람용 INDEX는 구조변경 때만 |

## 변경 크기별 규칙

### 내용만 수정
- 같은 경로·역할·lifecycle
- 정본 파일 수정
- read-back
- 전체 tree 재검사 금지

### 의미상태 변경
- 본문 상태/근거 수정
- 관련 local INDEX 또는 registry 수정
- 영향받는 참조만 확인

### 구조 변경
- 새 파일·이동·archive·role 변경·pointer 생성
- local INDEX 갱신
- `state/REPOSITORY_CLASSIFICATION_v0_3.json` 갱신
- `FULL_PATH_INDEX`, `REPOSITORY_ROLE_INDEX` 재생성
- 링크/path-set 검증

## 새 파일 이름

- 한국어 현재 정본: `<NAME>_vX_Y_KO.md`
- 기계상태: `<NAME>_vX_Y.json`
- 날짜 핵심 감사/사고: `<NAME>_YYYY-MM-DD_KO.md`
- 영어는 실제 외부 필요가 있을 때만 `_EN`
- 새 무접미사 본문은 만들지 않는다.

## 완료조건

내용수정:
- 의도한 의미 반영
- read-back 일치

구조수정:
- recursive tree `truncated=false`
- 실제 path set = classification path set
- 새 링크 깨짐 0
- local INDEX에서 새 current path 발견 가능
- 필요한 legacy pointer 존재

**하나의 의미에는 하나의 정본 위치, 하나의 수정에는 필요한 최소 색인만 갱신한다.**
