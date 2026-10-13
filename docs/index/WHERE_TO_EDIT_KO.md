# 어디를 수정할 것인가 — 인간·AI 공통 라우팅 가이드

상태: **ACTIVE MAINTAINER / AGENT ROUTING GUIDE**

**자료관리 시스템 명칭: 교집합 연구기억 v0.1 (내부 식별자 PI-ANCHOR 유지).** 기능·계약 정본은 [RESEARCH_ARCHITECTURE_V1_KO.md](RESEARCH_ARCHITECTURE_V1_KO.md), 기존 실행코드는 ../../tools/research_architecture/build_index.py, 기존 회귀검사는 같은 폴더 test_build_index.py, 기존 CI는 .github/workflows/research-registry-check.yml. 이름만 정한다고 새 파일·중복 정본·새 저장소를 만들지 않는다.


**언어 적용범위:** 비공개 연구의 작업언어는 한국어이고, **신규 공개 연구 정본은 영어 원본1 + 한국어 원본2의 동등한 전문**이 필수다. 두 원본의 의미·근거·실패·기여자·권리 상태가 불일치하면 완료가 아니라 `HOLD_LANGUAGE_GATE`다. 현행 상세 규칙은 [정본 언어 정책 v0.3](../../governance/CANONICAL_LANGUAGE_POLICY_v0_3_KO.md)을 따른다. 과거 파일을 일괄 번역하거나 덮어쓰지 않는다.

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
- 정본 파일 수정 (새 공개 전문은 EN1/KO2 동등성 검사 포함)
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

- 비공개 내부 한국어 작업 정본: `<NAME>_vX_Y_KO.md`
- **새로 공개할 연구 전문:** `<NAME>_vX_Y_EN.md`(영어 원본1) + `<NAME>_vX_Y_KO.md`(동등한 한국어 원본2). 같은 버전·근거·상태·기여 계보를 유지한다.
- 기계상태: `<NAME>_vX_Y.json`
- 날짜별 비공개 감사/사고: `<NAME>_YYYY-MM-DD_KO.md` (공개 연구 정본으로 승격 시는 전문 쌍 필요)
- 기계 스키마·실행코드·원시 측정치는 언어 정본의 예외이며 연구 해석을 공개하면 동등한 전문 필요.
- 새 무접미사 중복 연구 본문은 만들지 않는다.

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

## 표준 변경 레시피

### 기존 내용만 수정
1. local INDEX/registry로 current artifact를 확인한다.
2. 비공개 내부 current는 한국어 작업 정본을 수정한다. 공개 연구 정본을 수정할 때는 영어 원본1과 한국어 원본2의 대응 절·주장·근거·기여 상태를 함께 검수·수정한다.
3. read-back으로 의도한 내용이 반영됐는지 확인한다.
4. 경로·역할·상태가 안 바뀌었다면 전체 색인과 classification은 건드리지 않는다.

### 새 theory 추가
1. `theory/<NAME>_vX_Y_KO.md`
2. `theory/INDEX_KO.md`
3. `state/THEORY_VERSION_REGISTRY_v0_1.json`
4. `state/REPOSITORY_CLASSIFICATION_v0_3.json`
5. 전체 path/role index 재생성
6. 구조 validator 실행

### 새 experiment 추가
1. `experiments/<id_slug>/` 생성
2. README/protocol과 필요한 code/result/run-record 배치
3. `state/EXPERIMENT_REGISTRY_v0_1.json`에 UID/path 등록
4. `experiments/INDEX_KO.md`
5. 신규 경로 classification 등록
6. 전체 path/role index 재생성
7. 구조 validator 실행

### theory/research의 의미상태만 변경
1. 본문 상태와 evidence boundary 수정
2. current/HOLD/ROS/NOVELTY_REJECTED/UNSUPPORTED/NARROWED/superseded 여부가 바뀌면 관련 INDEX 또는 registry만 수정
3. 영향받는 참조만 확인
4. 새 경로가 없으면 full path index 재생성은 하지 않는다.

### 이동·archive·rename
1. inbound reference 검색
2. 원본문을 archive/history에 보존
3. 필요한 기존 경로는 compatibility pointer로 유지
4. 경로 identity가 바뀌면 `state/PATH_ALIAS_REGISTRY_v0_1.json` 갱신
5. local INDEX + classification 갱신
6. 전체 path/role index 재생성
7. 구조 validator 실행

## 한 명령 구조검사

로컬 checkout:

`python tools/validate_repository_structure.py`

AI/자동화용:

`python tools/validate_repository_structure.py --json`

성공:

`repository structure: PASS`

## 브랜치 규칙

- live 정본은 `main`.
- feature/integration branch는 main에 재결합되기 전까지 현재 저장소의 정답 원천이 아니다.
- 일반 수정은 main의 current artifact를 기준으로 한다.
- 오래된 branch의 파일을 main보다 최신 정본으로 추정하지 않는다.
