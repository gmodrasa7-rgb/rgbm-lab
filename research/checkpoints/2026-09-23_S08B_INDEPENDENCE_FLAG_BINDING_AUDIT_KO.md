# S08B 독립 외부재현 플래그 결합 검수 — 한글 원본1

날짜: 2026-09-23
범위: claim 1개 / positive-support source flag의 provenance 결합 여부

## 관찰

현재 `engine/evaluation_ledger.py`의 positive-support 소비 경로는 source evidence node에서 다음을 직접 읽는다.

- `independent_external_replication == true`
- `project_claim_direct_validation == true`
- `source_lineage_group`
- edge의 `lineage_id` 일치

그러나 이 경로는 `replication_packet_ref`를 요구하지 않으며 `engine/replication_packet.py` 또는 `engine/external_replication_packet.py` validator를 호출하지 않는다.

반대로 `state/EVIDENCE_EDGE_SEMANTIC_GATE_v0_1.json`의 정책 문구는 미래 positive-support source가 structurally valid replication packet을 참조하고 별도 S06/S07 review를 통과해야 한다고 선언한다.

따라서 현재는 **정책과 실행 gate 사이에 결합 누락**이 있다.

## 가설

`independent_external_replication=true`는 현재 graph positive-support ingestion 층에서 validator-derived fact가 아니라 저장된 source-node metadata flag다.

## 숨은 가정

이 판정은 `evaluation_ledger`의 canonical positive-support gate 경로에 한정한다. 저장소의 모든 미래/비정본 consumer가 조사되었다는 뜻은 아니다.

## 경쟁가설

“별도 packet validator가 존재하고 gate 정책이 packet requirement를 선언하므로 source-node flag도 사실상 검증된 값이다.”

이 경쟁가설은 현재 구현에서 지지되지 않는다. packet validator 존재와 graph flag의 실제 데이터 결합은 별개이며, graph gate에는 그 연결 검사가 없다.

## 가장 강한 반례

기존 `tests/test_evaluation_ledger.py::test_positive_support_counts_independent_lineages_not_duplicate_edges`는 기존 evidence node에 직접:

- `source_lineage_group = external lineage`
- `independent_external_replication = true`
- `project_claim_direct_validation = true`

를 기록한 뒤 positive edge를 추가하고 positive support/independent lineage count를 기대한다.

이 fixture에는 replication packet reference나 packet validator result가 없다.

즉 현재 테스트 사양 자체가 “packet 결합 없이 flag만으로 positive-source gate를 통과시키는 구조”를 허용하고 있다.

## 반례의 약점

현재 canonical gate의 `positive_support_edge_types=[]`이므로 이 경로는 실제 정본 positive support를 지금 생성하지 않는다.

따라서 이것은 **현재 활성 evidence 오염**이 아니라 **미래 positive type 활성화 전 반드시 닫아야 할 dormant ingestion vulnerability**다.

## 검증 가능한 예측

미래에 positive edge type을 활성화하면서 현재 코드 구조를 그대로 유지하면, packet reference/validator binding 없이도 필요한 node flag와 edge metadata를 직접 기록하여 positive-support 후보가 소비될 수 있다.

현재 세션에서는 CI/pytest 실행을 관측하지 않았으므로 runtime PASS/FAIL로 승격하지 않는다. 다만 코드 경로와 저장된 회귀테스트의 기대값은 이 예측을 직접 지지한다.

## 최소비용 실험

다음 원자 단위에서 positive-support fixture에서 replication packet binding을 제거한 상태를 명시적 실패 케이스로 바꾸고, graph gate가 packet provenance 없이는 fail-closed 하도록 최소 결합 규칙을 설계한다.

## 판정

**MODIFY**

- 현재 positive-support 비활성 상태: KEEP
- `independent_external_replication`의 graph-level self-certification 가능성: MODIFY
- “flag가 이미 packet validator 결과에 결합돼 있다”: FALSE_SUPPORTED (canonical evaluation_ledger 경로)
- 실제 외부 독립성 자체: OUTSIDE_REPOSITORY_METADATA_SUPPORT

## 다음 단일 작업

positive-support source가 임의 bool이 아니라 검증된 replication packet provenance에 결합되어야 한다는 **최소 fail-closed binding contract 1개**를 코드/테스트 수준에서 설계·적용한다.