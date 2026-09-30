# 저장소 아키텍처 — 한글 원본1

## 보편 읽기·수정 구조

저장소 내부 작업의 공통 진입점은 다음 네 층으로 고정한다.

1. `START_HERE_KO.md` — 인간·AI 공통 시작점
2. `docs/index/MASTER_REPOSITORY_TOC_v1_KO.md` — 의미 구조
3. `docs/index/WHERE_TO_EDIT_KO.md` — 변경 라우팅
4. `state/REPOSITORY_OPERATING_MANIFEST_v1.json` — 기계판독 운영지도

각 주요 도메인은 `INDEX_KO.md`를 local entrypoint로 가진다.

`START_HERE → local INDEX → current artifact`

내용만 수정할 때는 전체 저장소를 재스캔하지 않는다. 새 경로·이동·archive·role 변경이 있을 때만 classification과 전체 경로/역할 색인을 갱신한다.

정본 도메인은 물리적으로 분리한다.

- **Project Intersection / RGBM 본연구** — 이 저장소, `gmodrasa7-rgb/rgbm-lab`
- **OCP 유기육체 연구** — `gmodrasa7-rgb/rgbm-lab-improvements` (임시 물리 이름; rename target: `organic-continuity-platform`)
- **펀딩 운영** — `gmodrasa7-rgb/funding`
- **주식 / 현대차 / 포트폴리오 분석** — `gmodrasa7-rgb/Hyundai-`

비활성:
- `gmodrasa7-rgb/-` — 우발적 placeholder; 사용하지 않는다.

## 배치 규칙

각 새 artifact는 정확히 하나의 정본 도메인에 둔다.

- 공존 논리, 주권, ICM 이론, 반증, 거버넌스 실험 → `rgbm-lab`
- 유기육체 설계, 전환, 인간/AI 채택, OCP 버전 → OCP 저장소
- grant, sponsorship, 신청, funding state, payout/compliance 운영 → `funding`
- 현실 주식, 현대차, 포트폴리오, 신용, 예측, 시장 데이터 → `Hyundai-`

교차 도메인 링크는 허용한다. 정본 중복본은 허용하지 않는다.

## 연구 main

`main`에는 Project Intersection / RGBM 본연구의 claim, experiment, governance research, falsification tooling, reproducibility, negative result, reviewer-safe research artifact를 둔다.

OCP는 별도 연구 프로젝트이며 `rgbm-lab/main`에 정본 복사본으로 추가하지 않는다.

## 현재 GitHub 역할 — 저장 전용 모드

2026-09-20 현재 GitHub Actions 연산은 정상 검증 수단으로 사용할 수 없다.

따라서 GitHub는 현재:
- 정본 저장
- 버전관리와 provenance
- KO 원본1 / EN 원본2 보존
- 실험 사전등록·결과·negative result 저장
- 코드와 재현 절차 보존

에 사용한다.

GitHub Actions 결과를 현재 정본 승인이나 연구 타당성 판정에 사용하지 않는다.
실제 연산과 실행 검증은 GitHub 외부 실행 가능 환경에서 수행하고 그 증거를 다시 저장소에 기록한다.

상세 규칙:
- `governance/GITHUB_STORAGE_ONLY_OPERATION_v0_1_2026-09-20_KO.md`
- `governance/GITHUB_STORAGE_ONLY_OPERATION_v0_1_2026-09-20_EN.md`

## 휴면 검증 명세

두 workflow는 삭제하지 않고 향후 복구용 검증 명세로 보존한다.
- `domain-boundary-ci`
- `research-ci`

현재는 자동 push/PR trigger를 제거하고 `workflow_dispatch` 전용으로 둔다.
runner/compute 복구가 독립적으로 확인되기 전에는 자동 재활성화하지 않는다.

레거시 비연구 브랜치는 provenance 전용이다. `docs/LEGACY_BRANCH_POLICY_2026-09-18.md` 참조.

## 단일 권위 원칙

같은 질문에 여러 파일이 경쟁하지 않게 한다.

- “처음 어디서 읽나?” → `START_HERE_KO.md`
- “전체 의미구조는?” → `docs/index/MASTER_REPOSITORY_TOC_v1_KO.md`
- “어디를 수정하나?” → `docs/index/WHERE_TO_EDIT_KO.md`
- “기계가 따라야 할 운영규칙은?” → `state/REPOSITORY_OPERATING_MANIFEST_v1.json`
- “현재 theory는?” → `state/THEORY_VERSION_REGISTRY_v0_1.json`
- “실험 ID/상태는?” → `state/EXPERIMENT_REGISTRY_v0_1.json`
- “이 경로 역할은?” → `state/REPOSITORY_CLASSIFICATION_v0_3.json`
- “옛 경로는 어디로 갔나?” → `state/PATH_ALIAS_REGISTRY_v0_1.json`

전수 path index는 구조감사용이고, 일반 읽기의 첫 진입점이 아니다.

## 브랜치 권위

- live 정본 브랜치: `main`
- feature/integration/archive branch는 main에 재결합되기 전까지 비정본 작업·provenance branch다.
- 저장소 상태를 일반적으로 묻는 경우 main을 기준으로 답한다.
- 다른 branch의 파일이 더 새 날짜여도 자동으로 current canon으로 승격하지 않는다.

## 수정 후 검증

구조변경 뒤 로컬 checkout에서:

`python tools/validate_repository_structure.py`

AI/자동화:

`python tools/validate_repository_structure.py --json`

내용만 수정한 경우에는 current artifact read-back만으로 충분하며 전체 전수검사는 하지 않는다.
