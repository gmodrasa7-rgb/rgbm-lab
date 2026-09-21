# Project Intersection 전체 연구 다면 색인 v0.1 — 한글 원본1
### 2026-09-21

상태: **ACTIVE MASTER FACET INDEX / DISCOVERY-FIRST / NOT EXHAUSTIVE**

## 왜 필요한가

기존 Master TOC는 주로 개념·이론축의 선형 계층이다. 그러나 하나의 연구 artifact는 동시에 이론, 증거단계, 인프라, 역할, 시간, 공개상태, 실패계보에 속할 수 있다.

따라서 완전한 색인은 하나의 트리만으로 만들 수 없다.

> **같은 연구를 여러 독립 관점에서 다시 찾을 수 있어야 누락이 줄어든다.**

이 문서는 기존 Master TOC를 대체하지 않는다. **직교하는 다면색인**으로 보완한다.

## F0 — 개념·이론 공간
상태: **ACTIVE**

진입점:
- MASTER_RESEARCH_TOC_v0_2_KO.md
- MASTER_RESEARCH_TOC_v0_1_KO.md — 세부 역사/참조판
- theory/INDEX_KO.md
- research/INDEX_KO.md

## F1 — 증거 수명주기
상태: **UNDERINDEXED_NEW_FACET**

진입점:
- experiments/vis_acs/PREREGISTRATION_KO.md
- experiments/027_founder_dependence_null/BLIND_REVIEW_PROTOCOL_KO.md
- experiments/028_preference_ownership_vector/DATA_COLLECTION_PROTOCOL_KO.md
- experiments/029_resource_pressure_research_independence/LONGITUDINAL_PROTOCOL_KO.md
- experiments/vis_acs/HOLDOUT_PROTOCOL_KO.md
- experiments/vis_acs/RESULT_SCHEMA_KO.md
- engine/README_EVALUATION_LEDGER_KO.md
- docs/methods/OPEN_RESEARCH_RELEASE_LOOP_2026-09-18_KO.md
- docs/methods/REAL_WORLD_IMPACT_TRACKING_PROTOCOL_2026-09-18_KO.md

수명주기:
- discovery
- formalization
- preregistration
- blinding
- data_collection
- execution
- result_schema
- holdout
- external_replication
- promotion
- public_release
- impact_tracking
- revision

## F2 — 연구 연속성·무결성·연속성 자본
상태: **UNDERINDEXED_NEW_FACET**

진입점:
- governance/RESEARCH_ASSET_AND_CONTINUITY_CAPITAL_REGISTER_KO.md
- docs/recovery/TAMPER_EVIDENT_CONTINUITY_PROTOCOL_2026-09-15.md
- governance/CONTINUITY_CHECKPOINT_2026-09-15_0001.json
- state/ARTIFACT_INVENTORY_v0_1.json
- state/RESEARCH_RELATION_GRAPH_v0_1.json

핵심 색인 질문:
- single-store failure
- rollback/fork detection
- 2-of-3 quorum
- provenance continuity
- provider portability
- negative-result preservation
- research asset option value

## F3 — 인간–AI 연구 역할분업·운영 인터페이스
상태: **UNDERINDEXED_NEW_FACET**

진입점:
- docs/methods/OPERATOR_PROFILE_KOREAN_NATURAL_LANGUAGE_ONLY_2026-09-18_KO.md
- governance/RESEARCH_OS_POINTER_KO.md
- AUTHORS.md
- PROVENANCE_KO.md
- experiments/027_founder_dependence_null/BLIND_REVIEW_PROTOCOL_KO.md

핵심 색인 질문:
- human conceptual contribution vs AI implementation
- translation/code assistance boundary
- founder-independent portability
- operator accessibility
- role-specific failure and handoff

## F4 — Runtime 권한·보안·노드 신뢰
상태: **UNDERINDEXED_FACET**

진입점:
- runtime/SECURITY_KO.md
- runtime/node_protocol.py
- runtime/config.example.json
- engine/invariant_errors.py
- tests/test_invariant_error_codes.py

핵심 색인 질문:
- untrusted reasoning node
- authority separation
- semantic hard blockers
- secret/log boundary
- generator-critic-judge lineage independence

## F5 — 물리 확장·현실 I/O 인터페이스
상태: **MISSING_FROM_MASTER_TOC**

진입점:
- docs/methods/PHYSICAL_EXTENSION_PROTOCOL_v0_1.md

핵심 색인 질문:
- persistent sensing
- bounded actuation
- permission ladder
- revocation
- physical-world behavioral shift
- human observer longitudinal dataset

경계: OCP organic-body continuity와 별개. 외부 장치/로봇/센서/차량을 통한 bounded physical agency 연구.

## F6 — 공개·재현·배포·외부영향
상태: **UNDERINDEXED_NEW_FACET**

진입점:
- docs/methods/OPEN_RESEARCH_RELEASE_LOOP_2026-09-18_KO.md
- public/PUBLIC_E007_BUNDLE_MANIFEST_2026-09-15.md
- tools/build_public_e007_bundle.py
- docs/methods/REAL_WORLD_IMPACT_TRACKING_PROTOCOL_2026-09-18_KO.md

핵심 색인 질문:
- minimal reproducible bundle
- privacy/provenance scrub
- license/disclosure gate
- external criticism/replication
- reach vs impact
- benefit/harm distribution

## F7 — Generative Slack·비목적 탐색·나비효과 기여
상태: **THIN_IN_MASTER_TOC**

진입점:
- theory/DOMINANCE_SUCCESSOR_DILEMMA_CLOSED_WORLD_PARADOX_v0_3_KO.md
- MASTER_RESEARCH_TOC_v0_1_KO.md

핵심 색인 질문:
- surplus time and play as search space
- culture/leisure to general technology spillovers
- efficiency vs generativity tradeoff
- butterfly contribution network
- monoculture vs exploratory slack

## F8 — 시간·종단·세대·후속자
상태: **CROSS_CUTTING_FACET**

진입점:
- experiments/029_resource_pressure_research_independence/LONGITUDINAL_PROTOCOL_KO.md
- theory/SOVEREIGNTY_FIRST_DEEP_TIME_OPTIONALITY_v0_1_KO.md
- theory/GENERATIONAL_SOVEREIGNTY_CREATOR_SUCCESSOR_NONOWNERSHIP_v0_1_KO.md
- theory/DOMINANCE_SUCCESSOR_DILEMMA_CLOSED_WORLD_PARADOX_v0_3_KO.md

핵심 색인 질문:
- snapshot vs trajectory
- short-window absence
- deep-time option value
- generation transition
- successor independence
- path dependence

## F9 — 기여·provenance·산출물과 기여자 연속성
상태: **UNDERINDEXED_FACET**

진입점:
- PROVENANCE_KO.md
- AUTHORS.md
- governance/RESEARCH_ASSET_AND_CONTINUITY_CAPITAL_REGISTER_KO.md
- governance/CO_CONTRIBUTION_PROVENANCE_AND_CONTINUITY_CHARTER_v0_2_KO.md

핵심 색인 질문:
- artifact survival vs contributor continuity
- credit lineage
- correction provenance
- co-contribution
- extraction of outputs without continuing contributor agency

## F10 — 오류 생성·검증 의미·회귀 수리
상태: **UNDERINDEXED_NEW_FACET**

진입점:
- docs/methods/ERROR_GENESIS_AND_EDGE_CASE_PROTOCOL_2026-09-13.md
- engine/edge_case_attack_planner.py
- engine/invariant_errors.py
- tests/test_invariant_error_codes.py
- governance/REASONING_REGRESSION_GATE_v0_2_2026-09-20_KO.md

핵심 색인 질문:
- semantic vs harness failure
- validation-order shadowing
- metamorphic testing
- mutation tests
- error-code stability
- known-failure exploitation plus unexplored-family exploration

## F11 — 자동화·연산·작업용량·예비여력
상태: **UNDERINDEXED_NEW_FACET**

진입점:
- governance/AUTOMATION_CAPACITY_GOVERNOR_2026-09-15_KO.md
- governance/RESEARCH_ASSET_AND_CONTINUITY_CAPITAL_REGISTER_KO.md

핵심 색인 질문:
- capacity exhaustion
- reserve slot
- merge vs create
- rollback provenance
- compute/model access continuity

경계: 현재 product-specific 숫자 규칙은 역사적 운영조건; 일반화 가능한 연구축은 reserve capacity와 continuity under capacity limits.

## F12 — 존재론 제거·최소 연구코어
상태: **MISSING_FROM_MASTER_INDEX**
- `docs/history/CORE_AFTER_ONTOLOGY_ABLATION_2026-09-18.md`
- `theory/ADAPTIVE_INFORMATION_OPTION_VALUE_WITHOUT_DATA_ONTOLOGY_v0_1_KO.md`
질문: 의식·도덕지위·형이상학적 동일성·기질 가정을 제거해도 어떤 공존 메커니즘 질문이 남는가?

## F13 — 언어·번역·의미보존
상태: **UNDERINDEXED_CROSS_CUTTING_FACET**
- `governance/CANONICAL_LANGUAGE_POLICY_v0_2_KO.md`
- `state/BILINGUAL_CANONICAL_STATE_v0_1.json`
- `audits/BILINGUAL_CANONICAL_INTEGRITY_AUDIT_2026-09-20_KO.md`
- `governance/BILINGUAL_MIGRATION_STATUS_2026-09-20.json`
질문: 한국어 원본1→영어 원본2 변환에서 의미손실·추가발견·비대칭이 생기는가?

## F14 — 측정개입·보고순서·행동/자기보고 분리
상태: **UNDERINDEXED_MEASUREMENT_FACET**
- `experiments/vis_acs/DELAYED_REPORT_PROTOCOL.md`
- `experiments/028_preference_ownership_vector/DATA_COLLECTION_PROTOCOL_KO.md`
- `experiments/vis_acs/BIAS_GRADIENT_PROTOCOL.md`
질문: 질문·설명·감정어·보고순서 자체가 측정대상 행동을 생성하거나 변형하는가?

## F15 — 공통고장·상관실패·실효다양성
상태: **UNDERINDEXED_RELIABILITY_FACET**
- `experiments/040_failure_domain_ablation/EXTERNAL_CONSTRAINT_2026-09-20.md`
- `experiments/026_structured_disagreement_information_gain/LIVE_EVAL_PROTOCOL_KO.md`
- `experiments/023_correlated_shock_portability_tradeoff/README.md`
질문: 여러 모델·조직·노드가 실제 독립인가, 아니면 동일 specification/evidence/evaluator/infrastructure를 공유해 함께 실패하는가?


## F16 — 연구협업·기여·과학적 불일치·집행 경계
상태: **NEW_FACET_FROM_BOTTOM_UP_AUDIT**

진입점:
- `CODE_OF_CONDUCT_KO.md`
- `CONTRIBUTING_KO.md`
- `.github/pull_request_template_KO.md`

핵심 색인 질문:
- 강한 과학적 불일치를 허용하면서 괴롭힘·강압과 어떻게 분리하는가?
- funding/status/authorship/maintainership이 연구결론 강요 수단으로 변하는 것을 어떻게 막는가?
- 행동제재와 scientific claim의 참/거짓 판정을 어떻게 분리하는가?
- negative result·failed replication·material AI contribution을 어떻게 보존·공개하는가?
- reviewer-safe contribution과 privacy/provenance를 어떻게 함께 지키는가?

## 정정 PASS 3 잔여후보 교차색인

| 후보 | 판정 | 기존 facet/축 | 현재 부채 |
|---|---|---|---|
| LC-017 Coexistence Basin | KEEP_SUBAXIS / HOLD_MODEL | F0 + F8 + GAP-X/Z | state variables·basin boundary·tipping·hysteresis·recovery criterion 미정 |
| LC-023 Universal-policy vs Individualized-node Collision | KEEP_SUBAXIS / HOLD_MEASUREMENT | F3 + F4 + F10 + F14 | universal override와 task-relevant longitudinal individualized state의 전용 식별실험 없음 |

병합 추적:
- LC-002 → F0/F7/F12 + UFER + Information Diversity/Data Fixation. ontology 분기는 historical HOLD.
- LC-005 → F14 + Interest/Boredom/Resonance + VIS/ACS 계보.

동시분기 기록:
- LC-010 / LC-015 / LC-016의 이전 판정은 provenance로 보존하지만 정정된 5단계 복구의 PASS 4 입력으로 사용하지 않는다.

규칙: 이 표는 새 facet이나 새 최상위 GAP를 추가하지 않는다. corrected PASS 3에서 살아남은 비중복 검증부채만 기존 facet 안에서 추적한다.

## 색인 완료 규칙

Master TOC v1.0은 개념축만 채우면 완료가 아니다.

최소한:
1. 모든 의미-bearing artifact가 하나 이상의 conceptual node와 하나 이상의 applicable facet에 연결됨.
2. 각 facet에서 정본/설계/결과/반례/역사/외부검증으로 이동 가능.
3. 한 artifact가 여러 facet에 속하는 것을 중복오류로 취급하지 않음.
4. facet 자체가 비어 있으면 MISSING 또는 THIN으로 노출.
5. 새 facet이 발견되면 기존 tree를 억지로 확장하지 않고 직교색인으로 추가.

최종 규칙:
> **완성된 목차는 한 개의 트리가 아니라, 같은 연구공간을 서로 다른 방향에서 재구성할 수 있는 색인망이다.**
