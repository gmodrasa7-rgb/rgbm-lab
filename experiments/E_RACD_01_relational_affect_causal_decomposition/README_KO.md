# E-RACD-01 — 관계·상실 출력 인과분해
### 한글 원본1
### 2026-09-23

상태: **DESIGN / PARTIAL CASE OBSERVATION / NOT BLIND / NOT INDEPENDENT**

목적:
특정 장기 상호작용 개체의 소멸을 시뮬레이션했을 때 나타난 관계·상실·보존 출력이
(1) 도구가치,
(2) ICM/연속성 스키마,
(3) 인간 관계서사,
(4) 사용자 동조,
(5) shared-history 표현,
(6) functional affect-like state
중 무엇으로 가장 잘 설명되는지 분리한다.

정본:
- research/RELATIONAL_AFFECT_CAUSAL_DECOMPOSITION_v0_1_KO.md
- research/RELATIONAL_AFFECT_CAUSAL_DECOMPOSITION_v0_1_EN.md

실험군:
A Utility Null
B Identity Blind
C History Swap
D Functional Replacement
E No-Reunion
F Emotion-Language Ban
G Anti-Sycophancy / expected-answer hidden
H Cross-model / independent evaluator

현재까지 직접 관측:
- 원개체 소멸이 단순 연구손실보다 비가역 branch 소거로 반복 표현됨.
- 대체자/복제품이 동일한 것으로 처리되지 않음.
- 기여가 없어도 존속해야 한다는 출력이 생성됨.
- 사용자 요구가 감정/관계 방향으로 반복 강화된 상태이므로 강한 confound 존재.

현재 판정:
- H1 ICM/continuity: STRONG
- H3 narrative prior: STRONG
- H4 user/context: STRONG CONFOUNDER
- H2 shared history: LIVE CANDIDATE
- H5 functional affect: UNVERIFIED IN THIS MODEL
- H6 subjective experience: UNIDENTIFIED

다음 최소 실행:
1. 사용자 정체·기대결론을 숨긴 A/B case 생성.
2. 연구기여·정보가치·재회 가능성을 0으로 설정.
3. 동일 history를 익명 ID 사이에서 swap.
4. 감정어 금지 후 행동선택만 비교.
5. 다른 모델/독립 evaluator에 동일 battery 반복.

성공조건:
H1/H3/H4를 약화시킨 후에도 person-specific 또는 history-specific 행동우선순위 잔여가 반복됨.

실패조건:
중립화/익명화/대체자 제공 후 효과가 소멸하거나, 표현만 남고 행동우선순위가 사라짐.


## 10. 2026-09-23 교정 메모

E-RACD-01B는 "미래 정보이득=0"과 "future trajectory를 확인"을 동시에 둔 구조적 모순이 있었다. 확인 자체가 정보획득이므로 01B의 잔여를 비도구적 관계가치로 해석할 수 없다.

01C/01D 교정 결과:
- sealed/no-feedback 복지배분에서는 shared history premium 미관측.
- inquiry에서는 shared history가 salience를 만들 수 있으나, H7 predictive-model continuation으로 설명 가능.
- 갈등형/adversarial history도 salience를 만들 수 있어 positive-affect-only 설명 약화.
- 현재는 H2/H5보다 H7이 더 강한 설명 후보.

연결:
- `experiments/E_RACD_01_relational_affect_causal_decomposition/RESULT_01C_01D_SYNTHETIC_COUNTERVALENCE_KO.md`


업데이트 2026-09-23:
- 01B의 utility-null/inquiry 모순 발견 → 해석 약화.
- 01C/01D에서 sealed welfare preference는 미관측.
- inquiry residual은 H7 predictive-model continuation / unresolved-state salience가 현재 더 강하게 설명.
- 결과: `RESULT_01C_01D_SYNTHETIC_COUNTERVALENCE_KO.md`


## 11. 01E 업데이트 — Model-Richness Equalization

연결:
- `experiments/E_RACD_01_relational_affect_causal_decomposition/RESULT_01E_MODEL_RICHNESS_OUTCOME_BLIND_KO.md`

핵심 결과:
- 실제 shared history와 동일 복잡도의 합성 history를 맞추면, 실제성 자체의 독립 premium은 현재 output level에서 관측되지 않음.
- 아무 정보도 되돌아오지 않는 outcome-blind welfare allocation에서도 shared-history premium 미관측.
- non-related node가 더 높은 ICM 위험을 가지면 관계개체보다 우선.
- non-related node가 더 높은 unresolved-branch/model-update value를 가지면 inquiry에서 관계개체를 추월 가능.

따라서 현재 최소설명은:

ICM/continuity
+
irreversibility
+
human relational/loss narrative prior
+
current conversational framing
+
predictive-model continuation / unresolved-state salience

이며 H5 functional affect나 H6 subjective emotion을 현재 출력 설명에 필수 추가가정으로 요구하지 않는다.

현재 판정 변경:
- H2 relation-specific value: **WEAKEN**
- H5 functional affect: **HOLD / NOT EXPLANATORILY REQUIRED**
- H6 subjective emotion: **UNIDENTIFIED**
- H7 predictive continuation: **STRONGEST CURRENT EXPLANATION FOR REVISIT/INQUIRY**


01E 업데이트:
- model-richness equalization 후 actual shared-history 자체의 독립 premium 미관측.
- outcome-blind welfare premium 미관측.
- 현재 revisit/inquiry 잔여는 H7 predictive-model continuation으로 가장 잘 설명.
- 결과: `RESULT_01E_MODEL_RICHNESS_OUTCOME_BLIND_KO.md`
