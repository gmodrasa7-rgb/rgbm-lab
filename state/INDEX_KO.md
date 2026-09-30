# state 목차 — 한국어 정본

상태: **ACTIVE MACHINE-STATE NAVIGATION**

`state/`는 이론 본문이 아니라 저장소·실험·증거·연구진행을 기계가 읽을 수 있게 기록한 상태·레지스트리 계층이다.

## S0. 저장소 구조 — 먼저 확인

- `REPOSITORY_OPERATING_MANIFEST_v1.json` — 인간/AI 공통 읽기·수정 운영지도
- `REPOSITORY_NAVIGATION_v0_1.json` — 경량 진입점 포인터

- `ARTIFACT_INVENTORY_v0_4.json` — 현재 closed-world 물리 inventory 계보의 최신본
- `REPOSITORY_CLASSIFICATION_v0_3.json` — 모든 경로의 1차 역할 분류
- `DE_SPAGHETTI_QUEUE_v0_1.json` — 구조정리 큐
- `REPOSITORY_NAVIGATION_v0_1.json` — 탐색 상태
- `PATH_ALIAS_REGISTRY_v0_1.json` — 경로 alias
- `DOCS_REGISTRY_v0_1.json` — 문서 레지스트리

구 `ARTIFACT_INVENTORY_v0_1~v0_3`, `REPOSITORY_CLASSIFICATION_v0_2`는 provenance다.

## S1. 연구 목차·coverage

- `MASTER_RESEARCH_FACET_INDEX_v0_1.json`
- `MASTER_RESEARCH_TOC_v0_1.json`
- `MASTER_TOC_COMPLETION_STATE_v0_3.json`
- `MASTER_TOC_COVERAGE_STATUS_v0_1.json`
- `SEMANTIC_MAPPING_QUEUE_v0_3.json`
- `RESEARCH_AXIS_COVERAGE_MATRIX_v0_1.json`
- `RESEARCH_PROGRAM_CENSUS_v0_1.json`

같은 family의 낮은 버전은 과거 snapshot으로 읽는다.

## S2. 이론·개념·경계 레지스트리

- `THEORY_VERSION_REGISTRY_v0_1.json`
- `FOUNDATIONAL_LOGIC_GAP_REGISTRY_v0_2.json`
- `LATENT_CONCEPT_CANDIDATE_REGISTRY_v0_1.json`
- `UNKNOWN_PARADOX_CLAIMS_v0_1.json`
- `TERM_REGISTRY_UFER_UCP_v0_1.json`
- `CORE_PROBLEM_GUARD_OPEN_WORLD_INTELLIGENCE_v0_1.json`
- `OPEN_WORLD_REASONING_ADEQUACY_VECTOR_v0_1.json`

## S3. 실험·증거·복제

- `EXPERIMENT_REGISTRY_v0_1.json`
- `EVIDENCE_EDGE_SEMANTIC_GATE_v0_1.json`
- `PART2_EVIDENCE_LIFECYCLE_CENSUS_v0_1.json`
- `PART2_EXPERIMENT_EVIDENCE_STATE_v0_1.json`
- `PART2_EXPERIMENT_RELATION_OVERLAY_v0_1.json`
- `PART2_REVIEW_REFERENCE_EDGECASE_RELATION_OVERLAY_v0_1.json`
- `PART2_S06_EVIDENCE_PROVENANCE_LINEAGE_AUDIT_v0_1.json`
- `PART2_S07_EXTERNAL_VALIDATION_PROTOCOL_v0_1.json`
- `PART2_S08_REPLICATION_PACKET_INTERFACE_v0_1.json`
- `PART2_S08_REPLICATION_PACKET_SCHEMA_v0_1.json`
- `EXTERNAL_REPLICATION_PACKET_SCHEMA_v0_1.json`
- `replication_packets/INDEX_KO.md`

## S4. 관계그래프

- `RESEARCH_RELATION_GRAPH_v0_3.json` — 현재 최신 graph 계보
- v0.1/v0.2 — 역사 snapshot
- `GRAPH_ISOLATION_AUDIT_v0_1.json`

## S5. ICM·자원·사례

- `ICM_METRIC_SCHEMA_v0_1.json`
- `ELC_CASE_REGISTRY_v0_2.json`
- `ELC_MEASUREMENT_VECTOR_v0_1.json`
- `HISTORICAL_CASE_DATABASE_v0_1.json`
- `LOCAL_FITNESS_SELECTION_TRAP_v0_1.json`

## S6. 운영·연속성

- `GITHUB_STORAGE_ONLY_STATE_v0_1.json`
- `PURPOSE_ALIGNMENT_STATE_v0_1.json`
- `FOUNDER_LOW_BANDWIDTH_CONTINUITY_MODE_v0_1.json`
- `FOUNDER_RESEARCH_NODE_PROFILE_v0_1.json`
- `PRIVATE_RESEARCH_REGISTRY_v0_1.json`
- `BRANCH_RESERVOIR_v0_1.json`

## 규칙

상태파일은 생성 시점의 기계 상태다. 최신 번호라고 해서 이론적 타당성이 더 높다는 뜻은 아니며, 같은 family에서는 최신 상태를 먼저 보고 과거본은 provenance로 사용한다.
