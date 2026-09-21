# Master Research TOC v0.2 — Part 4/5: Runtime, Engine, Tests, Tools, and Public Reproducibility — English Original 2
### 2026-09-21

Status: **ACTIVE STRUCTURAL COVERAGE SHARD / DISCOVERY-FIRST / NOT SEMANTICALLY EXHAUSTIVE**

This is one of five shards used to prevent overload in the former monolithic TOC. It exposes every repository path in scope and marks whether the path is directly named in `MASTER_RESEARCH_TOC_v0_1_KO.md`.

- Scope: `runtime`, `engine`, `tests`, `tools`, `.github`, `public`
- Current paths: **117**
- [R] directly referenced by v0.1: **18**
- [U] not directly referenced by v0.1: **99**

Important: **[U] does not mean semantic omission or error.** It only means the literal path is absent from the v0.1 TOC text; aliases, parent indexes, or version lineages may already cover it indirectly. Likewise, [R] does not mean the content is sufficient.

## Questions for this shard
1. Which artifacts are current canon, hypotheses, experiments, results, counterexamples, history, or pointers?
2. Which files duplicate, supersede, attack, support, or operationalize the same semantic unit?
3. Which independent research axes, failure modes, or measurement dimensions were hidden from the TOC?
4. Which axes are thin, stub-only, or missing substantive content?
5. Which duplicates, misplaced artifacts, or stale pointers can later be quarantined without losing provenance?

## Full path index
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

## Next gate
This list is a **discovery reservoir**. Phase 1B must read [U] entries and ambiguous [R] entries as semantic units and classify them as `CANON / KEEP / MODIFY / HOLD / HISTORICAL / POINTER / CONTENT_GAP / UNCLASSIFIED_OPEN`. Weak evidence alone is not a deletion criterion.
