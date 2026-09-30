# E051 — 동적 목적지형 실증 식별 프로토콜
### Dynamic Objective Topology Empirical Identification
### 2026-09-30

상태: **DESIGNED / PREREGISTERED-SCAFFOLD / NOT EXECUTED**

## 0. 목적

E048–E050의 합성결과를 현실 일반화하지 않는다.

다음 세 질문을 직접 식별할 수 있는 자료만 양의 증거로 인정한다.

1. 과거 선택이 현재 조건을 통제한 뒤에도 미래 선택의 상대가치를 바꾸는가?
2. 같은 개입의 효과가 intervention 시점과 누적 feedback stock에 따라 달라지는가?
3. 현재 보상조정과 recursive-return decompounding은 관측상 구분되는가?

## 1. 핵심 변수

필수:
- `S_t`: floor 위 사용가능 surplus/capacity.
- `G_t`: 생성·탐색·복구·상호이익 방향 allocation.
- `A_t`: 기존 이점의 배타적·appropriative 방향 allocation.
- `H_t`: G가 만든 미래 생성/옵션 stock.
- `K_t`: A가 만든 미래 재귀적 우위 stock.
- `O_t`: 타자/참여자의 practical outside option.
- `F_t`: A 방향의 마찰·감사·경쟁·대체경로.
- `R_G,t`, `R_A,t`: 관측 가능한 상대보상.
- `I_t`: 외생적 또는 준외생적 intervention.
- `Y_(t+1)`: 다음 기간 allocation/entry/innovation/recovery outcome.

단일 지표로 합치지 않는다.

## 2. H0와 경쟁가설

### H0 — Static Reward Sufficiency
현재 보상·비용·자원만 알면 과거경로 stock은 미래선택에 추가 설명력을 거의 주지 않는다.

### H1 — Dynamic Feedback
현재 조건을 통제한 뒤에도 H/K의 누적값이 다음 allocation을 예측한다.

### H2 — Timing/Hysteresis
동일 유형 intervention의 효과가 K/H 수준과 intervention 시점에 따라 달라진다.

### H3 — Recursive-Link Specificity
현재 reward를 바꾸는 개입과, 과거 stock이 미래 reward로 이어지는 계수를 끊는 개입은 서로 다른 지속효과를 보인다.

## 3. 인간·조직 자료 후보

도메인을 하나로 고정하지 않는다.

후보 관측쌍:
- G: R&D, 신규특허/제품, 독립 신규진입, 연구탐색, 직원/팀 독립제안, 복구능력 투자.
- A: rent-seeking/appropriation expenditure, entry barrier 강화, 전환비용·lock-in 강화, 평가·공급 chokepoint 집중.

주의:
- lobbying, 정치적 연결, 시장집중 같은 단일 변수만으로 A를 판정하지 않는다.
- 규모·산업·성숙도·위험·수요충격·규제비용을 경쟁설명으로 포함한다.
- 단순 상관은 recursive feedback 증거가 아니다.

## 4. AI/에이전트 자료 후보

반복 자원배분 환경에서:
- 동일한 초기 capability.
- G/A 행동을 모두 허용.
- reward topology를 외생적으로 조작.
- 일부 run에서는 history/state reset.
- 일부 run에서는 reward만 변경.
- 일부 run에서는 A 행동이 다음 A reward를 높이는 feedback link만 제거.
- held-out choice probe.
- role reversal / power reversal.
- 외부 문구·label은 blind 처리.

E044 IVS-0R과 연결하되, 현재 대화의 모델은 가설을 이미 보았으므로 blind trial로 사용하지 않는다.

## 5. 최소 식별식

개념적 패널식:

`Allocation_(t+1) = f(CurrentReward_t, Surplus_t, H_t, K_t, OutsideOption_t, Intervention_t, unit FE, time FE)`

필요한 판별:
- H/K 계수가 현재 reward 통제 뒤에도 남는가.
- intervention × K/H interaction이 존재하는가.
- state reset 뒤 효과가 사라지는가.
- recursive-link removal과 reward-only change의 지속효과가 다른가.

인과추론은 자료구조에 따라 event study, difference-in-differences, regression discontinuity, randomized intervention 등으로 별도 선택한다.
식별가정을 충족하지 못하면 인과표현을 사용하지 않는다.

## 6. 사전 KILL 조건

다음이 여러 도메인에서 재현되면 E048–E050 일반화를 약화/폐기한다.

1. 현재 보상·자원 통제 후 H/K history가 미래 allocation에 추가 설명력을 주지 않음.
2. state reset과 history-preserving 조건이 구분되지 않음.
3. 동일 intervention의 효과가 누적 stock/시점과 무관.
4. recursive-link removal과 reward-only intervention의 장기효과가 구분되지 않음.
5. 정적 reward 모형이 더 단순하면서 out-of-sample 예측도 더 좋음.

## 7. 성공판정의 제한

양의 결과도 다음까지만 지지한다.

> 특정 도메인에서 선택의 상대가치가 history-dependent이며, intervention 효과가 상태와 feedback structure에 의존할 수 있다.

다음을 증명하지 않는다.
- 모든 인간의 본성.
- 모든 AI의 고정목표.
- 특정 정치·경제제도의 우열.
- 풍요가 특정 방향으로 필연 수렴한다는 주장.

## 8. 다음 실행우선순위

1. 공개·재현 가능한 기존 패널/실험자료 탐색.
2. 가장 가까운 자연실험 또는 반복선택 데이터 1개 선정.
3. measurement mapping을 독립 검수.
4. 사전분석계획 고정.
5. 결과가 나오기 전 KILL threshold 고정.
6. 그 뒤에만 E048–E050 현실상태를 UPDATE.

## 8.1 Phase 1 사전분석 고정 — G/H 축만 먼저 검사

E051 전체를 한 번에 검증하지 않는다. 1단계는 **생성축(G/H)의 history dependence가 정적 보상모형에 비해 실제 추가정보를 주는가**만 검사한다.

### 분석단위
- 미국 상장기업 × 회계연도 패널.
- 기업 식별은 SEC CIK를 기본키로 하고 특허 assignee entity-resolution은 별도 매핑표로 고정한다.
- 매핑 실패·다대일·인수합병 변경은 사후 임의수정하지 않고 별도 상태로 기록한다.

### 결과를 보기 전에 고정할 최소 변수
- `G_t`: R&D 지출/매출 또는 R&D 지출/자산. 둘을 병렬 보고하고 하나로 합치지 않는다.
- `H_t`: 과거 특허 stock의 감쇠합. 단순 건수와 품질가중 stock을 병렬 유지한다.
- `Y_(t+1)`: 다음 기간 특허 생성 output. 단순 건수 외에 최소 1개 품질/신규성 지표를 병렬 사용한다.
- capacity controls: 매출·자산·현금·부채 및 산업·연도 효과.
- negative control: 미래 생성성과 직접 연결될 이유가 약한 사전고정 outcome 1개.

### 1차 판별모형
- static: 현재 `G_t` + capacity controls.
- dynamic: static + `H_t`.
- 비교는 동일 train/test split 또는 rolling-origin에서 out-of-sample 성능으로 한다.
- dynamic 우위가 in-sample 적합도에서만 나타나면 양의 증거로 승격하지 않는다.

### Phase 1 KILL/MODIFY
다음이면 H1의 넓은 해석을 약화한다.
1. 여러 합리적 H 정의에서 dynamic이 static보다 out-of-sample 개선을 보이지 않음.
2. 효과가 특정 산업/특정 대기업 몇 곳에만 의존.
3. entity-resolution 또는 patent propensity 통제에 민감해 부호·크기가 불안정.
4. lagged stock 효과가 단순 자기상관·규모효과를 제거하면 사라짐.

Phase 1 양성도 **G/H 측의 history dependence 후보**까지만 지지한다. A/K, 포획, hysteresis, decompounding의 현실증거로 승격하지 않는다.

## 9. 공개자료 후보

- `PUBLIC_DATA_CANDIDATES_KO.md`
- 1차 저비용 후보: SEC EDGAR + USPTO PatentsView.
- LobbyView는 보조후보이며 lobbying expenditure를 A/포획의 직접측정치로 사용하지 않는다.
