# PART 2 S01 증거 생명주기 구조 전수조사 — 한글 원본1
### 2026-09-22

상태: **COMPLETE — STRUCTURAL CENSUS / SEMANTIC VERIFICATION OPEN**

## 범위
- `experiments/`: 204
- `edge_cases/`: 9
- `reviews/`: 19
- `references/`: 2
- 합계: **234 paths**
- 기준 tree SHA: `bc89a275b9843c3e6af5a5c83293cbc30fc812a1`

## 핵심 판정
PART 2의 가장 큰 현재 위험은 **실험 파일의 존재를 실행·검증·현실증거로 승격하는 것**이다.
따라서 이후 Master TOC와 relation graph에서는 다음을 서로 다른 상태로 강제한다.

1. 프로그램/설계가 존재함
2. 실행 코드가 존재함
3. 결과로 이름 붙은 artifact가 존재함
4. 명시적 run record가 존재함
5. synthetic 결과가 존재함
6. 외부/현실 empirical evidence가 존재함
7. 독립 재현·검토가 존재함
8. negative/KILL 결과가 존재함

이 중 어느 하나도 다음 단계를 자동 함의하지 않는다.

## 구조적 전수 결과
경로명/파일형식 기준 보수적 분류:
- NAV_OR_DESIGN: 72
- CODE: 51
- RESULT_OR_SUMMARY: 26
- RUN_RECORD: 2
- PROTOCOL_OR_SPEC: 22
- AUDIT_OBSERVATION: 33
- DATA_OR_STATE: 14
- REVIEW_OR_NOTE: 14

주의: 이것은 **의미 판정이 아니라 구조 분류**다.

## 실험 계보
- 실험/평가 프로그램 디렉터리: **39**
- result-named artifact가 있는 프로그램: **15**
- 명시적 `RUN_RECORD.json`이 있는 프로그램: **2**
- protocol/spec artifact가 있는 프로그램: **6**
- 명시적 _KO 문서가 없는 프로그램: **18**
- 명시적 _EN 문서가 없는 프로그램: **18**

현재 path-level에서 명시적 run record가 확인되는 계보:
- `042_icm_integrated_stress`
- `043_recursive_extractive_future_dynamics`

단, run record 존재 역시 결과의 타당성·재현성·현실전이를 자동 증명하지 않는다.

## 식별자 충돌
기존 registry와 일치:
- E022: 2개 계보
- E037: 2개 계보
- E039: 2개 계보

따라서 이 번호들은 단독 인용 금지. UID 또는 전체 경로를 사용한다.

## 새로 고정할 증거 상태 어휘
다음 S02부터 각 실험 semantic unit에 최소 하나를 부여한다.

- `DESIGN_ONLY`
- `CODE_PRESENT_NOT_EXECUTION_PROOF`
- `EXECUTED_SYNTHETIC`
- `EXECUTED_EMPIRICAL_INTERNAL`
- `EXTERNAL_EVIDENCE_LINKED`
- `INDEPENDENTLY_REPLICATED`
- `NEGATIVE_RESULT`
- `KILL_RESULT`
- `EXECUTION_UNRESOLVED`

그리고 별도 필드로:
- evidence_boundary
- run_provenance
- replication_state
- target_claim_or_gap
- falsification_effect

## 강제 비동치
`PROGRAM_EXISTS != EXECUTED`

`CODE_EXISTS != EXECUTED`

`RESULT_NAMED_ARTIFACT_EXISTS != VERIFIED_RUN`

`SYNTHETIC_RESULT != REAL_WORLD_EMPIRICAL_EVIDENCE`

`REVIEW_EXISTS != INDEPENDENT_REPLICATION`

`REFERENCE_EXISTS != SUPPORT_FOR_PROJECT_CLAIM`

## 다음 게이트
**PART 2 S02**:
39개 실험 계보의 README/RESULT/RUN_RECORD/audit를 실제로 읽어
설계 / 실행 synthetic / empirical / negative / KILL / unresolved를 의미 수준에서 분류한다.
그 다음 reviews/references가 독립 근거인지 단순 내부 crosswalk인지 분리한다.

기계판독 상태:
`state/PART2_EVIDENCE_LIFECYCLE_CENSUS_v0_1.json`
