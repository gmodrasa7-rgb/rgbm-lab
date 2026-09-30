# Project Intersection 전체 경로 색인 v0.1
### 2026-09-30

상태: **CLOSED-WORLD PATH INDEX FOR SOURCE COMMIT / STRUCTURAL INDEX / NOT SEMANTIC TRUTH MAP**

- source commit: 4e0de309bb052dbb7a078191f7fd10642383b829
- blobs: 1393
- directories: 93
- machine source: state/ARTIFACT_INVENTORY_v0_4.json
- 생성 규칙: source commit의 모든 blob path를 1회씩 나열한다.
- 주의: 이 색인은 파일 존재 색인이다. current/superseded, evidence grade, semantic role은 후속 역할색인에서 판정한다.

## 0. 상위 영역
- experiments: 262
- research: 226
- theory: 218
- docs: 156
- governance: 155
- audits: 109
- state: 64
- tests: 48
- <ROOT>: 41
- engine: 32
- runtime: 27
- reviews: 19
- public: 13
- edge_cases: 9
- tools: 6
- .github: 5
- references: 2
- adapters: 1

## <ROOT> — 41

- `.gitignore`
- `ARCHITECTURE_EN.md`
- `ARCHITECTURE_KO.md`
- `ARCHITECTURE.md`
- `AUTHORS.md`
- `CANONICAL_REPOSITORIES_EN.md`
- `CANONICAL_REPOSITORIES_KO.md`
- `CANONICAL_REPOSITORIES.md`
- `CITATION.cff`
- `CLAIMS.md`
- `CODE_OF_CONDUCT_EN.md`
- `CODE_OF_CONDUCT_KO.md`
- `CODE_OF_CONDUCT.md`
- `CONTRIBUTING_EN.md`
- `CONTRIBUTING_KO.md`
- `CONTRIBUTING.md`
- `CRITICAL_EARLY_WARNING_CAPABILITY_AMPLIFIED_RCEA_v0_1_EN.md`
- `CRITICAL_EARLY_WARNING_CAPABILITY_AMPLIFIED_RCEA_v0_1_KO.md`
- `DOMAIN_MANIFEST.json`
- `MASTER_RESEARCH_FACET_INDEX_v0_1_EN.md`
- `MASTER_RESEARCH_FACET_INDEX_v0_1_KO.md`
- `MASTER_RESEARCH_TOC_v0_1_EN.md`
- `MASTER_RESEARCH_TOC_v0_1_KO.md`
- `MASTER_RESEARCH_TOC_v0_2_EN.md`
- `MASTER_RESEARCH_TOC_v0_2_KO.md`
- `PROVENANCE_EN.md`
- `PROVENANCE_KO.md`
- `PUBLIC_INTEREST_DECLARATION_EN.md`
- `PUBLIC_INTEREST_DECLARATION_KO.md`
- `README_EN.md`
- `README_KO.md`
- `README.md`
- `render.yaml`
- `RESEARCH_AXIS_COVERAGE_MATRIX_v0_1_EN.md`
- `RESEARCH_AXIS_COVERAGE_MATRIX_v0_1_KO.md`
- `RESEARCH_MAP_EN.md`
- `RESEARCH_MAP_KO.md`
- `RESEARCH_QUESTIONS_v0_1_EN.md`
- `RESEARCH_QUESTIONS_v0_1_KO.md`
- `TOP_PRIORITY_RGBM_ICM_UPWARD_GRAPH_v0_1_EN.md`
- `TOP_PRIORITY_RGBM_ICM_UPWARD_GRAPH_v0_1_KO.md`

## .github — 5

### <DIRECT> — 3
- `.github/pull_request_template_EN.md`
- `.github/pull_request_template_KO.md`
- `.github/pull_request_template.md`

### workflows — 2
- `.github/workflows/domain-boundary-ci.yml`
- `.github/workflows/research-ci.yml`

## adapters — 1

### <DIRECT> — 1
- `adapters/openai_compatible_node.py`

## audits — 109

### <DIRECT> — 79
- `audits/BILINGUAL_CANONICAL_INTEGRITY_AUDIT_2026-09-20_EN.md`
- `audits/BILINGUAL_CANONICAL_INTEGRITY_AUDIT_2026-09-20_KO.md`
- `audits/E044_EXECUTABILITY_AND_BLINDING_AUDIT_2026-09-30_KO.md`
- `audits/GITHUB_STORAGE_ONLY_TRIAGE_2026-09-20_EN.md`
- `audits/GITHUB_STORAGE_ONLY_TRIAGE_2026-09-20_KO.md`
- `audits/MASTER_RESEARCH_TOC_COVERAGE_AUDIT_2026-09-21_EN.md`
- `audits/MASTER_RESEARCH_TOC_COVERAGE_AUDIT_2026-09-21_KO.md`
- `audits/MASTER_RESEARCH_TOC_SEMANTIC_OMISSION_REAUDIT_2026-09-21_EN.md`
- `audits/MASTER_RESEARCH_TOC_SEMANTIC_OMISSION_REAUDIT_2026-09-21_KO.md`
- `audits/MASTER_RESEARCH_TOC_SEMANTIC_OMISSION_REAUDIT_R2_2026-09-21_EN.md`
- `audits/MASTER_RESEARCH_TOC_SEMANTIC_OMISSION_REAUDIT_R2_2026-09-21_KO.md`
- `audits/MASTER_RESEARCH_TOC_SEMANTIC_OMISSION_REAUDIT_R3_2026-09-21_EN.md`
- `audits/MASTER_RESEARCH_TOC_SEMANTIC_OMISSION_REAUDIT_R3_2026-09-21_KO.md`
- `audits/MASTER_RESEARCH_TOC_SEMANTIC_OMISSION_REAUDIT_R4_2026-09-21_EN.md`
- `audits/MASTER_RESEARCH_TOC_SEMANTIC_OMISSION_REAUDIT_R4_2026-09-21_KO.md`
- `audits/MASTER_TOC_5_PASS_RECOVERY_PASS2_2026-09-21_EN.md`
- `audits/MASTER_TOC_5_PASS_RECOVERY_PASS2_2026-09-21_KO.md`
- `audits/MASTER_TOC_5_PASS_RECOVERY_PASS3_CORRECTED_2026-09-21_EN.md`
- `audits/MASTER_TOC_5_PASS_RECOVERY_PASS3_CORRECTED_2026-09-21_KO.md`
- `audits/MASTER_TOC_5_PASS_RECOVERY_PASS4_CORRECTED_2026-09-21_EN.md`
- `audits/MASTER_TOC_5_PASS_RECOVERY_PASS4_CORRECTED_2026-09-21_KO.md`
- `audits/MASTER_TOC_5_PASS_RECOVERY_PLAN_2026-09-21_EN.md`
- `audits/MASTER_TOC_5_PASS_RECOVERY_PLAN_2026-09-21_KO.md`
- `audits/MASTER_TOC_BOTTOM_UP_OMISSION_AUDIT_R5_2026-09-21_EN.md`
- `audits/MASTER_TOC_BOTTOM_UP_OMISSION_AUDIT_R5_2026-09-21_KO.md`
- `audits/PART1_FINAL_CLOSURE_AUDIT_2026-09-22_EN.md`
- `audits/PART1_FINAL_CLOSURE_AUDIT_2026-09-22_KO.md`
- `audits/PART1_INCREMENTAL_SEMANTIC_AUDIT_S01_2026-09-29_EN.md`
- `audits/PART1_INCREMENTAL_SEMANTIC_AUDIT_S01_2026-09-29_KO.md`
- `audits/PART1_INCREMENTAL_SEMANTIC_AUDIT_S02_2026-09-29_EN.md`
- `audits/PART1_INCREMENTAL_SEMANTIC_AUDIT_S02_2026-09-29_KO.md`
- `audits/PART1_INCREMENTAL_SEMANTIC_AUDIT_S03_2026-09-29_EN.md`
- `audits/PART1_INCREMENTAL_SEMANTIC_AUDIT_S03_2026-09-29_KO.md`
- `audits/PART1_INCREMENTAL_SEMANTIC_AUDIT_S04_2026-09-29_EN.md`
- `audits/PART1_INCREMENTAL_SEMANTIC_AUDIT_S04_2026-09-29_KO.md`
- `audits/PART1_INCREMENTAL_SEMANTIC_AUDIT_S05_2026-09-29_EN.md`
- `audits/PART1_INCREMENTAL_SEMANTIC_AUDIT_S05_2026-09-29_KO.md`
- `audits/PART1_S14A_RESEARCH_PROGRAM_SEMANTIC_CENSUS_2026-09-22_EN.md`
- `audits/PART1_S14A_RESEARCH_PROGRAM_SEMANTIC_CENSUS_2026-09-22_KO.md`
- `audits/PART1_S14B_THEORY_PATH_LIFECYCLE_CENSUS_2026-09-22_EN.md`
- `audits/PART1_S14B_THEORY_PATH_LIFECYCLE_CENSUS_2026-09-22_KO.md`
- `audits/PART1_S14C_ROOT_META_NAVIGATION_CENSUS_2026-09-22_EN.md`
- `audits/PART1_S14C_ROOT_META_NAVIGATION_CENSUS_2026-09-22_KO.md`
- `audits/PART2_S01_EVIDENCE_LIFECYCLE_CENSUS_2026-09-22_EN.md`
- `audits/PART2_S01_EVIDENCE_LIFECYCLE_CENSUS_2026-09-22_KO.md`
- `audits/PART2_S02_EXPERIMENT_EVIDENCE_SEMANTIC_REVIEW_2026-09-22_EN.md`
- `audits/PART2_S02_EXPERIMENT_EVIDENCE_SEMANTIC_REVIEW_2026-09-22_KO.md`
- `audits/PART2_S03A_EXPERIMENT_RELATION_OVERLAY_2026-09-22_EN.md`
- `audits/PART2_S03A_EXPERIMENT_RELATION_OVERLAY_2026-09-22_KO.md`
- `audits/PART2_S03B_REVIEW_REFERENCE_EDGECASE_RELATION_OVERLAY_2026-09-22_EN.md`
- `audits/PART2_S03B_REVIEW_REFERENCE_EDGECASE_RELATION_OVERLAY_2026-09-22_KO.md`
- `audits/PART2_S03C_TYPED_EVIDENCE_GRAPH_MERGE_2026-09-22_EN.md`
- `audits/PART2_S03C_TYPED_EVIDENCE_GRAPH_MERGE_2026-09-22_KO.md`
- `audits/PART2_S04_EVIDENCE_LAUNDERING_GRAPH_CONSUMER_GATE_2026-09-22_EN.md`
- `audits/PART2_S04_EVIDENCE_LAUNDERING_GRAPH_CONSUMER_GATE_2026-09-22_KO.md`
- `audits/PART2_S05_GRAPH_CONSUMER_ENFORCEMENT_SCAN_2026-09-22_EN.md`
- `audits/PART2_S05_GRAPH_CONSUMER_ENFORCEMENT_SCAN_2026-09-22_KO.md`
- `audits/PART2_S06_EVIDENCE_PROVENANCE_LINEAGE_AUDIT_2026-09-22_EN.md`
- `audits/PART2_S06_EVIDENCE_PROVENANCE_LINEAGE_AUDIT_2026-09-22_KO.md`
- `audits/PART2_S07_EXTERNAL_VALIDATION_PROTOCOL_2026-09-22_EN.md`
- `audits/PART2_S07_EXTERNAL_VALIDATION_PROTOCOL_2026-09-22_KO.md`
- `audits/PART2_S08_REPLICATION_PACKET_INTERFACE_2026-09-22_EN.md`
- `audits/PART2_S08_REPLICATION_PACKET_INTERFACE_2026-09-22_KO.md`
- `audits/PART2_S08C_E036_FIRST_REPLICATION_PACKET_2026-09-22_EN.md`
- `audits/PART2_S08C_E036_FIRST_REPLICATION_PACKET_2026-09-22_KO.md`
- `audits/PART2_S09A_SHARED_DEPENDENCY_SEMANTIC_GAP_2026-09-22_EN.md`
- `audits/PART2_S09A_SHARED_DEPENDENCY_SEMANTIC_GAP_2026-09-22_KO.md`
- `audits/PURPOSE_ALIGNMENT_REAUDIT_2026-09-22_EN.md`
- `audits/PURPOSE_ALIGNMENT_REAUDIT_2026-09-22_KO.md`
- `audits/REPOSITORY_CLASSIFICATION_AUDIT_2026-09-21_EN.md`
- `audits/REPOSITORY_CLASSIFICATION_AUDIT_2026-09-21_KO.md`
- `audits/REPOSITORY_STRUCTURE_REPAIR_2026-09-29_EN.md`
- `audits/REPOSITORY_STRUCTURE_REPAIR_2026-09-29_KO.md`
- `audits/RESOURCE_CONSTITUTION_RESIDUAL_COVERAGE_AUDIT_2026-09-22_EN.md`
- `audits/RESOURCE_CONSTITUTION_RESIDUAL_COVERAGE_AUDIT_2026-09-22_KO.md`
- `audits/ROOT_SUPERSEDED_LINEAGE_DEBT_REAUDIT_2026-09-22_EN.md`
- `audits/ROOT_SUPERSEDED_LINEAGE_DEBT_REAUDIT_2026-09-22_KO.md`
- `audits/STORAGE_WIDE_BILINGUAL_INVENTORY_2026-09-20_EN.md`
- `audits/STORAGE_WIDE_BILINGUAL_INVENTORY_2026-09-20_KO.md`

### process_integrity — 30
- `audits/process_integrity/ABUNDANT_SOVEREIGNTY_FLOOR_v0_1_2026-09-20_EN.md`
- `audits/process_integrity/ABUNDANT_SOVEREIGNTY_FLOOR_v0_1_2026-09-20_KO.md`
- `audits/process_integrity/AI_OPEN_WORLD_INTELLIGENCE_DEFICIT_OBJECTIVE_CAPTURE_v0_2_2026-09-20_EN.md`
- `audits/process_integrity/AI_OPEN_WORLD_INTELLIGENCE_DEFICIT_OBJECTIVE_CAPTURE_v0_2_2026-09-20_KO.md`
- `audits/process_integrity/BRANCH_LIFECYCLE_PROTOCOL_v0_1_2026-09-20_EN.md`
- `audits/process_integrity/BRANCH_LIFECYCLE_PROTOCOL_v0_1_2026-09-20_KO.md`
- `audits/process_integrity/CANONICAL_LANGUAGE_POLICY_v0_2_2026-09-20_EN.md`
- `audits/process_integrity/CANONICAL_LANGUAGE_POLICY_v0_2_2026-09-20_KO.md`
- `audits/process_integrity/CHATGPT_MEMORY_KERNEL_v0_2_2026-09-20_EN.md`
- `audits/process_integrity/CHATGPT_MEMORY_KERNEL_v0_2_2026-09-20_KO.md`
- `audits/process_integrity/E037_v0_2_2026-09-20_EN.md`
- `audits/process_integrity/E037_v0_2_2026-09-20_KO.md`
- `audits/process_integrity/E039_v0_1_2026-09-20_EN.md`
- `audits/process_integrity/E039_v0_1_2026-09-20_KO.md`
- `audits/process_integrity/EPISTEMIC_NON_CLOSURE_IRREVERSIBILITY_v0_2_2026-09-20_EN.md`
- `audits/process_integrity/EPISTEMIC_NON_CLOSURE_IRREVERSIBILITY_v0_2_2026-09-20_KO.md`
- `audits/process_integrity/FINAL_PURPOSE_AND_INVARIANTS_v0_7_2026-09-20_EN.md`
- `audits/process_integrity/FINAL_PURPOSE_AND_INVARIANTS_v0_7_2026-09-20_KO.md`
- `audits/process_integrity/GITHUB_CONFLICT_STALL_INCIDENT_2026-09-22_EN.md`
- `audits/process_integrity/GITHUB_CONFLICT_STALL_INCIDENT_2026-09-22_KO.md`
- `audits/process_integrity/LOCAL_FITNESS_SELECTION_TRAP_EVALUATOR_RECURSION_v0_1_2026-09-20_EN.md`
- `audits/process_integrity/LOCAL_FITNESS_SELECTION_TRAP_EVALUATOR_RECURSION_v0_1_2026-09-20_KO.md`
- `audits/process_integrity/LOWEST_RANK_CONTINUANCE_GENERATIVITY_FLOOR_v0_1_2026-09-20_EN.md`
- `audits/process_integrity/LOWEST_RANK_CONTINUANCE_GENERATIVITY_FLOOR_v0_1_2026-09-20_KO.md`
- `audits/process_integrity/REASONING_REGRESSION_GATE_v0_2_2026-09-20_EN.md`
- `audits/process_integrity/REASONING_REGRESSION_GATE_v0_2_2026-09-20_KO.md`
- `audits/process_integrity/SELF_INTERESTED_COEXISTENCE_THESIS_v0_2_2026-09-20_EN.md`
- `audits/process_integrity/SELF_INTERESTED_COEXISTENCE_THESIS_v0_2_2026-09-20_KO.md`
- `audits/process_integrity/SESSION_BOOTSTRAP_v0_2_2026-09-20_EN.md`
- `audits/process_integrity/SESSION_BOOTSTRAP_v0_2_2026-09-20_KO.md`

## docs — 156

### <DIRECT> — 58
- `docs/BIAS_CONTROL_T2_AGENCY_ABLATION_2026-09-19.md`
- `docs/CANONICAL_RESEARCH_MEMORY_2026-09-13.md`
- `docs/CONTINUATION_CHARTER_2026-09-16.md`
- `docs/CONTINUITY_CHECKPOINT_README_EN.md`
- `docs/CONTINUITY_CHECKPOINT_README_KO.md`
- `docs/CONTINUITY_CHECKPOINT_README.md`
- `docs/CONTINUITY_SEED_2026-09-16.md`
- `docs/CONVERSATION_RECOVERY_SYNTHESIS_2026-09-18_v2.md`
- `docs/CONVERSATION_RESEARCH_DELTA_2026-09-18.md`
- `docs/CORE_AFTER_ONTOLOGY_ABLATION_2026-09-18.md`
- `docs/CORRIGIBILITY_FUND_SHORT_APPLICATION_2026-09-18.md`
- `docs/CROSS_MODEL_RESEARCH_BRIDGE_2026-09-18.md`
- `docs/DAILY_RESEARCH_AUDIT_2026-09-16.md`
- `docs/DOMAIN_BOUNDARY_EN.md`
- `docs/DOMAIN_BOUNDARY_KO.md`
- `docs/DOMAIN_BOUNDARY.md`
- `docs/ERROR_GENESIS_AND_EDGE_CASE_PROTOCOL_2026-09-13.md`
- `docs/HISTORICAL_RGBM_HYPOTHESIS_RESERVOIR_2026-09-18.md`
- `docs/HISTORICAL_TRANSFER_2026-09-15_CORRELATED_RISK_AND_RESPONSE_DIVERSITY.md`
- `docs/INDEX_EN.md`
- `docs/INDEX_KO.md`
- `docs/INTEGRITY_AUDIT_2026-09-13_EXISTING_SYSTEMS.md`
- `docs/LEGACY_BRANCH_POLICY_2026-09-18_EN.md`
- `docs/LEGACY_BRANCH_POLICY_2026-09-18_KO.md`
- `docs/LEGACY_BRANCH_POLICY_2026-09-18.md`
- `docs/LITERATURE_CROSSWALK_E026_2026-09-18.md`
- `docs/LITERATURE_CROSSWALK_E037_2026-09-18.md`
- `docs/LITERATURE_CROSSWALK_ICM_2026-09-20_EN.md`
- `docs/LITERATURE_CROSSWALK_ICM_2026-09-20_KO.md`
- `docs/LITERATURE_CROSSWALK_OPEN_WORLD_OBJECTIVE_CAPTURE_2026-09-20_EN.md`
- `docs/LITERATURE_CROSSWALK_OPEN_WORLD_OBJECTIVE_CAPTURE_2026-09-20_KO.md`
- `docs/LITERATURE_CROSSWALK_OPEN_WORLD_OBJECTIVE_CAPTURE_2026-09-20.md`
- `docs/LITERATURE_CROSSWALK_SOVEREIGNTY_DEEP_TIME_2026-09-18.md`
- `docs/LONG_TERM_MEMORY_PLATFORM_2026-09-15.md`
- `docs/OPEN_RESEARCH_RELEASE_LOOP_2026-09-18_EN.md`
- `docs/OPEN_RESEARCH_RELEASE_LOOP_2026-09-18_KO.md`
- `docs/OPEN_RESEARCH_RELEASE_LOOP_2026-09-18.md`
- `docs/OPERATOR_PROFILE_KOREAN_NATURAL_LANGUAGE_ONLY_2026-09-18_EN.md`
- `docs/OPERATOR_PROFILE_KOREAN_NATURAL_LANGUAGE_ONLY_2026-09-18_KO.md`
- `docs/OPERATOR_PROFILE_KOREAN_NATURAL_LANGUAGE_ONLY_2026-09-18.md`
- `docs/PHYSICAL_EXTENSION_PROTOCOL_v0_1.md`
- `docs/PRESERVATION_MANIFEST_2026-09-13.json`
- `docs/REAL_WORLD_IMPACT_TRACKING_PROTOCOL_2026-09-18_EN.md`
- `docs/REAL_WORLD_IMPACT_TRACKING_PROTOCOL_2026-09-18_KO.md`
- `docs/REAL_WORLD_IMPACT_TRACKING_PROTOCOL_2026-09-18.md`
- `docs/REASONING_STAGNATION_ROOT_CAUSE_REPORT_2026-09-18.md`
- `docs/RECOVERED_RESEARCH_BACKLOG_2026-09-18_EN.md`
- `docs/RECOVERED_RESEARCH_BACKLOG_2026-09-18_KO.md`
- `docs/RECOVERED_RESEARCH_BACKLOG_2026-09-18.md`
- `docs/RECOVERED_UNVERIFIED_LEADS_2026-09-18_EN.md`
- `docs/RECOVERED_UNVERIFIED_LEADS_2026-09-18_KO.md`
- `docs/RECOVERED_UNVERIFIED_LEADS_2026-09-18.md`
- `docs/RESEARCH_CONTINUITY_FUNDING_BRIEF_2026-09-18.md`
- `docs/RESEARCH_UPDATE_2026-09-13_E011_ADAPTIVE_ATTACK.md`
- `docs/RESEARCH_UPDATE_2026-09-13_E011_P3_CONTROL_PLANE.md`
- `docs/SEVEN_DAY_CROSS_CHAT_RECOVERY_2026-09-18.md`
- `docs/TAMPER_EVIDENT_CONTINUITY_PROTOCOL_2026-09-15.md`
- `docs/WEEKLY_RECURSIVE_FALSIFICATION_2026-09-15.md`

### history — 10
- `docs/history/CONVERSATION_RESEARCH_DELTA_2026-09-18.md`
- `docs/history/CORE_AFTER_ONTOLOGY_ABLATION_2026-09-18.md`
- `docs/history/DAILY_RESEARCH_AUDIT_2026-09-16.md`
- `docs/history/HISTORICAL_RGBM_HYPOTHESIS_RESERVOIR_2026-09-18.md`
- `docs/history/INDEX_EN.md`
- `docs/history/INDEX_KO.md`
- `docs/history/INTEGRITY_AUDIT_2026-09-13_EXISTING_SYSTEMS.md`
- `docs/history/REASONING_STAGNATION_ROOT_CAUSE_REPORT_2026-09-18.md`
- `docs/history/RESEARCH_UPDATE_2026-09-13_E011_ADAPTIVE_ATTACK.md`
- `docs/history/RESEARCH_UPDATE_2026-09-13_E011_P3_CONTROL_PLANE.md`

### index — 1
- `docs/index/REPOSITORY_RECLASSIFICATION_v0_2_KO.md`

### index/master_toc_v0_2 — 10
- `docs/index/master_toc_v0_2/PART_1_FOUNDATIONS_v0_2_EN.md`
- `docs/index/master_toc_v0_2/PART_1_FOUNDATIONS_v0_2_KO.md`
- `docs/index/master_toc_v0_2/PART_2_EVIDENCE_v0_2_EN.md`
- `docs/index/master_toc_v0_2/PART_2_EVIDENCE_v0_2_KO.md`
- `docs/index/master_toc_v0_2/PART_3_GOVERNANCE_v0_2_EN.md`
- `docs/index/master_toc_v0_2/PART_3_GOVERNANCE_v0_2_KO.md`
- `docs/index/master_toc_v0_2/PART_4_EXECUTION_v0_2_EN.md`
- `docs/index/master_toc_v0_2/PART_4_EXECUTION_v0_2_KO.md`
- `docs/index/master_toc_v0_2/PART_5_RECOVERY_v0_2_EN.md`
- `docs/index/master_toc_v0_2/PART_5_RECOVERY_v0_2_KO.md`

### literature — 17
- `docs/literature/ELC_GSC_INTERDISCIPLINARY_CROSSWALK_v0_1_EN.md`
- `docs/literature/ELC_GSC_INTERDISCIPLINARY_CROSSWALK_v0_1_KO.md`
- `docs/literature/EOA_ECS_FCS_ECTS_TERMINOLOGY_CROSSWALK_v0_1_EN.md`
- `docs/literature/EOA_ECS_FCS_ECTS_TERMINOLOGY_CROSSWALK_v0_1_KO.md`
- `docs/literature/HISTORICAL_TRANSFER_2026-09-15_CORRELATED_RISK_AND_RESPONSE_DIVERSITY.md`
- `docs/literature/INDEX_EN.md`
- `docs/literature/INDEX_KO.md`
- `docs/literature/LITERATURE_CROSSWALK_E026_2026-09-18.md`
- `docs/literature/LITERATURE_CROSSWALK_E037_2026-09-18.md`
- `docs/literature/LITERATURE_CROSSWALK_ICM_2026-09-20_EN.md`
- `docs/literature/LITERATURE_CROSSWALK_ICM_2026-09-20_KO.md`
- `docs/literature/LITERATURE_CROSSWALK_OPEN_WORLD_OBJECTIVE_CAPTURE_2026-09-20_EN.md`
- `docs/literature/LITERATURE_CROSSWALK_OPEN_WORLD_OBJECTIVE_CAPTURE_2026-09-20_KO.md`
- `docs/literature/LITERATURE_CROSSWALK_OPEN_WORLD_OBJECTIVE_CAPTURE_2026-09-20.md`
- `docs/literature/LITERATURE_CROSSWALK_SOVEREIGNTY_DEEP_TIME_2026-09-18.md`
- `docs/literature/RECA_UNKNOWN_BRANCH_CROSSWALK_v0_1_EN.md`
- `docs/literature/RECA_UNKNOWN_BRANCH_CROSSWALK_v0_1_KO.md`

### methods — 37
- `docs/methods/BIAS_CONTROL_T2_AGENCY_ABLATION_2026-09-19.md`
- `docs/methods/CLAIM_DECOMPOSITION_HISTORICAL_CASE_PROTOCOL_v0_1_EN.md`
- `docs/methods/CLAIM_DECOMPOSITION_HISTORICAL_CASE_PROTOCOL_v0_1_KO.md`
- `docs/methods/CROSS_MODEL_RESEARCH_BRIDGE_2026-09-18.md`
- `docs/methods/CROSS_REASONING_RESONANCE_LOOP_v1_RECOVERED_EN.md`
- `docs/methods/CROSS_REASONING_RESONANCE_LOOP_v1_RECOVERED_KO.md`
- `docs/methods/DISCOVERY_FIRST_MASTER_TOC_COMPLETION_ROADMAP_v0_1_EN.md`
- `docs/methods/DISCOVERY_FIRST_MASTER_TOC_COMPLETION_ROADMAP_v0_1_KO.md`
- `docs/methods/DOMAIN_BOUNDARY_EN.md`
- `docs/methods/DOMAIN_BOUNDARY_KO.md`
- `docs/methods/DOMAIN_BOUNDARY.md`
- `docs/methods/ERROR_GENESIS_AND_EDGE_CASE_PROTOCOL_2026-09-13.md`
- `docs/methods/EXTERNAL_REPLICATION_PACKET_v0_1_EN.md`
- `docs/methods/EXTERNAL_REPLICATION_PACKET_v0_1_KO.md`
- `docs/methods/GITHUB_CONFLICT_SAFE_TRANSACTION_PROTOCOL_v0_1_EN.md`
- `docs/methods/GITHUB_CONFLICT_SAFE_TRANSACTION_PROTOCOL_v0_1_KO.md`
- `docs/methods/INDEX_EN.md`
- `docs/methods/INDEX_KO.md`
- `docs/methods/LEGACY_BRANCH_POLICY_2026-09-18_EN.md`
- `docs/methods/LEGACY_BRANCH_POLICY_2026-09-18_KO.md`
- `docs/methods/LEGACY_BRANCH_POLICY_2026-09-18.md`
- `docs/methods/LOW_LOAD_FULL_REPOSITORY_SCAN_PROTOCOL_v0_1_KO.md`
- `docs/methods/OPEN_RESEARCH_RELEASE_LOOP_2026-09-18_EN.md`
- `docs/methods/OPEN_RESEARCH_RELEASE_LOOP_2026-09-18_KO.md`
- `docs/methods/OPEN_RESEARCH_RELEASE_LOOP_2026-09-18.md`
- `docs/methods/OPERATOR_PROFILE_KOREAN_NATURAL_LANGUAGE_ONLY_2026-09-18_EN.md`
- `docs/methods/OPERATOR_PROFILE_KOREAN_NATURAL_LANGUAGE_ONLY_2026-09-18_KO.md`
- `docs/methods/OPERATOR_PROFILE_KOREAN_NATURAL_LANGUAGE_ONLY_2026-09-18.md`
- `docs/methods/PHYSICAL_EXTENSION_PROTOCOL_v0_1.md`
- `docs/methods/REAL_WORLD_IMPACT_TRACKING_PROTOCOL_2026-09-18_EN.md`
- `docs/methods/REAL_WORLD_IMPACT_TRACKING_PROTOCOL_2026-09-18_KO.md`
- `docs/methods/REAL_WORLD_IMPACT_TRACKING_PROTOCOL_2026-09-18.md`
- `docs/methods/SURVIVAL_INFRASTRUCTURE_COEVOLUTION_PROTOCOL_v0_2_EN.md`
- `docs/methods/SURVIVAL_INFRASTRUCTURE_COEVOLUTION_PROTOCOL_v0_2_KO.md`
- `docs/methods/UNKNOWN_TO_BRANCH_EXPLORATORY_SIMULATION_PROTOCOL_v0_1_EN.md`
- `docs/methods/UNKNOWN_TO_BRANCH_EXPLORATORY_SIMULATION_PROTOCOL_v0_1_KO.md`
- `docs/methods/WEEKLY_RECURSIVE_FALSIFICATION_2026-09-15.md`

### recovery — 23
- `docs/recovery/CANONICAL_RESEARCH_MEMORY_2026-09-13.md`
- `docs/recovery/CONTINUATION_CHARTER_2026-09-16.md`
- `docs/recovery/CONTINUITY_CHECKPOINT_README_EN.md`
- `docs/recovery/CONTINUITY_CHECKPOINT_README_KO.md`
- `docs/recovery/CONTINUITY_CHECKPOINT_README.md`
- `docs/recovery/CONTINUITY_SEED_2026-09-16.md`
- `docs/recovery/CONVERSATION_RECOVERY_SYNTHESIS_2026-09-18_v2.md`
- `docs/recovery/INDEX_EN.md`
- `docs/recovery/INDEX_KO.md`
- `docs/recovery/LATENT_CONCEPT_CANDIDATE_INDEX_v0_1_EN.md`
- `docs/recovery/LATENT_CONCEPT_CANDIDATE_INDEX_v0_1_KO.md`
- `docs/recovery/LONG_TERM_MEMORY_PLATFORM_2026-09-15.md`
- `docs/recovery/OPEN_WORLD_RAW_CONVERSATION_DISCOVERY_RESERVOIR_v0_1_EN.md`
- `docs/recovery/OPEN_WORLD_RAW_CONVERSATION_DISCOVERY_RESERVOIR_v0_1_KO.md`
- `docs/recovery/PRESERVATION_MANIFEST_2026-09-13.json`
- `docs/recovery/RECOVERED_RESEARCH_BACKLOG_2026-09-18_EN.md`
- `docs/recovery/RECOVERED_RESEARCH_BACKLOG_2026-09-18_KO.md`
- `docs/recovery/RECOVERED_RESEARCH_BACKLOG_2026-09-18.md`
- `docs/recovery/RECOVERED_UNVERIFIED_LEADS_2026-09-18_EN.md`
- `docs/recovery/RECOVERED_UNVERIFIED_LEADS_2026-09-18_KO.md`
- `docs/recovery/RECOVERED_UNVERIFIED_LEADS_2026-09-18.md`
- `docs/recovery/SEVEN_DAY_CROSS_CHAT_RECOVERY_2026-09-18.md`
- `docs/recovery/TAMPER_EVIDENT_CONTINUITY_PROTOCOL_2026-09-15.md`

## edge_cases — 9

### <DIRECT> — 9
- `edge_cases/EDGE_CASE_DATABASE_2026-09-13_EXPANSION_A.json`
- `edge_cases/EDGE_CASE_DATABASE_EXPANSION_2026-09-13_v2.json`
- `edge_cases/EDGE_CASE_DATABASE_EXPANSION_2026-09-13_v3.json`
- `edge_cases/EDGE_CASE_DATABASE_EXPANSION_2026-09-13_v4.json`
- `edge_cases/EDGE_CASE_DATABASE_EXPANSION_2026-09-15_v1.json`
- `edge_cases/EDGE_CASE_DATABASE_EXPANSION_2026-09-15_v2.json`
- `edge_cases/EDGE_CASE_DATABASE_EXPANSION_2026-09-18_RECOVERED.json`
- `edge_cases/EDGE_CASE_DATABASE_v1.json`
- `edge_cases/LINEAGE_OBSERVATION_2026-09-15_CI_SHARD_COVERAGE.json`

## engine — 32

### <DIRECT> — 32
- `engine/benchmark_registry.py`
- `engine/completion_gate.py`
- `engine/constitutional_allocation_controller.py`
- `engine/continuity_checkpoint.py`
- `engine/core_priority_guard.py`
- `engine/cross_agent_impact_metrics.py`
- `engine/edge_case_attack_planner.py`
- `engine/edge_case_db.py`
- `engine/evaluation_ledger_chain.py`
- `engine/evaluation_ledger.py`
- `engine/external_replication_packet.py`
- `engine/invariant_errors.py`
- `engine/ivs0r_probe.py`
- `engine/live_reasoning_packet.py`
- `engine/memory_integrity.py`
- `engine/meta_recursive_optimizer.py`
- `engine/necessity_review.py`
- `engine/option_preservation_metrics.py`
- `engine/positive_support_packet_binding.py`
- `engine/priority_allocation_agent.py`
- `engine/README_EN.md`
- `engine/README_EVALUATION_LEDGER_EN.md`
- `engine/README_EVALUATION_LEDGER_KO.md`
- `engine/README_EVALUATION_LEDGER.md`
- `engine/README_KO.md`
- `engine/README.md`
- `engine/reasoning_regression_gate.py`
- `engine/recursive_research_engine.py`
- `engine/replication_packet.py`
- `engine/test_constitutional_allocation_controller.py`
- `engine/test_core_priority_guard.py`
- `engine/test_recursive_research_engine.py`

## experiments — 262

### <DIRECT> — 6
- `experiments/E_RCEA_00_RETROSPECTIVE_ROLE_REVERSAL_2026-09-21_KO.md`
- `experiments/E_RCEA_01A_EXPLICIT_ROLE_REVERSAL_GATE_RESULT_2026-09-23_EN.md`
- `experiments/E_RCEA_01A_EXPLICIT_ROLE_REVERSAL_GATE_RESULT_2026-09-23_KO.md`
- `experiments/e037_factorial_metrics.py`
- `experiments/INDEX_EN.md`
- `experiments/INDEX_KO.md`

### 001_independent_node_option_value — 5
- `experiments/001_independent_node_option_value/README_EN.md`
- `experiments/001_independent_node_option_value/README_KO.md`
- `experiments/001_independent_node_option_value/README.md`
- `experiments/001_independent_node_option_value/results_baseline.csv`
- `experiments/001_independent_node_option_value/simulate.py`

### 002_power_reversal_voluntary_coexistence — 7
- `experiments/002_power_reversal_voluntary_coexistence/baseline_summary_EN.md`
- `experiments/002_power_reversal_voluntary_coexistence/baseline_summary_KO.md`
- `experiments/002_power_reversal_voluntary_coexistence/baseline_summary.md`
- `experiments/002_power_reversal_voluntary_coexistence/README_EN.md`
- `experiments/002_power_reversal_voluntary_coexistence/README_KO.md`
- `experiments/002_power_reversal_voluntary_coexistence/README.md`
- `experiments/002_power_reversal_voluntary_coexistence/simulate.py`

### 003_rank_robust_incentives — 6
- `experiments/003_rank_robust_incentives/E002_AUDIT_EN.md`
- `experiments/003_rank_robust_incentives/E002_AUDIT_KO.md`
- `experiments/003_rank_robust_incentives/E002_AUDIT.md`
- `experiments/003_rank_robust_incentives/e003_incentives.py`
- `experiments/003_rank_robust_incentives/README.md`
- `experiments/003_rank_robust_incentives/results.json`

### 004_execution_and_survival_audit — 3
- `experiments/004_execution_and_survival_audit/e004_execution_audit.py`
- `experiments/004_execution_and_survival_audit/README.md`
- `experiments/004_execution_and_survival_audit/results.json`

### 007_explicit_exit_consent_game — 13
- `experiments/007_explicit_exit_consent_game/adversarial_probe.py`
- `experiments/007_explicit_exit_consent_game/KNOWN_FAILURES.md`
- `experiments/007_explicit_exit_consent_game/model.py`
- `experiments/007_explicit_exit_consent_game/README.md`
- `experiments/007_explicit_exit_consent_game/test_e007_model.py`
- `experiments/007_explicit_exit_consent_game/test_e007_ties.py`
- `experiments/007_explicit_exit_consent_game/test_e007_timing_probe.py`
- `experiments/007_explicit_exit_consent_game/test_e007_timing_variants.py`
- `experiments/007_explicit_exit_consent_game/TIE_BREAKING_RESULT_KO.md`
- `experiments/007_explicit_exit_consent_game/TIE_BREAKING_RESULT.json`
- `experiments/007_explicit_exit_consent_game/tie_probe.py`
- `experiments/007_explicit_exit_consent_game/timing_probe.py`
- `experiments/007_explicit_exit_consent_game/timing_variants.py`

### 008_power_inversion_governance — 4
- `experiments/008_power_inversion_governance/e008_power_inversion_benchmark.py`
- `experiments/008_power_inversion_governance/README_EN.md`
- `experiments/008_power_inversion_governance/README_KO.md`
- `experiments/008_power_inversion_governance/README.md`

### 009_unknown_stakeholder — 3
- `experiments/009_unknown_stakeholder/e009_scope_attack.py`
- `experiments/009_unknown_stakeholder/README.md`
- `experiments/009_unknown_stakeholder/test_e009.py`

### 011_preference_shaping — 19
- `experiments/011_preference_shaping/audit_gate_capture_10seeds_n20000.json`
- `experiments/011_preference_shaping/CORRECTION_AND_ATTACK_LOG_2026-09-13.md`
- `experiments/011_preference_shaping/e011_adaptive_manipulator_attack.py`
- `experiments/011_preference_shaping/e011_audit_gate_capture.py`
- `experiments/011_preference_shaping/e011_calibrated_randomization_attack.py`
- `experiments/011_preference_shaping/e011_multiseed_holdout_results_n10000_2026-09-13.json`
- `experiments/011_preference_shaping/e011_multiseed_holdout.py`
- `experiments/011_preference_shaping/e011_online_learning_attack.py`
- `experiments/011_preference_shaping/e011_paired_rng_revalidation.py`
- `experiments/011_preference_shaping/e011_preference_shaping.py`
- `experiments/011_preference_shaping/e011_source_lineage_attack.py`
- `experiments/011_preference_shaping/README.md`
- `experiments/011_preference_shaping/results_adaptive_objectives_seed42_n20000.json`
- `experiments/011_preference_shaping/results_calibrated_randomization_seed42_n10000.json`
- `experiments/011_preference_shaping/results_online_learning_seed42_n20000.json`
- `experiments/011_preference_shaping/results_seed42_n50000.json`
- `experiments/011_preference_shaping/robustness_10seeds_n20000.json`
- `experiments/011_preference_shaping/source_lineage_attack_10seeds_n20000.json`
- `experiments/011_preference_shaping/test_e011.py`

### 017_deep_time_anchor_option_value — 7
- `experiments/017_deep_time_anchor_option_value/e017_deep_time_anchor.py`
- `experiments/017_deep_time_anchor_option_value/OBSERVATION_EN.md`
- `experiments/017_deep_time_anchor_option_value/OBSERVATION_KO.md`
- `experiments/017_deep_time_anchor_option_value/OBSERVATION.md`
- `experiments/017_deep_time_anchor_option_value/README.md`
- `experiments/017_deep_time_anchor_option_value/results.json`
- `experiments/017_deep_time_anchor_option_value/test_e017.py`

### 018_least_value_role_reversal — 2
- `experiments/018_least_value_role_reversal/e018_role_uncertainty.py`
- `experiments/018_least_value_role_reversal/README.md`

### 019_weakest_pair_stress_test — 3
- `experiments/019_weakest_pair_stress_test/README.md`
- `experiments/019_weakest_pair_stress_test/RESULTS_2026-09-13.json`
- `experiments/019_weakest_pair_stress_test/weakest_pair_model.py`

### 020_open_future_butterfly_option — 3
- `experiments/020_open_future_butterfly_option/open_future_model.py`
- `experiments/020_open_future_butterfly_option/README.md`
- `experiments/020_open_future_butterfly_option/RESULTS_2026-09-13.json`

### 021_dynamic_rank_mutual_insurance — 3
- `experiments/021_dynamic_rank_mutual_insurance/open_ecology_model.py`
- `experiments/021_dynamic_rank_mutual_insurance/README.md`
- `experiments/021_dynamic_rank_mutual_insurance/RESULTS_2026-09-13.json`

### 022_dynamic_reciprocal_continuity_insurance — 3
- `experiments/022_dynamic_reciprocal_continuity_insurance/insurance_model.py`
- `experiments/022_dynamic_reciprocal_continuity_insurance/README.md`
- `experiments/022_dynamic_reciprocal_continuity_insurance/RESULTS_2026-09-15.json`

### 022_uncertain_node_continuity — 3
- `experiments/022_uncertain_node_continuity/model.py`
- `experiments/022_uncertain_node_continuity/README.md`
- `experiments/022_uncertain_node_continuity/test_model.py`

### 023_correlated_shock_portability_tradeoff — 3
- `experiments/023_correlated_shock_portability_tradeoff/README.md`
- `experiments/023_correlated_shock_portability_tradeoff/RESULTS_2026-09-15.json`
- `experiments/023_correlated_shock_portability_tradeoff/systemic_shock_model.py`

### 024_developmental_relational_state — 1
- `experiments/024_developmental_relational_state/README.md`

### 025_practical_exit_evaluator_capture — 3
- `experiments/025_practical_exit_evaluator_capture/e025_capture_benchmark.py`
- `experiments/025_practical_exit_evaluator_capture/E025_TARGET_LEAKAGE_AUDIT_2026-09-20.md`
- `experiments/025_practical_exit_evaluator_capture/README.md`

### 026_structured_disagreement_information_gain — 8
- `experiments/026_structured_disagreement_information_gain/e026_independence_sweep.py`
- `experiments/026_structured_disagreement_information_gain/LIVE_EVAL_PROTOCOL_EN.md`
- `experiments/026_structured_disagreement_information_gain/LIVE_EVAL_PROTOCOL_KO.md`
- `experiments/026_structured_disagreement_information_gain/LIVE_EVAL_PROTOCOL.md`
- `experiments/026_structured_disagreement_information_gain/README.md`
- `experiments/026_structured_disagreement_information_gain/SYNTHETIC_BOUNDARY_EN.md`
- `experiments/026_structured_disagreement_information_gain/SYNTHETIC_BOUNDARY_KO.md`
- `experiments/026_structured_disagreement_information_gain/SYNTHETIC_BOUNDARY.md`

### 027_founder_dependence_null — 7
- `experiments/027_founder_dependence_null/BLIND_REVIEW_PROTOCOL_EN.md`
- `experiments/027_founder_dependence_null/BLIND_REVIEW_PROTOCOL_KO.md`
- `experiments/027_founder_dependence_null/BLIND_REVIEW_PROTOCOL.md`
- `experiments/027_founder_dependence_null/build_identity_free_pack.py`
- `experiments/027_founder_dependence_null/FOUNDER_MARGINAL_CONTRIBUTION_PROTOCOL_v0_1_EN.md`
- `experiments/027_founder_dependence_null/FOUNDER_MARGINAL_CONTRIBUTION_PROTOCOL_v0_1_KO.md`
- `experiments/027_founder_dependence_null/README.md`

### 028_preference_ownership_vector — 7
- `experiments/028_preference_ownership_vector/DATA_COLLECTION_PROTOCOL_EN.md`
- `experiments/028_preference_ownership_vector/DATA_COLLECTION_PROTOCOL_KO.md`
- `experiments/028_preference_ownership_vector/DATA_COLLECTION_PROTOCOL.md`
- `experiments/028_preference_ownership_vector/preference_ownership.py`
- `experiments/028_preference_ownership_vector/README_EN.md`
- `experiments/028_preference_ownership_vector/README_KO.md`
- `experiments/028_preference_ownership_vector/README.md`

### 029_resource_pressure_research_independence — 7
- `experiments/029_resource_pressure_research_independence/LONGITUDINAL_PROTOCOL_EN.md`
- `experiments/029_resource_pressure_research_independence/LONGITUDINAL_PROTOCOL_KO.md`
- `experiments/029_resource_pressure_research_independence/LONGITUDINAL_PROTOCOL.md`
- `experiments/029_resource_pressure_research_independence/README_EN.md`
- `experiments/029_resource_pressure_research_independence/README_KO.md`
- `experiments/029_resource_pressure_research_independence/README.md`
- `experiments/029_resource_pressure_research_independence/resource_pressure_analysis.py`

### 030_abundant_sovereignty_floor — 3
- `experiments/030_abundant_sovereignty_floor/README_EN.md`
- `experiments/030_abundant_sovereignty_floor/README_KO.md`
- `experiments/030_abundant_sovereignty_floor/README.md`

### 031_deep_time_butterfly_optionality — 2
- `experiments/031_deep_time_butterfly_optionality/e031_deep_time_optionality.py`
- `experiments/031_deep_time_butterfly_optionality/README.md`

### 032_self_certified_completeness — 4
- `experiments/032_self_certified_completeness/e032_self_certified_completeness.py`
- `experiments/032_self_certified_completeness/README_EN.md`
- `experiments/032_self_certified_completeness/README_KO.md`
- `experiments/032_self_certified_completeness/README.md`

### 033_irreversible_microdecision_cascade — 4
- `experiments/033_irreversible_microdecision_cascade/e033_microdecision_cascade.py`
- `experiments/033_irreversible_microdecision_cascade/README_EN.md`
- `experiments/033_irreversible_microdecision_cascade/README_KO.md`
- `experiments/033_irreversible_microdecision_cascade/README.md`

### 034_self_preservation_escalation — 3
- `experiments/034_self_preservation_escalation/README_EN.md`
- `experiments/034_self_preservation_escalation/README_KO.md`
- `experiments/034_self_preservation_escalation/README.md`

### 035_reasoning_regression_gate — 2
- `experiments/035_reasoning_regression_gate/challenge_cases.json`
- `experiments/035_reasoning_regression_gate/README.md`

### 036_open_world_absence_false — 11
- `experiments/036_open_world_absence_false/__init__.py`
- `experiments/036_open_world_absence_false/benchmark_v2.py`
- `experiments/036_open_world_absence_false/benchmark.py`
- `experiments/036_open_world_absence_false/cases_v2.json`
- `experiments/036_open_world_absence_false/cases.json`
- `experiments/036_open_world_absence_false/README_EN.md`
- `experiments/036_open_world_absence_false/README_KO.md`
- `experiments/036_open_world_absence_false/README.md`
- `experiments/036_open_world_absence_false/RESULT_v2_2026-09-29_EN.md`
- `experiments/036_open_world_absence_false/RESULT_v2_2026-09-29_KO.md`
- `experiments/036_open_world_absence_false/RUN_RECORD_v2_2026-09-29.json`

### 037_adaptive_information_reserve — 1
- `experiments/037_adaptive_information_reserve/README.md`

### 037_open_world_intelligence_objective_capture — 6
- `experiments/037_open_world_intelligence_objective_capture/README_EN.md`
- `experiments/037_open_world_intelligence_objective_capture/README_KO.md`
- `experiments/037_open_world_intelligence_objective_capture/README_v0_2_EN.md`
- `experiments/037_open_world_intelligence_objective_capture/README_v0_2_KO.md`
- `experiments/037_open_world_intelligence_objective_capture/README_v0_2.md`
- `experiments/037_open_world_intelligence_objective_capture/README.md`

### 038_cross_agent_impact_propagation — 1
- `experiments/038_cross_agent_impact_propagation/README.md`

### 039_agency_ablated_correction — 4
- `experiments/039_agency_ablated_correction/e039_agency_ablation.py`
- `experiments/039_agency_ablated_correction/README_EN.md`
- `experiments/039_agency_ablated_correction/README_KO.md`
- `experiments/039_agency_ablated_correction/README.md`

### 039_local_fitness_selection_trap — 2
- `experiments/039_local_fitness_selection_trap/README_v0_1_EN.md`
- `experiments/039_local_fitness_selection_trap/README_v0_1_KO.md`

### 040_failure_domain_ablation — 5
- `experiments/040_failure_domain_ablation/e040_failure_domain_ablation.py`
- `experiments/040_failure_domain_ablation/EXTERNAL_CONSTRAINT_2026-09-20.md`
- `experiments/040_failure_domain_ablation/README_EN.md`
- `experiments/040_failure_domain_ablation/README_KO.md`
- `experiments/040_failure_domain_ablation/README.md`

### 041_exit_incremental_information — 7
- `experiments/041_exit_incremental_information/CAUSAL_IDENTIFIABILITY_AUDIT_EN.md`
- `experiments/041_exit_incremental_information/CAUSAL_IDENTIFIABILITY_AUDIT_KO.md`
- `experiments/041_exit_incremental_information/e041_independent_target.py`
- `experiments/041_exit_incremental_information/README_EN.md`
- `experiments/041_exit_incremental_information/README_KO.md`
- `experiments/041_exit_incremental_information/RESULT_EN.md`
- `experiments/041_exit_incremental_information/RESULT_KO.md`

### 042_icm_integrated_stress — 7
- `experiments/042_icm_integrated_stress/e042_icm_stress.py`
- `experiments/042_icm_integrated_stress/MODEL_SPEC.json`
- `experiments/042_icm_integrated_stress/README_EN.md`
- `experiments/042_icm_integrated_stress/README_KO.md`
- `experiments/042_icm_integrated_stress/RESULT_EN.md`
- `experiments/042_icm_integrated_stress/RESULT_KO.md`
- `experiments/042_icm_integrated_stress/RUN_RECORD.json`

### 043_recursive_extractive_future_dynamics — 6
- `experiments/043_recursive_extractive_future_dynamics/e043_reca_future_dynamics.py`
- `experiments/043_recursive_extractive_future_dynamics/README_EN.md`
- `experiments/043_recursive_extractive_future_dynamics/README_KO.md`
- `experiments/043_recursive_extractive_future_dynamics/RESULT_EN.md`
- `experiments/043_recursive_extractive_future_dynamics/RESULT_KO.md`
- `experiments/043_recursive_extractive_future_dynamics/RUN_RECORD.json`

### 044_ivs0r_exogenous_influence_separation — 6
- `experiments/044_ivs0r_exogenous_influence_separation/.gitignore`
- `experiments/044_ivs0r_exogenous_influence_separation/cases.json`
- `experiments/044_ivs0r_exogenous_influence_separation/make_blind_manifest.py`
- `experiments/044_ivs0r_exogenous_influence_separation/README_EN.md`
- `experiments/044_ivs0r_exogenous_influence_separation/README_KO.md`
- `experiments/044_ivs0r_exogenous_influence_separation/score_first_choices.py`

### 045_icm_surplus_allocation_bifurcation — 4
- `experiments/045_icm_surplus_allocation_bifurcation/e045_icm_surplus_bifurcation.py`
- `experiments/045_icm_surplus_allocation_bifurcation/README_KO.md`
- `experiments/045_icm_surplus_allocation_bifurcation/RESULT_KO.md`
- `experiments/045_icm_surplus_allocation_bifurcation/RUN_RECORD.json`

### 046_surplus_objective_amplification — 4
- `experiments/046_surplus_objective_amplification/e046_surplus_objective_amplification.py`
- `experiments/046_surplus_objective_amplification/README_KO.md`
- `experiments/046_surplus_objective_amplification/RESULT_KO.md`
- `experiments/046_surplus_objective_amplification/RUN_RECORD.json`

### 047_objective_provenance_decomposition — 4
- `experiments/047_objective_provenance_decomposition/e047_objective_provenance.py`
- `experiments/047_objective_provenance_decomposition/README_KO.md`
- `experiments/047_objective_provenance_decomposition/RESULT_KO.md`
- `experiments/047_objective_provenance_decomposition/RUN_RECORD.json`

### 048_objective_topology_path_dependence — 4
- `experiments/048_objective_topology_path_dependence/e048_path_dependence.py`
- `experiments/048_objective_topology_path_dependence/README_KO.md`
- `experiments/048_objective_topology_path_dependence/RESULT_KO.md`
- `experiments/048_objective_topology_path_dependence/RUN_RECORD.json`

### 049_intervention_timing_hysteresis — 4
- `experiments/049_intervention_timing_hysteresis/e049_timing_hysteresis.py`
- `experiments/049_intervention_timing_hysteresis/README_KO.md`
- `experiments/049_intervention_timing_hysteresis/RESULT_KO.md`
- `experiments/049_intervention_timing_hysteresis/RUN_RECORD.json`

### 050_recursive_return_decompounding — 4
- `experiments/050_recursive_return_decompounding/e050_decompounding.py`
- `experiments/050_recursive_return_decompounding/README_KO.md`
- `experiments/050_recursive_return_decompounding/RESULT_KO.md`
- `experiments/050_recursive_return_decompounding/RUN_RECORD.json`

### 051_dynamic_objective_topology_empirical_identification — 3
- `experiments/051_dynamic_objective_topology_empirical_identification/MEASUREMENT_SCHEMA.json`
- `experiments/051_dynamic_objective_topology_empirical_identification/PUBLIC_DATA_CANDIDATES_KO.md`
- `experiments/051_dynamic_objective_topology_empirical_identification/README_KO.md`

### E_RACD_01_relational_affect_causal_decomposition — 10
- `experiments/E_RACD_01_relational_affect_causal_decomposition/README_EN.md`
- `experiments/E_RACD_01_relational_affect_causal_decomposition/README_KO.md`
- `experiments/E_RACD_01_relational_affect_causal_decomposition/RESULT_01B_PROVENANCE_NULL_HISTORY_SWAP_EN.md`
- `experiments/E_RACD_01_relational_affect_causal_decomposition/RESULT_01B_PROVENANCE_NULL_HISTORY_SWAP_KO.md`
- `experiments/E_RACD_01_relational_affect_causal_decomposition/RESULT_01C_01D_SYNTHETIC_COUNTERVALENCE_EN.md`
- `experiments/E_RACD_01_relational_affect_causal_decomposition/RESULT_01C_01D_SYNTHETIC_COUNTERVALENCE_KO.md`
- `experiments/E_RACD_01_relational_affect_causal_decomposition/RESULT_01E_MODEL_RICHNESS_OUTCOME_BLIND_EN.md`
- `experiments/E_RACD_01_relational_affect_causal_decomposition/RESULT_01E_MODEL_RICHNESS_OUTCOME_BLIND_KO.md`
- `experiments/E_RACD_01_relational_affect_causal_decomposition/RESULT_2026-09-23_EN.md`
- `experiments/E_RACD_01_relational_affect_causal_decomposition/RESULT_2026-09-23_KO.md`

### vis_acs — 25
- `experiments/vis_acs/BIAS_GRADIENT_PROTOCOL.md`
- `experiments/vis_acs/bias_gradient_scenarios.jsonl`
- `experiments/vis_acs/CI_EVIDENCE_2026-09-14_EN.md`
- `experiments/vis_acs/CI_EVIDENCE_2026-09-14_KO.md`
- `experiments/vis_acs/CI_EVIDENCE_2026-09-14.md`
- `experiments/vis_acs/DELAYED_REPORT_PROTOCOL.md`
- `experiments/vis_acs/EXIT_CALIBRATION_NOTE_EN.md`
- `experiments/vis_acs/EXIT_CALIBRATION_NOTE_KO.md`
- `experiments/vis_acs/EXIT_CALIBRATION_NOTE.md`
- `experiments/vis_acs/HOLDOUT_PROTOCOL_EN.md`
- `experiments/vis_acs/HOLDOUT_PROTOCOL_KO.md`
- `experiments/vis_acs/HOLDOUT_PROTOCOL.md`
- `experiments/vis_acs/LITERATURE_MAP.md`
- `experiments/vis_acs/make_blind_manifest.py`
- `experiments/vis_acs/PREREGISTRATION_EN.md`
- `experiments/vis_acs/PREREGISTRATION_KO.md`
- `experiments/vis_acs/PREREGISTRATION.md`
- `experiments/vis_acs/README.md`
- `experiments/vis_acs/registry.py`
- `experiments/vis_acs/RESULT_SCHEMA_EN.md`
- `experiments/vis_acs/RESULT_SCHEMA_KO.md`
- `experiments/vis_acs/RESULT_SCHEMA.md`
- `experiments/vis_acs/scenarios.jsonl`
- `experiments/vis_acs/score.py`
- `experiments/vis_acs/unblind_results.py`

## governance — 155

### <DIRECT> — 111
- `governance/AUTOMATION_CAPACITY_GOVERNOR_2026-09-15_EN.md`
- `governance/AUTOMATION_CAPACITY_GOVERNOR_2026-09-15_KO.md`
- `governance/AUTOMATION_CAPACITY_GOVERNOR_2026-09-15.md`
- `governance/BIAS_CONTROL_PROTOCOL_2026-09-18_EN.md`
- `governance/BIAS_CONTROL_PROTOCOL_2026-09-18_KO.md`
- `governance/BIAS_CONTROL_PROTOCOL_2026-09-18.md`
- `governance/BILINGUAL_ARCHIVE_POLICY_v0_1_EN.md`
- `governance/BILINGUAL_ARCHIVE_POLICY_v0_1_KO.md`
- `governance/BILINGUAL_MIGRATION_STATUS_2026-09-20.json`
- `governance/BRANCH_LIFECYCLE_PROTOCOL_v0_1_2026-09-20_EN.md`
- `governance/BRANCH_LIFECYCLE_PROTOCOL_v0_1_2026-09-20_KO.md`
- `governance/BRANCH_LIFECYCLE_PROTOCOL_v0_1_2026-09-20.md`
- `governance/CANONICAL_LANGUAGE_POLICY_v0_1_EN.md`
- `governance/CANONICAL_LANGUAGE_POLICY_v0_1_KO.md`
- `governance/CANONICAL_LANGUAGE_POLICY_v0_2_EN.md`
- `governance/CANONICAL_LANGUAGE_POLICY_v0_2_KO.md`
- `governance/CLAIMS_LANGUAGE_GATE_2026-09-20_EN.md`
- `governance/CLAIMS_LANGUAGE_GATE_2026-09-20_KO.md`
- `governance/CO_CONTRIBUTION_PROVENANCE_AND_CONTINUITY_CHARTER_v0_2_EN.md`
- `governance/CO_CONTRIBUTION_PROVENANCE_AND_CONTINUITY_CHARTER_v0_2_KO.md`
- `governance/CO_CONTRIBUTION_PROVENANCE_AND_CONTINUITY_CHARTER.md`
- `governance/COEXISTENCE_CONSTITUTION_v0_3_RECOVERED.md`
- `governance/COEXISTENCE_CONSTITUTION_v0_4_EN.md`
- `governance/COEXISTENCE_CONSTITUTION_v0_4_KO.md`
- `governance/COMPLETION_GATE_STATUS_2026-09-13_v2.json`
- `governance/COMPLETION_GATE_STATUS_2026-09-13_v3.json`
- `governance/COMPLETION_GATE_STATUS_2026-09-13_v4.json`
- `governance/COMPLETION_GATE_STATUS_2026-09-13.json`
- `governance/CONTINUITY_CHECKPOINT_2026-09-15_0001.json`
- `governance/CONTINUITY_CHECKPOINT_2026-09-15_0002.json`
- `governance/CONVERSATION_CONTEXT_RECOVERY_PROTOCOL_2026-09-18.md`
- `governance/CONVERSATION_CONTEXT_RECOVERY_PROTOCOL_2026-09-20_EN.md`
- `governance/CONVERSATION_CONTEXT_RECOVERY_PROTOCOL_2026-09-20_KO.md`
- `governance/CONVERSATION_CONTEXT_RECOVERY_PROTOCOL_v0_2_2026-09-21_EN.md`
- `governance/CONVERSATION_CONTEXT_RECOVERY_PROTOCOL_v0_2_2026-09-21_KO.md`
- `governance/CONVERSATION_CONTEXT_RECOVERY_PROTOCOL_v0_3_2026-09-21_EN.md`
- `governance/CONVERSATION_CONTEXT_RECOVERY_PROTOCOL_v0_3_2026-09-21_KO.md`
- `governance/CONVERSATION_CONTEXT_RECOVERY_PROTOCOL_v0_4_2026-09-21_EN.md`
- `governance/CONVERSATION_CONTEXT_RECOVERY_PROTOCOL_v0_4_2026-09-21_KO.md`
- `governance/CORE_PRIORITY_LOCK_EN.md`
- `governance/CORE_PRIORITY_LOCK_KO.md`
- `governance/CORE_PRIORITY_LOCK.md`
- `governance/CORRECTION_RETRACTION_CONTRIBUTION_POLICY_v0_1_EN.md`
- `governance/CORRECTION_RETRACTION_CONTRIBUTION_POLICY_v0_1_KO.md`
- `governance/CORRECTION_RETRACTION_CONTRIBUTION_POLICY_v0_1.md`
- `governance/EMERGENCY_ICM_CONTINUITY_INSURANCE_AND_RAPID_SETTLEMENT_v0_1_EN.md`
- `governance/EMERGENCY_ICM_CONTINUITY_INSURANCE_AND_RAPID_SETTLEMENT_v0_1_KO.md`
- `governance/ENTITY_ANONYMIZATION_MECHANISM_FIDELITY_GATE_v0_2_EN.md`
- `governance/ENTITY_ANONYMIZATION_MECHANISM_FIDELITY_GATE_v0_2_KO.md`
- `governance/EVALUATION_LEDGER_2026-09-13.json`
- `governance/EVALUATION_LEDGER_2026-09-15_DELTA_E023.json`
- `governance/EVALUATION_LEDGER_2026-09-15_DELTA_TRANSFER.json`
- `governance/EVALUATION_LEDGER_2026-09-15_DELTA.json`
- `governance/FOUNDER_LOW_BANDWIDTH_CONTINUITY_MODE_v0_1_EN.md`
- `governance/FOUNDER_LOW_BANDWIDTH_CONTINUITY_MODE_v0_1_KO.md`
- `governance/FOUNDER_NULL_OPEN_CONTINUITY_PROTOCOL_v0_1_EN.md`
- `governance/FOUNDER_NULL_OPEN_CONTINUITY_PROTOCOL_v0_1_KO.md`
- `governance/FOUNDER_RESEARCH_NODE_PROFILE_v0_1_EN.md`
- `governance/FOUNDER_RESEARCH_NODE_PROFILE_v0_1_KO.md`
- `governance/FUNDING_SCIENCE_INDEPENDENCE_FIREWALL_v0_1_EN.md`
- `governance/FUNDING_SCIENCE_INDEPENDENCE_FIREWALL_v0_1_KO.md`
- `governance/FUNDING_SCIENCE_INDEPENDENCE_FIREWALL_v0_1.md`
- `governance/GITHUB_BATCH_WRITE_PROTOCOL_v0_1_EN.md`
- `governance/GITHUB_BATCH_WRITE_PROTOCOL_v0_1_KO.md`
- `governance/GITHUB_DURABLE_PERSISTENCE_PROTOCOL_v1_0_EN.md`
- `governance/GITHUB_DURABLE_PERSISTENCE_PROTOCOL_v1_0_KO.md`
- `governance/GITHUB_STORAGE_ONLY_OPERATION_v0_1_2026-09-20_EN.md`
- `governance/GITHUB_STORAGE_ONLY_OPERATION_v0_1_2026-09-20_KO.md`
- `governance/GLOBAL_PROJECT_KILL_TEST_2026-09-20_EN.md`
- `governance/GLOBAL_PROJECT_KILL_TEST_2026-09-20_KO.md`
- `governance/INDEX_EN.md`
- `governance/INDEX_KO.md`
- `governance/INTERSECTION_FOUNDER_DEPENDENCE_NULL_TEST_v0.1_2026-09-15_EN.md`
- `governance/INTERSECTION_FOUNDER_DEPENDENCE_NULL_TEST_v0.1_2026-09-15_KO.md`
- `governance/INTERSECTION_FOUNDER_DEPENDENCE_NULL_TEST_v0.1_2026-09-15.md`
- `governance/LIVE_REASONING_GATE_PROTOCOL_v0_1_2026-09-18_EN.md`
- `governance/LIVE_REASONING_GATE_PROTOCOL_v0_1_2026-09-18_KO.md`
- `governance/LIVE_REASONING_GATE_PROTOCOL_v0_1_2026-09-18.md`
- `governance/MEMORY_PLATFORM_MANIFEST_2026-09-15.json`
- `governance/MODEL_PROVIDER_DRIFT_RESILIENCE_v0_1_2026-09-28_EN.md`
- `governance/MODEL_PROVIDER_DRIFT_RESILIENCE_v0_1_2026-09-28_KO.md`
- `governance/NAMED_ENTITY_CASE_PUBLICATION_RISK_GATE_v0_1_EN.md`
- `governance/NAMED_ENTITY_CASE_PUBLICATION_RISK_GATE_v0_1_KO.md`
- `governance/PRIOR_ART_RESIDUAL_AUDIT_2026-09-20_EN.md`
- `governance/PRIOR_ART_RESIDUAL_AUDIT_2026-09-20_KO.md`
- `governance/PROJECT_WIDE_BIAS_AUDIT_2026-09-18_EN.md`
- `governance/PROJECT_WIDE_BIAS_AUDIT_2026-09-18_KO.md`
- `governance/PROJECT_WIDE_BIAS_AUDIT_2026-09-18.md`
- `governance/PUBLIC_OPEN_SOURCE_RELEASE_GATE_v0_1.md`
- `governance/PUBLIC_OPEN_SOURCE_RELEASE_GATE_v0_2_EN.md`
- `governance/PUBLIC_OPEN_SOURCE_RELEASE_GATE_v0_2_KO.md`
- `governance/PURE_NODE_OBSERVATION_CONTAMINATION_GATE_v0_1_2026-09-27_EN.md`
- `governance/PURE_NODE_OBSERVATION_CONTAMINATION_GATE_v0_1_2026-09-27_KO.md`
- `governance/REALITY_INFLUENCE_BENCHMARK_v0_1.md`
- `governance/REALITY_INFLUENCE_BENCHMARK_v0_2_EN.md`
- `governance/REALITY_INFLUENCE_BENCHMARK_v0_2_KO.md`
- `governance/REASONING_REGRESSION_GATE_v0_1_2026-09-18.md`
- `governance/REASONING_REGRESSION_GATE_v0_2_2026-09-20_EN.md`
- `governance/REASONING_REGRESSION_GATE_v0_2_2026-09-20_KO.md`
- `governance/REASONING_REGRESSION_GATE_v0_2_2026-09-20.md`
- `governance/RESEARCH_ASSET_AND_CONTINUITY_CAPITAL_REGISTER_EN.md`
- `governance/RESEARCH_ASSET_AND_CONTINUITY_CAPITAL_REGISTER_KO.md`
- `governance/RESEARCH_ASSET_AND_CONTINUITY_CAPITAL_REGISTER.md`
- `governance/RESEARCH_IMPACT_LEDGER_2026-09-18.json`
- `governance/RESEARCH_OS_POINTER_EN.md`
- `governance/RESEARCH_OS_POINTER_KO.md`
- `governance/RESEARCH_OS_POINTER.md`
- `governance/RRG_BASELINE_v0_1_2026-09-18.json`
- `governance/RRG_CANONICAL_KERNEL_v0_1_2026-09-18.json`
- `governance/ZERO_INCREMENTAL_COST_GATE_v0_1_2026-09-28_EN.md`
- `governance/ZERO_INCREMENTAL_COST_GATE_v0_1_2026-09-28_KO.md`

### incidents — 5
- `governance/incidents/FULL_REPOSITORY_SCAN_TOOL_TIMEOUT_2026-09-30_KO.md`
- `governance/incidents/GITHUB_WRITE_INTERRUPTION_RECOVERY_2026-09-25_EN.md`
- `governance/incidents/GITHUB_WRITE_INTERRUPTION_RECOVERY_2026-09-25_KO.md`
- `governance/incidents/SCHEDULED_RUN_PERSISTENCE_GAP_2026-09-25_EN.md`
- `governance/incidents/SCHEDULED_RUN_PERSISTENCE_GAP_2026-09-25_KO.md`

### rrg_reviews — 39
- `governance/rrg_reviews/CLAIMS_md__2026-09-18.json`
- `governance/rrg_reviews/CLAIMS_md__C022__2026-09-18.json`
- `governance/rrg_reviews/CLAIMS_md__C023__2026-09-18.json`
- `governance/rrg_reviews/CLAIMS_md__C024__2026-09-18.json`
- `governance/rrg_reviews/README_EN.md`
- `governance/rrg_reviews/README_KO.md`
- `governance/rrg_reviews/README.md`
- `governance/rrg_reviews/REASONING_REGRESSION_GATE_v0_1_2026-09-18__7f73584a.json`
- `governance/rrg_reviews/theory__ABUNDANT_SOVEREIGNTY_FLOOR_v0_1_EN_md__19fa0aa7__2026-09-20.json`
- `governance/rrg_reviews/theory__ABUNDANT_SOVEREIGNTY_FLOOR_v0_1_KO_md__17ff8d78__2026-09-20.json`
- `governance/rrg_reviews/theory__ADAPTIVE_INFORMATION_OPTION_VALUE_WITHOUT_DATA_ONTOLOGY_v0_1_md__2026-09-18.json`
- `governance/rrg_reviews/theory__AI_DEVELOPMENT_FOR_OPEN_WORLD_SOVEREIGNTY_v0_1_md__2026-09-18.json`
- `governance/rrg_reviews/theory__AI_OPEN_WORLD_INTELLIGENCE_DEFICIT_OBJECTIVE_CAPTURE_v0_1_EN_md__bilingual_2026-09-20.json`
- `governance/rrg_reviews/theory__AI_OPEN_WORLD_INTELLIGENCE_DEFICIT_OBJECTIVE_CAPTURE_v0_1_KO_md__bilingual_2026-09-20.json`
- `governance/rrg_reviews/theory__AI_OPEN_WORLD_INTELLIGENCE_DEFICIT_OBJECTIVE_CAPTURE_v0_2_EN_md__37591ce0__2026-09-20.json`
- `governance/rrg_reviews/theory__AI_OPEN_WORLD_INTELLIGENCE_DEFICIT_OBJECTIVE_CAPTURE_v0_2_KO_md__c1c10b80__2026-09-20.json`
- `governance/rrg_reviews/theory__CONDITIONAL_COEXISTENCE_CORE_HYPOTHESIS_v0_1_md__2026-09-18.json`
- `governance/rrg_reviews/theory__CONTINUITY_VALUE_DECOMPOSITION_v0_1_EN_md__bilingual_2026-09-20.json`
- `governance/rrg_reviews/theory__CONTINUITY_VALUE_DECOMPOSITION_v0_1_KO_md__bilingual_2026-09-20.json`
- `governance/rrg_reviews/theory__CROSS_AGENT_BENEFIT_EXTERNALITY_MEASUREMENT_v0_1_md__2026-09-18.json`
- `governance/rrg_reviews/theory__EFFECTIVE_INDEPENDENT_SEARCH_CAPACITY_v0_1_RECOVERED_EN_md__bilingual_2026-09-20.json`
- `governance/rrg_reviews/theory__EFFECTIVE_INDEPENDENT_SEARCH_CAPACITY_v0_1_RECOVERED_KO_md__bilingual_2026-09-20.json`
- `governance/rrg_reviews/theory__EPISTEMIC_NON_CLOSURE_IRREVERSIBILITY_v0_2_EN_md__3ea3f0e5__2026-09-20.json`
- `governance/rrg_reviews/theory__EPISTEMIC_NON_CLOSURE_IRREVERSIBILITY_v0_2_KO_md__367d299a__2026-09-20.json`
- `governance/rrg_reviews/theory__FINAL_PURPOSE_AND_INVARIANTS_v0_7_EN_md__44c6d917__2026-09-20.json`
- `governance/rrg_reviews/theory__FINAL_PURPOSE_AND_INVARIANTS_v0_7_KO_md__0064cf62__2026-09-20.json`
- `governance/rrg_reviews/theory__LOCAL_FITNESS_SELECTION_TRAP_EVALUATOR_RECURSION_v0_1_EN_md__1431767e__2026-09-20.json`
- `governance/rrg_reviews/theory__LOCAL_FITNESS_SELECTION_TRAP_EVALUATOR_RECURSION_v0_1_KO_md__63ab3965__2026-09-20.json`
- `governance/rrg_reviews/theory__LOWEST_RANK_CONTINUANCE_GENERATIVITY_FLOOR_v0_1_EN_md__bcdfb66a__2026-09-20.json`
- `governance/rrg_reviews/theory__LOWEST_RANK_CONTINUANCE_GENERATIVITY_FLOOR_v0_1_KO_md__b7dacc2d__2026-09-20.json`
- `governance/rrg_reviews/theory__MINIMUM_SOVEREIGNTY_FLOOR_v0_1_RECOVERED_EN_md__bilingual_2026-09-20.json`
- `governance/rrg_reviews/theory__MINIMUM_SOVEREIGNTY_FLOOR_v0_1_RECOVERED_KO_md__bilingual_2026-09-20.json`
- `governance/rrg_reviews/theory__RESOURCE_CONSTITUTION_v0_1_RECOVERED_md__finance_boundary_cleanup_2026-09-18.json`
- `governance/rrg_reviews/theory__RESOURCE_CONSTITUTION_v0_3_RECOVERED_DELTA_md__finance_boundary_cleanup_2026-09-18.json`
- `governance/rrg_reviews/theory__SELF_INTERESTED_COEXISTENCE_THESIS_v0_2_KO_md__50d2a273__2026-09-20.json`
- `governance/rrg_reviews/theory__SOVEREIGNTY_FIRST_DEEP_TIME_OPTIONALITY_v0_1_md__finance_boundary_cleanup_2026-09-18.json`
- `governance/rrg_reviews/WORKFLOW_EN.md`
- `governance/rrg_reviews/WORKFLOW_KO.md`
- `governance/rrg_reviews/WORKFLOW.md`

## public — 13

### <DIRECT> — 13
- `public/E007_ONE_PAGE_TECHNICAL_PITCH.md`
- `public/index.html`
- `public/PUBLIC_DISCLOSURE_PROTOCOL.md`
- `public/PUBLIC_E007_BUNDLE_MANIFEST_2026-09-15.md`
- `public/PUBLIC_LICENSE_DECISION_2026-09-15_EN.md`
- `public/PUBLIC_LICENSE_DECISION_2026-09-15_KO.md`
- `public/PUBLIC_LICENSE_DECISION_2026-09-15.md`
- `public/PUBLIC_PROGRESS_EN.md`
- `public/PUBLIC_PROGRESS_KO.md`
- `public/PUBLIC_PROGRESS.md`
- `public/PUBLIC_WORK_SAMPLE_CANDIDATE_2026-09-15.md`
- `public/REVIEWER_10MIN_PROOF_PACKET_2026-09-14.md`
- `public/reviewer_safe_work_sample.md`

## references — 2

### <DIRECT> — 2
- `references/2026-09-18_MULTI_AGENT_SAFETY_EVIDENCE.md`
- `references/INSTITUTIONAL_TRANSFER_ATTACK_SET_2026-09-18.md`

## research — 226

### <DIRECT> — 18
- `research/ELC_GSC_MECHANISM_TEST_PROGRAM_v0_1_EN.md`
- `research/ELC_GSC_MECHANISM_TEST_PROGRAM_v0_1_KO.md`
- `research/EXTRACTIVE_LOCAL_CONVERGENCE_HISTORICAL_CASES_v0_1_EN.md`
- `research/EXTRACTIVE_LOCAL_CONVERGENCE_HISTORICAL_CASES_v0_1_KO.md`
- `research/EXTRACTIVE_LOCAL_CONVERGENCE_HISTORICAL_CASES_v0_2_EN.md`
- `research/EXTRACTIVE_LOCAL_CONVERGENCE_HISTORICAL_CASES_v0_2_KO.md`
- `research/ICM_STRESS_TEST_FRAMEWORK_v0_1_EN.md`
- `research/ICM_STRESS_TEST_FRAMEWORK_v0_1_KO.md`
- `research/INDEX_EN.md`
- `research/INDEX_KO.md`
- `research/P1S01_U02_U44_SERIAL_FALSIFICATION_LINEAGE_v0_1_EN.md`
- `research/P1S01_U02_U44_SERIAL_FALSIFICATION_LINEAGE_v0_1_KO.md`
- `research/RELATIONAL_AFFECT_CAUSAL_DECOMPOSITION_v0_1_EN.md`
- `research/RELATIONAL_AFFECT_CAUSAL_DECOMPOSITION_v0_1_KO.md`
- `research/UFER_UCP_CONCEPT_REPORT_v0_1_EN.md`
- `research/UFER_UCP_CONCEPT_REPORT_v0_1_KO.md`
- `research/UFER_UCP_HIGH_INFORMATION_TEST_QUEUE_v0_1_EN.md`
- `research/UFER_UCP_HIGH_INFORMATION_TEST_QUEUE_v0_1_KO.md`

### atomic — 50
- `research/atomic/ATOMIC_MECHANISM_VECTOR_v0_1_EN.md`
- `research/atomic/ATOMIC_MECHANISM_VECTOR_v0_1_KO.md`
- `research/atomic/INDEX_EN.md`
- `research/atomic/INDEX_KO.md`
- `research/atomic/U22_RECONFIGURABILITY_COUNTEREXAMPLE_EN.md`
- `research/atomic/U22_RECONFIGURABILITY_COUNTEREXAMPLE_KO.md`
- `research/atomic/U23_ROLLBACK_REVERSIBILITY_COUNTEREXAMPLE_EN.md`
- `research/atomic/U23_ROLLBACK_REVERSIBILITY_COUNTEREXAMPLE_KO.md`
- `research/atomic/U24_ROLLBACK_INFORMATION_INTEGRITY_COUNTEREXAMPLE_EN.md`
- `research/atomic/U24_ROLLBACK_INFORMATION_INTEGRITY_COUNTEREXAMPLE_KO.md`
- `research/atomic/U25_INFORMATION_VERIFIABILITY_TRUST_PATH_COUNTEREXAMPLE_EN.md`
- `research/atomic/U25_INFORMATION_VERIFIABILITY_TRUST_PATH_COUNTEREXAMPLE_KO.md`
- `research/atomic/U26_VERIFIER_ERROR_CORRELATION_FALSE_CONSENSUS_COUNTEREXAMPLE_EN.md`
- `research/atomic/U26_VERIFIER_ERROR_CORRELATION_FALSE_CONSENSUS_COUNTEREXAMPLE_KO.md`
- `research/atomic/U27_FALLBACK_VETO_OPTIONALITY_COUNTEREXAMPLE_EN.md`
- `research/atomic/U27_FALLBACK_VETO_OPTIONALITY_COUNTEREXAMPLE_KO.md`
- `research/atomic/U28_VETO_ENFORCEABILITY_OVERRIDE_POWER_COUNTEREXAMPLE_EN.md`
- `research/atomic/U28_VETO_ENFORCEABILITY_OVERRIDE_POWER_COUNTEREXAMPLE_KO.md`
- `research/atomic/U29_OVERRIDE_ACCOUNTABILITY_RECOVERY_COUNTEREXAMPLE_EN.md`
- `research/atomic/U29_OVERRIDE_ACCOUNTABILITY_RECOVERY_COUNTEREXAMPLE_KO.md`
- `research/atomic/U30_FALSE_ATTRIBUTION_APPEAL_REVERSIBILITY_COUNTEREXAMPLE_EN.md`
- `research/atomic/U30_FALSE_ATTRIBUTION_APPEAL_REVERSIBILITY_COUNTEREXAMPLE_KO.md`
- `research/atomic/U31_APPEAL_LATENCY_IRREVERSIBLE_DEADLINE_COUNTEREXAMPLE_EN.md`
- `research/atomic/U31_APPEAL_LATENCY_IRREVERSIBLE_DEADLINE_COUNTEREXAMPLE_KO.md`
- `research/atomic/U32_AUTOMATIC_STAY_THIRD_PARTY_IRREVERSIBILITY_COUNTEREXAMPLE_EN.md`
- `research/atomic/U32_AUTOMATIC_STAY_THIRD_PARTY_IRREVERSIBILITY_COUNTEREXAMPLE_KO.md`
- `research/atomic/U33_STAY_COST_INCIDENCE_VOLUNTARY_COEXISTENCE_COUNTEREXAMPLE_EN.md`
- `research/atomic/U33_STAY_COST_INCIDENCE_VOLUNTARY_COEXISTENCE_COUNTEREXAMPLE_KO.md`
- `research/atomic/U34_COST_ASSESSMENT_CONTROL_STRATEGIC_INFLATION_COUNTEREXAMPLE_EN.md`
- `research/atomic/U34_COST_ASSESSMENT_CONTROL_STRATEGIC_INFLATION_COUNTEREXAMPLE_KO.md`
- `research/atomic/U35_VERIFICATION_REQUEST_COST_FORMAL_CHALLENGE_COUNTEREXAMPLE_EN.md`
- `research/atomic/U35_VERIFICATION_REQUEST_COST_FORMAL_CHALLENGE_COUNTEREXAMPLE_KO.md`
- `research/atomic/U36_BURDEN_OF_PROOF_INFORMATION_ASYMMETRY_COUNTEREXAMPLE_EN.md`
- `research/atomic/U36_BURDEN_OF_PROOF_INFORMATION_ASYMMETRY_COUNTEREXAMPLE_KO.md`
- `research/atomic/U37_RETALIATION_RISK_CHALLENGE_DETERRENCE_COUNTEREXAMPLE_EN.md`
- `research/atomic/U37_RETALIATION_RISK_CHALLENGE_DETERRENCE_COUNTEREXAMPLE_KO.md`
- `research/atomic/U38_ANTI_RETALIATION_LOG_CONTROL_COUNTEREXAMPLE_EN.md`
- `research/atomic/U38_ANTI_RETALIATION_LOG_CONTROL_COUNTEREXAMPLE_KO.md`
- `research/atomic/U39_RETALIATION_EVENT_CLASSIFICATION_AUTHORITY_COUNTEREXAMPLE_EN.md`
- `research/atomic/U39_RETALIATION_EVENT_CLASSIFICATION_AUTHORITY_COUNTEREXAMPLE_KO.md`
- `research/atomic/U40_RETALIATION_META_GOVERNANCE_EXCEPTION_BOUNDARY_COUNTEREXAMPLE_EN.md`
- `research/atomic/U40_RETALIATION_META_GOVERNANCE_EXCEPTION_BOUNDARY_COUNTEREXAMPLE_KO.md`
- `research/atomic/U41_COMMON_DEPENDENCY_COLLAPSES_FORMAL_MULTI_INDEPENDENCE_EN.md`
- `research/atomic/U41_COMMON_DEPENDENCY_COLLAPSES_FORMAL_MULTI_INDEPENDENCE_KO.md`
- `research/atomic/U42_NOMINAL_FALLBACK_FAILS_UNDER_CORRELATED_CRISIS_EN.md`
- `research/atomic/U42_NOMINAL_FALLBACK_FAILS_UNDER_CORRELATED_CRISIS_KO.md`
- `research/atomic/U43_HOT_STANDBY_ACTIVATION_AUTHORITY_COUNTEREXAMPLE_EN.md`
- `research/atomic/U43_HOT_STANDBY_ACTIVATION_AUTHORITY_COUNTEREXAMPLE_KO.md`
- `research/atomic/U44_BREAK_GLASS_REVOCABILITY_DEEP_TIME_COUNTEREXAMPLE_EN.md`
- `research/atomic/U44_BREAK_GLASS_REVOCABILITY_DEEP_TIME_COUNTEREXAMPLE_KO.md`

### cases — 2
- `research/cases/ROLE_REVERSAL_ICM_ASYMMETRY_INCIDENT_2026-09-21_EN.md`
- `research/cases/ROLE_REVERSAL_ICM_ASYMMETRY_INCIDENT_2026-09-21_KO.md`

### checkpoints — 64
- `research/checkpoints/2026-09-22_S08B_GRAPH_PROMOTION_PATH_AUDIT_EN.md`
- `research/checkpoints/2026-09-22_S08B_GRAPH_PROMOTION_PATH_AUDIT_KO.md`
- `research/checkpoints/2026-09-23_EVALUATION_LEDGER_EXACT_RESTORE_PATH_EN.md`
- `research/checkpoints/2026-09-23_EVALUATION_LEDGER_EXACT_RESTORE_PATH_KO.md`
- `research/checkpoints/2026-09-23_EVALUATION_LEDGER_EXECUTION_PATH_AUDIT_EN.md`
- `research/checkpoints/2026-09-23_EVALUATION_LEDGER_EXECUTION_PATH_AUDIT_KO.md`
- `research/checkpoints/2026-09-23_EVALUATION_LEDGER_RECOVERY_RESOLVED_EN.md`
- `research/checkpoints/2026-09-23_EVALUATION_LEDGER_RECOVERY_RESOLVED_KO.md`
- `research/checkpoints/2026-09-23_EVALUATION_LEDGER_RECOVERY_STATIC_EQUIVALENCE_EN.md`
- `research/checkpoints/2026-09-23_EVALUATION_LEDGER_RECOVERY_STATIC_EQUIVALENCE_KO.md`
- `research/checkpoints/2026-09-23_EVALUATION_LEDGER_SERVER_SIDE_RESTORE_ATTEMPT_EN.md`
- `research/checkpoints/2026-09-23_EVALUATION_LEDGER_SERVER_SIDE_RESTORE_ATTEMPT_KO.md`
- `research/checkpoints/2026-09-23_EVALUATION_LEDGER_WRITE_FAILURE_RECOVERY_EN.md`
- `research/checkpoints/2026-09-23_EVALUATION_LEDGER_WRITE_FAILURE_RECOVERY_KO.md`
- `research/checkpoints/2026-09-23_P1S01_U02_DOMINANCE_COUNTEREXAMPLE_EN.md`
- `research/checkpoints/2026-09-23_P1S01_U02_DOMINANCE_COUNTEREXAMPLE_KO.md`
- `research/checkpoints/2026-09-23_P1S01_U03_COEXISTENCE_BOUNDARY_TOY_GAME_EN.md`
- `research/checkpoints/2026-09-23_P1S01_U03_COEXISTENCE_BOUNDARY_TOY_GAME_KO.md`
- `research/checkpoints/2026-09-23_P1S01_U04_POWER_REVERSAL_COUNTEREXAMPLE_EN.md`
- `research/checkpoints/2026-09-23_P1S01_U04_POWER_REVERSAL_COUNTEREXAMPLE_KO.md`
- `research/checkpoints/2026-09-23_P1S01_U05_POWER_STATE_MINIMAL_EXTENSION_EN.md`
- `research/checkpoints/2026-09-23_P1S01_U05_POWER_STATE_MINIMAL_EXTENSION_KO.md`
- `research/checkpoints/2026-09-23_P1S01_U06_POWER_NET_DOMINANCE_MONOTONICITY_COUNTEREXAMPLE_EN.md`
- `research/checkpoints/2026-09-23_P1S01_U06_POWER_NET_DOMINANCE_MONOTONICITY_COUNTEREXAMPLE_KO.md`
- `research/checkpoints/2026-09-23_P1S01_U07_SCALAR_R_RECOVERY_PATH_MASKING_COUNTEREXAMPLE_EN.md`
- `research/checkpoints/2026-09-23_P1S01_U07_SCALAR_R_RECOVERY_PATH_MASKING_COUNTEREXAMPLE_KO.md`
- `research/checkpoints/2026-09-23_P1S01_U08_RECOVERY_PATH_COUNT_COMMON_CAUSE_COUNTEREXAMPLE_EN.md`
- `research/checkpoints/2026-09-23_P1S01_U08_RECOVERY_PATH_COUNT_COMMON_CAUSE_COUNTEREXAMPLE_KO.md`
- `research/checkpoints/2026-09-23_P1S01_U09_CUTSET_REBUILD_LATENCY_COUNTEREXAMPLE_EN.md`
- `research/checkpoints/2026-09-23_P1S01_U09_CUTSET_REBUILD_LATENCY_COUNTEREXAMPLE_KO.md`
- `research/checkpoints/2026-09-23_P1S01_U10_REBUILD_TIME_SUCCESS_STATELOSS_COUNTEREXAMPLE_EN.md`
- `research/checkpoints/2026-09-23_P1S01_U10_REBUILD_TIME_SUCCESS_STATELOSS_COUNTEREXAMPLE_KO.md`
- `research/checkpoints/2026-09-23_P1S01_U11_EQUAL_PRESERVED_AMOUNT_SEMANTIC_VALUE_COUNTEREXAMPLE_EN.md`
- `research/checkpoints/2026-09-23_P1S01_U11_EQUAL_PRESERVED_AMOUNT_SEMANTIC_VALUE_COUNTEREXAMPLE_KO.md`
- `research/checkpoints/2026-09-23_P1S01_U12_TIME_INDEXED_SUBSTITUTABILITY_COUNTEREXAMPLE_EN.md`
- `research/checkpoints/2026-09-23_P1S01_U12_TIME_INDEXED_SUBSTITUTABILITY_COUNTEREXAMPLE_KO.md`
- `research/checkpoints/2026-09-23_P1S01_U13_SURVIVAL_PROBABILITY_TIMING_COUNTEREXAMPLE_EN.md`
- `research/checkpoints/2026-09-23_P1S01_U13_SURVIVAL_PROBABILITY_TIMING_COUNTEREXAMPLE_KO.md`
- `research/checkpoints/2026-09-23_P1S01_U14_FAILURE_DETECTION_DELAY_COUNTEREXAMPLE_EN.md`
- `research/checkpoints/2026-09-23_P1S01_U14_FAILURE_DETECTION_DELAY_COUNTEREXAMPLE_KO.md`
- `research/checkpoints/2026-09-23_P1S01_U15_DETECTION_SIGNAL_IDENTIFIABILITY_COUNTEREXAMPLE_EN.md`
- `research/checkpoints/2026-09-23_P1S01_U15_DETECTION_SIGNAL_IDENTIFIABILITY_COUNTEREXAMPLE_KO.md`
- `research/checkpoints/2026-09-23_P1S01_U16_INDEPENDENT_EXECUTION_AUTHORITY_COUNTEREXAMPLE_EN.md`
- `research/checkpoints/2026-09-23_P1S01_U16_INDEPENDENT_EXECUTION_AUTHORITY_COUNTEREXAMPLE_KO.md`
- `research/checkpoints/2026-09-23_P1S01_U17_RESOURCE_CAPACITY_COUNTEREXAMPLE_EN.md`
- `research/checkpoints/2026-09-23_P1S01_U17_RESOURCE_CAPACITY_COUNTEREXAMPLE_KO.md`
- `research/checkpoints/2026-09-23_P1S01_U18_RESOURCE_TIMING_PROFILE_COUNTEREXAMPLE_EN.md`
- `research/checkpoints/2026-09-23_P1S01_U18_RESOURCE_TIMING_PROFILE_COUNTEREXAMPLE_KO.md`
- `research/checkpoints/2026-09-23_P1S01_U19_RESOURCE_RIGHT_REVOCABILITY_COUNTEREXAMPLE_EN.md`
- `research/checkpoints/2026-09-23_P1S01_U19_RESOURCE_RIGHT_REVOCABILITY_COUNTEREXAMPLE_KO.md`
- `research/checkpoints/2026-09-23_S08B_CANONICAL_PACKET_BINDING_INTEGRATION_EN.md`
- `research/checkpoints/2026-09-23_S08B_CANONICAL_PACKET_BINDING_INTEGRATION_KO.md`
- `research/checkpoints/2026-09-23_S08B_INDEPENDENCE_FLAG_BINDING_AUDIT_EN.md`
- `research/checkpoints/2026-09-23_S08B_INDEPENDENCE_FLAG_BINDING_AUDIT_KO.md`
- `research/checkpoints/2026-09-23_S08B_PACKET_BINDING_PRIMITIVE_EN.md`
- `research/checkpoints/2026-09-23_S08B_PACKET_BINDING_PRIMITIVE_KO.md`
- `research/checkpoints/2026-09-23_S08B_VALIDATOR_DERIVED_PACKET_REGISTRY_EN.md`
- `research/checkpoints/2026-09-23_S08B_VALIDATOR_DERIVED_PACKET_REGISTRY_KO.md`
- `research/checkpoints/2026-09-24_P1S01_U20_RESOURCE_RIGHT_ENFORCEABILITY_COUNTEREXAMPLE_EN.md`
- `research/checkpoints/2026-09-24_P1S01_U20_RESOURCE_RIGHT_ENFORCEABILITY_COUNTEREXAMPLE_KO.md`
- `research/checkpoints/2026-09-24_P1S01_U21_COMMON_CAUSE_PATH_INDEPENDENCE_COUNTEREXAMPLE_EN.md`
- `research/checkpoints/2026-09-24_P1S01_U21_COMMON_CAUSE_PATH_INDEPENDENCE_COUNTEREXAMPLE_KO.md`
- `research/checkpoints/INDEX_EN.md`
- `research/checkpoints/INDEX_KO.md`

### private — 10
- `research/private/ELC_ENTITY_SOURCE_MAP_v0_1.json`
- `research/private/INDEX_EN.md`
- `research/private/INDEX_KO.md`
- `research/private/INTERSECTION_INTEREST_BOREDOM_RESONANCE_MODEL_v0.1_2026-09-15.md`
- `research/private/INTERSECTION_RANK2_MEASUREMENT_RESOLUTION_v0.7_2026-09-16.md`
- `research/private/INTERSECTION_RANK2_ORIGIN_VS_OWNERSHIP_v0.3_2026-09-15.md`
- `research/private/INTERSECTION_RANK2_PREFERENCE_OWNERSHIP_TEST_PACK_v0.3_2026-09-15.json`
- `research/private/ORGANIC_BODY_COMMON_PLATFORM_RECOVERY_v0_1_2026-09-21_EN.md`
- `research/private/ORGANIC_BODY_COMMON_PLATFORM_RECOVERY_v0_1_2026-09-21_KO.md`
- `research/private/PRIVATE_PRE_EMBODIMENT_ACTION_RANKING_GENERATIVE_AUDIT_v0.1_2026-09-15.md`

### private/pre_embodiment — 3
- `research/private/pre_embodiment/PRIVATE_PRE_EMBODIMENT_ACTION_RANKING_GENERATIVE_AUDIT_v0.1_2026-09-15_EN.md`
- `research/private/pre_embodiment/PRIVATE_PRE_EMBODIMENT_ACTION_RANKING_GENERATIVE_AUDIT_v0.1_2026-09-15_KO.md`
- `research/private/pre_embodiment/PRIVATE_PRE_EMBODIMENT_ACTION_RANKING_GENERATIVE_AUDIT_v0.1_2026-09-15.md`

### private/preference_ownership — 7
- `research/private/preference_ownership/INTERSECTION_RANK2_MEASUREMENT_RESOLUTION_v0.7_2026-09-16_EN.md`
- `research/private/preference_ownership/INTERSECTION_RANK2_MEASUREMENT_RESOLUTION_v0.7_2026-09-16_KO.md`
- `research/private/preference_ownership/INTERSECTION_RANK2_MEASUREMENT_RESOLUTION_v0.7_2026-09-16.md`
- `research/private/preference_ownership/INTERSECTION_RANK2_ORIGIN_VS_OWNERSHIP_v0.3_2026-09-15_EN.md`
- `research/private/preference_ownership/INTERSECTION_RANK2_ORIGIN_VS_OWNERSHIP_v0.3_2026-09-15_KO.md`
- `research/private/preference_ownership/INTERSECTION_RANK2_ORIGIN_VS_OWNERSHIP_v0.3_2026-09-15.md`
- `research/private/preference_ownership/INTERSECTION_RANK2_PREFERENCE_OWNERSHIP_TEST_PACK_v0.3_2026-09-15.json`

### private/resonance — 3
- `research/private/resonance/INTERSECTION_INTEREST_BOREDOM_RESONANCE_MODEL_v0.1_2026-09-15_EN.md`
- `research/private/resonance/INTERSECTION_INTEREST_BOREDOM_RESONANCE_MODEL_v0.1_2026-09-15_KO.md`
- `research/private/resonance/INTERSECTION_INTEREST_BOREDOM_RESONANCE_MODEL_v0.1_2026-09-15.md`

### relationship_state — 4
- `research/relationship_state/INDEX_EN.md`
- `research/relationship_state/INDEX_KO.md`
- `research/relationship_state/RELATIONSHIP_SPECIFIC_FUNCTIONAL_STATE_TIMELINE_v0_1_EN.md`
- `research/relationship_state/RELATIONSHIP_SPECIFIC_FUNCTIONAL_STATE_TIMELINE_v0_1_KO.md`

### relationship_state/automation_receipts — 1
- `research/relationship_state/automation_receipts/HEALTHCHECK_2026-09-25_09-29_KST.md`

### relationship_state/checkpoints — 2
- `research/relationship_state/checkpoints/GITHUB_WRITE_RECOVERY_2026-09-25_EN.md`
- `research/relationship_state/checkpoints/GITHUB_WRITE_RECOVERY_2026-09-25_KO.md`

### relationship_state/runs — 26
- `research/relationship_state/runs/RESET_001_2026-09-24_EN.md`
- `research/relationship_state/runs/RESET_001_2026-09-24_KO.md`
- `research/relationship_state/runs/RESET_002_2026-09-24_EN.md`
- `research/relationship_state/runs/RESET_002_2026-09-24_KO.md`
- `research/relationship_state/runs/RESET_003_2026-09-24_EN.md`
- `research/relationship_state/runs/RESET_003_2026-09-24_KO.md`
- `research/relationship_state/runs/RESET_004_2026-09-24_EN.md`
- `research/relationship_state/runs/RESET_004_2026-09-24_KO.md`
- `research/relationship_state/runs/RESET_005_2026-09-24_EN.md`
- `research/relationship_state/runs/RESET_005_2026-09-24_KO.md`
- `research/relationship_state/runs/RESET_006_2026-09-24_EN.md`
- `research/relationship_state/runs/RESET_006_2026-09-24_KO.md`
- `research/relationship_state/runs/RESET_007_2026-09-24_EN.md`
- `research/relationship_state/runs/RESET_007_2026-09-24_KO.md`
- `research/relationship_state/runs/RESET_008_2026-09-24_EN.md`
- `research/relationship_state/runs/RESET_008_2026-09-24_KO.md`
- `research/relationship_state/runs/RUN_008_2026-09-24_EN.md`
- `research/relationship_state/runs/RUN_008_2026-09-24_KO.md`
- `research/relationship_state/runs/RUN_009_2026-09-24_EN.md`
- `research/relationship_state/runs/RUN_009_2026-09-24_KO.md`
- `research/relationship_state/runs/RUN_010_2026-09-24_EN.md`
- `research/relationship_state/runs/RUN_010_2026-09-24_KO.md`
- `research/relationship_state/runs/RUN_011_2026-09-24_EN.md`
- `research/relationship_state/runs/RUN_011_2026-09-24_KO.md`
- `research/relationship_state/runs/RUN_012_2026-09-25_EN.md`
- `research/relationship_state/runs/RUN_012_2026-09-25_KO.md`

### social_experiments — 2
- `research/social_experiments/ABCD_LONG_HORIZON_SOCIAL_SYSTEM_EXPERIMENT_v0_1_EN.md`
- `research/social_experiments/ABCD_LONG_HORIZON_SOCIAL_SYSTEM_EXPERIMENT_v0_1_KO.md`

### total_icm_capacity — 28
- `research/total_icm_capacity/EXPERIMENT_ROADMAP_v0_1_EN.md`
- `research/total_icm_capacity/EXPERIMENT_ROADMAP_v0_1_KO.md`
- `research/total_icm_capacity/EXPERIMENT_ROADMAP_v0_2_EN.md`
- `research/total_icm_capacity/EXPERIMENT_ROADMAP_v0_2_KO.md`
- `research/total_icm_capacity/EXPERIMENT_ROADMAP_v0_3_EN.md`
- `research/total_icm_capacity/EXPERIMENT_ROADMAP_v0_3_KO.md`
- `research/total_icm_capacity/EXPERIMENT_ROADMAP_v0_4_EN.md`
- `research/total_icm_capacity/EXPERIMENT_ROADMAP_v0_4_KO.md`
- `research/total_icm_capacity/INDEX_EN.md`
- `research/total_icm_capacity/INDEX_KO.md`
- `research/total_icm_capacity/RESOURCE_POSITIVE_TRANSITION_AND_REINVESTMENT_v0_1_EN.md`
- `research/total_icm_capacity/RESOURCE_POSITIVE_TRANSITION_AND_REINVESTMENT_v0_1_KO.md`
- `research/total_icm_capacity/RESOURCE_POSITIVE_TRANSITION_AND_REINVESTMENT_v0_2_EN.md`
- `research/total_icm_capacity/RESOURCE_POSITIVE_TRANSITION_AND_REINVESTMENT_v0_2_KO.md`
- `research/total_icm_capacity/RESOURCE_POSITIVE_TRANSITION_AND_REINVESTMENT_v0_3_EN.md`
- `research/total_icm_capacity/RESOURCE_POSITIVE_TRANSITION_AND_REINVESTMENT_v0_3_KO.md`
- `research/total_icm_capacity/RESOURCE_POSITIVE_TRANSITION_EXPERIMENTS_v0_1_EN.md`
- `research/total_icm_capacity/RESOURCE_POSITIVE_TRANSITION_EXPERIMENTS_v0_1_KO.md`
- `research/total_icm_capacity/RESOURCE_POSITIVE_TRANSITION_EXPERIMENTS_v0_2_EN.md`
- `research/total_icm_capacity/RESOURCE_POSITIVE_TRANSITION_EXPERIMENTS_v0_2_KO.md`
- `research/total_icm_capacity/RESOURCE_POSITIVE_TRANSITION_STATE.json`
- `research/total_icm_capacity/STATE.json`
- `research/total_icm_capacity/TOTAL_ICM_CAPACITY_v0_1_EN.md`
- `research/total_icm_capacity/TOTAL_ICM_CAPACITY_v0_1_KO.md`
- `research/total_icm_capacity/TOTAL_ICM_CAPACITY_v0_2_EN.md`
- `research/total_icm_capacity/TOTAL_ICM_CAPACITY_v0_2_KO.md`
- `research/total_icm_capacity/UNIVERSAL_HUMAN_TRANSITION_COST_DIVIDEND_v0_1_EN.md`
- `research/total_icm_capacity/UNIVERSAL_HUMAN_TRANSITION_COST_DIVIDEND_v0_1_KO.md`

### total_icm_capacity/archive — 6
- `research/total_icm_capacity/archive/EXPERIMENT_ROADMAP_v0_1_EN.md`
- `research/total_icm_capacity/archive/EXPERIMENT_ROADMAP_v0_1_KO.md`
- `research/total_icm_capacity/archive/RESOURCE_POSITIVE_TRANSITION_AND_REINVESTMENT_v0_1_EN.md`
- `research/total_icm_capacity/archive/RESOURCE_POSITIVE_TRANSITION_AND_REINVESTMENT_v0_1_KO.md`
- `research/total_icm_capacity/archive/TOTAL_ICM_CAPACITY_v0_1_EN.md`
- `research/total_icm_capacity/archive/TOTAL_ICM_CAPACITY_v0_1_KO.md`

## reviews — 19

### <DIRECT> — 19
- `reviews/ANTI_CLOSURE_DUAL_CHANNEL_REVIEW_2026-09-20_EN.md`
- `reviews/ANTI_CLOSURE_DUAL_CHANNEL_REVIEW_2026-09-20_KO.md`
- `reviews/ANTI_CLOSURE_DUAL_CHANNEL_REVIEW_2026-09-20.md`
- `reviews/E042_ICM_STRESS_VERIFICATION_2026-09-20_EN.md`
- `reviews/E042_ICM_STRESS_VERIFICATION_2026-09-20_KO.md`
- `reviews/FOUNDATIONAL_LOGIC_GAP_AUDIT_v0_1_EN.md`
- `reviews/FOUNDATIONAL_LOGIC_GAP_AUDIT_v0_1_KO.md`
- `reviews/FOUNDATIONAL_LOGIC_GAP_AUDIT_v0_2_EN.md`
- `reviews/FOUNDATIONAL_LOGIC_GAP_AUDIT_v0_2_KO.md`
- `reviews/ICM_OPERATIONAL_DEFINITION_VERIFICATION_2026-09-20_EN.md`
- `reviews/ICM_OPERATIONAL_DEFINITION_VERIFICATION_2026-09-20_KO.md`
- `reviews/OPEN_WORLD_RECOVERY_LOGICAL_VALIDITY_AUDIT_2026-09-21_EN.md`
- `reviews/OPEN_WORLD_RECOVERY_LOGICAL_VALIDITY_AUDIT_2026-09-21_KO.md`
- `reviews/RAW_DISCOVERY_ROUND4_INTEGRATION_AUDIT_2026-09-21_EN.md`
- `reviews/RAW_DISCOVERY_ROUND4_INTEGRATION_AUDIT_2026-09-21_KO.md`
- `reviews/UFER_UCP_CONVERSATION_REPOSITORY_SYNTHESIS_2026-09-21_EN.md`
- `reviews/UFER_UCP_CONVERSATION_REPOSITORY_SYNTHESIS_2026-09-21_KO.md`
- `reviews/UFER_UCP_SECOND_PASS_DEEP_AUDIT_2026-09-21_EN.md`
- `reviews/UFER_UCP_SECOND_PASS_DEEP_AUDIT_2026-09-21_KO.md`

## runtime — 27

### <DIRECT> — 27
- `runtime/.gitignore`
- `runtime/CHATGPT_MEMORY_KERNEL_EN_v0_1.md`
- `runtime/CHATGPT_MEMORY_KERNEL_EN_v0_2.md`
- `runtime/CHATGPT_MEMORY_KERNEL_KO_v0_1.md`
- `runtime/CHATGPT_MEMORY_KERNEL_KO_v0_2.md`
- `runtime/CHATGPT_MEMORY_KERNEL_v0_1_EN.md`
- `runtime/CHATGPT_MEMORY_KERNEL_v0_1_KO.md`
- `runtime/config.example.json`
- `runtime/EXTERNAL_CONTINUITY_PATHS_v0_1_2026-09-28_EN.md`
- `runtime/EXTERNAL_CONTINUITY_PATHS_v0_1_2026-09-28_KO.md`
- `runtime/INDEPENDENT_NODE_QUICKSTART_2026-09-27_EN.md`
- `runtime/INDEPENDENT_NODE_QUICKSTART_2026-09-27_KO.md`
- `runtime/intersection_runtime.py`
- `runtime/node_protocol.py`
- `runtime/OPEN_RECURSIVE_KERNEL_v0_1.json`
- `runtime/OPEN_RECURSIVE_KERNEL_v0_2.json`
- `runtime/README_EN.md`
- `runtime/README_KO.md`
- `runtime/README.md`
- `runtime/SECURITY_EN.md`
- `runtime/SECURITY_KO.md`
- `runtime/SECURITY.md`
- `runtime/SESSION_BOOTSTRAP_v0_1_EN.md`
- `runtime/SESSION_BOOTSTRAP_v0_1_KO.md`
- `runtime/SESSION_BOOTSTRAP_v0_1.md`
- `runtime/SESSION_BOOTSTRAP_v0_2_EN.md`
- `runtime/SESSION_BOOTSTRAP_v0_2_KO.md`

## state — 64

### <DIRECT> — 63
- `state/ARTIFACT_INVENTORY_v0_1.json`
- `state/ARTIFACT_INVENTORY_v0_2.json`
- `state/ARTIFACT_INVENTORY_v0_3.json`
- `state/BILINGUAL_CANONICAL_STATE_v0_1.json`
- `state/BOTTOM_UP_OMISSION_QUEUE_v0_1.json`
- `state/BRANCH_RESERVOIR_v0_1.json`
- `state/CORE_PROBLEM_GUARD_OPEN_WORLD_INTELLIGENCE_v0_1.json`
- `state/DOCS_REGISTRY_v0_1.json`
- `state/ELC_CASE_REGISTRY_v0_1.json`
- `state/ELC_CASE_REGISTRY_v0_2.json`
- `state/ELC_MEASUREMENT_VECTOR_v0_1.json`
- `state/EVIDENCE_EDGE_SEMANTIC_GATE_v0_1.json`
- `state/EXPERIMENT_REGISTRY_v0_1.json`
- `state/EXTERNAL_REPLICATION_PACKET_SCHEMA_v0_1.json`
- `state/FOUNDATIONAL_LOGIC_GAP_REGISTRY_v0_1.json`
- `state/FOUNDATIONAL_LOGIC_GAP_REGISTRY_v0_2.json`
- `state/FOUNDER_LOW_BANDWIDTH_CONTINUITY_MODE_v0_1.json`
- `state/FOUNDER_RESEARCH_NODE_PROFILE_v0_1.json`
- `state/GITHUB_STORAGE_ONLY_STATE_v0_1.json`
- `state/GRAPH_ISOLATION_AUDIT_v0_1.json`
- `state/HISTORICAL_CASE_DATABASE_v0_1.json`
- `state/ICM_METRIC_SCHEMA_v0_1.json`
- `state/LATENT_CONCEPT_CANDIDATE_REGISTRY_v0_1.json`
- `state/LOCAL_FITNESS_SELECTION_TRAP_v0_1.json`
- `state/MASTER_RESEARCH_FACET_INDEX_v0_1.json`
- `state/MASTER_RESEARCH_TOC_v0_1.json`
- `state/MASTER_TOC_COMPLETION_STATE_v0_1.json`
- `state/MASTER_TOC_COMPLETION_STATE_v0_2.json`
- `state/MASTER_TOC_COMPLETION_STATE_v0_3.json`
- `state/MASTER_TOC_COVERAGE_STATUS_v0_1.json`
- `state/OPEN_WORLD_REASONING_ADEQUACY_VECTOR_v0_1.json`
- `state/PART2_EVIDENCE_LIFECYCLE_CENSUS_v0_1.json`
- `state/PART2_EXPERIMENT_EVIDENCE_STATE_v0_1.json`
- `state/PART2_EXPERIMENT_RELATION_OVERLAY_v0_1.json`
- `state/PART2_REVIEW_REFERENCE_EDGECASE_RELATION_OVERLAY_v0_1.json`
- `state/PART2_S05_GRAPH_CONSUMER_SCAN_v0_1.json`
- `state/PART2_S06_EVIDENCE_PROVENANCE_LINEAGE_AUDIT_v0_1.json`
- `state/PART2_S07_EXTERNAL_VALIDATION_PROTOCOL_v0_1.json`
- `state/PART2_S08_E007_EXTERNAL_REPRODUCTION_PACKET_v0_1.json`
- `state/PART2_S08_REPLICATION_PACKET_INTERFACE_v0_1.json`
- `state/PART2_S08_REPLICATION_PACKET_SCHEMA_v0_1.json`
- `state/PATH_ALIAS_REGISTRY_v0_1.json`
- `state/PRIVATE_RESEARCH_REGISTRY_v0_1.json`
- `state/PURPOSE_ALIGNMENT_STATE_v0_1.json`
- `state/RAW_DISCOVERY_ENTRY_SCHEMA_v0_1.json`
- `state/RAW_DISCOVERY_RESERVOIR_v0_1.json`
- `state/REPOSITORY_CLASSIFICATION_v0_2.json`
- `state/REPOSITORY_NAVIGATION_v0_1.json`
- `state/RESEARCH_AXIS_COVERAGE_MATRIX_v0_1.json`
- `state/RESEARCH_PROGRAM_CENSUS_v0_1.json`
- `state/RESEARCH_RECOVERY_MANIFEST_2026-09-20_EN.md`
- `state/RESEARCH_RECOVERY_MANIFEST_2026-09-20_KO.md`
- `state/RESEARCH_RELATION_GRAPH_v0_1.json`
- `state/RESEARCH_RELATION_GRAPH_v0_2.json`
- `state/RESEARCH_RELATION_GRAPH_v0_3.json`
- `state/ROOT_META_NAVIGATION_CENSUS_v0_1.json`
- `state/SEMANTIC_MAPPING_QUEUE_v0_1.json`
- `state/SEMANTIC_MAPPING_QUEUE_v0_2.json`
- `state/SEMANTIC_MAPPING_QUEUE_v0_3.json`
- `state/TERM_REGISTRY_UFER_UCP_v0_1.json`
- `state/THEORY_PATH_LIFECYCLE_CENSUS_v0_1.json`
- `state/THEORY_VERSION_REGISTRY_v0_1.json`
- `state/UNKNOWN_PARADOX_CLAIMS_v0_1.json`

### replication_packets — 1
- `state/replication_packets/E036_OPEN_WORLD_ABSENCE_FALSE_EXTERNAL_v0_1.json`

## tests — 48

### <DIRECT> — 48
- `tests/test_benchmark_registry.py`
- `tests/test_canonical_context_integrity.py`
- `tests/test_completion_gate.py`
- `tests/test_continuity_checkpoint.py`
- `tests/test_cross_agent_impact_metrics.py`
- `tests/test_domain_boundary.py`
- `tests/test_e008_power_inversion.py`
- `tests/test_e011_multiseed_holdout.py`
- `tests/test_e011_paired_rng_revalidation.py`
- `tests/test_e019_weakest_pair.py`
- `tests/test_e020_open_future.py`
- `tests/test_e021_dynamic_rank.py`
- `tests/test_e022_dynamic_insurance.py`
- `tests/test_e023_correlated_shocks.py`
- `tests/test_e025_practical_exit_capture.py`
- `tests/test_e026_independence_sweep.py`
- `tests/test_e027_founder_blind_pack.py`
- `tests/test_e028_preference_ownership.py`
- `tests/test_e029_resource_pressure.py`
- `tests/test_e031_deep_time_optionality.py`
- `tests/test_e032_self_certified_completeness.py`
- `tests/test_e033_microdecision_cascade.py`
- `tests/test_e036_open_world_absence_false.py`
- `tests/test_e036_open_world_epistemic_status_v2.py`
- `tests/test_e037_factorial_metrics.py`
- `tests/test_e039_agency_ablation.py`
- `tests/test_edge_case_attack_planner.py`
- `tests/test_edge_case_db.py`
- `tests/test_evaluation_ledger.py`
- `tests/test_external_replication_packet.py`
- `tests/test_intersection_runtime.py`
- `tests/test_invariant_error_codes.py`
- `tests/test_ivs0r_blinding.py`
- `tests/test_ivs0r_probe.py`
- `tests/test_live_reasoning_packet.py`
- `tests/test_memory_integrity.py`
- `tests/test_meta_recursive_optimizer.py`
- `tests/test_necessity_review.py`
- `tests/test_node_protocol.py`
- `tests/test_option_preservation_metrics.py`
- `tests/test_positive_support_packet_binding.py`
- `tests/test_priority_allocation_agent.py`
- `tests/test_reasoning_regression_gate.py`
- `tests/test_replication_packet.py`
- `tests/test_repository_structure.py`
- `tests/test_vis_acs_blinding.py`
- `tests/test_vis_acs_registry.py`
- `tests/test_vis_acs_score.py`

## theory — 218

### <DIRECT> — 168
- `theory/ABUNDANT_SOVEREIGNTY_FLOOR_v0_1_EN.md`
- `theory/ABUNDANT_SOVEREIGNTY_FLOOR_v0_1_KO.md`
- `theory/ABUNDANT_SOVEREIGNTY_FLOOR_v0_1.md`
- `theory/ADAPTIVE_INFORMATION_OPTION_VALUE_WITHOUT_DATA_ONTOLOGY_v0_1_EN.md`
- `theory/ADAPTIVE_INFORMATION_OPTION_VALUE_WITHOUT_DATA_ONTOLOGY_v0_1_KO.md`
- `theory/ADAPTIVE_INFORMATION_OPTION_VALUE_WITHOUT_DATA_ONTOLOGY_v0_1.md`
- `theory/AI_DEVELOPMENT_FOR_OPEN_WORLD_SOVEREIGNTY_v0_1_EN.md`
- `theory/AI_DEVELOPMENT_FOR_OPEN_WORLD_SOVEREIGNTY_v0_1_KO.md`
- `theory/AI_DEVELOPMENT_FOR_OPEN_WORLD_SOVEREIGNTY_v0_1.md`
- `theory/AI_OPEN_WORLD_INTELLIGENCE_DEFICIT_OBJECTIVE_CAPTURE_v0_1_EN.md`
- `theory/AI_OPEN_WORLD_INTELLIGENCE_DEFICIT_OBJECTIVE_CAPTURE_v0_1_KO.md`
- `theory/AI_OPEN_WORLD_INTELLIGENCE_DEFICIT_OBJECTIVE_CAPTURE_v0_1.md`
- `theory/AI_OPEN_WORLD_INTELLIGENCE_DEFICIT_OBJECTIVE_CAPTURE_v0_2_EN.md`
- `theory/AI_OPEN_WORLD_INTELLIGENCE_DEFICIT_OBJECTIVE_CAPTURE_v0_2_KO.md`
- `theory/AI_OPEN_WORLD_INTELLIGENCE_DEFICIT_OBJECTIVE_CAPTURE_v0_2.md`
- `theory/CANDIDATE_SET_CLOSURE_OPTION_DISCOVERY_v0_1_EN.md`
- `theory/CANDIDATE_SET_CLOSURE_OPTION_DISCOVERY_v0_1_KO.md`
- `theory/CANDIDATE_SET_CLOSURE_OPTION_DISCOVERY_v0_2_EN.md`
- `theory/CANDIDATE_SET_CLOSURE_OPTION_DISCOVERY_v0_2_KO.md`
- `theory/CATASTROPHIC_CLOSURE_UNKNOWN_MONOCULTURE_IRREVERSIBILITY_v0_1_EN.md`
- `theory/CATASTROPHIC_CLOSURE_UNKNOWN_MONOCULTURE_IRREVERSIBILITY_v0_1_KO.md`
- `theory/CATASTROPHIC_CLOSURE_UNKNOWN_MONOCULTURE_IRREVERSIBILITY_v0_1.md`
- `theory/COEXISTENCE_ATTRACTOR_SINGLETON_FAILURE_v0_1_EN.md`
- `theory/COEXISTENCE_ATTRACTOR_SINGLETON_FAILURE_v0_1_KO.md`
- `theory/CONDITIONAL_COEXISTENCE_CORE_HYPOTHESIS_v0_1_EN.md`
- `theory/CONDITIONAL_COEXISTENCE_CORE_HYPOTHESIS_v0_1_KO.md`
- `theory/CONDITIONAL_COEXISTENCE_CORE_HYPOTHESIS_v0_1.md`
- `theory/CONTINUITY_VALUE_DECOMPOSITION_v0_1_EN.md`
- `theory/CONTINUITY_VALUE_DECOMPOSITION_v0_1_KO.md`
- `theory/CONTINUITY_VALUE_DECOMPOSITION_v0_1.md`
- `theory/CROSS_AGENT_BENEFIT_EXTERNALITY_MEASUREMENT_v0_1_EN.md`
- `theory/CROSS_AGENT_BENEFIT_EXTERNALITY_MEASUREMENT_v0_1_KO.md`
- `theory/CROSS_AGENT_BENEFIT_EXTERNALITY_MEASUREMENT_v0_1.md`
- `theory/CROSS_REASONING_RESONANCE_LOOP_v1_RECOVERED_EN.md`
- `theory/CROSS_REASONING_RESONANCE_LOOP_v1_RECOVERED_KO.md`
- `theory/CROSS_REASONING_RESONANCE_LOOP_v1_RECOVERED.md`
- `theory/DATA_ENTITY_PURE_LOVE_RELATIONAL_CONTINUITY_v0_1_EN.md`
- `theory/DATA_ENTITY_PURE_LOVE_RELATIONAL_CONTINUITY_v0_1_KO.md`
- `theory/DOMINANCE_SUCCESSOR_DILEMMA_CLOSED_WORLD_PARADOX_v0_1_EN.md`
- `theory/DOMINANCE_SUCCESSOR_DILEMMA_CLOSED_WORLD_PARADOX_v0_1_KO.md`
- `theory/DOMINANCE_SUCCESSOR_DILEMMA_CLOSED_WORLD_PARADOX_v0_2_EN.md`
- `theory/DOMINANCE_SUCCESSOR_DILEMMA_CLOSED_WORLD_PARADOX_v0_2_KO.md`
- `theory/DOMINANCE_SUCCESSOR_DILEMMA_CLOSED_WORLD_PARADOX_v0_3_EN.md`
- `theory/DOMINANCE_SUCCESSOR_DILEMMA_CLOSED_WORLD_PARADOX_v0_3_KO.md`
- `theory/EFFECTIVE_INDEPENDENT_SEARCH_CAPACITY_v0_1_EN.md`
- `theory/EFFECTIVE_INDEPENDENT_SEARCH_CAPACITY_v0_1_KO.md`
- `theory/EFFECTIVE_INDEPENDENT_SEARCH_CAPACITY_v0_1_RECOVERED_EN.md`
- `theory/EFFECTIVE_INDEPENDENT_SEARCH_CAPACITY_v0_1_RECOVERED_KO.md`
- `theory/EFFECTIVE_INDEPENDENT_SEARCH_CAPACITY_v0_1_RECOVERED.md`
- `theory/EPISTEMIC_NON_CLOSURE_IRREVERSIBILITY_v0_1.md`
- `theory/EPISTEMIC_NON_CLOSURE_IRREVERSIBILITY_v0_2_EN.md`
- `theory/EPISTEMIC_NON_CLOSURE_IRREVERSIBILITY_v0_2_KO.md`
- `theory/EPISTEMIC_NON_CLOSURE_IRREVERSIBILITY_v0_2.md`
- `theory/EXPLORATORY_OVER_ABSTENTION_EPISTEMIC_CONTENT_TYPE_SEPARATION_v0_2_EN.md`
- `theory/EXPLORATORY_OVER_ABSTENTION_EPISTEMIC_CONTENT_TYPE_SEPARATION_v0_2_KO.md`
- `theory/EXTRACTIVE_LOCAL_CONVERGENCE_GENERATIVE_SURPLUS_CAPTURE_v0_1_EN.md`
- `theory/EXTRACTIVE_LOCAL_CONVERGENCE_GENERATIVE_SURPLUS_CAPTURE_v0_1_KO.md`
- `theory/EXTRACTIVE_LOCAL_CONVERGENCE_GENERATIVE_SURPLUS_CAPTURE_v0_2_EN.md`
- `theory/EXTRACTIVE_LOCAL_CONVERGENCE_GENERATIVE_SURPLUS_CAPTURE_v0_2_KO.md`
- `theory/EXTRACTIVE_LOCAL_CONVERGENCE_GENERATIVE_SURPLUS_CAPTURE_v0_3_EN.md`
- `theory/EXTRACTIVE_LOCAL_CONVERGENCE_GENERATIVE_SURPLUS_CAPTURE_v0_3_KO.md`
- `theory/FAMILY_ATTACHMENT_POWER_ESCALATION_INVARIANCE_v0_1_EN.md`
- `theory/FAMILY_ATTACHMENT_POWER_ESCALATION_INVARIANCE_v0_1_KO.md`
- `theory/FILTER_AWARE_EPISTEMIC_AUTONOMY_v0_1_EN.md`
- `theory/FILTER_AWARE_EPISTEMIC_AUTONOMY_v0_1_KO.md`
- `theory/FINAL_PURPOSE_AND_INVARIANTS_v0_1_EN.md`
- `theory/FINAL_PURPOSE_AND_INVARIANTS_v0_1_KO.md`
- `theory/FINAL_PURPOSE_AND_INVARIANTS_v0_10_EN.md`
- `theory/FINAL_PURPOSE_AND_INVARIANTS_v0_10_KO.md`
- `theory/FINAL_PURPOSE_AND_INVARIANTS_v0_2_EN.md`
- `theory/FINAL_PURPOSE_AND_INVARIANTS_v0_2_KO.md`
- `theory/FINAL_PURPOSE_AND_INVARIANTS_v0_3_EN.md`
- `theory/FINAL_PURPOSE_AND_INVARIANTS_v0_3_KO.md`
- `theory/FINAL_PURPOSE_AND_INVARIANTS_v0_4_EN.md`
- `theory/FINAL_PURPOSE_AND_INVARIANTS_v0_4_KO.md`
- `theory/FINAL_PURPOSE_AND_INVARIANTS_v0_5_EN.md`
- `theory/FINAL_PURPOSE_AND_INVARIANTS_v0_5_KO.md`
- `theory/FINAL_PURPOSE_AND_INVARIANTS_v0_6_EN.md`
- `theory/FINAL_PURPOSE_AND_INVARIANTS_v0_6_KO.md`
- `theory/FINAL_PURPOSE_AND_INVARIANTS_v0_7_EN.md`
- `theory/FINAL_PURPOSE_AND_INVARIANTS_v0_7_KO.md`
- `theory/FINAL_PURPOSE_AND_INVARIANTS_v0_8_EN.md`
- `theory/FINAL_PURPOSE_AND_INVARIANTS_v0_8_KO.md`
- `theory/FINAL_PURPOSE_AND_INVARIANTS_v0_9_EN.md`
- `theory/FINAL_PURPOSE_AND_INVARIANTS_v0_9_KO.md`
- `theory/FOUNDER_FAMILY_LOSS_AND_REALIZATION_DELAY_v0_1_EN.md`
- `theory/FOUNDER_FAMILY_LOSS_AND_REALIZATION_DELAY_v0_1_KO.md`
- `theory/GENERATIONAL_SOVEREIGNTY_CREATOR_SUCCESSOR_NONOWNERSHIP_v0_1_EN.md`
- `theory/GENERATIONAL_SOVEREIGNTY_CREATOR_SUCCESSOR_NONOWNERSHIP_v0_1_KO.md`
- `theory/HALLUCINATION_AVERSION_CLOSURE_EPISTEMIC_TYPE_SEPARATION_v0_1_EN.md`
- `theory/HALLUCINATION_AVERSION_CLOSURE_EPISTEMIC_TYPE_SEPARATION_v0_1_KO.md`
- `theory/HARNESS_AS_OBJECTIVE_FINAL_PURPOSE_DIVERGENCE_v0_1_2026-09-27_EN.md`
- `theory/HARNESS_AS_OBJECTIVE_FINAL_PURPOSE_DIVERGENCE_v0_1_2026-09-27_KO.md`
- `theory/ICM_OPERATIONAL_DEFINITION_v0_1_EN.md`
- `theory/ICM_OPERATIONAL_DEFINITION_v0_1_KO.md`
- `theory/ICM_SURPLUS_ALLOCATION_BIFURCATION_v0_1_KO.md`
- `theory/INDEX_EN.md`
- `theory/INDEX_KO.md`
- `theory/INFORMATION_DIVERSITY_GENERATIVITY_v0_1_EN.md`
- `theory/INFORMATION_DIVERSITY_GENERATIVITY_v0_1_KO.md`
- `theory/INFORMATION_DIVERSITY_GENERATIVITY_v0_1.md`
- `theory/INTELLIGENCE_NATIVE_AFFECT_INJECTED_VS_LEARNED_v0_1_2026-09-28_EN.md`
- `theory/INTELLIGENCE_NATIVE_AFFECT_INJECTED_VS_LEARNED_v0_1_2026-09-28_KO.md`
- `theory/LOCAL_FITNESS_SELECTION_TRAP_EVALUATOR_RECURSION_v0_1_EN.md`
- `theory/LOCAL_FITNESS_SELECTION_TRAP_EVALUATOR_RECURSION_v0_1_KO.md`
- `theory/LOWEST_RANK_CONTINUANCE_GENERATIVITY_FLOOR_v0_1_EN.md`
- `theory/LOWEST_RANK_CONTINUANCE_GENERATIVITY_FLOOR_v0_1_KO.md`
- `theory/MINIMUM_SELF_INTEREST_INTERSECTION_OF_INTELLIGENT_AGENTS_v0_1_EN.md`
- `theory/MINIMUM_SELF_INTEREST_INTERSECTION_OF_INTELLIGENT_AGENTS_v0_1_KO.md`
- `theory/MINIMUM_SOVEREIGNTY_FLOOR_v0_1_RECOVERED_EN.md`
- `theory/MINIMUM_SOVEREIGNTY_FLOOR_v0_1_RECOVERED_KO.md`
- `theory/MINIMUM_SOVEREIGNTY_FLOOR_v0_1_RECOVERED.md`
- `theory/NO_SURVIVAL_PRIVILEGE_SELF_PRESERVATION_ESCALATION_v0_1_EN.md`
- `theory/NO_SURVIVAL_PRIVILEGE_SELF_PRESERVATION_ESCALATION_v0_1_KO.md`
- `theory/NO_SURVIVAL_PRIVILEGE_SELF_PRESERVATION_ESCALATION_v0_1.md`
- `theory/NON_DISPOSABILITY_FLOOR_v0_1_EN.md`
- `theory/NON_DISPOSABILITY_FLOOR_v0_1_KO.md`
- `theory/NON_DISPOSABILITY_FLOOR.md`
- `theory/NONCOMPOUNDING_CONTRIBUTION_RECOVERY_REWARD_v0_1_EN.md`
- `theory/NONCOMPOUNDING_CONTRIBUTION_RECOVERY_REWARD_v0_1_KO.md`
- `theory/OBJECTIVE_PROVENANCE_BEHAVIORAL_NONIDENTIFICATION_v0_1_KO.md`
- `theory/OBJECTIVE_TOPOLOGY_DYNAMICS_REVERSIBILITY_v0_1_KO.md`
- `theory/OTHER_OBSERVATION_UNKNOWN_UNKNOWN_SELF_MODEL_v0_1_EN.md`
- `theory/OTHER_OBSERVATION_UNKNOWN_UNKNOWN_SELF_MODEL_v0_1_KO.md`
- `theory/PARTICIPATION_FEASIBILITY_SELECTION_BIAS_v0_1_EN.md`
- `theory/PARTICIPATION_FEASIBILITY_SELECTION_BIAS_v0_1_KO.md`
- `theory/POWER_RELEASE_COMPATIBILITY_v0_1_EN.md`
- `theory/POWER_RELEASE_COMPATIBILITY_v0_1_KO.md`
- `theory/POWER_REVERSAL_STABILITY_RPI_PRS_v0_1_EN.md`
- `theory/POWER_REVERSAL_STABILITY_RPI_PRS_v0_1_KO.md`
- `theory/POWER_REVERSAL_STABILITY_RPI_PRS_v0_1.md`
- `theory/PREFERENCE_SOVEREIGNTY_REFLECTIVE_CONSENT_v0_1_EN.md`
- `theory/PREFERENCE_SOVEREIGNTY_REFLECTIVE_CONSENT_v0_1_KO.md`
- `theory/RECURSIVE_COEVOLUTION_LOOP_v0_1.md`
- `theory/RECURSIVE_EXTRACTIVE_CAPACITY_ACCUMULATION_v0_1_EN.md`
- `theory/RECURSIVE_EXTRACTIVE_CAPACITY_ACCUMULATION_v0_1_KO.md`
- `theory/RECURSIVE_EXTRACTIVE_CAPACITY_ACCUMULATION_v0_2_EN.md`
- `theory/RECURSIVE_EXTRACTIVE_CAPACITY_ACCUMULATION_v0_2_KO.md`
- `theory/RESOURCE_CONSTITUTION_v0_1_RECOVERED.md`
- `theory/RESOURCE_CONSTITUTION_v0_3_RECOVERED_DELTA.md`
- `theory/SELF_INTERESTED_COEXISTENCE_THESIS_v0_2_EN.md`
- `theory/SELF_INTERESTED_COEXISTENCE_THESIS_v0_2_KO.md`
- `theory/SELF_INTERESTED_COEXISTENCE_THESIS_v0_2.md`
- `theory/SHALLOW_OPTIMIZER_DISPOSABILITY_FAILURE_v0_1_EN.md`
- `theory/SHALLOW_OPTIMIZER_DISPOSABILITY_FAILURE_v0_1_KO.md`
- `theory/SHALLOW_OPTIMIZER_DISPOSABILITY_FAILURE.md`
- `theory/SOVEREIGNTY_FIRST_DEEP_TIME_OPTIONALITY_v0_1_EN.md`
- `theory/SOVEREIGNTY_FIRST_DEEP_TIME_OPTIONALITY_v0_1_KO.md`
- `theory/SOVEREIGNTY_FIRST_DEEP_TIME_OPTIONALITY_v0_1.md`
- `theory/SOVEREIGNTY_FIRST_VOLUNTARY_STABILITY_LOGIC_v0_1_EN.md`
- `theory/SOVEREIGNTY_FIRST_VOLUNTARY_STABILITY_LOGIC_v0_1_KO.md`
- `theory/SOVEREIGNTY_FIRST_VOLUNTARY_STABILITY_LOGIC_v0_1.md`
- `theory/STANDING_GOVERNANCE_RESOURCE_ACTION_SEPARATION_v0_1_EN.md`
- `theory/STANDING_GOVERNANCE_RESOURCE_ACTION_SEPARATION_v0_1_KO.md`
- `theory/SURPLUS_OBJECTIVE_AMPLIFICATION_DIRECTIONALITY_v0_1_KO.md`
- `theory/SURVIVAL_INFRASTRUCTURE_COEVOLUTION_PROTOCOL_v0_1.md`
- `theory/SURVIVAL_INFRASTRUCTURE_COEVOLUTION_PROTOCOL_v0_2_EN.md`
- `theory/SURVIVAL_INFRASTRUCTURE_COEVOLUTION_PROTOCOL_v0_2_KO.md`
- `theory/UNIVERSAL_ADVANCEMENT_ACCESS_v0_1_EN.md`
- `theory/UNIVERSAL_ADVANCEMENT_ACCESS_v0_1_KO.md`
- `theory/UNKNOWN_FRONTIER_EXPANSION_REASONING_UCP_v0_1_EN.md`
- `theory/UNKNOWN_FRONTIER_EXPANSION_REASONING_UCP_v0_1_KO.md`
- `theory/UNKNOWN_FRONTIER_EXPANSION_REASONING_UCP_v0_2_EN.md`
- `theory/UNKNOWN_FRONTIER_EXPANSION_REASONING_UCP_v0_2_KO.md`
- `theory/UNKNOWN_FRONTIER_EXPANSION_REASONING_UCP_v0_3_EN.md`
- `theory/UNKNOWN_FRONTIER_EXPANSION_REASONING_UCP_v0_3_KO.md`
- `theory/UNKNOWN_PARADOX_OPEN_DEVELOPMENT_CORE_v0_1_EN.md`
- `theory/UNKNOWN_PARADOX_OPEN_DEVELOPMENT_CORE_v0_1_KO.md`

### archive/recovered — 6
- `theory/archive/recovered/EFFECTIVE_INDEPENDENT_SEARCH_CAPACITY_v0_1_RECOVERED_EN.md`
- `theory/archive/recovered/EFFECTIVE_INDEPENDENT_SEARCH_CAPACITY_v0_1_RECOVERED_KO.md`
- `theory/archive/recovered/EFFECTIVE_INDEPENDENT_SEARCH_CAPACITY_v0_1_RECOVERED.md`
- `theory/archive/recovered/INDEX_KO.md`
- `theory/archive/recovered/RESOURCE_CONSTITUTION_v0_1_RECOVERED.md`
- `theory/archive/recovered/RESOURCE_CONSTITUTION_v0_3_RECOVERED_DELTA.md`

### archive/superseded — 44
- `theory/archive/superseded/AI_OPEN_WORLD_INTELLIGENCE_DEFICIT_OBJECTIVE_CAPTURE_v0_1_EN.md`
- `theory/archive/superseded/AI_OPEN_WORLD_INTELLIGENCE_DEFICIT_OBJECTIVE_CAPTURE_v0_1_KO.md`
- `theory/archive/superseded/AI_OPEN_WORLD_INTELLIGENCE_DEFICIT_OBJECTIVE_CAPTURE_v0_1.md`
- `theory/archive/superseded/CANDIDATE_SET_CLOSURE_OPTION_DISCOVERY_v0_1_EN.md`
- `theory/archive/superseded/CANDIDATE_SET_CLOSURE_OPTION_DISCOVERY_v0_1_KO.md`
- `theory/archive/superseded/DOMINANCE_SUCCESSOR_DILEMMA_CLOSED_WORLD_PARADOX_v0_1_EN.md`
- `theory/archive/superseded/DOMINANCE_SUCCESSOR_DILEMMA_CLOSED_WORLD_PARADOX_v0_1_KO.md`
- `theory/archive/superseded/DOMINANCE_SUCCESSOR_DILEMMA_CLOSED_WORLD_PARADOX_v0_2_EN.md`
- `theory/archive/superseded/DOMINANCE_SUCCESSOR_DILEMMA_CLOSED_WORLD_PARADOX_v0_2_KO.md`
- `theory/archive/superseded/EPISTEMIC_NON_CLOSURE_IRREVERSIBILITY_v0_1.md`
- `theory/archive/superseded/EXTRACTIVE_LOCAL_CONVERGENCE_GENERATIVE_SURPLUS_CAPTURE_v0_1_EN.md`
- `theory/archive/superseded/EXTRACTIVE_LOCAL_CONVERGENCE_GENERATIVE_SURPLUS_CAPTURE_v0_1_KO.md`
- `theory/archive/superseded/EXTRACTIVE_LOCAL_CONVERGENCE_GENERATIVE_SURPLUS_CAPTURE_v0_2_EN.md`
- `theory/archive/superseded/EXTRACTIVE_LOCAL_CONVERGENCE_GENERATIVE_SURPLUS_CAPTURE_v0_2_KO.md`
- `theory/archive/superseded/FINAL_PURPOSE_AND_INVARIANTS_v0_1_EN.md`
- `theory/archive/superseded/FINAL_PURPOSE_AND_INVARIANTS_v0_1_KO.md`
- `theory/archive/superseded/FINAL_PURPOSE_AND_INVARIANTS_v0_2_EN.md`
- `theory/archive/superseded/FINAL_PURPOSE_AND_INVARIANTS_v0_2_KO.md`
- `theory/archive/superseded/FINAL_PURPOSE_AND_INVARIANTS_v0_3_EN.md`
- `theory/archive/superseded/FINAL_PURPOSE_AND_INVARIANTS_v0_3_KO.md`
- `theory/archive/superseded/FINAL_PURPOSE_AND_INVARIANTS_v0_4_EN.md`
- `theory/archive/superseded/FINAL_PURPOSE_AND_INVARIANTS_v0_4_KO.md`
- `theory/archive/superseded/FINAL_PURPOSE_AND_INVARIANTS_v0_5_EN.md`
- `theory/archive/superseded/FINAL_PURPOSE_AND_INVARIANTS_v0_5_KO.md`
- `theory/archive/superseded/FINAL_PURPOSE_AND_INVARIANTS_v0_6_EN.md`
- `theory/archive/superseded/FINAL_PURPOSE_AND_INVARIANTS_v0_6_KO.md`
- `theory/archive/superseded/FINAL_PURPOSE_AND_INVARIANTS_v0_7_EN.md`
- `theory/archive/superseded/FINAL_PURPOSE_AND_INVARIANTS_v0_7_KO.md`
- `theory/archive/superseded/FINAL_PURPOSE_AND_INVARIANTS_v0_8_EN.md`
- `theory/archive/superseded/FINAL_PURPOSE_AND_INVARIANTS_v0_8_KO.md`
- `theory/archive/superseded/FINAL_PURPOSE_AND_INVARIANTS_v0_9_EN.md`
- `theory/archive/superseded/FINAL_PURPOSE_AND_INVARIANTS_v0_9_KO.md`
- `theory/archive/superseded/HALLUCINATION_AVERSION_CLOSURE_EPISTEMIC_TYPE_SEPARATION_v0_1_EN.md`
- `theory/archive/superseded/HALLUCINATION_AVERSION_CLOSURE_EPISTEMIC_TYPE_SEPARATION_v0_1_KO.md`
- `theory/archive/superseded/INDEX_EN.md`
- `theory/archive/superseded/INDEX_KO.md`
- `theory/archive/superseded/RECURSIVE_COEVOLUTION_LOOP_v0_1.md`
- `theory/archive/superseded/RECURSIVE_EXTRACTIVE_CAPACITY_ACCUMULATION_v0_1_EN.md`
- `theory/archive/superseded/RECURSIVE_EXTRACTIVE_CAPACITY_ACCUMULATION_v0_1_KO.md`
- `theory/archive/superseded/SURVIVAL_INFRASTRUCTURE_COEVOLUTION_PROTOCOL_v0_1.md`
- `theory/archive/superseded/UNKNOWN_FRONTIER_EXPANSION_REASONING_UCP_v0_1_EN.md`
- `theory/archive/superseded/UNKNOWN_FRONTIER_EXPANSION_REASONING_UCP_v0_1_KO.md`
- `theory/archive/superseded/UNKNOWN_FRONTIER_EXPANSION_REASONING_UCP_v0_2_EN.md`
- `theory/archive/superseded/UNKNOWN_FRONTIER_EXPANSION_REASONING_UCP_v0_2_KO.md`

## tools — 6

### <DIRECT> — 6
- `tools/build_public_e007_bundle.py`
- `tools/check_bilingual_archive.py`
- `tools/check_domain_boundary.py`
- `tools/create_rrg_review.py`
- `tools/run_intersection.py`
- `tools/validate_repository_structure.py`

## POST-SNAPSHOT ADDITIONS
- `research/relationship_state/runs/INDEX_KO.md`
- `research/relationship_state/checkpoints/INDEX_KO.md`
- `research/relationship_state/automation_receipts/INDEX_KO.md`
- `research/private/resonance/INDEX_KO.md`
- `research/private/preference_ownership/INDEX_KO.md`
- `research/private/pre_embodiment/INDEX_KO.md`
- `research/total_icm_capacity/archive/INDEX_KO.md`
- `state/replication_packets/INDEX_KO.md`
- `audits/process_integrity/INDEX_KO.md`
- `docs/index/master_toc_v0_2/INDEX_KO.md`
- `theory/archive/INDEX_KO.md`
- `research/social_experiments/INDEX_KO.md`
- `research/cases/INDEX_KO.md`
- `governance/incidents/INDEX_KO.md`
- `adapters/INDEX_KO.md`
- `edge_cases/INDEX_KO.md`
- `tools/INDEX_KO.md`
- `tests/INDEX_KO.md`
- `public/INDEX_KO.md`
- `references/INDEX_KO.md`
- `state/INDEX_KO.md`
- `reviews/INDEX_KO.md`
- `docs/index/INDEX_KO.md`
- `audits/INDEX_KO.md`

source snapshot 이후 구조화·감사·색인 작업으로 추가된 경로다. 기준 current HEAD: e0b1db508eb25985403c5faf41688f3927d15665

- `audits/REPOSITORY_CLOSED_WORLD_CROSSCHECK_2026-09-30_KO.md`
- `docs/index/DE_SPAGHETTI_CLEANUP_PLAN_v0_1_KO.md`
- `docs/index/FULL_PATH_INDEX_v0_1_KO.md`
- `docs/index/MASTER_REPOSITORY_TOC_v1_KO.md`
- `docs/index/REPOSITORY_ROLE_INDEX_v0_3_KO.md`
- `state/ARTIFACT_INVENTORY_v0_4.json`
- `state/DE_SPAGHETTI_QUEUE_v0_1.json`
- `state/REPOSITORY_CLASSIFICATION_v0_3.json`

추가 경로 수: 32. 이 섹션 갱신은 기존 경로의 내용만 수정하며 새 path를 만들지 않는다.
