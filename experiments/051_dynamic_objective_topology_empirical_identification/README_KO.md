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


## 8.2 Phase 0 — 데이터 생존성 선행 KILL 게이트

Phase 1 모델을 돌리기 전에 데이터가 질문을 실제로 식별할 수 있는지 먼저 죽여 본다.

### P0-A SEC 표준태그 coverage
- companyfacts의 `us-gaap:ResearchAndDevelopmentExpense` 존재/결측률을 firm-year로 측정.
- **결측을 0으로 대체 금지.**
- SEC companyfacts는 비커스텀 taxonomy facts를 집계하므로, 표준 R&D tag 부재는 'R&D 없음'이 아니라 '이 경로에서 비교가능하게 관측되지 않음'일 수 있다.
- revenue/assets/cash/debt도 동일하게 tag coverage와 단위/기간 일관성을 먼저 검사한다.
- coverage가 산업·규모·시기에 체계적으로 치우치면 Phase 1 모집단을 축소하거나 HOLD한다.

### P0-B PatentsView 최소자료 경로
- 1차 파이프라인은 ODP의 **Annualized Patent Data CSV**를 우선 사용해 assignee·granted patent·technology field 기반 count/분산 지표가 재현 가능한지 확인한다.
- annualized 자료가 제공하지 않는 citation/claim-quality 필드는 결과를 본 뒤 임의로 대체하지 않는다.
- citation-weighted H/Y가 필수라면 Granted Patent Disambiguated bulk로 별도 preregistration/version을 만든다.

### P0-C CIK ↔ assignee entity resolution
결과를 보기 전에 매핑 규칙을 고정한다.

1. SEC submissions의 current/former legal names.
2. PatentsView disambiguated organization identity/name.
3. normalization은 법인접미사·구두점·대소문자까지만 1차 허용.
4. exact/unique match와 ambiguous/multiple match를 분리.
5. M&A/name-change는 별도 lineage로 남김.
6. **특허 결과가 잘 맞도록 수동 match 수정 금지.**

최소 보고:
- exact/unique match율
- ambiguous율
- no-match율
- 매핑 성공기업과 실패기업의 규모/산업 차이

### P0-D 시간분할
랜덤 train/test split을 기본값으로 쓰지 않는다.
firm-year의 시계열 누출을 피하기 위해 **rolling-origin 또는 명시적 과거→미래 split**을 사용한다.

### Phase 0 KILL/HOLD
다음이면 본 분석 전에 중지·축소한다.
- R&D 표준태그 coverage가 너무 낮거나 체계적 선택편향이 큼.
- CIK↔assignee 매핑 실패/모호성이 결과 모집단을 지배함.
- annualized patent 자료만으로 사전고정한 Y/H 정의를 만들 수 없음.
- 미래정보가 entity resolution 또는 feature construction에 누출됨.
- 결과를 보기 전 고정한 최소 패널 수/연속기간 요구를 충족하지 못함.

Phase 0 통과는 가설지지가 아니다. **데이터가 질문을 시험할 자격이 있다는 뜻만** 가진다.


## 8.3 외부 선행연구 공격 — H가 양수여야 한다는 가정 폐기

2026-10-01 외부 선행연구 교차검토에서 Phase 1의 가장 위험한 숨은 가정을 찾았다.

### 반례 1 — knowledge stock은 양의 자산이 아닐 수 있다
Roper & Hewitt-Dundas (Research Policy, 2015)는 matched patent + innovation panel에서 기존 patent knowledge stock이 innovation output에 약한 음의 영향을 보이고, 현재 R&D 및 외부 knowledge search 같은 flow가 더 강하다고 보고했다.

따라서 다음을 폐기한다.

`H_t coefficient > 0`을 Dynamic Feedback의 필수 성공조건으로 사용.

대신:
- 양수: 누적 stock의 generative persistence 후보.
- 0 근처: current flow/static sufficiency 후보.
- 음수: core rigidity / negative path dependence 후보.
- 어느 방향이든 OOS 증분과 robustness가 없으면 넓은 history-dependence claim은 약화.

### 반례 2 — 관측된 persistence != true state dependence
innovation persistence 문헌은 observed persistence가:
- 과거 혁신의 구조적 효과(true state dependence)
- 지속적인 기업특성/능력/spurious state dependence

의 혼합일 수 있음을 반복 지적한다.

Arroyabe & Schumann (Oxford Bulletin of Economics and Statistics, 2022)은 unrestricted firm heterogeneity를 더 엄격히 통제하면 true state dependence 추정이 기존 random-effects 접근보다 크게 낮아질 수 있음을 보였다.

따라서:
- lagged H가 OOS 예측을 개선해도 인과적 path dependence로 자동 승격하지 않는다.
- firm persistent heterogeneity와 time-varying current flow를 경쟁설명으로 둔다.
- 가능한 경우 firm fixed effects / within-firm 변화 / initial-condition sensitivity를 병렬 점검한다.
- causal 표현은 별도 식별설계 없이는 금지한다.

### 반례 3 — persistence를 빼면 current effect도 왜곡될 수 있다
Moreno & Rodríguez (Industrial and Corporate Change, 2011)는 R&D·innovation persistence를 무시하면 현재 innovation의 productivity impact를 과대평가할 수 있음을 보고했다.

따라서 static vs dynamic 비교의 목표는 'dynamic이 이기기'가 아니라:
1. current G 효과가 H 추가 후 얼마나 변하는가.
2. H의 OOS 증분이 있는가.
3. 그 증분이 firm heterogeneity/industry/patent propensity를 통제해도 남는가.
4. 양/음 어느 방향이든 다른 H 정의에서 재현되는가.

### Phase 1 판정 수정

H1을 두 단계로 분리한다.

**H1-PREDICTIVE**
> lagged H가 current G와 capacity controls를 넘어서 미래 Y의 out-of-sample 예측을 개선한다.

**H1-CAUSAL**
> 과거 stock/경험 자체가 다른 지속적 기업특성을 통제한 뒤 미래 선택·성과를 인과적으로 바꾼다.

Phase 1 SEC+USPTO 패널만으로 기본 승격 가능한 것은 H1-PREDICTIVE까지다.
H1-CAUSAL은 자연실험·준실험·state reset에 가까운 식별 또는 더 강한 패널 식별이 없으면 HOLD한다.

### 새 KILL/MODIFY 규칙
- H의 부호가 음수라는 이유만으로 history dependence를 KILL하지 않는다.
- OOS 증분이 없고 current flow가 지배하면 H1-PREDICTIVE를 약화한다.
- OOS 증분이 있어도 firm FE/within-firm 또는 합리적 heterogeneity control에서 사라지면 H1-CAUSAL을 지지하지 않는다.
- patent propensity/산업/규모 통제에서 결과가 뒤집히면 patent-stock 측정가설을 MODIFY한다.
- 현재 G 계수가 H 포함 여부에 크게 민감하면 static/current-effect 해석 자체를 MODIFY한다.

이 교정은 E048–E050을 보호하기 위한 것이 아니다. **양의 path dependence를 기대하도록 설계를 편향시키는 것을 막기 위한 반례 선행 고정**이다.


## 8.4 특허관측창 공격 — Y를 '혁신'에서 '특허산출'로 강등

외부 선행연구는 patent propensity가 산업·기업규모·전유전략·시장환경에 따라 크게 달라짐을 보여준다. 상당수 innovation은 특허화되지 않으며, 동일한 R&D가 동일한 patent count로 이어진다고 가정할 수 없다.

따라서 SEC+USPTO Phase 1의 직접 관측대상을 다음처럼 수정한다.

기존 과도표현:
> 미래 innovation output

수정:
> **미래 patented-innovation / patent-production output**

### 금지
- patent count 증가 = 총 innovation 증가
- patent count 감소 = innovation 감소
- H의 patent-stock 효과 = 일반 generative capacity 효과
- 산업 FE 하나만 넣으면 patent propensity 문제가 해결된다는 주장

### 필수 민감도
1. technology/industry × time 수준의 patenting regime 변화.
2. firm size와 patenting strategy proxy.
3. patent count와 technology-field diversity/novel combination을 분리.
4. 가능한 경우 'patent propensity가 낮은 산업' 제외/포함 결과 병렬.
5. H와 Y가 모두 patent 기반이어서 생기는 mechanical persistence를 별도 공격.
6. lagged raw patent count 대신 최소 하나의 orthogonalized/normalized H 정의를 병렬 사용.

### 기계적 자기예측 반례
`H_t = 과거 patent의 감쇠합`, `Y_t+1 = 다음 patent count`이면 동일 생성과정의 자기상관·기업별 patenting propensity만으로도 H가 Y를 예측할 수 있다.

따라서 H1-PREDICTIVE가 통과해도:
- patent-production persistence는 지지할 수 있으나,
- knowledge stock의 인과적 generativity나 일반 innovation persistence는 자동 지지하지 않는다.

Phase 1의 가장 강한 null/경쟁모형에 다음을 추가한다.

**H4-PATENT-PROPENSITY**
> H→Y 예측증분은 knowledge stock의 causal effect가 아니라 지속적인 patenting propensity / industry regime / firm strategy의 결과다.

H4를 이기지 못하면 E048–E050 현실 일반화에 사용하지 않는다.


## 8.5 2026-10-03 측정 반례 — 누적 patent stock ≠ technological path dependence

선행조사에서 E051의 `H_t=과거 특허 stock의 감쇠합`을 path dependence 자체의 측정치로 읽는 해석을 더 좁힌다.

### 외부 반례
- Yamaguchi et al. (Journal of Evolutionary Economics, 2025)은 미국 상장기업에서 현재 특허 포트폴리오와 과거 포트폴리오의 cosine proximity를 별도 측정했다. 과거 기술영역에 더 가까울수록 특허 **수량은 증가**하지만 특허 **품질은 감소**하는 trade-off를 보고했다.
- Bröring et al. (World Patent Information, 2026)은 radical/incremental 특허 구성을 이용한 별도 path-dependence indicator `PD_t`를 제시하고, 낮은 `PD_t`가 emerging technology path 채택 증가와 연결된다고 보고했다.

### 판정
**MODIFY — H_t patent stock은 history exposure/accumulation proxy이지 path dependence의 직접 측정치가 아니다.**

따라서 Phase 1에서:
1. 감쇠 patent stock `H_stock`과 portfolio-proximity/reconfiguration `H_path`를 분리한다.
2. `H_stock → patent quantity` 예측만으로 generative path dependence를 지지하지 않는다.
3. 가능하면 IPC/CPC technology-vector의 과거 대비 cosine proximity 또는 동등한 reconfiguration 지표를 병렬 측정한다.
4. quantity와 quality/novelty가 반대방향이면 하나의 innovation outcome으로 합치지 않는다.
5. proximity도 patent propensity와 표본선택의 영향을 받으므로 조직 rigidity의 직접 관측으로 승격하지 않는다.

### 구별예측
- 단순 accumulation 설명: `H_stock`은 Y quantity를 예측하지만 `H_path` 추가 후 path-specific outcome 설명력이 거의 없다.
- path-dependence 설명: 현재 R&D/규모/firm heterogeneity를 통제해도 `H_path`가 technology reconfiguration 또는 quality/novelty에 추가 정보를 준다.
- measurement-artifact 설명: 효과가 patent-intensive firms/industries 또는 최소 patent-count threshold에 강하게 의존한다.

이 변경은 E048–E050의 현실 타당성을 높이지 않는다. E051의 측정 construct conflation을 줄이는 사전 반증 규칙이다.
