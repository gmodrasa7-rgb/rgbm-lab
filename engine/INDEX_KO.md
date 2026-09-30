# engine 목차 — 한국어 정본

상태: **ACTIVE ENGINE NAVIGATION**

`engine/`는 Project Intersection의 검증·반증·재현·재귀연구 코드 계층이다. 코드 존재와 실제 실행 성공은 구분한다.

## E0. 먼저 읽기
- `README_KO.md`
- `README_EVALUATION_LEDGER_KO.md`

## E1. 불변조건·승격·필요성 gate
- `core_priority_guard.py`
- `completion_gate.py`
- `evaluation_ledger.py`
- `evaluation_ledger_chain.py`
- `invariant_errors.py`
- `necessity_review.py`
- `reasoning_regression_gate.py`

## E2. 재귀 연구·자원배분
- `recursive_research_engine.py`
- `meta_recursive_optimizer.py`
- `priority_allocation_agent.py`
- `constitutional_allocation_controller.py`

## E3. 복제·외부검증
- `replication_packet.py`
- `external_replication_packet.py`
- `positive_support_packet_binding.py`
- `benchmark_registry.py`

## E4. 연속성·영향·옵션보존
- `continuity_checkpoint.py`
- `memory_integrity.py`
- `cross_agent_impact_metrics.py`
- `option_preservation_metrics.py`
- `live_reasoning_packet.py`

## E5. 반례·공격·탐색
- `edge_case_attack_planner.py`
- `edge_case_db.py`
- `ivs0r_probe.py`

## 테스트
주 회귀테스트는 `../tests/INDEX_KO.md`에서 찾는다.

## 수정 규칙
engine 동작을 바꾸면 관련 `tests/`를 함께 확인한다. 코드 존재를 실행 성공·현실검증으로 승격하지 않는다.
