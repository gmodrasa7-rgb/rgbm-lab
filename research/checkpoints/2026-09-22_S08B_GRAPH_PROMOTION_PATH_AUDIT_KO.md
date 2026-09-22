# S08B 그래프 승격 경로 원자 검수 — 한글 원본1

날짜: 2026-09-22
범위: claim 1개 / evidence-graph 소비 경로

## 관찰

`engine/evaluation_ledger.py`의 `validate_evidence_graph_gate()`는 positive-support edge가 활성화된 경우 source evidence node의 `independent_external_replication=true`, `project_claim_direct_validation=true`, canonical `source_lineage_group`, edge의 lineage 일치를 요구한다.

그러나 현재 `state/EVIDENCE_EDGE_SEMANTIC_GATE_v0_1.json`의 `positive_support_edge_types`는 빈 배열이며 `explicitly_positive_support_edges=0`, `independent_external_replication_nodes=0`이다. 따라서 현재 canonical gate 상태에서는 S08B packet의 `positive_edge_eligible=true`가 곧바로 positive-support edge로 자동 승격되는 활성 경로가 없다.

## 가설

현재 상태에서 `positive_edge_eligible=true`만으로 canonical evidence graph support가 자동 증가한다는 가설은 지지되지 않는다.

## 숨은 가정 / 반례

이 결론은 repository-wide 모든 consumer가 조사되었다는 뜻이 아니다. gate 자체도 `repository_wide_consumer_scan_completed=false`, `runtime_automatic_enforcement=false`를 기록한다. 따라서 다른 미조사 consumer가 별도 승격을 수행할 가능성은 open-world에서 `UNRESOLVED`다.

또한 미래에 positive edge type을 활성화하면 source node의 `independent_external_replication=true`가 실제 외부 독립성 증명과 연결되지 않은 채 self-certification 통로가 될 수 있다. 현재 비활성 상태는 이 미래 취약점을 제거하지 않는다.

## 판정

**KEEP (현재 비활성 fail-closed 상태) / HOLD (repository-wide 자동승격 부재 주장)**

현재 확인 범위에서는 자동승격 위험이 활성화되어 있지 않다. 이를 전체 저장소의 부재 증명으로 승격하지 않는다.

## 다음 단일 작업

`independent_external_replication=true` source-node flag가 S08B의 provenance-bounded validator 결과와 실제로 결합되는지, 또는 사람이 임의로 기록할 수 있는 self-certification 필드인지 claim 1개로 추적한다.
