# tests 목차 — 한국어 정본

상태: **ACTIVE REGRESSION TEST NAVIGATION**

`tests/`는 코드·규칙·실험 구현의 회귀테스트다. 테스트 파일 존재와 실제 실행 PASS는 분리한다.

## T0. 저장소·정본·연속성

- `test_repository_structure.py`
- `test_canonical_context_integrity.py`
- `test_memory_integrity.py`
- `test_continuity_checkpoint.py`
- `test_domain_boundary.py`

## T1. 평가·증거·복제

- `test_evaluation_ledger.py`
- `test_external_replication_packet.py`
- `test_replication_packet.py`
- `test_positive_support_packet_binding.py`
- `test_reasoning_regression_gate.py`
- `test_necessity_review.py`

## T2. 개별 E-series 실험

`test_e008_*`, `test_e011_*`, `test_e019_*` … `test_e039_*`가 각 실험 구현을 검증한다.

## T3. 런타임·노드·IVS-0R

- `test_intersection_runtime.py`
- `test_node_protocol.py`
- `test_live_reasoning_packet.py`
- `test_ivs0r_blinding.py`
- `test_ivs0r_probe.py`

## T4. VIS/ACS·edge case·옵션보존

- `test_vis_acs_blinding.py`
- `test_vis_acs_registry.py`
- `test_vis_acs_score.py`
- `test_edge_case_attack_planner.py`
- `test_edge_case_db.py`
- `test_option_preservation_metrics.py`

## 원칙

테스트의 역할은 구현 회귀 탐지다. synthetic PASS를 현실 일반화 증거로 승격하지 않는다.
