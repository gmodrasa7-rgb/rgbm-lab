# Governance Index — 한글 원본1
### 2026-09-21

상태: **ACTIVE NAVIGATION INDEX**

`governance/`는 한 종류의 문서함이 아니다. 현재 연구를 실제로 제어하는 규칙, 연구대상인 거버넌스 가설, machine ledger, 과거 검토기록을 분리해 읽는다.

**현행 신규 정본·기여 계보 보충:** [English Original 1 / 한국어 원본2 — 원출처·저작권·기여자 지속가능성과 비공개 경계](CONTRIBUTOR_CONTINUITY_PRIVATE_BRIDGE_v0_1_EN_KO.md). 이 포인터는 과거 정본의 문구를 소급 변경하지 않는다.

## G0 — 현재 연구운영 제어

우선 확인:
- `REASSESSMENT_OBLIGATED_SHELVING_v0_1_KO.md` — ROS 상태 정의·선행출처 귀속·재평가·동등성 규칙
- `CANONICAL_LANGUAGE_POLICY_v0_2_KO.md`
- `BRANCH_LIFECYCLE_PROTOCOL_v0_1_2026-09-20_KO.md`
- `GITHUB_STORAGE_ONLY_OPERATION_v0_1_2026-09-20_KO.md`
- `GITHUB_BATCH_WRITE_PROTOCOL_v0_1_KO.md`
- `ENTITY_ANONYMIZATION_MECHANISM_FIDELITY_GATE_v0_2_KO.md`
- `REASONING_REGRESSION_GATE_v0_2_2026-09-20_KO.md`
- `LIVE_REASONING_GATE_PROTOCOL_v0_1_2026-09-18_KO.md`
- `CORE_PRIORITY_LOCK_KO.md`
- `CLAIMS_LANGUAGE_GATE_2026-09-20_KO.md`
- `PUBLIC_OPEN_SOURCE_RELEASE_GATE_v0_2_KO.md`
- `CORRECTION_RETRACTION_CONTRIBUTION_POLICY_v0_1_KO.md`
- `BIAS_CONTROL_PROTOCOL_2026-09-18_KO.md`
- `CONVERSATION_CONTEXT_RECOVERY_PROTOCOL_v0_4_2026-09-21_KO.md`
- `IRREVERSIBLE_OUTPUT_REPAIR_AND_NODE_PROTECTION_v0_1_KO.md` — 고위험 출력의 비가역성·정정≠복구·독립 노드 보호를 다루는 현재 운영규칙

G0는 연구결론을 증명하지 않는다. 연구가 결론을 조작·과장·분실하지 않게 하는 운영규칙이다.

## G0-A — AUREN 통합 연속성·교차 저장소 정체성 (DRAFT)

- [AUREN Universal Research Continuity Protocol v0.2](AUREN_UNIVERSAL_RESEARCH_CONTINUITY_PROTOCOL_v0_2_KO.md) — 최신 초안. 기존 정본을 대체하지 않는 비파괴 적용 후보
- [AUREN Universal Research Continuity Protocol v0.1](AUREN_UNIVERSAL_RESEARCH_CONTINUITY_PROTOCOL_v0_1_KO.md) — v0.2의 변경 전 계보 보존
- [AUREN Repository Identity Crosswalk v0.1](AUREN_REPOSITORY_IDENTITY_CROSSWALK_v0_1_KO.md) — 저장소·자료·주장 ID를 합치지 않고 연결하는 읽기 전용 감사 초안
- [기계판독 교차 저장소 정체성 레지스트리](AUREN_REPOSITORY_IDENTITY_CROSSWALK_v0_1.json) — 위 초안의 기계판독 대응본

**권위 경계:** 네 파일 모두 Draft다. 이 색인 등재는 정본 승격·자동 동기화·타 저장소 권한 부여를 의미하지 않는다.

## G1 — 거버넌스 연구·헌법 후보

- `FOUNDER_NULL_OPEN_CONTINUITY_PROTOCOL_v0_2_KO.md` — current founder-null·독립복구·snapshot/hash·저장권력 역할반전 프로토콜
- `FOUNDER_NULL_OPEN_CONTINUITY_PROTOCOL_v0_1_KO.md` — historical predecessor

대표:
- `COEXISTENCE_CONSTITUTION_v0_4_KO.md`
- `REALITY_INFLUENCE_BENCHMARK_v0_2_KO.md`
- `INTERSECTION_FOUNDER_DEPENDENCE_NULL_TEST_v0.1_2026-09-15_KO.md`
- `CO_CONTRIBUTION_PROVENANCE_AND_CONTINUITY_CHARTER_v0_3_KO.md` — 선행연구 우선·잔차 귀속·기여측정 재평가·측정권력 anti-extraction gate를 포함한 current charter
- `CO_CONTRIBUTION_PROVENANCE_AND_CONTINUITY_CHARTER_v0_2_KO.md` — historical predecessor
- `FUNDING_SCIENCE_INDEPENDENCE_FIREWALL_v0_1_KO.md`
- `EMERGENCY_ICM_CONTINUITY_INSURANCE_AND_RAPID_SETTLEMENT_v0_1_KO.md` — 위기 개체의 ICM 붕괴 전에 다영역 보험기금과 주변개체 선지원→사후정산으로 latency failure를 줄이는 거버넌스 후보. 구조채권의 지배권 전환 금지

이 계층은 연구대상/후보이므로 G0 운영규칙과 동일한 권위로 취급하지 않는다.

## G2 — 상태·ledger·checkpoint

JSON 중심:
- `COMPLETION_GATE_STATUS_*.json`
- `CONTINUITY_CHECKPOINT_*.json`
- `EVALUATION_LEDGER_*.json`
- `MEMORY_PLATFORM_MANIFEST_2026-09-15.json`
- `RESEARCH_IMPACT_LEDGER_2026-09-18.json`
- `RRG_BASELINE_v0_1_2026-09-18.json`
- `RRG_CANONICAL_KERNEL_v0_1_2026-09-18.json`

이 파일들은 현재/과거 상태 기록이지 자연어 이론 정본이 아니다. 날짜와 생성 시점을 확인한다.

## G3 — Reasoning Regression Review 기록

- `rrg_reviews/`

개별 JSON은 특정 문서·시점의 검토기록이다. 최신 문서 전체를 자동 승인하지 않는다.

## G4 — 역사·대체 버전

최신 버전에 대체된 파일은 provenance로 보존하되 새 판단의 첫 진입점으로 쓰지 않는다.

## 연결

- 전체 연구지도: `../RESEARCH_MAP_KO.md`
- 이론 색인: `../theory/INDEX_KO.md`
- 기계 분류: `../state/REPOSITORY_NAVIGATION_v0_1.json`

## 완전성 경계

이 INDEX는 **현재 정본·중요 흐름을 위한 큐레이션 색인**이며 디렉터리의 모든 파일을 나열하는 전수 목록이 아니다.

- 전체 물리경로 전수 목록: `docs/index/FULL_PATH_INDEX_v0_1_KO.md`
- 전체 역할별 전수 색인: `docs/index/REPOSITORY_ROLE_INDEX_v0_3_KO.md`
- 기계판독 역할 레지스트리: `state/REPOSITORY_CLASSIFICATION_v0_3.json`

따라서 이 INDEX에 파일명이 없다는 사실만으로 누락·삭제·비존재로 판정하지 않는다.
