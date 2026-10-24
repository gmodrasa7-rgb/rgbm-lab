# START HERE — Project Intersection 저장소 사용법

상태: **PRIMARY HUMAN / AI ENTRYPOINT**  

> **2026-10-25 연구자 결정(대화 근거):** 공개 연구의 **원저 선행연구·역사 사례·원자료 수집을 신규 실험보다 우선**한다. 목적은 중복 실험/연산 축소와 실제 데이터 확보·개발속도 개선이다. 자료 과포화는 목표이며 **문헌포화·독립 검증 달성 아님**. [PI-DLMS 24시간 결정 증분](https://github.com/gmodrasa7-rgb/PI-DLMS/blob/main/reports/24H_RESEARCH_DECISIONS_2026-10-25_KO.md) · [공개 연구 24시간 검토용 PR #363](https://github.com/gmodrasa7-rgb/project-intersection-public/pull/363).
> **정본 주의:** 다음 줄의 공개 로드맵 v0.2.3 링크는 현행 main 진입점이다. v0.2.4 [PR #360](https://github.com/gmodrasa7-rgb/project-intersection-public/pull/360)은 **Draft/미병합**으로 현재 정본이라고 기술하지 않는다.
**최신 PI 실행 로드맵:** [v0.2.3 영어 원본1 전문·한국어 원본2 동등한 전문](https://github.com/gmodrasa7-rgb/project-intersection-public/blob/main/research/PI_ROADMAP_OPERATIONAL_GATES_V0_2_3_EN_KO.md) — 인간 원안 사고실험(개발·통제 가능성·지속기간), 기존 6단계 유지, 과학/도구/기여/비용 분리, 파일럿 A(원뜻)·B(기억회수)·C(조건부 공존), 부정결과와 롤백. **연구 설계이며 과학적 실증 아님.** 코드 기능 버전 v0.1과 혼동하지 않는다.

연구자와 내부 연구 대화 언어: **한국어** · 신규 공개 연구 전문 게시 순서(2026-10-13): **영어 원본1 → 한국어 원본2** ([현행 정책](governance/CANONICAL_LANGUAGE_POLICY_v0_3_KO.md)). 기존 원안의 한국어 기여와 역사적 문서 표기는 보존한다.

> **공개·비공개 저장소 전체 지도:** [통합 탐색문](docs/index/CROSS_REPOSITORY_PORTAL_2026-10-10_KO.md)
> **교집합 연구기억(구 PIA/피아) v0.1 업그레이드 목표:** [PI 연구 로드맵의 PIA v0.1→v0.2~v1.0 목표·검증 게이트](https://github.com/gmodrasa7-rgb/project-intersection-public/blob/main/research/RESEARCH_ROADMAP_v0_2_EN_KO.md) · [비공개 구현 우선순위와 재현·롤백 경계](docs/index/RESEARCH_ARCHITECTURE_V1_KO.md). 향후 버전은 미달성 계획이며, 현재 운영 버전은 v0.1.
> **연구자료 운영 시스템: 교집합 연구기억 v0.1 (내부 식별자 PI-ANCHOR 유지)** — [공식 명칭·영어 원본1/한국어 원본2·운영 계약](docs/index/RESEARCH_ARCHITECTURE_V1_KO.md). Project Intersection의 연구 이론이나 IVS-0R과 별도인 **정본·탐색·계보·변경감시·검증 계층**. 기존 도구에서 --system-info로 기능별 구현 범위를, --index-status로 현재 checkout 색인 상태를 확인하며 모든 의미의 무누락·교차저장소 자동검색은 아직 미완료.


**새 대외 표기:** 프로젝트명·기능명은 가능한 한 풀어 쓰며, 특히 **유기기질 연구(구 OCP)**, **재검토 보류(구 ROS)**, **단기 유인(구 STI)**, **평가 재처리권(구 ERP)**은 외부 유명 약어와 혼동되지 않게 구분한다. 과거 식별자는 출처·호환성을 위해 삭제하지 않는다. [현재 표준 171개 용어집](https://github.com/gmodrasa7-rgb/project-intersection-public/blob/main/RESEARCH_TOC.md#12-통합-용어집).

이 문서는 처음 보는 인간·AI가 저장소 전체를 다시 전수검색하지 않고도 **무엇을 먼저 읽고, 어디를 수정하며, 수정 뒤 무엇을 갱신해야 하는지** 알기 위한 공통 입구다.

> **전 단계 상위 방호 — 현재 AI·연구자원 한계:** [공개 연구 로드맵 v0.1의 0단계](https://github.com/gmodrasa7-rgb/project-intersection-public/blob/main/research/RESEARCH_ROADMAP_v0_1_EN_KO.md) 적용. LLM 추론·성능 편차, **연구 자본 부족·제한된 토큰 예산에 따른 축약·누락·불완전한 결과**, 할루시네이션, 컨텍스트 제한·세션 간 맥락 손실, 파일 파편화·중복·스파게티화, 검증되지 않은 오류의 재귀 누적을 전제한다. 새 세션에서는 주장보다 **정본·원출처·반례·미관측·미완료 체크포인트**를 먼저 복원한다. 저토큰 응답을 충분한 선행조사·전수검사·완성 결과로 승격하지 않으며, 경로·근거 확인→소범위 수정→재조회·필요한 회귀검사→실패 시 롤백한다. 다른 AI와의 의견 일치는 독립복제가 아니다.

**연구 용어 구분(2026-10-13):** **ICM = 최소 사심 교집합**과 **IndCM = 독립 존속 여력(Independent Continuance Margin)**은 별개다. 과거 후자에 사용한 ICM은 역사적 중복 약어로 보존한다. [공식 공개 이중언어 정의](https://github.com/gmodrasa7-rgb/project-intersection-public/blob/main/PUBLIC_PREAMBLE_VOLUNTARY_COEXISTENCE_2026-10-13_EN_KO.md) · [연구기억 시스템 내 용어 규칙](docs/index/RESEARCH_ARCHITECTURE_V1_KO.md). PIA v0.1 유지.

**용어 설명 바로가기:** [내부 최상위 의미목차 T0.1 — 핵심 약어 설명](docs/index/MASTER_REPOSITORY_TOC_v1_KO.md#t01-용어-바로-찾기--공개-연구용어집과-내부-실행용어-구별) · [공개 연구 목차 §12 — 영문 원본1/한국어 원본2 171개 정의 + 과거 별칭 8개 대응](https://github.com/gmodrasa7-rgb/project-intersection-public/blob/main/RESEARCH_TOC.md#12-통합-용어집). PIA·ICM·IndCM의 현재 명칭과 미검증·역사 표기를 구별한다.

## 1. 60초 구조

연구 흐름:

`목적·ICM → 이론 → 연구설계 → 실험·증거 → 검토·감사 → 거버넌스·코드 → 상태 → 역사·archive`

| 영역 | 역할 | 첫 진입점 |
|---|---|---|
| `theory/` | 현재 이론·운영정의 | `theory/INDEX_KO.md` |
| `research/` | 연구 프로그램·사례·로드맵 | `research/INDEX_KO.md` |
| `experiments/` | 반증·실험·프로토콜·결과 | `experiments/INDEX_KO.md` |
| `edge_cases/` | 경계·공격 사례 | `edge_cases/INDEX_KO.md` |
| `reviews/` | 특정 주장·이론 검토 | `reviews/INDEX_KO.md` |
| `audits/` | 구조·증거·과정 감사 | `audits/INDEX_KO.md` |
| `governance/` | 연구 운영규칙·거버넌스 연구 | `governance/INDEX_KO.md` |
| `engine/` | 검증·반증·재귀 연구 엔진 | `engine/INDEX_KO.md` |
| `runtime/` | provider-neutral 실행·노드·연속성 | `runtime/INDEX_KO.md` |
| `tests/` | 회귀·불변조건 테스트 | `tests/INDEX_KO.md` |
| `tools/` | 저장소·연구 유틸리티 | `tools/INDEX_KO.md` |
| `state/` | 기계판독 상태·레지스트리 | `state/INDEX_KO.md` |
| `docs/` | 방법·문헌·복구·역사 | `docs/INDEX_KO.md` |
| `references/` | 외부 참고·공격세트 | `references/INDEX_KO.md` |
| `public/` | 외부 공개 산출물 | `public/INDEX_KO.md` |
| `adapters/` | 외부 모델·런타임 연결 | `adapters/INDEX_KO.md` |

## 2. 읽기 순서

사람:
1. `README_KO.md`
2. `docs/index/MASTER_REPOSITORY_TOC_v1_KO.md`
3. 관심 영역의 `INDEX_KO.md`
4. 실제 current artifact
5. 필요할 때 review/audit/archive

AI·자동화:
1. `state/REPOSITORY_OPERATING_MANIFEST_v1.json`
2. `state/REPOSITORY_CLASSIFICATION_v0_3.json`
3. 작업 대상 `INDEX_KO.md`
4. 실제 current artifact
5. 구조변경이면 `docs/index/WHERE_TO_EDIT_KO.md`

전체 파일 존재 여부를 확인할 때만:
- `docs/index/FULL_PATH_INDEX_v0_1_KO.md`
- `docs/index/REPOSITORY_ROLE_INDEX_v0_3_KO.md`

## 3. 정본 판정

1. 해당 artifact의 현재 정본과 근거를 우선한다. **신규 발표 문서는 영어 원본1·한국어 원본2를 동등한 전문으로 확인**하되, 인간 연구 원안의 한국어 출처는 역사적 증거로 보존한다.
2. local INDEX와 version/experiment registry가 현재 진입점을 정한다.
3. pointer/archive/history/recovery/superseded/recovered는 계보다.
4. synthetic 결과, 코드 존재, 실행 성공, 독립복제, 현실검증은 서로 다른 증거등급이다.
5. 영어는 필요할 때만 참고·외부 협업용으로 사용한다.

## 4. 수정 기본값

- **내용만 수정** → current artifact 수정 + read-back.
- **역할·상태·버전 변경** → 해당 local INDEX/registry만 추가 갱신.
- **새 파일·이동·archive·pointer 생성** → local INDEX + classification + 전체 경로/역할 색인 갱신.
- **새 theory** → theory INDEX + theory version registry.
- **새 experiment** → experiments INDEX + experiment registry.

정확한 라우팅: `docs/index/WHERE_TO_EDIT_KO.md`

## 5. 안전순서

`관련 INDEX → current artifact → 최소 변경 → read-back → 필요한 registry → 링크검사`

전수 구조작업만:
`고정 HEAD → recursive tree 1회 → truncated=false → path-set 대조 → 소배치 수정`

## 6. 금지

- 루트에 새 대형 연구본문 추가
- KO/EN/무접미사 동일 본문 3벌 생성
- 파일명만 보고 current 추정
- archive를 current와 동시에 정본처럼 수정
- 작은 내용수정마다 전체 저장소 재스캔
- inbound reference 확인 없이 이동·삭제

## 7. 무엇을 알고 싶을 때 어디를 볼까

| 질문 | 정답 원천 |
|---|---|
| 지금 실제로 어떤 파일이 존재하는가? | recursive Git tree + `state/REPOSITORY_CLASSIFICATION_v0_3.json` |
| 저장소 전체 의미구조는? | `docs/index/MASTER_REPOSITORY_TOC_v1_KO.md` |
| 이 파일은 무슨 역할인가? | `state/REPOSITORY_CLASSIFICATION_v0_3.json` |
| 어느 파일을 수정해야 하나? | `docs/index/WHERE_TO_EDIT_KO.md` |
| 현재 theory 버전은? | `state/THEORY_VERSION_REGISTRY_v0_1.json` + `theory/INDEX_KO.md` |
| experiment ID·상태는? | `state/EXPERIMENT_REGISTRY_v0_1.json` + 해당 실험 README/RESULT/RUN_RECORD |
| 옛 경로가 어디로 갔나? | `state/PATH_ALIAS_REGISTRY_v0_1.json` |
| 모든 파일을 빠짐없이 보고 싶다 | `docs/index/FULL_PATH_INDEX_v0_1_KO.md` |
| 모든 파일을 역할별로 보고 싶다 | `docs/index/REPOSITORY_ROLE_INDEX_v0_3_KO.md` |
| 인간·AI가 공통으로 따라야 할 운영규칙은? | `state/REPOSITORY_OPERATING_MANIFEST_v1.json` |

## 8. 수정 후 검사

로컬 checkout이 있으면 구조변경 뒤 한 번 실행한다.

`python tools/validate_repository_structure.py`

AI·자동화용 JSON 출력:

`python tools/validate_repository_structure.py --json`

성공 기준:

`repository structure: PASS`

일반 내용수정은 전체 재검사를 요구하지 않는다. 구조·역할·경로·registry가 바뀐 경우에만 이 검사를 필수로 본다.

## 9. 브랜치 권위

- 현재 live 정본 브랜치: `main`
- integration/feature/archive 브랜치는 main에 재결합되기 전까지 참고·작업 브랜치다.
- 일반 독자는 브랜치가 명시되지 않으면 `main`의 상태를 현재 저장소 상태로 읽는다.

## 한 줄 규칙

**읽기는 START_HERE → 의미목차 → local INDEX → current artifact, 수정은 WHERE_TO_EDIT → 최소 변경 → 필요한 registry만 갱신한다.**
