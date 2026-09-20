# 저장소 아키텍처 — 한글 원본1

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

## 집행

두 CI layer가 있다.
- `domain-boundary-ci` — 모든 main push/PR에 대한 빠른 scope/credential guard.
- `research-ci` — 전체 연구, 반증, provenance, reproducibility regression suite.

레거시 비연구 브랜치는 provenance 전용이다. `docs/LEGACY_BRANCH_POLICY_2026-09-18.md` 참조.
