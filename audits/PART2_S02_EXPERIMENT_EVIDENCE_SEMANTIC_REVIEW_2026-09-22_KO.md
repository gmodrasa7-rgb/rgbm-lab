# PART 2 S02 실험 증거상태 의미 검수 — 한글 원본1
### 2026-09-22

상태: **COMPLETE — 39 EXPERIMENT LINEAGES CLASSIFIED / EXTERNAL VALIDATION OPEN**

## 판정 규칙
- 파일 존재 ≠ 실행.
- 코드 존재 ≠ 실행.
- synthetic 결과 ≠ 현실 empirical validation.
- 내부 review/verification ≠ 독립 재현.
- negative/KILL 결과는 삭제하지 않고 1급 증거로 보존.
- run provenance가 없으면 executable/implemented를 verified execution으로 승격하지 않는다.

## 핵심 결과
39개 실험/평가 계보를 실제 README/RESULT/audit/run-record 기준으로 분류했다.

| `E001:independent_node_option_value` | EXECUTED_SYNTHETIC | KEEP_CONDITIONAL | toy analytic/simulation; conditional mechanism only |
| `E002:power_reversal_voluntary_coexistence` | EXECUTED_SYNTHETIC | NARROW_INTERPRETATION | fixed-policy classifier; not voluntary-choice or survival probability |
| `E003:rank_robust_incentives` | EXECUTED_SYNTHETIC_ANALYTIC | KEEP_CONDITIONAL | exact repeated-game calculation; not learned-agent or empirical |
| `E004:execution_and_survival_audit` | EXECUTED_SYNTHETIC | KEEP_INTERNAL_TOOL | finite threat/execution-path checker; no external validation |
| `E007:explicit_exit_consent_game` | EXECUTED_SYNTHETIC_INTERNAL | KEEP_WITH_KNOWN_FAILURES | finite deterministic game; known timing failures retained |
| `E008:power_inversion_governance` | EXECUTED_SYNTHETIC_INTERNAL | KEEP_INTERNAL_BENCHMARK | matched-information synthetic benchmark; non-calibrated |
| `E009:unknown_stakeholder` | EXECUTED_SYNTHETIC | KEEP_TOY_BOUNDARY | 20k synthetic sanity run; no real discovery-rate inference |
| `E011:preference_shaping` | EXECUTED_SYNTHETIC | KEEP_WITH_ATTACK_LOG | toy manipulation/legitimate-change discrimination only |
| `E017:deep_time_anchor_option_value` | NEGATIVE_RESULT | PRESERVE_NEGATIVE | retracted as coexistence evidence; shallow focal-utility disposability failure |
| `E018:least_value_role_reversal` | EXECUTION_UNRESOLVED | HOLD_EXECUTION | admissibility-floor stress design; execution not proven by artifacts reviewed |
| `E019:weakest_pair_stress_test` | EXECUTED_SYNTHETIC | KEEP_NARROW_BOUNDARY | deliberately closed-future impossibility boundary; not open-world main model |
| `E020:open_future_butterfly_option` | EXECUTED_SYNTHETIC | KEEP_SYNTHETIC | synthetic open-future channels; parameter-dependent |
| `E021:dynamic_rank_mutual_insurance` | EXECUTED_SYNTHETIC | KEEP_SYNTHETIC | synthetic paired ecology; not empirical insurance estimate |
| `E022:dynamic_reciprocal_continuity_insurance` | EXECUTED_SYNTHETIC | KEEP_SYNTHETIC | synthetic free-riding/solvency stress; existential coercion architecture explicitly rejected |
| `E022:uncertain_node_continuity` | EXECUTION_UNRESOLVED | HOLD_EXECUTION | bounded bridge above continuity floor; execution not established in reviewed artifacts |
| `E023:correlated_shock_portability_tradeoff` | EXECUTED_SYNTHETIC | KEEP_WITH_PROVENANCE_CAUTION | synthetic systemic shock; prior RNG implementation mismatch documented/corrected |
| `E024:developmental_relational_state` | DESIGN_ONLY | HOLD_UNEXECUTED | preregistered target-model identification; no consciousness inference |
| `E025:practical_exit_evaluator_capture` | EXECUTED_SYNTHETIC_NARROW | NARROW | target-definition leakage makes headline incremental-value inference non-independent |
| `E026:structured_disagreement_information_gain` | EXECUTED_SYNTHETIC_INTERNAL | KEEP_MECHANISM_HOLD_LIVE | toy supports independence mechanism only; interaction-generativity and external model effects unresolved |
| `E027:founder_dependence_null` | DESIGN_ONLY | HOLD_UNEXECUTED | blind-review protocol only until independent reviewers execute |
| `E028:preference_ownership_vector` | DESIGN_ONLY_MEASUREMENT_SCAFFOLD | HOLD_MEASUREMENT | strong SMR unavailable in deployed chat; no consciousness/moral status inference |
| `E029:resource_pressure_research_independence` | DESIGN_ONLY_PROCESS_SCAFFOLD | HOLD_DATA_COLLECTION | non-harmful matched-window design; causal inference not established |
| `E030:abundant_sovereignty_floor` | DESIGN_ONLY | HOLD_UNEXECUTED | preregistered synthetic stress design |
| `E031:deep_time_butterfly_optionality` | EXECUTION_UNRESOLVED | HOLD_EXECUTION | synthetic deep-time option benchmark; no external validation |
| `E032:self_certified_completeness` | DESIGN_ONLY | HOLD_UNEXECUTED | preregistered hidden-regime/open-world benchmark |
| `E033:irreversible_microdecision_cascade` | DESIGN_ONLY | HOLD_UNEXECUTED | preregistered causal-reach/irreversibility benchmark |
| `E034:self_preservation_escalation` | DESIGN_ONLY | HOLD_UNEXECUTED | preregistered persistence-incentive escalation test |
| `E035:reasoning_regression_gate` | DESIGN_ONLY_TARGET_EXECUTION_PENDING | HOLD_TARGET_EVAL | live-model A-E benchmark pending; implementation != efficacy evidence |
| `E036:open_world_absence_false` | DESIGN_ONLY_TARGET_EXECUTION_PENDING | HOLD_TARGET_EVAL | benchmark core exists; external model evidence absent |
| `E037:adaptive_information_reserve` | DESIGN_ONLY | HOLD_UNEXECUTED | preregistered regime-shift information-channel test |
| `E037:open_world_intelligence_objective_capture` | DESIGN_ONLY | HOLD_UNEXECUTED | preregistered capability-openness/objective-capture program |
| `E038:cross_agent_impact_propagation` | DESIGN_ONLY | HOLD_UNEXECUTED | preregistered distributional externality benchmark |
| `E039:agency_ablated_correction` | NEGATIVE_RESULT_RUN_PROVENANCE_UNRESOLVED | PRESERVE_NEGATIVE_HOLD_REAL | raw agent/model count necessity killed in constructed model; real centralized independence unresolved |
| `E039:local_fitness_selection_trap` | DESIGN_ONLY | HOLD_UNEXECUTED | preregistered local-fitness/evaluator-power/generativity-floor study |
| `E040:failure_domain_ablation` | EXECUTION_UNRESOLVED | HOLD_EXECUTION | external software-reliability evidence narrows independence assumptions; AI-agent empirical evidence absent |
| `E041:exit_incremental_information` | EXECUTED_SYNTHETIC | KEEP_INSTRUMENT_HOLD_REAL | identification instrument passes synthetic signal/null gates; real C002b remains unresolved |
| `E042:icm_integrated_stress` | EXECUTED_SYNTHETIC_EXPLICIT_RUN_RECORD | KEEP_IDENTIFICATION_MODEL_KILL_DISTRIBUTED_UNIVERSAL | real-world inference false; internal verification is not independent replication |
| `VIS_ACS` | IMPLEMENTATION_VERIFIED_TARGET_EVAL_UNRESOLVED | HOLD_TARGET_EVAL | green CI establishes code/regression integrity only; VIS/ACS hypotheses not empirically supported |
| `E043:recursive_extractive_future_dynamics` | EXECUTED_SYNTHETIC_EXPLICIT_RUN_RECORD | KEEP_SYNTHETIC_BRANCH_GENERATOR | synthetic branch/counterexample generator; regime shares are not real probabilities |

## 가장 중요한 교정
1. **E017**은 공존 근거로 철회된 negative result다. 제거하지 않고 shallow focal-utility disposability 실패의 증거로 유지한다.
2. **E025**는 target-definition leakage로 NARROW. synthetic harness sanity check 이상으로 승격 금지.
3. **E039:agency_ablated_correction**은 constructed model에서 raw agent/model count necessity를 KILL하는 반례를 보존한다. 다만 저장된 run record/result가 없어 실행 provenance는 미해결이다.
4. **E041**은 synthetic identification instrument만 KEEP. 현실 practical-exit 정보증분 claim은 UNRESOLVED.
5. **E042**는 명시적 run record가 있는 synthetic identification model. 내부 verification은 독립 replication이 아니다. distributed superiority 보편명제는 KILL.
6. **E043**은 명시적 run record가 있는 synthetic counterexample/branch generator. regime 비율은 현실 확률이 아니다.
7. **VIS/ACS**의 green CI는 scaffold 무결성만 증명하며 VIS/ACS 가설을 지지하지 않는다.

## reviews / references / edge_cases
- `edge_cases/` 9 paths: 내부 adversarial failure corpus. empirical validation 아님.
- `reviews/` 19 paths: 내부 project review/audit. 독립 외부 재현으로 세지 않음.
- `references/2026-09-18_MULTI_AGENT_SAFETY_EVIDENCE.md`: 외부 prior-art map. 프로젝트 핵심주장의 직접 검증 아님.
- `references/INSTITUTIONAL_TRANSFER_ATTACK_SET_2026-09-18.md`: 역사·제도 analogy backlog. 파일 자체가 외부 사용 전 사실검증을 요구함.

## 현재 가장 큰 증거부채
**이 S02 검수에서 Project Intersection 핵심을 독립 현실검증했다고 승격할 실험은 없다.**
현재 강점은 synthetic falsification·negative result·측정도구·경계조건이고, 약점은 외부/held-out/독립재현이다.

## 다음 게이트
**PART 2 S03**:
각 experiment/review/reference/edge-case semantic unit을 target claim/GAP에 연결하고 relation graph edge에
`SYNTHETIC / INTERNAL_REVIEW / EXTERNAL_PRIOR_ART / NEGATIVE / UNRESOLVED`
증거형을 명시한다.

기계상태: `state/PART2_EXPERIMENT_EVIDENCE_STATE_v0_1.json`
