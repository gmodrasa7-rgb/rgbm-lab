# S08B canonical positive-support packet 결합 통합 — 한글 원본1

날짜: 2026-09-23
범위: 코드 통합 1개 / canonical evidence consumer

## 관찰

직전 체크포인트에서 `engine/positive_support_packet_binding.py` primitive는 저장되어 있었지만 canonical `engine/evaluation_ledger.py`가 이를 호출하지 않아 integration 상태가 HOLD였다.

현재 재검수에서 canonical positive-support 경로는 source node의 독립재현 bool, direct-validation bool, lineage 일치만 검사하고 packet provenance binding은 수행하지 않는 상태였다.

## 가설

positive-support edge가 실제 존재할 때 canonical consumer가 별도 검증 registry를 요구하고 source/edge의 동일 packet ref를 그 registry에 결합하면, packet ref 없는 임의 self-certification 경로를 fail-closed로 줄일 수 있다.

## 숨은 가정

`validated_packet_refs` registry 자체가 신뢰 가능한 validator 결과에서 만들어진다는 보장은 아직 없다. 따라서 이번 통합은 실제 외부 독립성을 증명하지 않고 **canonical graph consumer와 packet provenance 사이의 구조적 결합**만 강화한다.

## 경쟁가설

policy JSON에 packet requirement가 이미 있으므로 코드 결합은 불필요하다.

이 가설은 기각한다. 직전 구현에서 policy 문구와 runtime consumer 사이 실제 호출 경로가 없었기 때문이다.

## 가장 강한 반례

공격자가 caller 수준에서 가짜 packet ref를 `validated_packet_refs` 집합에 삽입할 수 있다면 새 gate도 그 ref를 구조적으로 검증된 것으로 취급한다.

따라서 registry의 생성 provenance가 별도 validator 성공 결과와 결합되지 않는 한 이 변경만으로 causal independence 또는 attestation 진실성을 보장하지 못한다.

## 이번 최소 구현

1. `validate_evidence_graph_gate(..., validated_packet_refs=None)`를 추가했다.
2. positive edge마다 `require_validated_replication_packet_binding()`을 호출한다.
3. registry가 없거나 ref가 미등록이면 `EvidenceGraphGateError`로 fail-closed 한다.
4. `summarize_evidence_target()`도 registry를 전달한다.
5. gate의 required edge metadata에 `replication_packet_ref`를 추가했다.
6. 기존 positive-lineage 회귀 사양은 명시적 validated registry를 전달하도록 수정했다.
7. registry 미제공 positive edge가 실패해야 하는 회귀 사양을 추가했다.

현재 canonical graph의 positive-support edge type은 여전히 빈 배열이므로 기존 활성 evidence 상태에는 변화가 없다.

## 검증 경계

GitHub 재조회로 코드·테스트·gate 저장 상태는 확인했다.

현재 connector 세션에서는 pytest/CI 실행 성공을 관측하지 않았으므로 runtime execution PASS로 승격하지 않는다.

## 판정

**KEEP integration / HOLD validator-derived registry provenance**

- canonical packet-binding 호출 경로: KEEP
- positive edge에서 registry 미제공 fail-closed 사양: KEEP
- 구조적 결합이 실제 외부 독립성을 증명한다는 주장: KILL
- validated registry가 실제 packet validator 성공 출력에서만 파생된다는 주장: HOLD

## 저장 확인

- `engine/evaluation_ledger.py`: commit `075214f8`
- `tests/test_evaluation_ledger.py`: commit `50e19e54`
- `state/EVIDENCE_EDGE_SEMANTIC_GATE_v0_1.json`: commit `0c0f3963`

## 다음 단일 작업

`validated_packet_refs`를 caller가 임의 제공하는 집합이 아니라 **실제 replication packet validator 성공 결과에서 생성되는 registry**에 결합하는 최소 contract 1개를 설계·적용한다.
