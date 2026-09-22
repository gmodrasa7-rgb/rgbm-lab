# S08B positive-support packet 결합 원자 체크포인트 — 한글 원본1

날짜: 2026-09-23
범위: 코드 계약 1개

## 관찰
직전 검수에서 canonical `evaluation_ledger`는 `independent_external_replication=true`를 직접 소비하지만 replication packet validator 결과와 결합하지 않는 것으로 확인됐다. 현재 positive-support edge type은 비활성이라 활성 오염은 아니다.

## 가설
positive-support source와 edge가 동일한 `replication_packet_ref`를 가리키고, 그 ref가 별도 검증을 통과한 packet registry에 존재할 때만 구조적 후보 자격을 허용하면 임의 bool self-certification 경로를 한 단계 차단할 수 있다.

## 숨은 가정
`validated_packet_refs`를 만드는 상위 단계가 실제 packet validator 결과에서 파생되어야 한다. caller가 registry 자체를 임의 조작할 수 있다면 이 계약만으로 독립성은 증명되지 않는다.

## 경쟁가설
source-node bool과 lineage 일치만으로 충분하다. 직전 반례 때문에 기각한다. packet provenance와 실제 결합되지 않기 때문이다.

## 가장 강한 반례
공격자가 source와 edge에 같은 가짜 packet ref를 쓰고 그 ref를 caller-supplied registry에도 넣을 수 있다. 따라서 새 primitive는 실제 외부 독립성 증명이 아니라 **구조적 binding primitive**일 뿐이다.

## 반례의 약점
registry가 별도 validator의 성공 출력으로만 생성되도록 다음 단계에서 결합하면 이 공격면을 줄일 수 있다.

## 최소비용 실험/구현
`engine/positive_support_packet_binding.py`를 추가해 다음을 fail-closed로 요구했다.
1. source의 non-empty `replication_packet_ref`
2. edge의 non-empty `replication_packet_ref`
3. source/edge ref 동일성
4. ref가 `validated_packet_refs`에 존재

`tests/test_positive_support_packet_binding.py`에 정상 1개와 실패 3개 사양을 저장했다. 현재 connector 세션에서는 pytest 실행을 관측하지 않았으므로 테스트 실행 성공으로 승격하지 않는다.

## 판정
**KEEP primitive / HOLD integration**

primitive 자체는 임의 bool보다 강한 구조적 결합을 제공하므로 KEEP. 그러나 아직 canonical `evaluation_ledger` 소비 경로에 연결되지 않았으므로 runtime enforcement는 HOLD.

## 다음 단일 작업
`evaluation_ledger`의 positive-support 소비 경로가 이 primitive를 실제 호출하고, validated registry 없이 positive edge가 존재하면 fail-closed 하도록 최소 통합 1개를 수행한다.
