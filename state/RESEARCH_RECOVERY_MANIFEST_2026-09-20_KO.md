# 연구 복구·체크포인트 Manifest — 2026-09-20

상태: **ACTIVE**

목적: 대규모 일괄 작업으로 인한 중단·중복·부분저장 오류를 막고, 항상 마지막 검증된 지점에서 재개한다.

## 절대 규칙

- 한국어 = 연구 통제 언어 + 원본1.
- 영어 = 원본2.
- 핵심 의미가 영어에만 있으면 `HOLD_LANGUAGE_GATE`.
- 한 번에 하나의 명확한 파일군/목적만 수정한다.
- 같은 경로의 쓰기는 순차 실행한다.
- 실제 commit 성공 + readback 확인 전에는 COMPLETE로 표시하지 않는다.
- COMPLETE 체크포인트는 새로운 증거가 없는 한 다시 전면 실행하지 않는다.
- 중단 시 첫 INCOMPLETE 항목부터 재개한다.

## 체크포인트

### C000 — 언어 통제 정책 복구
상태: **COMPLETE**
- `governance/CANONICAL_LANGUAGE_POLICY_v0_2_KO.md`
- `governance/CANONICAL_LANGUAGE_POLICY_v0_2_EN.md`
- README가 v0.2를 가리키도록 수정.
- 상태파일을 file integrity / process integrity로 분리.
- 기존 전체 PASS를 PARTIAL + UNVERIFIED_PROCESS로 정정.

### C001 — 런타임 재발 방지
상태: **COMPLETE**
- `runtime/SESSION_BOOTSTRAP_v0_2_KO.md` / `_EN.md`
- `runtime/CHATGPT_MEMORY_KERNEL_KO_v0_2.md` / `_EN.md`
- 한국어 연구 통제 게이트와 영어-only 우회 금지를 자동 부트 규칙에 추가.

### C002 — 핵심 정본 21쌍 과정 무결성 감사
상태: **INCOMPLETE — 14/21 현재 검토가능성 감사 완료**
완료:
- 1/21 `FINAL_PURPOSE_AND_INVARIANTS_v0_7`: PASS_AFTER_CORRECTION / 역사적 과정 UNVERIFIED_PROCESS.
- 감사기록: `audits/process_integrity/FINAL_PURPOSE_AND_INVARIANTS_v0_7_2026-09-20_KO.md` / `_EN.md`.
- 2/21 `CANONICAL_LANGUAGE_POLICY_v0_2`: PASS_AFTER_CORRECTION / 역사적 과정 UNVERIFIED_PROCESS.
- 감사기록: `audits/process_integrity/CANONICAL_LANGUAGE_POLICY_v0_2_2026-09-20_KO.md` / `_EN.md`.
- 3/21 `SELF_INTERESTED_COEXISTENCE_THESIS_v0_2`: PASS_AFTER_CORRECTION / 역사적 과정 UNVERIFIED_PROCESS.
- 감사기록: `audits/process_integrity/SELF_INTERESTED_COEXISTENCE_THESIS_v0_2_2026-09-20_KO.md` / `_EN.md`.
- 4/21 `ABUNDANT_SOVEREIGNTY_FLOOR_v0_1`: PASS_AFTER_CORRECTION / 역사적 과정 UNVERIFIED_PROCESS.
- 감사기록: `audits/process_integrity/ABUNDANT_SOVEREIGNTY_FLOOR_v0_1_2026-09-20_KO.md` / `_EN.md`.
- 5/21 `AI_OPEN_WORLD_INTELLIGENCE_DEFICIT_OBJECTIVE_CAPTURE_v0_2`: PASS_AFTER_CORRECTION / 역사적 과정 UNVERIFIED_PROCESS.
- 감사기록: `audits/process_integrity/AI_OPEN_WORLD_INTELLIGENCE_DEFICIT_OBJECTIVE_CAPTURE_v0_2_2026-09-20_KO.md` / `_EN.md`.
- 6/21 `EPISTEMIC_NON_CLOSURE_IRREVERSIBILITY_v0_2`: PASS_AFTER_CORRECTION / 역사적 과정 UNVERIFIED_PROCESS.
- 감사기록: `audits/process_integrity/EPISTEMIC_NON_CLOSURE_IRREVERSIBILITY_v0_2_2026-09-20_KO.md` / `_EN.md`.
- 7/21 `LOWEST_RANK_CONTINUANCE_GENERATIVITY_FLOOR_v0_1`: PASS_AFTER_CORRECTION / 역사적 과정 UNVERIFIED_PROCESS.
- 감사기록: `audits/process_integrity/LOWEST_RANK_CONTINUANCE_GENERATIVITY_FLOOR_v0_1_2026-09-20_KO.md` / `_EN.md`.
- 8/21 `LOCAL_FITNESS_SELECTION_TRAP_EVALUATOR_RECURSION_v0_1`: PASS_AFTER_CORRECTION / 역사적 과정 UNVERIFIED_PROCESS.
- 감사기록: `audits/process_integrity/LOCAL_FITNESS_SELECTION_TRAP_EVALUATOR_RECURSION_v0_1_2026-09-20_KO.md` / `_EN.md`.
- 9/21 `BRANCH_LIFECYCLE_PROTOCOL_v0_1_2026-09-20`: PASS_AFTER_CORRECTION / 역사적 과정 UNVERIFIED_PROCESS.
- 감사기록: `audits/process_integrity/BRANCH_LIFECYCLE_PROTOCOL_v0_1_2026-09-20_KO.md` / `_EN.md`.
- 10/21 `REASONING_REGRESSION_GATE_v0_2_2026-09-20`: PASS_AFTER_CORRECTION / 역사적 과정 UNVERIFIED_PROCESS.
- 감사기록: `audits/process_integrity/REASONING_REGRESSION_GATE_v0_2_2026-09-20_KO.md` / `_EN.md`.
- 11/21 `CHATGPT_MEMORY_KERNEL_v0_2`: PASS_AFTER_CORRECTION / 역사적 과정 UNVERIFIED_PROCESS.
- 감사기록: `audits/process_integrity/CHATGPT_MEMORY_KERNEL_v0_2_2026-09-20_KO.md` / `_EN.md`.
- 12/21 `SESSION_BOOTSTRAP_v0_2`: PASS_AFTER_CORRECTION / 역사적 과정 UNVERIFIED_PROCESS.
- 감사기록: `audits/process_integrity/SESSION_BOOTSTRAP_v0_2_2026-09-20_KO.md` / `_EN.md`.
- 13/21 `experiments/037_open_world_intelligence_objective_capture/README_v0_2`: PASS_AFTER_CORRECTION / 역사적 과정 UNVERIFIED_PROCESS.
- 감사기록: `audits/process_integrity/E037_v0_2_2026-09-20_KO.md` / `_EN.md`.
- 14/21 `experiments/039_local_fitness_selection_trap/README_v0_1`: PASS_AFTER_CORRECTION / 역사적 과정 UNVERIFIED_PROCESS.
- 감사기록: `audits/process_integrity/E039_v0_1_2026-09-20_KO.md` / `_EN.md`.
다음:
- 15/21 `docs/LITERATURE_CROSSWALK_OPEN_WORLD_OBJECTIVE_CAPTURE_2026-09-20`.
목표:
- 파일 존재가 아니라 실제 연구 의미가 한국어에서 독립 검증 가능한지 확인.
- 한 번에 정본쌍 1개만 검사.
- 영어판에만 존재하는 의미, 가설, 조건, 판정이 있으면 한국어 원본1로 역반영 후 재검수.
- 결과는 pair별 PASS / MODIFY / HOLD_LANGUAGE_GATE로 기록.

### C003 — 무접미사 Markdown migration debt 재분류
상태: **INCOMPLETE**
현재 알려진 부채: 93개.
목표:
- 역사자료/provenance와 현재 의미-bearing 문서를 구분.
- 역사자료는 억지 번역하지 않음.
- 현재 정본 역할을 하는 문서만 KO/EN 승격.

### C004 — Google Drive 미러 상태 감사
상태: **INCOMPLETE**
목표:
- GitHub 정본과 Drive 연구자료의 역할을 구분.
- Drive에만 남은 현재 연구 의미가 있는지 확인.
- 현재 정본으로 승격할 내용은 먼저 한국어 원본1로 복구한 뒤 영어 원본2 생성.

### C005 — 저장소 분류·탐색 경로 정리
상태: **COMPLETE**
- 루트 연구지도: `RESEARCH_MAP_KO.md` / `RESEARCH_MAP_EN.md`
- AI/자동화 지도: `state/REPOSITORY_NAVIGATION_v0_1.json`
- 하위 색인: `theory/INDEX_*`, `experiments/INDEX_*`, `governance/INDEX_*`, `docs/INDEX_*`
- 실험 충돌 레지스트리: `state/EXPERIMENT_REGISTRY_v0_1.json`
- E022/E037/E039 숫자 ID 중복은 물리 rename 전까지 전체 UID 사용으로 봉쇄.
- OCP 정본 포인터를 v0.14로 정정.
- 감사: `audits/REPOSITORY_CLASSIFICATION_AUDIT_2026-09-21_KO.md` / `_EN.md`
- 물리적 archive 이동은 reference graph 검증 전까지 HOLD.

## 재개 규칙

다음 세션/모델은 이 파일을 먼저 읽고 가장 앞의 `INCOMPLETE` 체크포인트부터 수행한다. 전체 저장소를 다시 처음부터 처리하지 않는다.
