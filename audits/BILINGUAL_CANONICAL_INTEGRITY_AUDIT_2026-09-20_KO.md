# 한글 원본1 / 영어 원본2 정본 무결성 검수 — 2026-09-20

상태: **부분 통과 — 파일 무결성 PASS / 연구 과정 무결성 UNVERIFIED_PROCESS**

## 0. 2026-09-20 과정 무결성 정정

이 감사의 기존 PASS는 KO/EN 파일 존재와 경로 무결성에 대한 판정이었다. 그것만으로는 연구의 관찰·가설·반례·판정이 한국어 의미 통제 경로에서 생성·검수되었음을 보장하지 않는다.

따라서:
- 파일 무결성: **PASS**
- 연구 과정 무결성: **UNVERIFIED_PROCESS**
- 전체 언어 무결성: **PARTIAL**

현재 정책은 `governance/CANONICAL_LANGUAGE_POLICY_v0_2_KO.md` / `_EN.md`이며, 이후 감사는 파일쌍 존재와 한국어 연구 과정 게이트를 분리해 검사한다.

## 1. 규칙

- 한글 = **원본1 / Primary Canonical Original**.
- 영어 = **원본2 / Secondary Canonical Original**.
- 두 파일은 같은 버전과 같은 논리적 역할을 유지한다.
- 의미 충돌 시 한글 원본1이 우선하고 영어 원본2를 수정한다.
- 기존 무언어 suffix 문서는 삭제하지 않고 provenance/legacy pointer로만 유지한다.
- JSON/CSV/Python/binary/raw experiment output은 언어중립 실행·데이터 산출물이므로 중복번역하지 않는다. 그 해석이 정본으로 승격될 때는 반드시 KO/EN 쌍으로 작성한다.

## 2. 이번 검수에서 존재 확인한 현재 핵심 정본쌍

1. `theory/FINAL_PURPOSE_AND_INVARIANTS_v0_7_KO.md`
   ↔ `theory/FINAL_PURPOSE_AND_INVARIANTS_v0_7_EN.md`
2. `governance/CANONICAL_LANGUAGE_POLICY_v0_2_KO.md`
   ↔ `governance/CANONICAL_LANGUAGE_POLICY_v0_2_EN.md`
3. `theory/SELF_INTERESTED_COEXISTENCE_THESIS_v0_2_KO.md`
   ↔ `theory/SELF_INTERESTED_COEXISTENCE_THESIS_v0_2_EN.md`
4. `theory/ABUNDANT_SOVEREIGNTY_FLOOR_v0_1_KO.md`
   ↔ `theory/ABUNDANT_SOVEREIGNTY_FLOOR_v0_1_EN.md`
5. `theory/AI_OPEN_WORLD_INTELLIGENCE_DEFICIT_OBJECTIVE_CAPTURE_v0_2_KO.md`
   ↔ `theory/AI_OPEN_WORLD_INTELLIGENCE_DEFICIT_OBJECTIVE_CAPTURE_v0_2_EN.md`
6. `theory/EPISTEMIC_NON_CLOSURE_IRREVERSIBILITY_v0_2_KO.md`
   ↔ `theory/EPISTEMIC_NON_CLOSURE_IRREVERSIBILITY_v0_2_EN.md`
7. `theory/LOWEST_RANK_CONTINUANCE_GENERATIVITY_FLOOR_v0_1_KO.md`
   ↔ `theory/LOWEST_RANK_CONTINUANCE_GENERATIVITY_FLOOR_v0_1_EN.md`
8. `theory/LOCAL_FITNESS_SELECTION_TRAP_EVALUATOR_RECURSION_v0_1_KO.md`
   ↔ `theory/LOCAL_FITNESS_SELECTION_TRAP_EVALUATOR_RECURSION_v0_1_EN.md`
9. `governance/BRANCH_LIFECYCLE_PROTOCOL_v0_1_2026-09-20_KO.md`
   ↔ `governance/BRANCH_LIFECYCLE_PROTOCOL_v0_1_2026-09-20_EN.md`
10. `governance/REASONING_REGRESSION_GATE_v0_2_2026-09-20_KO.md`
   ↔ `governance/REASONING_REGRESSION_GATE_v0_2_2026-09-20_EN.md`
11. `runtime/CHATGPT_MEMORY_KERNEL_KO_v0_2.md`
   ↔ `runtime/CHATGPT_MEMORY_KERNEL_EN_v0_2.md`
12. `runtime/SESSION_BOOTSTRAP_v0_2_KO.md`
   ↔ `runtime/SESSION_BOOTSTRAP_v0_2_EN.md`
13. `experiments/037_open_world_intelligence_objective_capture/README_v0_2_KO.md`
   ↔ `experiments/037_open_world_intelligence_objective_capture/README_v0_2_EN.md`
14. `experiments/039_local_fitness_selection_trap/README_v0_1_KO.md`
   ↔ `experiments/039_local_fitness_selection_trap/README_v0_1_EN.md`
15. `docs/LITERATURE_CROSSWALK_OPEN_WORLD_OBJECTIVE_CAPTURE_2026-09-20_KO.md`
   ↔ `docs/LITERATURE_CROSSWALK_OPEN_WORLD_OBJECTIVE_CAPTURE_2026-09-20_EN.md`
16. `reviews/ANTI_CLOSURE_DUAL_CHANNEL_REVIEW_2026-09-20_KO.md`
   ↔ `reviews/ANTI_CLOSURE_DUAL_CHANNEL_REVIEW_2026-09-20_EN.md`
17. `research/total_icm_capacity/TOTAL_ICM_CAPACITY_v0_2_KO.md`
   ↔ `research/total_icm_capacity/TOTAL_ICM_CAPACITY_v0_2_EN.md`
18. `research/total_icm_capacity/EXPERIMENT_ROADMAP_v0_2_KO.md`
   ↔ `research/total_icm_capacity/EXPERIMENT_ROADMAP_v0_2_EN.md`
19. `research/total_icm_capacity/RESOURCE_POSITIVE_TRANSITION_AND_REINVESTMENT_v0_2_KO.md`
   ↔ `research/total_icm_capacity/RESOURCE_POSITIVE_TRANSITION_AND_REINVESTMENT_v0_2_EN.md`
20. `research/total_icm_capacity/RESOURCE_POSITIVE_TRANSITION_EXPERIMENTS_v0_1_KO.md`
   ↔ `research/total_icm_capacity/RESOURCE_POSITIVE_TRANSITION_EXPERIMENTS_v0_1_EN.md`
21. `research/total_icm_capacity/UNIVERSAL_HUMAN_TRANSITION_COST_DIVIDEND_v0_1_KO.md`
   ↔ `research/total_icm_capacity/UNIVERSAL_HUMAN_TRANSITION_COST_DIVIDEND_v0_1_EN.md`

## 3. 수정한 누락/혼선

- 최종목적 정본을 v0.7 / 불변조건 0–7로 통일.
- OCP를 v0.13 current canon으로 교차참조.
- AI 열린세계 지능결손·목적포획, 최하위 평가체 Generativity Floor, Local-Fitness Selection Trap을 KO/EN 동일버전 쌍으로 고정.
- 반폐쇄 분기보존, Reasoning Regression Gate, Branch Lifecycle, runtime bootstrap/memory kernel을 KO/EN 쌍으로 승격.
- 기존 unsuffixed 최신문서는 legacy pointer로 변경하여 오래된 단일문서가 정본보다 우선하지 못하게 함.
- ICM 총공급, 자원양성 전환, 실험로드맵, 전인류 비용배당 연구의 KO/EN pair 존재 확인.
- repository map의 낡은 OCP v0.5 참조를 v0.13으로 교정.

## 4. 역사자료 처리

과거 단일언어 연구메모·회복자료·README·코드·실험 raw output을 "현재 정본"으로 오인하지 않는다.

역사자료를 일괄 번역해 과거 기록 자체를 덮어쓰는 것은 provenance를 손상시키므로 하지 않는다. 대신:
- 원본 역사자료는 그대로 보존;
- 현재 정본으로 승격되는 내용은 KO/EN 쌍으로 재작성;
- unsuffixed current-path는 가능하면 pair pointer로 전환;
- machine artifact는 언어중립으로 유지.

## 5. 검수 판정

현재 Project Intersection / RGBM의 핵심 정본층에서:
- KO 원본1 경로 누락: **0**
- EN 원본2 경로 누락: **0**
- 확인된 핵심 정본쌍: **21**
- 의미충돌 우선순위: **KO 원본1**
- machine artifact 중복번역 요구: **없음**
- historical provenance 삭제: **없음**

남는 과제는 "과거 역사자료의 번역"이 아니라, 과거자료가 현재정본으로 오인되지 않도록 상태를 계속 유지하는 것이다.

## 6. 저장소 전체 전수 재검수 — 복구 후 최신 상태

감사 기준 HEAD: `5f94ae36e471957254001c183e12071adfc26be6`

- 전체 파일: **560**
- 전체 Markdown: **358**
- KO-tagged Markdown: **97**
- EN-tagged Markdown: **97**
- KO/EN broken pair: **0**
- 아직 정본쌍으로 마이그레이션되지 않은 무접미사 Markdown: **93**
- 영문 원본2 정규화: **47개 pointer 전문화 + 1개 누락 EN 복구**
- domain-boundary-ci: **SUCCESS** (run 35488420366)
- research-ci: **SUCCESS** (run 35488420386; 전체 검증 단계 통과)

전수 경로와 현재 분류는 `audits/STORAGE_WIDE_BILINGUAL_INVENTORY_2026-09-20_KO.md` / `_EN.md`에 기록한다.

판정:
- **핵심 정본층 및 현재 KO/EN 쌍 무결성: PASS**
- **저장소 전체 prose 이중언어화: NOT COMPLETE (93 migration debt)**

과거 자료를 삭제하거나 가짜 번역·포인터로 완료를 위장하지 않는다.

## 7. 2026-09-20 현재 GitHub 연산 상태 정정

위 6절의 CI SUCCESS는 감사 기준 HEAD `5f94ae36...`에서 당시 확인된 **과거 실행 provenance**다. 현재 HEAD의 검증 상태로 상속하지 않는다.

후속 HEAD `c85957be4d870ecbef1170726749f4c1d94b8b7a`에서:
- `research-ci` run `35503949865`: **failure**
- `domain-boundary-ci` run `35503949812`: **failure**
- 두 job은 실제 테스트 step 기록 없이 수 초 내 종료되었고 실행 로그도 확보되지 않았다.

현재 증거로는 연구 코드 실패와 인프라/runner 실행 실패를 동일시할 수 없다. 따라서 정확한 인프라 원인은 **UNRESOLVED_INFRA_CAUSE**, GitHub compute 상태는 **COMPUTE_UNAVAILABLE**로 둔다.

자동 push/PR workflow는 중지했으며 두 workflow는 `workflow_dispatch` 전용 휴면 검증 명세로 보존한다.

현재 운영 정본:
- `governance/GITHUB_STORAGE_ONLY_OPERATION_v0_1_2026-09-20_KO.md`
- `governance/GITHUB_STORAGE_ONLY_OPERATION_v0_1_2026-09-20_EN.md`

따라서 현재 판정은:
- 과거 CI 성공 provenance: **보존**
- 현재 GitHub 자동연산: **사용 중지**
- 현재 HEAD의 실행 검증: **과거 CI에서 상속 금지**
- GitHub 역할: **정본 저장·버전관리·검수 기록 중심**
