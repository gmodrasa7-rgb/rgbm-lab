# PART 2 S05 그래프 소비자 강제 스캔 — 한글 원본1
### 2026-09-22

상태: **STATIC SCAN PASS / EXECUTION VERIFICATION HOLD**

## 질문

PART 2 S04의 evidence semantic gate를 저장소 내부 실행코드가 우회하여 다음처럼 사용할 수 있는가?

`raw typed-edge degree → support / confidence / truth score`

## 관찰 범위

이 private 저장소는 GitHub code-search index가 비활성화되어 있다. 따라서 코드검색 0건을 완전검색의 증거로 사용하지 않았다.

대신 현재 `engine/`, `runtime/`, `tools/` 아래 production Python 실행파일 **30개 전부**를 직접 읽었다. 이어서 `tests/`의 Python **42개**, `.github/workflows/`의 YAML **2개**, `runtime/`의 JSON config/state-entry **3개**까지 별도 정적 스캔하여 총 **77개 executable/test/config surface**를 확인했다.

- relation graph / evidence gate 직접 참조
- JSON state loading
- confidence / support / score / degree
- evidence aggregation
- graph consumer 가능 경로

특히 `.github/workflows/research-ci.yml`의 실행 명세와 `tests/test_evaluation_ledger.py`의 graph-gate 회귀 테스트를 확인했다. 직접 graph/gate consumer 참조는 정본 `engine/evaluation_ledger.py`, 해당 테스트, dormant/manual workflow에서만 발견됐다.

## 결과

### 1. 우회 graph consumer

현재 S05 관찰 범위에서 `RESEARCH_RELATION_GRAPH_v0_3.json`의 typed evidence degree를 읽어 confidence/support로 변환하는 별도 consumer는 발견되지 않았다.

정본 consumer 구현:
- `engine/evaluation_ledger.py::validate_evidence_graph_gate`
- `engine/evaluation_ledger.py::summarize_evidence_target`
- `engine/evaluation_ledger.py::raw_graph_confidence`

### 2. 일반 confidence 필드

`runtime/node_protocol.py`에는 일반적인 `confidence: float | None` 필드가 있다.

그러나 현재 구현은:
- relation graph를 읽지 않고,
- edge count를 입력으로 받지 않으며,
- evidence degree를 confidence로 변환하지 않는다.

따라서 현재 우회경로는 아니다. 향후 graph와 연결되면 재감사 대상이다.

### 3. scalar score 계층

다음에는 scalar score가 존재한다.
- `engine/recursive_research_engine.py`
- `engine/meta_recursive_optimizer.py`
- `engine/priority_allocation_agent.py`
- `engine/constitutional_allocation_controller.py`

현재 이들은 각자의 evaluation/track 입력을 점수화하며 relation graph typed-edge degree를 소비하지 않는다.

특히 constitutional allocation controller는 aggregate score가 unlock evidence를 대체하지 못한다고 명시한다.

### 4. evidence gate 정합성

현재 확인:
- evidence nodes: **59**
- typed evidence edges: **188**
- explicitly positive support edges: **0**
- 미분류 evidence edge type: **0**
- gate category overlap: **0**

현재 정본 validator는 미분류·중복 semantic category를 fail-closed하고, raw graph degree를 confidence로 변환하는 API를 명시적으로 거부하도록 구현되어 있다.

## 가장 강한 반례

정적 코드스캔은 실행검증이 아니며, 키워드·경로를 쓰지 않는 동적/간접 로더까지 부재한다고 증명하지 않는다.

남는 실패가능성:
- Python import/typing/CLI 통합 오류
- 테스트가 실제 저장소 환경에서 실패
- 미래 consumer가 gate API를 우회
- 저장소 밖 consumer가 raw JSON을 직접 오용

따라서 "repository-wide machine enforcement verified"라고 승격하지 않는다.

## 인식론적 상태

- 구현 존재: **TRUE_SUPPORTED**
- 30개 production Python + 42개 test Python + 2개 workflow + 3개 runtime JSON = 77개 known executable/test/config surface 정적 scan: **TRUE_SUPPORTED**
- 현재 graph/gate 59/188/0 정합성: **TRUE_SUPPORTED**
- pytest/CI 실제 실행 성공: **UNRESOLVED**
- 임의의 외부 consumer 강제: **OUTSIDE_MODEL_SUPPORT**

## 판정

**KEEP + HOLD_EXECUTION_VERIFICATION**

S04 semantic contract와 정본 fail-closed 구현은 유지한다. 실제 pytest/CI 실행이 관측되기 전에는 machine enforcement verified라고 기록하지 않는다.

## 다음 관문

**PART 2 S06 — evidence provenance / lineage independence audit**

동일 source lineage의 반복 artifact·edge를 독립확인으로 오인하지 않는지, internal review와 independent replication이 분리되는지, 실제 external-validation frontier가 어디인지 감사한다.
