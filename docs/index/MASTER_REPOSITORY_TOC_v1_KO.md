# Project Intersection 저장소 통합 의미목차 v1 — 한국어 정본

상태: **ACTIVE MASTER SEMANTIC TOC**

**연구자료 운영 시스템 대외명:** **교집합 연구기억(Project Intersection Research Memory) v0.1** *(기존 내부 식별자 PI-ANCHOR는 보존)* — [Artifact Navigation, Change History, Observability & Retrieval: 영어 원본1·한국어 원본2](RESEARCH_ARCHITECTURE_V1_KO.md). 기존 의미목차·분류 레지스트리·검색 엔진을 대체하지 않고 연결하는 운영 계층. 자동 전수 의미검증/다중저장소 검색은 미구현.


이 문서는 저장소를 파일명 순서가 아니라 **연구 의미와 작업 흐름**으로 읽기 위한 최상위 목차다.

**PI 최신 연구 실행 보충:** [v0.2.3 — 영어 원본1 전문·한국어 원본2 동등한 전문](https://github.com/gmodrasa7-rgb/project-intersection-public/blob/main/research/PI_ROADMAP_OPERATIONAL_GATES_V0_2_3_EN_KO.md). 기존 6단계와 역사적 실패·변화·미관측 선행 연구를 보존하며, 원안·반증·기여·검증비용·복구 게이트를 명시한다. 연구 설계·자동 문서검사는 인간사회 또는 AI 공존 효과의 실증이 아니며 연구기억 소프트웨어 버전은 v0.1이다.

## T0.1. 용어 바로 찾기 — 공개 연구용어집과 내부 실행용어 구별

**공개 통합 용어집 — 동등한 전문 정본 한 쌍:** [원본1 영어 전문 §12](https://github.com/gmodrasa7-rgb/project-intersection-public/blob/main/RESEARCH_TOC.md#12-working-glossary) · [원본2 한글 전문 §12](https://github.com/gmodrasa7-rgb/project-intersection-public/blob/main/RESEARCH_TOC.md#12-통합-용어집). 각 전문에 **171개 용어 정의 + 과거 별칭 8건 + A–Z 26개 연구공백**을 동일한 순서로 수록한다. 영어를 먼저 게시하는 것은 국제 열람 순서이지, 한글로 진행된 원안·기여 기록을 격하하거나 한글을 축약 번역본으로 취급한다는 뜻이 아니다. 자세한 뜻은 해당 연구 원문과 [공개 ICM·IndCM 정의](https://github.com/gmodrasa7-rgb/project-intersection-public/blob/main/PUBLIC_PREAMBLE_VOLUNTARY_COEXISTENCE_2026-10-13_EN_KO.md), [권력·목표·정보비대칭 공식 정의](https://github.com/gmodrasa7-rgb/project-intersection-public/blob/main/TERMINOLOGY_POWER_ASYMMETRY_GOAL_INCONGRUENCE_KO.md)를 우선한다.

| 핵심 용어 | 이 저장소에서 검색할 때의 간단한 뜻 |
|---|---|
| **Project Intersection** | 자발적 공존 조건을 연구하는 프로젝트. 이전 약어 PI는 검색별칭 |
| **최소 사심 교집합** | 자기이익 간 협력 가능한 교집합. 옛 약어 ICM |
| **독립 존속 여력** | 존속·거절·이탈·복구에 필요한 실질 여력. 옛 약어 IndCM |
| **연구 실행·검증 원칙** | 역할반전·반증·검증·복구. 옛 실행원칙 코드 IVS-0R |
| **교집합 연구기억 v0.1 (구 PIA/PI-ANCHOR)** | 정본·탐색·변경·반례·출처·검증·복구 관리 시스템; [구현·미구현 구분](RESEARCH_ARCHITECTURE_V1_KO.md) |
| **권력·목표·정보·기존지위·관측행동** | 권력 비대칭 / 목표 불일치 / 정보 비대칭 / 기존 지위 / 관측행동; 의도·행동 자동 추정 금지 |
| **국소 추출수렴·생성잉여 포획·추출능력 재귀축적** | 착취적 국소수렴 / 생성잉여 포획 / 재귀적 착취능력 누적 연구가설 |
| **미지 경계탐색·관측폐쇄 문제** | 미지경계 탐색 / 미지폐쇄 문제; 공식 영어 확장 미확인 |
| **유기기질 연구·초기 연구체계** | 유기육체 응용축 / 역사적 명칭 계열; 검증 상태·영문 확장은 각 정본 확인 |
| **판정 보류·재검토 보류·미해결** | HOLD / REASSESS_PENDING(구 ROS) / UNRESOLVED의 의미 |
| **F01–F20 / G1–G8 / R01–R12** | 역사적 위험 사례 / 로드맵 방호규칙 / 제안된 회귀검사 규격 |
| **연구기억 실행계층 A0–A7·개선단계 P0–P5** | 관리시스템 8계층 / 다음 버전의 검증·업그레이드 목표; v0.1 유지 |
| **L0~L3 계층형 컨텍스트** | Git HEAD·권한 프레임 / 활성 원문 / HOLD·반례 검토 / 원문 복귀 포인터; 모두 현재 원문 기반 후보 |
| **Git 원문대조·독립 위험후보 검색** | SQLite 내용이 Git blob과 다른지 검사하고 일반 상위 검색 밖의 HOLD 후보를 제한적으로 재탐색; 의미적 완전성 미입증 |
| **원안자·기여·재사용 권한** | 원연구 저자·PI 응용 기여·허락범위·과거 계보 분리; 출처 표시는 복제 허가와 다름 |

**출처·검증 경계:** 이 표는 사람·AI가 목차에서 출발하기 위한 색인이지 두 번째 정의 정본이나 검증 완료 선언이 아니다. 모든 과거 약어를 무단 일괄치환하지 않는다. **ICM과 IndCM은 엄격히 구분**, 미확인 약어의 영문 풀이는 만들지 않는다. 다른 저장소의 비공개 자료를 공개 표로 자동 전송하지 않는다.


**이름 변경의 범위:** 연구자료의 공식 표기는 설명형 명칭으로 전환한다. 과거 Git 경로·실행 명령·데이터 값은 깨지지 않도록 보존한다. 명칭 충돌을 줄이는 정책이지 상표 비침해 또는 독립적인 법률 검토의 완료가 아니다. 타사 ROS·OCP·PIA 등과 제휴·승인을 주장하지 않는다.

## 권위 계층

이 문서는 **현재 저장소 의미탐색의 최상위 라우터**다.

- live 물리 존재: 현재 `main` recursive Git tree + `state/REPOSITORY_CLASSIFICATION_v0_3.json` path-set equality
- 현재 저장소 의미 라우팅: 이 문서
- 상세 연구축·과거 5분할 의미검수: `MASTER_RESEARCH_TOC_v0_2_KO.md` — **상세 보조지도 / snapshot-bound**, live path authority 아님
- 발견우선 목차완성 프로그램: `docs/methods/DISCOVERY_FIRST_MASTER_TOC_COMPLETION_ROADMAP_v0_1_KO.md`
- 진행상태: `state/MASTER_TOC_COMPLETION_STATE_v0_3.json`

따라서 오래된 문서의 944/1,054/1,294 등 경로 수는 해당 시점 provenance이며 현재 저장소 크기로 읽지 않는다.

## 역사적 구조검사 스냅샷 — 2026-10-02 (현재 HEAD 검증 아님)

- **2026-10-02 당시** 검사한 branch: `main`
- **그 당시** recursive Git tree: **1,434 blobs / 96 directories / truncated=false**
- `state/REPOSITORY_CLASSIFICATION_v0_3.json`: **1,434/1,434**, missing 0 / stale 0
- `FULL_PATH_INDEX_v0_1_KO.md`: **1,434/1,434 unique paths**, missing 0 / stale 0
- 독립 Contents 표본 대조: ROOT 60/60, theory 169/169, experiments 54/54, state 69/69
- 2026-10-01 이후 추가된 한국어 연구·거버넌스·설명 경로 15개를 2026-10-02 구조 동기화에 편입. path 역할 등록과 지역 INDEX 노출까지 완료했으며, 개별 문서의 경험적 타당성·신규성은 각 문서 판정을 따른다.
- **2026-10-02 당시** 구조 동기화 이후 path add/remove/rename: **0** (당시 메타데이터 파일 본문 수정만 존재)
- 증분 의미계수: 기존 1,054-path 검수 provenance 이후 **240 + 125 = 365개 추가 경로 전부 PART 1–5에 계수 완료**
- 상세 상태: `state/MASTER_TOC_COMPLETION_STATE_v0_3.json`

이 과거 체크포인트가 뜻하는 것은 **2026-10-02 시점 U-A 물리 경로 완전성과 당시 1,434경로의 역할·생명주기 계수 누락 0**이다. **2026-10-13 현재 파일 수 또는 현재 경로 무결성의 증거가 아니다.** 현재 경로는 고정한 `main` HEAD의 Git recursive tree(`truncated=false`)와 `state/REPOSITORY_CLASSIFICATION_v0_3.json`을 재대조해 확인한다. PART 1·2는 과거의 더 깊은 의미/증거 검수가 존재하지만, PART 3–5는 역할·현재성·증거경계 수준의 폐쇄이며 각 운영규칙·코드·방법·문헌의 실질 타당성은 별도 검증 대상이다. **1,434개 전부를 이번에 처음부터 줄단위 재독해했다는 뜻이 아니다.** 모든 문서의 진실성, 현실 경험검증, 독립재현, 외부 source universe U-B~U-E의 완성을 뜻하지 않는다.

기본 다음 행동은 새 메타문서를 늘리는 것이 아니라 **직접 반증·외부/현실 증거 확보**다. 구조 전수검사는 path-set 변경이나 validator drift가 있을 때만 다시 수행한다.

## T0. 처음 시작
- [START_HERE_KO.md](../../START_HERE_KO.md)
- [README_KO.md](../../README_KO.md)
- [RESEARCH_QUESTIONS_v0_1_KO.md](../../RESEARCH_QUESTIONS_v0_1_KO.md)
- [RESEARCH_MAP_KO.md](../../RESEARCH_MAP_KO.md)

## T0.5. 발견우선 목차완성
- [DISCOVERY_FIRST_MASTER_TOC_COMPLETION_ROADMAP_v0_1_KO.md](../methods/DISCOVERY_FIRST_MASTER_TOC_COMPLETION_ROADMAP_v0_1_KO.md)
- [state/MASTER_TOC_COMPLETION_STATE_v0_3.json](../../state/MASTER_TOC_COMPLETION_STATE_v0_3.json)
- [MASTER_RESEARCH_TOC_v0_2_KO.md](../../MASTER_RESEARCH_TOC_v0_2_KO.md) — 상세 연구축·역사적 5분할 검수 보조지도

목표는 파일 존재목록이 아니라 `artifact → semantic unit → research axis → 반례/실험/증거상태` 발견가능성을 닫는 것이다.


## T0.25. 2026-10-12 현재 대화에서 출발한 새 연구·교정 경로 (증분)

- [채팅 결정·원기여·역할반전·ICM/OCP/사회운영체제 전체 연결](../history/CHAT_2026-10-12_ICM_OCP_INSTITUTIONAL_DESIGN_LINEAGE_KO.md) — **17개 핵심 결정의 provenance history**; 아래 2026-10-02 수치와 별개의 2026-10-12 증분이다.
- [RGBM 통합 L0 교차감사 Issue #100](https://github.com/gmodrasa7-rgb/rgbm-lab/issues/100) · [정본 승격 전 HOLD Draft PR #101](https://github.com/gmodrasa7-rgb/rgbm-lab/pull/101).
- [정보공개·새 기여보상 제도·중앙 ICM 블랙박스 Issue #102](https://github.com/gmodrasa7-rgb/rgbm-lab/issues/102) · [비공개 코드검사 Draft PR #103](https://github.com/gmodrasa7-rgb/rgbm-lab/pull/103).
- [OCP v0.15·유기적 패러다임 전환의 별도 가설 Issue #2](https://github.com/gmodrasa7-rgb/rgbm-lab-improvements/issues/2) · [공개 비지배 규범 v0.2](https://github.com/gmodrasa7-rgb/project-intersection-public/blob/main/research/RECIPROCAL_NONDOMINATION_MINIMAL_INTRUSION_COMMON_LAW_2026-10-12_KO.md) · [공개 E010 탐색적 합성 실험](https://github.com/gmodrasa7-rgb/project-intersection-public/blob/main/experiments/e010/README_KO.md).

**범위 주의:** 위 연결은 문서/실험 상태의 맥락 복원을 위한 탐색 포인터다. 전체 Git tree / 분류표의 현재 100% 경로동기화는 별도 검증 전 **미확정**. 이슈·브랜치·시안은 자동으로 main 과학 정본이 되지 않는다.

## T1. 최우선 목적·ICM
- [TOP_PRIORITY_RGBM_ICM_UPWARD_GRAPH_v0_1_KO.md](../../TOP_PRIORITY_RGBM_ICM_UPWARD_GRAPH_v0_1_KO.md)
- [theory/INDEX_KO.md](../../theory/INDEX_KO.md)
- [theory/FINAL_PURPOSE_AND_INVARIANTS_v0_10_KO.md](../../theory/FINAL_PURPOSE_AND_INVARIANTS_v0_10_KO.md)
- [theory/ICM_OPERATIONAL_DEFINITION_v0_1_KO.md](../../theory/ICM_OPERATIONAL_DEFINITION_v0_1_KO.md)

## T2. 이론·기제
- [theory/INDEX_KO.md](../../theory/INDEX_KO.md)

읽기: current entrypoint → 관련 반례/실험 → review/audit.

## T3. 연구 프로그램·사례
- [research/INDEX_KO.md](../../research/INDEX_KO.md)

## T4. 실험·반례·증거
- [experiments/INDEX_KO.md](../../experiments/INDEX_KO.md)
- [edge_cases/INDEX_KO.md](../../edge_cases/INDEX_KO.md)
- [reviews/INDEX_KO.md](../../reviews/INDEX_KO.md)
- [audits/INDEX_KO.md](../../audits/INDEX_KO.md)

## T5. 거버넌스·운영
- [governance/INDEX_KO.md](../../governance/INDEX_KO.md)
- [docs/index/WHERE_TO_EDIT_KO.md](WHERE_TO_EDIT_KO.md)

## T6. 코드·실행·재현
- [engine/INDEX_KO.md](../../engine/INDEX_KO.md)
- [runtime/INDEX_KO.md](../../runtime/INDEX_KO.md)
- [tests/INDEX_KO.md](../../tests/INDEX_KO.md)
- [tools/INDEX_KO.md](../../tools/INDEX_KO.md)
- [adapters/INDEX_KO.md](../../adapters/INDEX_KO.md)

## T7. 기계상태
- [state/INDEX_KO.md](../../state/INDEX_KO.md)
- [state/REPOSITORY_OPERATING_MANIFEST_v1.json](../../state/REPOSITORY_OPERATING_MANIFEST_v1.json)
- [state/REPOSITORY_CLASSIFICATION_v0_3.json](../../state/REPOSITORY_CLASSIFICATION_v0_3.json)
- [state/EXPERIMENT_REGISTRY_v0_1.json](../../state/EXPERIMENT_REGISTRY_v0_1.json)
- [state/THEORY_VERSION_REGISTRY_v0_1.json](../../state/THEORY_VERSION_REGISTRY_v0_1.json)

## T8. 방법·문헌·외부자료·공개물
- [docs/INDEX_KO.md](../INDEX_KO.md)
- [references/INDEX_KO.md](../../references/INDEX_KO.md)
- [public/INDEX_KO.md](../../public/INDEX_KO.md)

## T9. 전체 저장소 확인
- [FULL_PATH_INDEX_v0_1_KO.md](FULL_PATH_INDEX_v0_1_KO.md) — 물리 경로 전수
- [REPOSITORY_ROLE_INDEX_v0_3_KO.md](REPOSITORY_ROLE_INDEX_v0_3_KO.md) — 역할별 전수
- [state/REPOSITORY_CLASSIFICATION_v0_3.json](../../state/REPOSITORY_CLASSIFICATION_v0_3.json) — 기계 역할 레지스트리

## 기본 구조

`목적/ICM → 이론 → 연구 → 실험/반례 → review/audit → governance → engine/runtime → state → history/archive`

새 파일은 이 흐름과 해당 local INDEX에서 발견 가능해야 한다.

## T10. 하위 색인 트리

상위 16개 local INDEX 아래의 세부 구조다.

### docs/
- [history/INDEX_KO.md](../history/INDEX_KO.md)
- [literature/INDEX_KO.md](../literature/INDEX_KO.md)
- [methods/INDEX_KO.md](../methods/INDEX_KO.md)
- [recovery/INDEX_KO.md](../recovery/INDEX_KO.md)

### research/
- [atomic/INDEX_KO.md](../../research/atomic/INDEX_KO.md)
- [checkpoints/INDEX_KO.md](../../research/checkpoints/INDEX_KO.md)
- [private/INDEX_KO.md](../../research/private/INDEX_KO.md)
- [relationship_state/INDEX_KO.md](../../research/relationship_state/INDEX_KO.md)
- [total_icm_capacity/INDEX_KO.md](../../research/total_icm_capacity/INDEX_KO.md)
- [archive/superseded/INDEX_KO.md](../../research/archive/superseded/INDEX_KO.md)

### theory/
- [archive/recovered/INDEX_KO.md](../../theory/archive/recovered/INDEX_KO.md)
- [archive/superseded/INDEX_KO.md](../../theory/archive/superseded/INDEX_KO.md)

이 트리는 세부 구조 탐색용이다. 파일 전수 확인은 T9의 전체 path/role index를 사용한다.
