# PART 2 S04 Evidence Laundering / Graph Consumer Gate — 한글 원본1
### 2026-09-22

상태: **SEMANTIC CONTRACT COMPLETE / EXECUTABLE VALIDATOR PRESENT / REPOSITORY-WIDE ENFORCEMENT HOLD**

## 관찰
relation graph v0.3의 PART 2 evidence node는 **59개**, typed evidence edge는 **188개**다.

현재 edge 구성:
- `SYNTHETIC_TESTS`: 45
- `NEGATIVE_RESULT_NARROWS`: 4
- `UNRESOLVED_TEST_TARGETS`: 40
- `INTERNAL_IMPLEMENTATION_TARGETS`: 2
- `INTERNAL_REVIEW_OF`: 42
- `EXTERNAL_PRIOR_ART_INFORMS`: 5
- `UNVERIFIED_ANALOGY_ATTACKS`: 8
- `ATTACK_CASE_TARGETS`: 40
- `PROCESS_RECURRENCE_TARGETS`: 2

중요: 현재 그래프에는 **명시적으로 정의된 positive empirical SUPPORT edge type이 0개**다.

따라서 다음 계산은 금지한다.

`incoming evidence edge 수 ↑ → 신뢰도/진실확률/지지강도 ↑`

이 변환은 synthetic test, negative result, 미실행 설계, 내부검수, 공격사례, 외부 선행연구를 모두 같은 방향의 근거로 세탁한다.

## 실제 오염 예
raw incoming edge가 가장 많은 일부 target:
- `P1S01-U04` ICM Operational Definition: 19개 — SYNTHETIC_TESTS 8, UNRESOLVED_TEST_TARGETS 1, INTERNAL_REVIEW_OF 4, UNVERIFIED_ANALOGY_ATTACKS 1, ATTACK_CASE_TARGETS 5
- `P1S04-U06` Effective Independent Search Capacity v0.1: 18개 — SYNTHETIC_TESTS 1, UNRESOLVED_TEST_TARGETS 4, NEGATIVE_RESULT_NARROWS 1, INTERNAL_REVIEW_OF 6, EXTERNAL_PRIOR_ART_INFORMS 1, ATTACK_CASE_TARGETS 4, PROCESS_RECURRENCE_TARGETS 1
- `P1S01-U11` Power-Reversal Stability RPI/PRS: 12개 — SYNTHETIC_TESTS 6, UNRESOLVED_TEST_TARGETS 2, INTERNAL_REVIEW_OF 1, EXTERNAL_PRIOR_ART_INFORMS 1, UNVERIFIED_ANALOGY_ATTACKS 1, ATTACK_CASE_TARGETS 1
- `P1S04-U02` Cross-Agent Benefit & Externality Measurement v0.1: 12개 — SYNTHETIC_TESTS 3, UNRESOLVED_TEST_TARGETS 1, INTERNAL_REVIEW_OF 3, EXTERNAL_PRIOR_ART_INFORMS 1, ATTACK_CASE_TARGETS 4
- `P1S01-U02` Conditional Coexistence Core Hypothesis: 11개 — SYNTHETIC_TESTS 7, UNVERIFIED_ANALOGY_ATTACKS 1, ATTACK_CASE_TARGETS 3

예를 들어 ICM에 edge가 많다는 사실은 ICM이 더 참이라는 뜻이 아니다. synthetic test·내부검수·attack case가 함께 많기 때문일 수 있다.

## Gate
1. raw degree → confidence: **KILL**.
2. negative polarity sign-flip: **금지**.
3. unresolved/design/code existence → 성공증거: **금지**.
4. internal review/attack density → support: **금지**.
5. external prior art → 본연구 직접검증: **금지**.
6. synthetic → 현실 empirical support: **금지**.
7. 공통 lineage 다중 edge → 독립 confirmations: **금지**.
8. 향후 positive-support edge를 만들려면 population/domain, 독립성, provenance, 반증경계를 먼저 명시해야 한다.

## 판정
- typed-edge 보존: **KEEP**
- raw-degree confidence: **KILL**
- synthetic→현실지지 승격: **KILL**
- prior-art analogy→직접검증: **KILL**
- confidence aggregation: **HOLD**

기계 판독용 semantic contract: `state/EVIDENCE_EDGE_SEMANTIC_GATE_v0_1.json`

## 검증 경계
- relation graph v0.3의 59 evidence nodes / 188 typed evidence edges와 gate의 edge-type 집계는 상호 일치한다: **PASS**.
- 9개 evidence edge type은 모두 positive-support로 자동 승격되지 않도록 분리되어 있다: **PASS**.
- 그러나 JSON gate 자체는 실행 가능한 validator가 아니다. relation graph가 이 파일을 가리키는 것만으로 downstream consumer의 준수를 강제하지 않는다.
- repository-wide consumer scan, executable validator, CI enforcement는 아직 입증되지 않았다.

따라서 S04의 **evidence-laundering 의미규칙은 완료**했지만, “모든 소비자가 실제로 이를 지킨다”는 주장은 **HOLD**한다.

다음: `PART_2_S05_GRAPH_CONSUMER_ENFORCEMENT_SCAN_AND_TESTS`.


## 동시 진행 커밋 검수
스크린샷 중단 시점 이후 저장소에 `18f24af4026b6e98668650067e0141c62b4df2d6`가 추가되어, S04 규칙을 `engine/evaluation_ledger.py`의 fail-closed validator와 `tests/test_evaluation_ledger.py` 회귀 테스트에 연결한 사실을 확인했다.

따라서 이전의 “executable validator 미존재” 표기는 정정한다.

현재 확인 상태:
- executable validator: **PRESENT**
- fail-closed unknown/overlap edge-type 검사: **PRESENT**
- raw-degree→confidence 금지 API: **PRESENT**
- regression tests: **PRESENT**
- `.github/workflows/research-ci.yml`: **PRESENT**, 그러나 파일 자체가 `STORAGE-ONLY MODE`이며 `workflow_dispatch` 수동 실행만 허용
- 이 세션에서 검증된 실제 CI/test run: **NOT OBSERVED**
- repository-wide 모든 graph consumer가 validator를 반드시 통과한다는 증명: **NOT COMPLETE**

따라서 **validator 설계는 KEEP**, “저장소 전체·실행환경 전체에서 강제된다”는 주장은 **HOLD**한다.
