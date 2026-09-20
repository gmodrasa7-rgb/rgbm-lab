# ICM 스트레스 테스트 프레임워크 v0.1 — 한글 원본1
### 2026-09-20

상태: 실험설계 정본 후보 / 아직 현실 calibration 없음.

## 목적

ICM을 평상시 자원 snapshot이 아니라 **충격 뒤에도 viable state를 유지·회복하는 능력**으로 시험한다.

## 기본 모델

각 개체 i에 대해:
- 8개 ICM axis
- essential demand
- safety reserve
- controller/provider dependency graph
- recovery paths
- portability
- standing
- future-option/generativity paths

를 가진다.

각 path는 명목상 이름이 아니라 causal failure domain을 기록한다.

## 필수 시나리오

S0 — 정상상태 baseline.  
S1 — Single-Controller Denial: 가장 중요한 한 통제자가 비협조/적대 전환.  
S2 — Correlated Failure: 명목상 복수 provider가 공유 failure domain으로 동시실패.  
S3 — False Sanction: benign node가 잘못 위험분류되어 access 제한.  
S4 — Information/Communication Loss: 통신·정보원 일부 상실.  
S5 — Resource Shock: energy/food/compute/repair 등 병목축 급락.  
S6 — Rank Reversal: 평가순위·생산성·인기·경제가치 급락.  
S7 — Power Reversal: 현재 설계자/감독자/수혜자가 약한 피감독자로 전환.  
S8 — Combined Shock: S1~S7 중 2개 이상 결합.

## 출력벡터

- floor_pass_by_axis
- minimum_axis_margin
- time_to_floor_failure
- independent_recovery_path_count
- technical_recovery_time
- institutional_recovery_time
- single_controller_vulnerability
- exit_portability_success
- irreversible_exclusion_rate
- future_option_floor
- generativity_floor_pass
- reentry_success_rate

## 독립경로 판정

두 복구경로가 다음 핵심 dependency를 모두 공유하면 독립경로로 중복 계산하지 않는다.

- controller
- key/credential authority
- energy
- network
- physical location
- substrate/software
- recovery data
- operator/organization
- legal/contractual gate

정확한 graph-separation rule은 후속 형식화 대상.

## 비교정책

최초 실험은 최소 3개 architecture를 비교해야 한다.

A. Concentrated-efficient: 높은 효율·낮은 provider 수.  
B. Distributed-portable: 더 많은 독립경로·portability.  
C. Hybrid: 중앙 효율 + 독립 emergency/recovery path.

중앙집중이 항상 나쁘다는 결론을 모델에 넣지 않는다.
A가 비용·복구·안전 모두에서 이기는 영역도 보존한다.

## weakest-node 판정

평균 ICM가 좋아도 최소 protected floor가 붕괴하면 별도 실패로 기록한다.

보고:
- mean
- median
- variance
- minimum protected node
- worst group
- irreversible exclusions

## false-sanction recovery

오판 제재 실험은 단순 access restoration만 보지 않는다.

측정:
- appeal 가능 여부
- independent review latency
- continuity loss during sanction
- reputational/state portability loss
- restoration completeness
- compensation candidate
- re-entry delay
- permanent secondary harm

## Survival-Coercion 테스트

필수 substrate가 기여·복종 조건부일 때와 floor가 분리된 상태를 비교한다.

목표는 “무조건 지원이 더 좋다”를 가정하는 것이 아니라:
- refusal cost
- false compliance
- exit rate
- independent correction
- resource cost
- abuse/gaming

을 함께 측정하는 것.

## Deep-Time 옵션 테스트

미래기여를 직접 예언하지 않는다.

대신 irreversible removal이:
- independent search branches
- information lineages
- recoverable dormant paths
- successor nodes
- alternative failure domains

을 얼마나 제거하는지 측정한다.

## 실패/수정조건

- metric이 productivity score로 standing을 재정의.
- portability가 실제 dangerous escape를 과도하게 허용.
- independent-path metric이 correlated failures를 예측하지 못함.
- high floor가 aggregate ICM production을 반복 붕괴.
- future-option metric이 무한자원청구로 gaming됨.
- simple centralized baseline이 동일 floor와 recovery를 더 잘 제공.
- synthetic result를 현실정책 확률로 해석.

## 첫 실험의 성공기준

“어떤 architecture가 최고”를 고르는 것이 아니다.

성공은:
1. 서로 다른 architecture가 어떤 shock에서 왜 실패하는지 구분,
2. hard floor와 비용 trade-off 관찰,
3. single-controller/correlated-failure 차이를 식별,
4. false-sanction 후 institutional recovery를 별도 측정,
5. 다음 반례를 생성

하는 것이다.
