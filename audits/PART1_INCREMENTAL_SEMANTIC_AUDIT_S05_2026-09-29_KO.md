# PART 1 증분 의미검수 S05 — total_icm_capacity

2026-09-29

상태: **ROADMAP CONSOLIDATION AUDIT / HYPOTHESES UNVALIDATED / TEST PROGRAM UNEXECUTED**

## 범위

`research/total_icm_capacity/`의 증분 6경로:
- `RESOURCE_POSITIVE_TRANSITION_AND_REINVESTMENT_v0_3` KO/EN
- `EXPERIMENT_ROADMAP_v0_3` KO/EN
- `RESOURCE_POSITIVE_TRANSITION_EXPERIMENTS_v0_2` KO/EN

## 내용 판정

핵심 가설 v0.3은 다음 경계를 이미 잘 유지한다.

- H1 Resource-Positive Transition과 H2 Positive Reinvestment Loop를 독립적으로 실패 가능하게 둠.
- heterogeneous resource를 하나의 화폐로 완전 상쇄하지 않음.
- aggregate surplus가 양수여도 weakest bottleneck floor가 깨지면 성공으로 분류하지 않음.
- OCP를 substrate-neutral 가설의 정답으로 전제하지 않음.
- rebound, capture, debt bondage, ecological externality, no-transition baseline을 경쟁가설/반례로 보존.

따라서 가설 문서는 **KEEP AS UNVALIDATED RESEARCH HYPOTHESIS**.

## 구조 결함

v0.2와 v0.3 실험목록이 둘 다 CURRENT였고 상당 부분 중복되면서도 서로만 가진 시험이 있었다.

단순 삭제:
- 중복은 줄지만 고유 시험 누락 위험.

병렬 유지:
- 실행 ID와 evidence lifecycle이 이중화.

## 수정

`EXPERIMENT_ROADMAP_v0_4_KO.md` / `_EN.md`를 생성했다.

v0.2 + v0.3의 모든 항목을 M00~M14로 crosswalk:
- lifecycle/externality ledger
- bottleneck metric
- redistribution vs capacity expansion
- robust slack
- failure-domain independence
- unit-cost/reinvestment/rebound
- new-agent absorption
- substrate + no-transition baseline
- open-standard/hidden dependency
- capture/control concentration
- candidate-set closure
- false surplus/ecology
- transition finance/power reversal
- cohort pacing
- prosperity dividend

기존 v0.2/v0.3 roadmap은 superseded provenance로 변경했다.

## 증거경계

현재 새 v0.4 자체도 **DESIGN_ONLY**다.
문서 통합은 실험실행이 아니다.

다음 자동승격을 금지한다:
- 자원효율 증가 → ICM 증가
- aggregate surplus → weakest-node floor 보존
- supplier count → failure-domain independence
- reinvestment 가능 → recursive positive loop 현실 성립
- substrate/OCP synthetic success → substrate-neutral empirical validation

## 판정

- Resource-Positive Transition H1: **HOLD / TESTABLE**
- Positive Reinvestment Loop H2: **HOLD / TESTABLE**
- 기존 경쟁가설·반증조건: **KEEP**
- v0.2/v0.3 이중 CURRENT: **KILL**
- 통합 v0.4 test program: **KEEP AS CANONICAL DESIGN**
- empirical calibration: **NOT YET OBSERVED**
- independent replication: **NOT YET OBSERVED**

최종: **KEEP HYPOTHESIS / CONSOLIDATE ROADMAP / NO EVIDENCE PROMOTION**.
