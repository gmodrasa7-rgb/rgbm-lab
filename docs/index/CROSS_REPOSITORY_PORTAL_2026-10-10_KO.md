# Project Intersection — GitHub 공개·비공개 저장소 통합 탐색문

상태: **탐색·배치 안내 / 2026-10-10 GitHub main 읽기 조사**. 정본 의미를 변경하지 않는 포인터. 기존 원문·Git 이력 우선.

## 1. 저장소별 정본 경계
| GitHub 저장소 | 공개 여부 | 저장 역할 | 핵심 진입점 |
|---|---|---|---|
| [rgbm-lab](https://github.com/gmodrasa7-rgb/rgbm-lab) | 비공개 | Project Intersection / RGBM 본연구 정본 | [한국어 README](../../README_KO.md) · [의미목차](MASTER_REPOSITORY_TOC_v1_KO.md) |
| [rgbm-lab-improvements](https://github.com/gmodrasa7-rgb/rgbm-lab-improvements) | 비공개 | OCP 유기체화 연구 정본 | [OCP 정본색인](https://github.com/gmodrasa7-rgb/rgbm-lab-improvements/blob/main/CANONICAL_INDEX_KO.md) |
| [funding](https://github.com/gmodrasa7-rgb/funding) | 비공개 | 지원·신청·지급·운영 | [자금 상태](https://github.com/gmodrasa7-rgb/funding/blob/main/operations/FUNDING_STATE.json) |
| [Hyundai-](https://github.com/gmodrasa7-rgb/Hyundai-) | 비공개 | 현대차·주식·포트폴리오·예측 | [투자 색인](https://github.com/gmodrasa7-rgb/Hyundai-/blob/main/CANONICAL_INDEX.md) |
| [project-intersection-public](https://github.com/gmodrasa7-rgb/project-intersection-public) | 공개 | 승인된 공개 증거·독립 검토·재현 안내 | [공개 시작점](https://github.com/gmodrasa7-rgb/project-intersection-public/blob/main/START_HERE_KO.md) |
| [이름이 '-'인 저장소](https://github.com/gmodrasa7-rgb/-) | 비공개 | 비활성 자리표시자 | 사용·복제·자료 추가 금지 |

정본 배치 규칙: [정본 저장소 지도](../../CANONICAL_REPOSITORIES_KO.md) · [배치 Manifest](../../DOMAIN_MANIFEST.json) · [작업별 수정 위치](WHERE_TO_EDIT_KO.md).

## 2. 본연구 내부 읽기 순서
1. 연구 의도: [START_HERE](../../START_HERE_KO.md) → [현재 의미목차](MASTER_REPOSITORY_TOC_v1_KO.md) → [최상위 목적](../../TOP_PRIORITY_RGBM_ICM_UPWARD_GRAPH_v0_1_KO.md).
2. 가설·기제: [theory 색인](../../theory/INDEX_KO.md) → [research 색인](../../research/INDEX_KO.md) → [선행연구 색인](../../docs/literature/INDEX_KO.md).
3. 반증·실행: [실험 색인](../../experiments/INDEX_KO.md) → [반례 색인](../../edge_cases/INDEX_KO.md) → [검토](../../reviews/INDEX_KO.md) / [감사](../../audits/INDEX_KO.md).
4. 운영·지속성: [거버넌스](../../governance/INDEX_KO.md) → [상태](../../state/INDEX_KO.md) → [엔진](../../engine/INDEX_KO.md) / [런타임](../../runtime/INDEX_KO.md).
5. 전수 탐색: [전체 경로 색인](FULL_PATH_INDEX_v0_1_KO.md) / [역할별 색인](REPOSITORY_ROLE_INDEX_v0_3_KO.md) / [분류 레지스트리](../../state/REPOSITORY_CLASSIFICATION_v0_3.json). **스냅샷 시점과 실제 main은 따로 대조한다.**

## 3. 2026-10-10 구조 점검 초기 관측
- 조사 당시 main: **1,474개 blob**, recursive tree `truncated=false`.
- 기존 `REPOSITORY_CLASSIFICATION_v0_3.json` 등록 **1,453개**: 파일명 집합 차이 **신규 21개, 삭제 0개**. 기존 파일 메타데이터(SHA 또는 크기) 차이 **86개**.
- 따라서 기존 색인에 적힌 '완전'은 **당시 검사시점**에 한정되며, 2026-10-10 조사 시점에는 live 최신성 보증이 아니었다.
- 이 수치는 아래 포인터/README를 새로 작성하기 **전**의 조사 스냅샷이며, 등록부를 새로 동기화했다는 뜻이 아니다.
- 미등록 경로는 삭제 대상이 아니며, 모두 보존하면서 역할 등록·수정 후 회귀 검증한다.

## 4. 중복·시간축 처리
- `current` 정본, `historical` 이력, `reference` 외부 선행연구, `negative` 부정적 결과, `pointer` 탐색층을 구분한다.
- 동일 파일을 복사해 다중 정본을 만들지 않는다. 여러 도메인의 산출물은 1곳에서 원문 관리하고 다른 저장소에는 공개 가능한 링크만 둔다.
- 과거 문서의 전체 파일 수, 상태값, 버전 표기는 **그 시점의 기록**이지 자동으로 최신값이 아니다.
- 자동화 정의의 존재 ≠ 작업 실행 ≠ GitHub 저장 ≠ 로컬 영속 저장. 각 단계에 별도의 로그/해시/재읽기 증거가 필요하다.
- 비공개 입력과 개인정보는 공개 저장소로 자동 이관하지 않으며, 검토·익명화·공개 경계를 적용한다.
- 기여와 실제 사용편익, 부담비용, 과학적 입증 수준, 보상 정산, 향후 고용을 서로 합치지 않는다.

## 4A. 구조색인 교정 완료 — 2026-10-10

- 정리 전 관측된 누락 **21개**와 신규 탐색문 **1개**, 총 **22개**의 경로를 등록했다.
- 재생성: [전체 경로 색인](FULL_PATH_INDEX_v0_1_KO.md) · [역할별 색인](REPOSITORY_ROLE_INDEX_v0_3_KO.md) · [기계 레지스트리](../../state/REPOSITORY_CLASSIFICATION_v0_3.json).
- GitHub 다시 읽기 대조: **현재 main 1,475 blobs = 등록 1,475 = 전체 경로 색인 1,475 = 역할별 색인 1,475**, 누락·초과·중복 경로 각각 **0**.
- SHA/size 등 메타데이터는 등록부 자신을 제외한 현재 파일 스냅샷에 동기화했다. 레지스트리 자신의 SHA/size는 갱신 시 변하므로 별도 예외로 명시했다.
- **신규 22개 경로의 의미분류는 임시**이다. 경로 완전성은 연구 주장 진위 판정, 독립 재현, 자동화의 매 실행 영속 저장을 의미하지 않는다.
- 다음 단계는 미검토 분류의 내용 단위 감사이며, 사용자에게 자료 재입증이나 복구 노동을 요구하지 않는다.

## 5. 잔여 구조작업
1. **완료:** 실제 경로와 등록 경로의 차이 0개 확인. 신규 경로는 임시 분류로 보존.
2. **완료:** `FULL_PATH_INDEX` / `REPOSITORY_ROLE_INDEX` 재생성 후 경로집합 대조 0누락.
3. 중복 본문은 증거·인용·inbound 참조 점검 전 삭제·이동 금지. 역사가 필요한 파일은 원문 보존.
4. 전수 구조 검사 성공을 연구 내용의 진실성·외부 검증 성공으로 확대 해석하지 않는다.
