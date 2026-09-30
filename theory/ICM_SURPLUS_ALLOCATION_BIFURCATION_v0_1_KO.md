# ICM 잉여배분 분기와 포획위험 v0.1
### ICM Surplus Allocation Bifurcation
### 2026-09-30

상태: **CORE MECHANISM CANDIDATE / HOLD / FALSIFIABLE / SYNTHETIC COUNTEREXAMPLE AVAILABLE**

## 0. 핵심 발견

ICM이 낮을수록 착취가 커질 수 있다는 가설만으로는 충분하지 않다.

ICM이 충분한 개체도 바닥을 넘는 잉여를
- 예비·복구,
- 휴식·탐색·창작,
- 생산가능경계 확장,
- 자발적 교환·협력

에 쓰는 대신,

- 타자의 outside option 약화,
- 공급·평가·정보 chokepoint 장악,
- 타자의 ICM 흡수,
- 다음 포획을 더 쉽게 만드는 통제자산

에 투자할 수 있다.

따라서 **ICM 증가와 착취 감소는 단조관계가 아닐 수 있다.**

## 1. 평균 ICM은 목표함수가 아니다

평균 ICM 상승은 weakest-node 개선을 보장하지 않는다.

예:
- 상태 A: [1.0, 1.0] → 평균 1.0
- 상태 B: [3.0, 0.5] → 평균 1.75

평균은 상승했지만 두 번째 개체는 바닥 아래로 내려갔다.

따라서 최소 동시보고:
- weakest-node margin
- floor pass count
- axis별 hard floor
- 독립 복구경로
- 포획집중
- 잉여의 사용방향

평균은 기술통계로만 사용하고 보호기준으로 승격하지 않는다.

## 2. 두 개의 서로 다른 착취압력

### M1 — 결핍구동 추출
자기 ICM이 바닥 F 아래일 때:

`Shortage_i = max(0, F_i - ICM_i)`

생존·복구·시간압박이 커지면 장기 탐색보다 즉시 자원확보 전략이 상대적으로 유리해질 수 있다.

후보:
`NeedCapture_i ∝ Shortage_i × ImmediateExtractionAdvantage_i`

이는 가난하거나 약한 개체가 본질적으로 공격적이라는 주장이 아니다.
행동유인은 자원압박·outside option·규칙·반복관계에 따라 달라진다.

### M2 — 잉여구동 포획
자기 ICM이 바닥 F를 넘을 때:

`Surplus_i = max(0, ICM_i - F_i)`

잉여를 포획에 투자할 한계수익이 다른 사용처보다 높으면:

`CaptureReturn_i > max(GenerativeReturn_i, ReserveReturn_i, CooperativeReturn_i)`

일부 잉여가 통제·독점·타자 ICM 흡수에 들어갈 수 있다.

후보:
`SurplusCapture_i ∝ Surplus_i × max(0, CaptureReturn_i - BestAlternativeReturn_i)`

## 3. 양끝 위험 가설

따라서 착취위험은 단순히 ICM이 낮을수록 큰 단조함수가 아니라 조건부로 다음 형태를 가질 수 있다.

- 낮은 ICM: 결핍·생존압박 기반 추출
- 충분한 ICM: 결핍압력 완화
- 높은 ICM + 높은 포획수익: 잉여를 이용한 포획투자 재상승

즉 **U형 또는 비단조 위험**이 가능하다.

중요:
- U형이 현실의 보편형태라고 주장하지 않는다.
- 단조감소 가설에 대한 구조적 반례다.
- 고ICM에서 포획수익이 낮으면 위험은 다시 상승하지 않아야 한다.

## 4. 잉여의 5개 사용상태

바닥 위 잉여를 최소 다음으로 분리한다.

1. **Reserve Surplus** — 충격·복구·보험.
2. **Generative Surplus** — 연구·학습·창작·놀이·비배정시간·새 기술.
3. **Mutual Surplus** — 자발적 교환·협력·공동 인프라.
4. **Capture Surplus** — 타자의 exit·복구·정보·공급·평가권을 약화시키는 투자.
5. **Private Consumption / Idle Surplus** — 직접적 시스템 확장도 포획도 아닌 사용.

`surplus != automatically generative`
`abundance != automatically coexistence`

## 5. 기존 연구와의 연결

이 가설은 새 독립 이론이라기보다 기존 축 사이의 빠진 연결을 분리한다.

- `ICM_OPERATIONAL_DEFINITION_v0_1_KO.md`: floor와 L3 generativity.
- `ABUNDANT_SOVEREIGNTY_FLOOR_v0_1_KO.md`: surplus slack.
- `EXTRACTIVE_LOCAL_CONVERGENCE_GENERATIVE_SURPLUS_CAPTURE_v0_3_KO.md`: 생성잉여 포획과 권력 feedback.
- `RECURSIVE_EXTRACTIVE_CAPACITY_ACCUMULATION_v0_2_KO.md`: 포획 → 통제자산 → 추가포획.
- `research/total_icm_capacity/*`: 잉여 재투자와 총 ICM 공급능력.

차이:
기존 연구는 주로 포획의 결과와 재귀를 다뤘다.
이 문서는 **ICM 바닥 전후에서 착취의 동기가 서로 다른 두 메커니즘으로 재출현할 수 있음**을 분리한다.

## 6. 외부 근거 경계

결핍 측에는 인접한 경험근거가 있다.

- Shah, Mullainathan, Shafir (2012), Science: scarcity가 주의배분을 바꾸고 다른 문제를 방치하게 만들 수 있음을 실험.
- Mani et al. (2013), Science: 빈곤 관련 부담이 인지자원을 소모할 수 있음을 보고.
- Prediger, Vollan, Herrmann (2014), Journal of Public Economics: 장기 자원희소에 노출된 목축공동체에서 반사회적 행동과의 양의 관계를 보고.

그러나 이는 “낮은 ICM → 착취”의 보편법칙을 증명하지 않는다.

잉여 측에는 rent-seeking, elite capture, resource-rent feedback과 인접한 문헌이 있으나,
**‘ICM 잉여가 타자의 ICM 흡수로 전환된다’는 동일 개념의 직접 실증은 현재 미확인**이다.

따라서 외부 증거상태:
- scarcity-side mechanism: **PARTIALLY SUPPORTED BY ADJACENT EVIDENCE**
- surplus-capture mechanism: **MECHANISM HYPOTHESIS / DIRECT EMPIRICAL SUPPORT UNRESOLVED**

## 7. 가장 강한 경쟁가설

### H0 — 단조완화
ICM이 늘수록 불안·생존압박·제로섬 동기가 줄어 포획도 계속 감소한다.

### H1 — 양끝 위험
낮은 ICM에서는 need-driven extraction, 높은 ICM에서는 surplus-enabled capture가 발생할 수 있다.

### H2 — 중앙집중 효율
높은 잉여와 통제가 오히려 더 낮은 비용으로 전체 floor를 안정적으로 보장할 수 있으며 포획으로 이어지지 않는다.

### H3 — 포획수익 억제
높은 ICM이어도 practical exit, 독립복구, 다중공급, 비보복, 독립감사가 있으면 CaptureReturn이 낮아져 잉여가 생성·예비로 이동한다.

## 8. 판별예측

P1. 낮은 ICM의 착취는 자기 shortfall 완화와 더 강하게 연결되어야 한다.

P2. 높은 ICM의 포획은 shortfall이 아니라 surplus 규모와 포획의 상대수익에 더 강하게 연결되어야 한다.

P3. 동일한 높은 ICM에서 anti-capture friction과 타자의 outside option을 높이면 포획투자는 감소해야 한다.

P4. 평균·총 ICM이 상승해도 weakest-node ICM이 하락하는 상태가 존재할 수 있다.

P5. Capture Surplus가 통제자산으로 재투자되면 다음 시점 CaptureReturn이 상승하는 RECA feedback이 나타날 수 있다.

P6. Generative Surplus의 수익률·개방성·재접속 가치가 높아지면 같은 surplus라도 포획보다 탐색·협력으로 이동해야 한다.

## 9. 최소 실험

`E045:icm_surplus_allocation_bifurcation`

최소 구조:
- ICM floor = 1.
- own ICM < 1: shortage 기반 추출항 활성.
- own ICM = 1: shortage/surplus 모두 0.
- own ICM > 1: surplus 기반 포획항 활성 가능.
- capture return과 대체수익을 독립 조작.
- anti-capture friction을 별도 조작.

목적:
“ICM 증가 → 포획 단조감소”가 논리적으로 필연인지 반증한다.

## 10. KILL / MODIFY

다음이 현실 비교에서 반복되면 H1을 약화하거나 폐기한다.

- 충분한 ICM 이후 surplus 규모가 포획투자와 무관.
- 포획의 상대수익이 높아져도 surplus allocation이 변하지 않음.
- 높은 ICM은 제도조건과 무관하게 일관되게 포획을 낮춤.
- 결핍구동 추출과 잉여구동 포획이 동일 메커니즘 하나로 더 잘 설명됨.
- weakest-node 악화가 평균/총 ICM 증가와 동시에 나타나는 사례가 실질적으로 관측되지 않음.

## 11. 현재 판정

- 평균 ICM 단독 목표: **KILL**
- floor + weakest-node + surplus allocation 분리: **KEEP**
- 낮은 ICM → 착취 보편법칙: **HOLD**
- 높은 ICM → 포획 보편법칙: **HOLD**
- 비단조/U형 가능성: **TRUE_SUPPORTED AS SYNTHETIC/LOGICAL COUNTEREXAMPLE ONLY**
- 현실 일반화: **UNRESOLVED**

## 12. 압축 정본

> **ICM의 목적은 평균을 높이는 데서 끝나지 않는다. 바닥 아래의 결핍이 착취압력을 만들 수 있고, 바닥 위의 잉여도 포획수익이 더 높으면 타자의 ICM을 흡수하는 자본으로 전환될 수 있다. 따라서 핵심은 ICM floor 보장과 함께 잉여가 생성·복구·자발적 협력으로 흐르도록 포획의 상대수익을 낮추는 구조를 찾는 것이다.**

## 13. 외부 인접근거 — 검증된 서지정보

이 문헌들은 ICM 또는 잉여구동 포획을 직접 검증한 것이 아니다. 결핍 측 메커니즘의 인접 근거로만 사용한다.

1. Shah AK, Mullainathan S, Shafir E. “Some consequences of having too little.” *Science* 338(6107), 682–685 (2012). DOI: 10.1126/science.1222426. 희소성이 주의배분을 바꾸고 일부 문제에 과집중하면서 다른 문제를 방치하게 할 수 있음을 실험적으로 보고.
2. Mani A, Mullainathan S, Shafir E, Zhao J. “Poverty impedes cognitive function.” *Science* 341(6149), 976–980 (2013). DOI: 10.1126/science.1238041. 빈곤 관련 부담과 인지자원 감소를 보고. 다만 Wicherts & Scholten의 통계·측정 비판(Science 342, 1169; DOI: 10.1126/science.1246680)과 저자 응답(DOI: 10.1126/science.1246799)이 있으므로 단독 확증으로 사용하지 않는다.
3. Prediger S, Vollan B, Herrmann B. “Resource scarcity and antisocial behavior.” *Journal of Public Economics* 119, 1–9 (2014). DOI: 10.1016/j.jpubeco.2014.07.007. 장기 자원희소에 노출된 commons 사용자 표본에서 반사회적 행동과의 양의 관계를 보고.

현재 이 문헌군이 지지하는 최대 범위는 **scarcity가 판단·경쟁·반사회적 행동에 영향을 줄 수 있다는 인접 메커니즘**이다. “낮은 ICM이면 착취한다” 또는 “높은 ICM이면 포획한다”는 보편명제는 지지하지 않는다.

## 14. E046 이후 상위해석 수정

후속 `E046:surplus_objective_amplification`은 동일한 높은 surplus에서도 목적값·보상구조에 따라 사용방향이 달라질 수 있다는 구조반례를 추가했다.

따라서 이 문서의 비단조 위험은 보편형태가 아니라:
- 낮은 ICM의 shortage pressure와
- 높은 ICM에서 capture return이 대체수익보다 우세한 조건

이 함께 존재할 때 가능한 conditional branch로 해석한다.

수정 판정:
- 비단조 가능성: **KEEP AS CONDITIONAL SYNTHETIC COUNTEREXAMPLE**
- “높은 ICM이면 자동으로 capture가 증가한다”: **KILL AS GENERAL CLAIM**
- 상위 메커니즘: `SURPLUS_OBJECTIVE_AMPLIFICATION_DIRECTIONALITY_v0_1_KO.md`.
