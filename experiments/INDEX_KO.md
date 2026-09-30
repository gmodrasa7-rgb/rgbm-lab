# Experiments Index — 한글 원본1
### 2026-09-21

상태: **ACTIVE NAVIGATION INDEX**

이 색인은 실험 결과의 진실성을 승인하지 않는다. 목적은 **실험 식별자 충돌과 잘못된 참조를 막는 것**이다.

기계 판독 정본:
- `state/EXPERIMENT_REGISTRY_v0_1.json`

## 식별 규칙

1. 물리 경로는 provenance 보존을 위해 당장 rename하지 않는다.
2. 숫자 ID가 유일하면 `E###` 또는 전체 UID를 사용할 수 있다.
3. 숫자 ID가 충돌하면 **숫자만 사용 금지**. 전체 UID 또는 전체 경로를 사용한다.
4. 레지스트리에 있다는 사실은 실행·검증·재현을 뜻하지 않는다.
5. 각 실험의 실행상태와 해석경계는 해당 실험의 README/RESULT/RUN_RECORD를 확인한다.

## 현재 숫자 충돌

| 금지되는 단독 표기 | 고유 UID |
|---|---|
| `E022` | `E022:dynamic_reciprocal_continuity_insurance` |
| `E022` | `E022:uncertain_node_continuity` |
| `E037` | `E037:adaptive_information_reserve` |
| `E037` | `E037:open_world_intelligence_objective_capture` |
| `E039` | `E039:agency_ablated_correction` |
| `E039` | `E039:local_fitness_selection_trap` |

따라서 새 문서·코드·감사에서 `E022`, `E037`, `E039`만 단독으로 쓰지 않는다.

## 보조 파일 주의

- `experiments/e037_factorial_metrics.py`는 `E037:adaptive_information_reserve`의 독립성 요인분해 보조 구현으로 현재 README에서 참조된다.
- `experiments/vis_acs/`는 숫자 E-series와 별도 lineage다.

## 연구 흐름에서의 위치

실험은 `RESEARCH_MAP_KO.md`의 R2 계층이다.

`R0 목적/불변조건 → R1 운영정의/기제 → R2 실험/반증 → R4 검수/증거상태`

실험이 R0/R1을 자동으로 승인하지 않는다. 반대로 실패·negative result도 삭제하지 않고 이론 수정 정보로 보존한다.

- `E036:open_world_absence_false` — v2에서 TRUE_SUPPORTED / FALSE_SUPPORTED / UNRESOLVED / OUTSIDE_MODEL_SUPPORT의 4상태 경계판정을 형식화하고, 자기인증 완전성·영구 over-HOLD·권력역전·비가역성 반례를 결합한 17-case deterministic synthetic sanity test를 실행함. 현실 AI 일반화는 HOLD.

- `E043:recursive_extractive_future_dynamics` — RECA 미래분기·생성저수지·AI 이중가속 synthetic stress test

- `E044:ivs0r_exogenous_influence_separation` — IVS-0R 최초선택에서 외부 권위·보상·역할·프레이밍·획득경로 영향을 분리하는 designed benchmark; 아직 미실행.

- `E045:icm_surplus_allocation_bifurcation` — ICM floor 전후의 결핍구동 추출과 잉여구동 포획을 분리한 synthetic structural counterexample. 현실의 비단조/U형 관계는 UNRESOLVED.

- `E046:surplus_objective_amplification` — 동일 잉여에서 목적값 지형에 따라 포획·생성·협력이 모두 가능함을 보이는 최소 합성반례. 잉여량과 방향을 분리한다.

- `E047:objective_provenance_decomposition` — 관측결과와 원인구성을 분리하는 합성 식별 실험.
- `E048:objective_topology_path_dependence` — 작은 초기차이가 positive feedback 아래 서로 다른 장기 basin으로 확대될 수 있는지 검사.
- `E049:intervention_timing_hysteresis` — 동일 개입의 효과가 누적상태·시점·지속기간에 따라 달라지는지 검사.
- `E050:recursive_return_decompounding` — 현재 보상조정과 재귀수익고리 약화가 동등한지 비교.
- `E051:dynamic_objective_topology_empirical_identification` — E048–E050을 현실에서 식별하기 위한 사전등록형 측정·반증 프로토콜. 아직 미실행.

## 완전성 경계

이 INDEX는 **현재 정본·중요 흐름을 위한 큐레이션 색인**이며 디렉터리의 모든 파일을 나열하는 전수 목록이 아니다.

- 전체 물리경로 전수 목록: `docs/index/FULL_PATH_INDEX_v0_1_KO.md`
- 전체 역할별 전수 색인: `docs/index/REPOSITORY_ROLE_INDEX_v0_3_KO.md`
- 기계판독 역할 레지스트리: `state/REPOSITORY_CLASSIFICATION_v0_3.json`

따라서 이 INDEX에 파일명이 없다는 사실만으로 누락·삭제·비존재로 판정하지 않는다.
