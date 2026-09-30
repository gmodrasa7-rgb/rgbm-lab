# 저장소 아키텍처 — 한글 원본1

## 보편 읽기·수정 구조

저장소 내부 작업의 공통 진입점은 다음 네 층으로 고정한다.

1. `START_HERE_KO.md` — 인간·AI 공통 시작점
2. `docs/index/MASTER_REPOSITORY_TOC_v1_KO.md` — 의미 구조
3. `docs/index/WHERE_TO_EDIT_KO.md` — 변경 라우팅과 후처리
4. `state/REPOSITORY_OPERATING_MANIFEST_v1.json` — 기계판독 운영지도

각 도메인 폴더는 가능한 한 `INDEX_KO.md`를 local entrypoint로 가진다. 실제 본문을 찾을 때 전체 저장소를 순회하지 않고:

`START_HERE → 해당 local INDEX → current artifact`

순서로 좁혀간다.

구조 변경이 있을 때만 classification과 전체 경로/역할 색인을 재생성한다. 단순 본문 수정은 해당 정본의 read-back으로 끝낸다.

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
