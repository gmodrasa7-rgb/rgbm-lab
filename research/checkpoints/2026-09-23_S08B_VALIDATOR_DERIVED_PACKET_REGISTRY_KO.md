# S08B validator-derived packet registry — 한글 원본1

날짜: 2026-09-23
범위: registry 생성 contract 1개

## 관찰
직전 canonical consumer 통합은 `validated_packet_refs`를 요구하지만 caller가 임의 집합을 공급할 수 있었다. 따라서 registry 이름만으로 검증 provenance가 보장되지 않았다.

또한 두 packet validator를 재검수한 결과, 일반 `replication_packet.validate_replication_packet()`은 `positive_support_activated=False`, `independence_verified=False`를 명시하며 구조 후보만 만든다. 반면 `external_replication_packet.validate_packet()`은 REVIEWED/실행/사전등록/lineage review 등 positive-edge 구조조건을 검사해 `positive_edge_structurally_eligible`을 반환한다.

## 가설
registry를 `external_replication_packet.validate_packet()` 성공 결과 중 structural positive eligibility가 true인 packet에서만 파생하면 caller 임의 문자열 집합보다 강한 provenance 결합을 얻는다.

## 숨은 가정
external packet validator 자체의 독립성 판정이 충분하다는 가정은 허용하지 않는다. 실제로 기존 테스트에는 의미적으로 공유된 dependency가 단순 문자열 alias 검사를 피하여 structural eligibility를 통과하는 known gap이 기록돼 있다.

## 경쟁가설
validator가 true를 반환하면 모든 shared dependency도 안전하다고 볼 수 있다.

기각. `COMMON_EVALUATOR_SERVICE_USED_BY_EXECUTOR_AND_REVIEWER` 같은 의미적 공통 의존성이 현재 validator의 exact-alias 검사에는 잡히지 않는 반례가 이미 존재한다.

## 가장 강한 반례
공통 evaluator/service가 executor와 reviewer를 동시에 오염시키지만 lineage 문자열과 직접 일치하지 않으면 packet은 structural positive candidate가 될 수 있다. 이 packet을 그대로 registry에 넣으면 독립 검토의 상관오류를 positive-support 경로로 전달할 수 있다.

## 반례의 약점
공유 dependency가 존재한다는 사실만으로 실제 비독립성이 확정되는 것은 아니다. 따라서 영구 KILL이 아니라 semantic shared-dependency review가 생길 때까지 registry 승격만 HOLD하는 보수적 경계가 적절하다.

## 최소 구현
`engine/positive_support_packet_binding.py`에 `build_structurally_eligible_packet_refs()`를 추가했다. 이 함수는 external packet validator를 실제 호출하며 structural eligibility가 true인 packet만 후보로 삼는다. 추가로 현재 semantic shared-dependency 판별 공백 때문에 `shared_dependencies`가 하나라도 선언된 packet은 registry에서 HOLD한다.

기존 known-gap fixture에 회귀 테스트 1개를 추가하여 validator structural eligibility가 true여도 shared dependency가 선언된 packet ref는 registry에 들어가지 않아야 함을 명시했다.

GitHub 저장 및 재조회는 확인했다. pytest/CI 실행 성공은 이번 실행에서 관측하지 않았으므로 runtime PASS로 승격하지 않는다.

## 판정
**MODIFY / KEEP conservative registry builder / HOLD end-to-end enforcement**

- caller 임의 registry를 검증 provenance로 취급: KILL
- external validator-derived structural registry builder: KEEP
- declared shared dependency가 있는 packet의 registry 승격: HOLD
- structural eligibility를 실제 외부 독립성 증명으로 승격: KILL

## 저장
- builder 최종 commit: `8a9a7762`
- 회귀테스트 commit: `db8cb3b0`

## 다음 단일 작업
`evaluation_ledger`가 외부에서 임의 `validated_packet_refs` 집합을 직접 받는 경로를 제거하거나 격리하고, raw packet 입력에서 `build_structurally_eligible_packet_refs()`를 통해서만 registry를 생성하도록 canonical API를 fail-closed로 변경한다.
