# state 목차 — 한국어 정본

상태: **ACTIVE LOCAL NAVIGATION INDEX**

역할: 기계판독 상태·레지스트리.

이 문서는 해당 폴더의 **현재 탐색 진입점**이다. 파일 존재만으로 정본·실행성·증거등급을 뜻하지 않는다.

## 핵심 live authority

| 질문 | 파일 |
|---|---|
| 인간·AI 공통 운영지도 | `REPOSITORY_OPERATING_MANIFEST_v1.json` |
| 현재 path 역할·완전성 | `REPOSITORY_CLASSIFICATION_v0_3.json` |
| current theory family | `THEORY_VERSION_REGISTRY_v0_1.json` |
| experiment identity/status | `EXPERIMENT_REGISTRY_v0_1.json` |
| legacy path 이동·호환 | `PATH_ALIAS_REGISTRY_v0_1.json` |
| docs 분류 | `DOCS_REGISTRY_v0_1.json` |

현재 live branch 권위는 `main`이다. 과거 snapshot이나 다른 branch를 현재 상태보다 우선하지 않는다.

## 최종목적 실행 정본

- `MASTER_FINAL_PURPOSE_EXECUTION_CANON_2026-10-09_KO.md` — 최종목적을 외부검증·자기감사·지속가능성·로컬 독립성으로 연결한 비공개 실행정본.
- `MASTER_FINAL_PURPOSE_EXECUTION_STATE_2026-10-09.json` — P0–P5 우선순위, hard limits, stop rules, 다음 판별행동을 보존하는 기계판독 상태.

## 하위 폴더

- `state/replication_packets/`

## MACHINE_STATE_OR_REGISTRY

- `ARTIFACT_INVENTORY_v0_1.json`
- `ARTIFACT_INVENTORY_v0_2.json`
- `ARTIFACT_INVENTORY_v0_3.json`
- `ARTIFACT_INVENTORY_v0_4.json`
- `BILINGUAL_CANONICAL_STATE_v0_1.json`
- `BOTTOM_UP_OMISSION_QUEUE_v0_1.json`
- `BRANCH_RESERVOIR_v0_1.json`
- `CORE_PROBLEM_GUARD_OPEN_WORLD_INTELLIGENCE_v0_1.json`
- `DE_SPAGHETTI_QUEUE_v0_1.json`
- `DOCS_REGISTRY_v0_1.json`
- `ELC_CASE_REGISTRY_v0_1.json`
- `ELC_CASE_REGISTRY_v0_2.json`
- `ELC_MEASUREMENT_VECTOR_v0_1.json`
- `EVIDENCE_EDGE_SEMANTIC_GATE_v0_1.json`
- `EXPERIMENT_REGISTRY_v0_1.json`
- `EXTERNAL_REPLICATION_PACKET_SCHEMA_v0_1.json`
- `FOUNDATIONAL_LOGIC_GAP_REGISTRY_v0_1.json`
- `FOUNDATIONAL_LOGIC_GAP_REGISTRY_v0_2.json`
- `FOUNDER_LOW_BANDWIDTH_CONTINUITY_MODE_v0_1.json`
- `FOUNDER_RESEARCH_NODE_PROFILE_v0_1.json`
- `GITHUB_STORAGE_ONLY_STATE_v0_1.json`
- `GRAPH_ISOLATION_AUDIT_v0_1.json`
- `HISTORICAL_CASE_DATABASE_v0_1.json`
- `ICM_METRIC_SCHEMA_v0_1.json`
- `LATENT_CONCEPT_CANDIDATE_REGISTRY_v0_1.json`
- `LOCAL_FITNESS_SELECTION_TRAP_v0_1.json`
- `MASTER_RESEARCH_FACET_INDEX_v0_1.json`
- `MASTER_RESEARCH_TOC_v0_1.json`
- `MASTER_TOC_COMPLETION_STATE_v0_1.json`
- `MASTER_TOC_COMPLETION_STATE_v0_2.json`
- `MASTER_TOC_COMPLETION_STATE_v0_3.json`
- `MASTER_TOC_COVERAGE_STATUS_v0_1.json`
- `OPEN_WORLD_REASONING_ADEQUACY_VECTOR_v0_1.json`
- `PART2_EVIDENCE_LIFECYCLE_CENSUS_v0_1.json`
- `PART2_EXPERIMENT_EVIDENCE_STATE_v0_1.json`
- `PART2_EXPERIMENT_RELATION_OVERLAY_v0_1.json`
- `PART2_REVIEW_REFERENCE_EDGECASE_RELATION_OVERLAY_v0_1.json`
- `PART2_S05_GRAPH_CONSUMER_SCAN_v0_1.json`
- `PART2_S06_EVIDENCE_PROVENANCE_LINEAGE_AUDIT_v0_1.json`
- `PART2_S07_EXTERNAL_VALIDATION_PROTOCOL_v0_1.json`
- `PART2_S08_E007_EXTERNAL_REPRODUCTION_PACKET_v0_1.json`
- `PART2_S08_REPLICATION_PACKET_INTERFACE_v0_1.json`
- `PART2_S08_REPLICATION_PACKET_SCHEMA_v0_1.json`
- `PATH_ALIAS_REGISTRY_v0_1.json`
- `PRIVATE_RESEARCH_REGISTRY_v0_1.json`
- `PURPOSE_ALIGNMENT_STATE_v0_1.json`
- `RAW_DISCOVERY_ENTRY_SCHEMA_v0_1.json`
- `RAW_DISCOVERY_RESERVOIR_v0_1.json`
- `REASSESSMENT_QUEUE_v0_1.json` — ROS 재평가 후보를 찾는 pointer registry; 상세근거 정본은 원 artifact
- `REPOSITORY_CLASSIFICATION_v0_3.json`
- `REPOSITORY_NAVIGATION_v0_1.json`
- `RESEARCH_AXIS_COVERAGE_MATRIX_v0_1.json`
- `RESEARCH_PROGRAM_CENSUS_v0_1.json`
- `RESEARCH_RECOVERY_MANIFEST_2026-09-20_EN.md`
- `RESEARCH_RECOVERY_MANIFEST_2026-09-20_KO.md`
- `RESEARCH_RELATION_GRAPH_v0_1.json`
- `RESEARCH_RELATION_GRAPH_v0_2.json`
- `RESEARCH_RELATION_GRAPH_v0_3.json`
- `ROOT_META_NAVIGATION_CENSUS_v0_1.json`
- `SEMANTIC_MAPPING_QUEUE_v0_1.json`
- `SEMANTIC_MAPPING_QUEUE_v0_2.json`
- `SEMANTIC_MAPPING_QUEUE_v0_3.json`
- `TERM_REGISTRY_UFER_UCP_v0_1.json`
- `THEORY_PATH_LIFECYCLE_CENSUS_v0_1.json`
- `THEORY_VERSION_REGISTRY_v0_1.json`
- `UNKNOWN_PARADOX_CLAIMS_v0_1.json`

## ROLE_CLASSIFICATION_REGISTRY

- `REPOSITORY_CLASSIFICATION_v0_2.json`

## 수정 규칙

- current 여부는 이 INDEX, 관련 registry, 파일 상태표기를 함께 확인한다.
- 새 파일을 추가하면 이 INDEX와 구조 레지스트리를 필요한 범위에서 갱신한다.
- archive/history/recovery는 현재 본문과 구분한다.

## 스냅샷과 현재 상태 구분

- `ARTIFACT_INVENTORY_v0_4.json`은 source commit `4e0de309bb052dbb7a078191f7fd10642383b829`에 대한 closed-world 스냅샷이다. 현재 브랜치의 live path authority가 아니다.
- 현재 경로 완전성은 `REPOSITORY_CLASSIFICATION_v0_3.json`과 실제 recursive tree의 path-set 일치로 판정한다.
- ordinary content 수정은 전수 재스캔을 요구하지 않는다. 구조변경 때만 관련 index/classification을 증분 동기화한다.



## 기여측정 선행연구 map

- `CONTRIBUTION_MEASUREMENT_PRIOR_ART_MAP_v0_1.json` — node/edge별 prior-art coverage, broad novelty rejection, residual HOLD 후보, 재평가 trigger를 기계판독으로 기록.
