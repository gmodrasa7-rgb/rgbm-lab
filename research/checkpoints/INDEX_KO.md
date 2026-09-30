# research/checkpoints 색인 — 한국어 원본1
2026-09-29

상태: **COMPLETE DIRECTORY INDEX FOR 62 FILES / 31 KO-EN PAIRS**

이 디렉터리는 31개의 독립 과학결과가 아니라 세 개의 서로 다른 계보를 담는다.

## A. P1S01 U02–U21 — 직렬 반증계보 전반부

- 범위: KO/EN 20쌍.
- 현재 해석: U22–U44와 이어지는 **하나의 U02–U44 직렬 반증계보**.
- 통합 색인: `../P1S01_U02_U44_SERIAL_FALSIFICATION_LINEAGE_v0_1_KO.md`
- 증거지위: logical/synthetic constraint discovery. 현실 효과크기·빈도·보편성은 별도 empirical evidence 없이는 HOLD.

핵심 흐름:
`무조건 공존수렴 반례 → toy 경계 → 권력상태 → 복구구조 → 시간/탐지 → 실행권 → 자원 → 사용권 → 공통원인 독립성`

## B. S08B — positive-support provenance binding 구현/감사 계보

파일:
- `2026-09-22_S08B_GRAPH_PROMOTION_PATH_AUDIT_KO.md`
- `2026-09-23_S08B_INDEPENDENCE_FLAG_BINDING_AUDIT_KO.md`
- `2026-09-23_S08B_PACKET_BINDING_PRIMITIVE_KO.md`
- `2026-09-23_S08B_CANONICAL_PACKET_BINDING_INTEGRATION_KO.md`
- `2026-09-23_S08B_VALIDATOR_DERIVED_PACKET_REGISTRY_KO.md`

현재 상태 재검수:
- `state/EVIDENCE_EDGE_SEMANTIC_GATE_v0_1.json`의 `positive_support_edge_types=[]` → **활성 positive-support 0**.
- `engine/positive_support_packet_binding.py`에 validator-derived registry builder 존재.
- 그러나 `engine/evaluation_ledger.py`의 canonical API는 아직 caller-supplied `validated_packet_refs`를 직접 받음.
- 따라서 **현재 오염 신호는 없지만 미래 positive-support 활성화 전 API binding blocker가 남아 있음**.

이 5개 checkpoint는 독립 검증 5회가 아니라 **하나의 구현·감사 계보**다.

## C. evaluation_ledger 쓰기사고·복구 계보

파일:
- `2026-09-23_EVALUATION_LEDGER_WRITE_FAILURE_RECOVERY_KO.md`
- `2026-09-23_EVALUATION_LEDGER_RECOVERY_STATIC_EQUIVALENCE_KO.md`
- `2026-09-23_EVALUATION_LEDGER_EXECUTION_PATH_AUDIT_KO.md`
- `2026-09-23_EVALUATION_LEDGER_EXACT_RESTORE_PATH_KO.md`
- `2026-09-23_EVALUATION_LEDGER_SERVER_SIDE_RESTORE_ATTEMPT_KO.md`
- `2026-09-23_EVALUATION_LEDGER_RECOVERY_RESOLVED_KO.md`

현재 해석:
- PLACEHOLDER 전체-file overwrite 사고와 복구과정의 **운영 provenance/incident lineage**.
- 후속 정적 정규화 비교에서 top-level 함수 16/16 동일 토큰열로 수렴했다는 내부 정적 결과가 기록됨.
- 이는 runtime PASS가 아니다. 해당 기록 자체도 `runtime execution PASS = UNRESOLVED`를 유지한다.
- 따라서 연구 주장을 지지하는 과학증거로 세지 않는다.

## 증거계수 규칙

- checkpoint file count ≠ independent evidence count.
- 구현 저장 ≠ 실행 성공.
- 정적 동등성 ≠ runtime 동등성.
- runtime 동등성 ≠ 외부 독립재현.
- positive-support edge 0이라는 현재 관측 ≠ 미래 ingestion 취약점 부재.

## 현재 우선행동

1. U-series는 `../P1S01_U02_U44_SERIAL_FALSIFICATION_LINEAGE_v0_1_KO.md`에서 통합 판독.
2. S08B는 positive-support 활성화 전에 caller-supplied registry blocker를 닫아야 함.
3. ledger 복구계보는 사고기록으로 보존하되 본연구 우선순위를 다시 점유하지 않음.

## 완전성 경계

이 INDEX는 **현재 정본·중요 흐름을 위한 큐레이션 색인**이며 디렉터리의 모든 파일을 나열하는 전수 목록이 아니다.

- 전체 물리경로 전수 목록: `docs/index/FULL_PATH_INDEX_v0_1_KO.md`
- 전체 역할별 전수 색인: `docs/index/REPOSITORY_ROLE_INDEX_v0_3_KO.md`
- 기계판독 역할 레지스트리: `state/REPOSITORY_CLASSIFICATION_v0_3.json`

따라서 이 INDEX에 파일명이 없다는 사실만으로 누락·삭제·비존재로 판정하지 않는다.
