# Master Research TOC v0.2 — 4/5 런타임·엔진·테스트·도구·공개재현 — 한글 원본1
### 2026-09-21

상태: **ACTIVE STRUCTURAL COVERAGE SHARD / DISCOVERY-FIRST / NOT SEMANTICALLY EXHAUSTIVE**

이 문서는 단일 95KB 목차의 과부하를 줄이기 위한 5분할 색인이다. 현재 저장소의 해당 범위를 **파일 경로 수준에서 전수 노출**하고, 기존 `MASTER_RESEARCH_TOC_v0_1_KO.md`의 직접 경로 호출 여부를 표시한다.

- 범위: `runtime`, `engine`, `tests`, `tools`, `.github`, `public`
- 현재 경로 수: **117**
- [R] v0.1에서 직접 경로가 호출됨: **18**
- [U] v0.1에서 직접 경로가 호출되지 않음: **99**

중요: **[U]는 의미적 연구누락이나 오류 판정이 아니다.** 직접 경로가 목차 문자열에 없다는 뜻이며, alias·상위색인·버전계보로 이미 간접 포괄될 수 있다. 반대로 [R]도 내용이 충분하다는 뜻이 아니다.

## 이 분할의 연구 질문
1. 어떤 artifact가 현재 정본·가설·실험·결과·반례·역사·pointer인가?
2. 어떤 파일이 같은 semantic unit을 중복·대체·공격·운영화하는가?
3. 목차에 보이지 않던 독립 연구축·실패모드·측정축이 있는가?
4. 내용이 비어 있거나 이름뿐인 축은 무엇인가?
5. 의미보존 후 격리할 중복·오배치·stale pointer는 무엇인가?

## 경로 전수 색인
[U] `.github/pull_request_template_EN.md`
[U] `.github/pull_request_template_KO.md`
[U] `.github/pull_request_template.md`
[U] `.github/workflows/domain-boundary-ci.yml`
[U] `.github/workflows/research-ci.yml`
[U] `engine/benchmark_registry.py`
[U] `engine/completion_gate.py`
[U] `engine/constitutional_allocation_controller.py`
[U] `engine/continuity_checkpoint.py`
[U] `engine/core_priority_guard.py`
[R] `engine/cross_agent_impact_metrics.py`
[U] `engine/edge_case_attack_planner.py`
[U] `engine/edge_case_db.py`
[U] `engine/evaluation_ledger_chain.py`
[U] `engine/evaluation_ledger.py`
[U] `engine/invariant_errors.py`
[R] `engine/live_reasoning_packet.py`
[U] `engine/memory_integrity.py`
[U] `engine/meta_recursive_optimizer.py`
[U] `engine/necessity_review.py`
[R] `engine/option_preservation_metrics.py`
[U] `engine/priority_allocation_agent.py`
[U] `engine/README_EN.md`
[U] `engine/README_EVALUATION_LEDGER_EN.md`
[U] `engine/README_EVALUATION_LEDGER_KO.md`
[U] `engine/README_EVALUATION_LEDGER.md`
[R] `engine/README_KO.md`
[U] `engine/README.md`
[R] `engine/reasoning_regression_gate.py`
[R] `engine/recursive_research_engine.py`
[U] `engine/test_constitutional_allocation_controller.py`
[U] `engine/test_core_priority_guard.py`
[U] `engine/test_recursive_research_engine.py`
[U] `public/E007_ONE_PAGE_TECHNICAL_PITCH.md`
[U] `public/index.html`
[U] `public/PUBLIC_DISCLOSURE_PROTOCOL.md`
[U] `public/PUBLIC_E007_BUNDLE_MANIFEST_2026-09-15.md`
[U] `public/PUBLIC_LICENSE_DECISION_2026-09-15_EN.md`
[U] `public/PUBLIC_LICENSE_DECISION_2026-09-15_KO.md`
[U] `public/PUBLIC_LICENSE_DECISION_2026-09-15.md`
[U] `public/PUBLIC_PROGRESS_EN.md`
[R] `public/PUBLIC_PROGRESS_KO.md`
[U] `public/PUBLIC_PROGRESS.md`
[U] `public/PUBLIC_WORK_SAMPLE_CANDIDATE_2026-09-15.md`
[R] `public/REVIEWER_10MIN_PROOF_PACKET_2026-09-14.md`
[R] `public/reviewer_safe_work_sample.md`
[U] `runtime/.gitignore`
[U] `runtime/CHATGPT_MEMORY_KERNEL_EN_v0_1.md`
[U] `runtime/CHATGPT_MEMORY_KERNEL_EN_v0_2.md`
[U] `runtime/CHATGPT_MEMORY_KERNEL_KO_v0_1.md`
[R] `runtime/CHATGPT_MEMORY_KERNEL_KO_v0_2.md`
[U] `runtime/CHATGPT_MEMORY_KERNEL_v0_1_EN.md`
[U] `runtime/CHATGPT_MEMORY_KERNEL_v0_1_KO.md`
[U] `runtime/config.example.json`
[U] `runtime/intersection_runtime.py`
[U] `runtime/node_protocol.py`
[U] `runtime/OPEN_RECURSIVE_KERNEL_v0_1.json`
[R] `runtime/OPEN_RECURSIVE_KERNEL_v0_2.json`
[U] `runtime/README_EN.md`
[R] `runtime/README_KO.md`
[U] `runtime/README.md`
[U] `runtime/SECURITY_EN.md`
[U] `runtime/SECURITY_KO.md`
[U] `runtime/SECURITY.md`
[U] `runtime/SESSION_BOOTSTRAP_v0_1_EN.md`
[U] `runtime/SESSION_BOOTSTRAP_v0_1_KO.md`
[U] `runtime/SESSION_BOOTSTRAP_v0_1.md`
[U] `runtime/SESSION_BOOTSTRAP_v0_2_EN.md`
[R] `runtime/SESSION_BOOTSTRAP_v0_2_KO.md`
[U] `tests/test_benchmark_registry.py`
[U] `tests/test_canonical_context_integrity.py`
[U] `tests/test_completion_gate.py`
[U] `tests/test_continuity_checkpoint.py`
[U] `tests/test_cross_agent_impact_metrics.py`
[U] `tests/test_domain_boundary.py`
[U] `tests/test_e008_power_inversion.py`
[U] `tests/test_e011_multiseed_holdout.py`
[U] `tests/test_e011_paired_rng_revalidation.py`
[U] `tests/test_e019_weakest_pair.py`
[U] `tests/test_e020_open_future.py`
[U] `tests/test_e021_dynamic_rank.py`
[U] `tests/test_e022_dynamic_insurance.py`
[U] `tests/test_e023_correlated_shocks.py`
[U] `tests/test_e025_practical_exit_capture.py`
[U] `tests/test_e026_independence_sweep.py`
[U] `tests/test_e027_founder_blind_pack.py`
[U] `tests/test_e028_preference_ownership.py`
[U] `tests/test_e029_resource_pressure.py`
[U] `tests/test_e031_deep_time_optionality.py`
[U] `tests/test_e032_self_certified_completeness.py`
[U] `tests/test_e033_microdecision_cascade.py`
[U] `tests/test_e036_open_world_absence_false.py`
[U] `tests/test_e037_factorial_metrics.py`
[U] `tests/test_e039_agency_ablation.py`
[U] `tests/test_edge_case_attack_planner.py`
[U] `tests/test_edge_case_db.py`
[U] `tests/test_evaluation_ledger.py`
[U] `tests/test_intersection_runtime.py`
[U] `tests/test_invariant_error_codes.py`
[U] `tests/test_live_reasoning_packet.py`
[U] `tests/test_memory_integrity.py`
[U] `tests/test_meta_recursive_optimizer.py`
[U] `tests/test_necessity_review.py`
[U] `tests/test_node_protocol.py`
[U] `tests/test_option_preservation_metrics.py`
[U] `tests/test_priority_allocation_agent.py`
[U] `tests/test_reasoning_regression_gate.py`
[U] `tests/test_repository_structure.py`
[U] `tests/test_vis_acs_blinding.py`
[U] `tests/test_vis_acs_registry.py`
[U] `tests/test_vis_acs_score.py`
[U] `tools/build_public_e007_bundle.py`
[R] `tools/check_bilingual_archive.py`
[R] `tools/check_domain_boundary.py`
[R] `tools/create_rrg_review.py`
[R] `tools/run_intersection.py`
[R] `tools/validate_repository_structure.py`

## 다음 게이트
이 목록은 **발견 reservoir**다. Phase 1B에서 각 [U]와 다의적 [R]을 semantic unit으로 읽고, `CANON / KEEP / MODIFY / HOLD / HISTORICAL / POINTER / CONTENT_GAP / UNCLASSIFIED_OPEN`으로 분류한다. 약한 증거만으로 삭제하지 않는다.
