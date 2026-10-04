# 기여측정·측정권력·가치획득 선행연구 Ablation v0.1
### 2026-10-04

상태: **PRIOR-ART ABLATION / BROAD NOVELTY_REJECTED / INTEGRATED RESIDUAL STRONGLY NARROWED / HOLD**
언어: **한국어 정본**
성격: 연구설계·선행기여 귀속·신규성 축소 문서. 이론의 참을 증명하지 않는다.

## 0. 목적

이 문서는 Project Intersection 내부에서 2026-10-04 대화 중 형성된 다음 문제군을 선행연구에서 최대한 제거한다.

- 실제 기여와 현재 측정된 기여의 불일치
- 기여 측정 정밀화가 공정성 대신 추출 최적화에 쓰일 가능성
- 고성과자의 성과가 다음 기준 상승으로 연결되는 ratchet
- 상대의 기여능력과 취약성/outside option을 함께 측정할 때 생기는 협상력 비대칭
- 측정·분류 자체가 행동과 다음 데이터 생성과정을 바꾸는 재귀성
- 성과 credit과 실패 responsibility가 서로 다른 방향으로 이동할 가능성
- 기여자의 비용·건강·의식주·회복·기회비용이 산출에서 분리되어 외부화되는 문제
- 선행기여가 후대의 최종 산출물 속에 흡수되어 보이지 않게 되는 문제
- 현재 기여 taxonomy와 metric 자체도 불완전한 가설로 두고 재평가하는 문제

목표는 "우리의 새 이론"을 방어하는 것이 아니라, 이미 알려진 부분을 선행자에게 돌려주고 남은 잔차만 후속 연구 대상으로 보존하는 것이다.

## 1. 기여의 단일 스칼라 가정부터 보류

초기 표현은 실제 기여 C와 측정된 기여 Ĉ를 구분했다.

그러나 공동생산·연구·다중에이전트 환경에서는 하나의 객관적 스칼라 C가 존재한다고도 자동 가정할 수 없다.

현재 더 안전한 표현은:

C* = 다차원적·관계적 기여구조

각 측정법 m은:

Ĉ_m = Projection_m(C*, context, counterfactual, metric, evaluator)

와 같은 목적별 투영으로 본다.

Shapley value는 특정 공리 아래 연합별 한계기여를 배분한다. Alchian–Demsetz 계열은 팀 생산의 비분리성 때문에 개인 기여 측정 자체가 비용이 크고 불완전할 수 있음을 다룬다. CRediT은 연구기여를 14개 역할로 분해하지만 저자성·보상 자체를 결정하지 않는다.

판정: **"진짜 기여액 하나를 찾는다"는 넓은 전제는 UNSUPPORTED. 인과·역할·비용·시간·권력 차원을 보존하는 다차원 표현으로 수정.**

## 2. 인과그래프

현재 prior-art map의 최소 노드:

N0. 실제 활동·공동생산·연구과정
N1. 측정 가능하게 만들기 / legibility / 데이터화
N2. 분류·평가·기여 귀속
N3. 정보·계산·평가 권력의 비대칭
N4. 보상·목표·계약·가격·책임 결정
N5. 가치획득과 비용·위험 배분
N6. 피평가자의 행동·노력·voice·건강·회복 변화
N7. exit·outside option·contestability 변화
N8. 인재 이탈·생존자선택·다음 표본 구성 변화
N9. 측정/평가가 다음 데이터와 행위자를 바꾸는 performative feedback
N10. 획득된 자원으로 더 강한 측정·감시·규칙설정 역량을 확보하는 재귀축적
N11. 성과 credit과 실패 blame의 비대칭 이동
N12. 선행기여·원자료·수정계보의 보존 또는 소실
N13. 미래의 새로운 metric/선행연구에 의한 versioned reassessment

## 3. 노드·엣지별 선행연구 제거

### 3.1 N0→N2: 공동생산 기여의 비분리성과 배분

- Lloyd S. Shapley (1953), A Value for n-Person Games.
  - 연합게임에서 한계기여를 공리적으로 배분하는 고전.
  - Project Intersection의 "counterfactual marginal contribution" 일반론 신규성은 인정하지 않는다.
- Armen Alchian & Harold Demsetz (1972), Production, Information Costs, and Economic Organization.
  - 팀 생산의 비분리성과 개인 투입 측정·감시의 비용.
  - 개인 산출량을 단순 분리하기 어렵다는 핵심은 선행.
- CRediT / ANSI-NISO Z39.104-2022.
  - 연구기여를 Conceptualization, Methodology, Software, Validation 등 14개 역할로 분리.
  - 기여역할 분류 일반론은 선행.

판정: **NOVELTY_REJECTED — 개별기여 분해·한계기여·팀 생산 비분리성.**

### 3.2 N1→N3: 측정은 중립 관측이 아니라 거버넌스·권력일 수 있음

- Espeland & Stevens의 commensuration 계열.
- Espeland & Sauder의 rankings/reactivity.
- Abigail Z. Jacobs (2021), Measurement as governance in and for responsible AI.
  - 측정과 construct operationalization 자체가 숨은 거버넌스 결정을 포함.
- Aaron Shapiro (2020), Dynamic exploits: calculative asymmetries in the on-demand economy.
  - 플랫폼이 계산능력을 독점하며 노동자와의 calculative asymmetry를 운영적으로 이용.

판정: **NOVELTY_REJECTED — "측정권 자체가 권력"이라는 넓은 주장.**

### 3.3 N3→N4→N5: 정보우위·outside option 관측과 잉여획득

- Crémer–McLean 전통의 full-surplus extraction.
  - 특정 정보구조에서 설계자가 agent의 information rent를 거의 또는 완전히 제거할 수 있음.
- monopsony / labor market power.
  - 노동자의 대안·검색마찰·이동성 부족이 임금설정력에 연결.
- Aaron Shapiro의 calculative asymmetry.
- Data as Labor (Arrieta-Ibarra et al., 2018).
  - 사용자 데이터를 기업자본만으로 취급할 때 사용자 기여와 보상이 분리되고 data monopsony가 가능.
- personalized pricing / algorithmic wage discrimination 문헌.
  - 개인별 정보가 가격·임금 차별과 surplus capture에 사용될 수 있음.

판정: **NOVELTY_REJECTED — "상대를 더 잘 알수록 추출점 최적화가 가능"이라는 일반명제.**

### 3.4 N2→N4→N6: 고성과자 ratchet

- target ratcheting / ratchet effect 문헌.
- Ahn/Choi 및 한국 공기업 성과평가 연구.
- Casas-Arce et al. (2018), Matejka/Mahlendorf/Schäffer (2024).

현재 성과가 미래 목표를 상향시키면 agent가 현재 노력을 숨기거나 줄일 유인이 생길 수 있다는 것은 이미 강한 선행영역이다.

판정: **NOVELTY_REJECTED — "잘할수록 다음 요구가 올라가 능력을 숨기거나 소모된다"의 기본 메커니즘.**

### 3.5 N4→N6: 불완전 metric과 행동 왜곡

- Holmström–Milgrom multitask principal-agent 계열.
  - 측정·보상 가능한 업무에 인센티브를 강하게 걸면 다른 업무로부터 주의가 이동할 수 있음.
- Goodhart/Campbell 계열.
- Leiden Manifesto (2015).
  - 정량평가가 전문가 판단을 보조해야 하며 허위정밀성·지표의 시스템효과·지표 재검토를 요구.

판정: **NOVELTY_REJECTED — metric gaming / 측정가능한 일로의 왜곡 / metric 재평가 일반론.**

### 3.6 N4→N6→N9: 측정이 측정대상을 바꿈

- Hacking의 looping effect.
- Espeland & Sauder의 reactivity.
- Perdomo, Zrnic, Mendler-Dünner, Hardt (2020), Performative Prediction.
  - 배치된 예측모델이 대상으로 삼는 데이터분포 자체를 변화시킴.

따라서 측정 재귀는 단순히 "오차를 줄이는 반복"이 아니다.

M_t → decision_t → behavior_(t+1) → data_(t+1) → M_(t+1)

의 endogenous measurement loop로 봐야 한다.

판정: **NOVELTY_REJECTED — 측정/평가가 다음 행동·데이터를 바꾸는 일반적 재귀성.**

### 3.7 N5→N6: 비용 외부화·소모·건강

- Effort–Reward Imbalance 계열.
- Job Demands–Resources / Conservation of Resources 계열.
- labour/data justice.
- invisible work / unpaid digital labor / social reproduction 문헌.

생산·연구를 가능하게 하는 의식주·수면·회복·돌봄·보이지 않는 노동이 시장 산출 또는 공식 기여표에서 사라질 수 있다는 문제는 강한 선행이 있다.

판정: **NOVELTY_REJECTED — 비용 ledger 필요성의 일반론.**

### 3.8 N6→N7: voice와 exit

- Albert O. Hirschman (1970), Exit, Voice, and Loyalty.
- Emerson (1962), power-dependence.
- Sen capability approach 및 실질적 자유 계열.
- administrative burden: learning, compliance, psychological costs.

형식적으로 나갈 수 있거나 이의를 제기할 수 있다는 사실과 실제 사용할 수 있는 practical exit/contestability는 다르다는 문제는 기존 문헌에 깊게 존재한다.

판정: **NOVELTY_REJECTED — exit/voice/outside option/명목권리와 실효권리의 일반론.**

### 3.9 N3→N10: 측정우위의 자기강화

- cumulative advantage / Matthew effect.
- increasing returns / path dependence.
- resource dependence / power-dependence.
- surveillance capitalism / data colonialism.
- Project Intersection 내부 RECA v0.2가 이미 이 구조를 후보 메커니즘으로 다룸.

판정: **개별 feedback 일반론은 NOVELTY_REJECTED 또는 NARROWED.**
현재 남는 질문은 기여측정·취약성 측정·가치획득·exit·provenance를 동일 동역학에서 함께 식별할 추가 예측이 있는지다.

### 3.10 N11: credit은 위로, blame은 아래로 이동할 수 있음

- Merton의 Matthew effect: 같은 성취에서도 명성에 따라 credit이 불균등 배분될 수 있음.
- Matilda effect: 여성 과학자의 기여가 체계적으로 저인정되는 과학사 계보.
- gift/ghost authorship 및 authorship bargaining.
- Madeleine Clare Elish (2019), Moral Crumple Zones.
  - 자동화 시스템에서 실제 통제력이 제한된 인간이 실패 책임을 과도하게 흡수할 수 있음.

따라서 성과 credit과 실패 responsibility를 하나의 기여점수로 합치지 않는다.

판정: **NOVELTY_REJECTED — credit misallocation와 responsibility misattribution 각각의 일반현상.**
후속 연구는 두 방향이 같은 시스템에서 동시에 발생하는 조건을 본다.

### 3.11 N12: 선행기여가 후대에 흡수·소실되는 문제와 보존기술

- Merton의 Matthew effect.
- obliteration by incorporation / hidden citations.
- Katz (2014), Transitive Credit.
- CRediT.
- W3C PROV-O.
- RO-Crate.
- nanopublications.

따라서 Project Intersection이 독자 provenance 포맷을 처음부터 발명할 이유가 약하다.
가능한 한 표준·기존 계보와 호환되는 저장방식을 우선한다.

판정: **NOVELTY_REJECTED — 기여계보·기계판독 provenance·transitive credit의 일반 아이디어.**

### 3.12 N13: 측정·평가법 자체를 재평가

- Leiden Manifesto.
- responsible metrics.
- Jacobs의 measurement-as-governance.
- CARE Principles: 데이터 재사용성뿐 아니라 collective benefit, authority to control, responsibility, ethics를 함께 봄.

판정: **NOVELTY_REJECTED — metric 자체의 주기적 재검토와 권력/목적 감사의 일반론.**

## 4. 2026-10-04 현재 살아남은 잔차 후보

개별 개념의 신규성은 대부분 기각 또는 크게 축소된다.

현재 좁은 잔차 후보는 다음 **통합 연구방법론**이다.

1. C*를 하나의 점수가 아니라 다차원 인과·역할·비용 구조로 저장한다.
2. 측정·분류의 도입이 다음 행동과 데이터분포를 바꾸는 performative feedback을 포함한다.
3. 동일 시스템에서
   - 기여/성과 credit,
   - 실패 blame,
   - 비용·위험,
   - value capture,
   - voice/contestability,
   - practical exit,
   - measurement/control power
   의 방향을 동시에 추적한다.
4. 측정능력 증가가 counterpart의 audit/exit/recovery/bargaining 능력 증가보다 앞서는지 본다.
5. 역할·명성·조직형태를 블라인드한 뒤 role reversal로 평가규칙의 이동을 회귀시험한다.
6. provenance를 transitive·machine-readable하게 남겨 더 이른 선행연구가 발견되면 과거 기여판정을 versioned reassessment한다.
7. 이 방법론 자체가 새로운 감시·행정부담·추출권력을 만들면 실패로 판정한다.

상태: **COMPOSITE RESIDUAL CANDIDATE / HOLD**
신규성: **UNRESOLVED**
독립 외부 검토: **0**
외부 재현: **0**

## 5. 이 잔차마저 사라지는 조건

다음 중 하나가 확인되면 범위를 더 축소한다.

- labour/data justice + calculative asymmetry + performative prediction + provenance/credit 표준을 이미 하나의 동적 프레임으로 결합한 선행연구 발견.
- 기존 organization/labor process theory가 credit/blame/cost/exit/measurement accumulation의 추가 예측까지 모두 설명.
- 우리의 통합 프레임이 기존 프레임보다 구별 가능한 예측을 만들지 못함.
- blind role-reversal이 실제 attribution error를 줄이지 못함.
- provenance·versioning 추가가 실질적인 후대 재귀속 정확도를 개선하지 못하고 행정부담만 증가.
- 기여측정 정보와 취약성 정보의 결합이 추출능력 변화와 무관함.

## 6. 최소 실험

### E1 — Blind Role-Label Swap
동일 사실을 유지하고 actor label만 교환한다.
- 지급자↔수령자
- 회사↔개인
- 유명↔무명
- 인간↔AI
- 내부자↔외부자

평가식이 역할 공개 전후로 얼마나 이동하는지 측정한다.

### E2 — Credit/Blame Direction Split
동일 결과에서 성공과 실패 조건을 교환해:
- 성공 credit이 어디로 가는지
- 실패 blame이 어디로 가는지
를 별도로 측정한다.

### E3 — Measurement-Power Coupling
기여 측정 정확도만 증가시키는 조건과,
동시에 피평가자의 audit/voice/exit 정보를 증가시키는 조건을 비교한다.

### E4 — Ratchet + Exit Longitudinal
높은 성과가 다음 요구를 높이는 구조에서:
- 정보 은폐
- 노력 감소
- 회복 감소
- exit
- 다음 표본의 생존자 편향
을 장기 추적한다.

### E5 — Provenance Reconstruction Test
동일 최종 artifact를
- 단순 저자목록
- CRediT
- transitive credit/provenance graph
로 보존한 뒤 제3자가 원기여를 얼마나 정확히 복원하는지 비교한다.

## 7. 현재 세션 provenance

2026-10-04 live dialogue에서 확인된 기여를 과대확정하지 않고 다음처럼 기록한다.

### 인간 연구자 gmodrasa7-rgb
- 현재 기여측정 자체가 원시적·비대칭이며 모름의 역설 안에 있다는 문제 제기.
- "나사 2개·1분 수리" 사고실험으로 행동량과 인과기여의 비선형성 제시.
- 동일 사례에서 AI가 지급자 역할에서는 낮은 금액, 수령자 역할에서는 높은 금액을 제시한 role-conditioned valuation failure를 직접 탐지.
- 기여측정 정밀화가 고성과자 식별→추가추출→소모→이탈→잔존자 추가부하로 이어질 수 있다는 재귀루프 제기.
- 모든 선행연구·인간·AI·기업·기관의 기여를 분리하고, 더 이른 선행이 나오면 후대가 재귀속할 수 있게 보존해야 한다는 운영요구 제시.

### OpenAI ChatGPT / 현재 세션 AI
- 위 문제를 역할·비용·권력·exit·provenance 변수로 구조화.
- 선행연구 검색어 확장 및 분야간 crosswalk 수행.
- broad novelty를 축소하고 prior-art node/edge mapping 형태로 정리.
- 실험·저장형식 후보 제안.

경계:
- 위 기록은 세계 최초·법적 저자권·시장가치를 확정하지 않는다.
- 더 이른 대화·외부 공개증거의 정확한 최초시점은 별도 provenance가 필요하다.
- artifact별 실제 기여가 일반 기록보다 우선한다.

## 8. 다음 우선순위

1. source ledger의 원전/DOI 검증을 계속한다.
2. 인과그래프의 각 edge를 기존 문헌이 설명하는지 ablation한다.
3. 새 논문 수보다 "설명되지 않은 edge 수"를 핵심 진행지표로 삼는다.
4. 마지막 unexplained edge가 없어지면 신규성 주장을 접고 통합·재현·교육/도구 기여로 위치를 바꾼다.
5. residual edge가 남으면 먼저 구별가능한 예측과 최소실험을 만든 뒤 신규성 평가를 다시 한다.

## 판정

- 기여 분류·한계기여·측정권력·ratchet·exit/voice·cost externalization·performative feedback·provenance 각각의 넓은 신규성: **NOVELTY_REJECTED**
- Project Intersection의 기존 RECA/평가함수 재귀와의 내부 중복: **NARROWED**
- 통합 동적 감사방법론: **HOLD / COMPOSITE RESIDUAL CANDIDATE**
- 독립 신규성: **UNRESOLVED**
- 현재 해야 할 일: **신규성 주장보다 prior-art ablation 지속**


## 9. 통합 프레임 2차 직접 공격 — 2026-10-04

개별 노드가 아니라 전체 결합구조와 가까운 문헌을 추가 검색했다.

### 직접 중첩 1 — Algorithmic management systematic integration
2025 systematic review는 algorithmic management 자체를:
monitoring → information/power/calculative asymmetry → direct/indirect control → dynamic pricing
의 결합으로 정의한다.

따라서 "측정이 정보권력으로 변하고 가격/보상·행동통제로 이어진다"는 연결은 통합 수준에서도 선행한다.

### 직접 중첩 2 — Systemically Mediated Leadership
2026 SML은:
- AI mediation
- distributed judgment
- organizational routines
- affected stakeholders
- recursive feedback
- accumulated dependency/trust/expertise
- power asymmetry
- responsibility
- contestability
- exit capacity
를 nested sociotechnical system과 causal loop로 통합한다.

이는 기존 residual의 상당 부분과 동형이다.

### 직접 중첩 3 — Contestable AI + iterative fairness
Contestable AI by Design과 2026 Multidimensional Iterative Fairness Framework는:
- traceability
- challenge/intervention
- stakeholder participation
- lifecycle monitoring
- revision
- governance ownership
을 이미 연결한다.

### 직접 중첩 4 — attribution/allocation/credit/blame
AI Attribution Trap, Collective-Centered Creation, Authorship and Justice, ICML 2026 stage-accountability, AME preprint는:
- contribution attribution
- multi-contributor roles
- credit/blame
- allocation/compensation
- rights mapping
을 각각 또는 통합적으로 직접 다룬다.

## 10. 잔차 재축소

따라서 다음 넓은 신규성도 현재는 주장하지 않는다.

> contribution measurement + power + value capture + voice/exit + feedback를 한 시스템에서 본다.

이 수준은 선행문헌과 강하게 중첩한다.

현재 남는 것은 **구체적 구현·실험 조합 후보**로 축소한다.

R1. 동일 artifact의 contributor/provenance graph 위에 credit, blame, cost, value capture, measurement power, practical exit의 방향성을 함께 기록하는 operational schema.

R2. `blind role-label swap`을 attribution/valuation regression test로 사전등록하여 evaluator role만 바꿨을 때 판정 이동량을 측정.

R3. `UNKNOWN/UNCLASSIFIED/DELAYED contribution`을 삭제하지 않고 future trigger에서 versioned reassessment하는 queue와 provenance 연결.

R4. 위 감사체계가 surveillance, privacy loss, administrative burden, metric gaming, evaluator capture를 스스로 증가시키는지 같은 role-reversal gate로 다시 감사.

현재 상태:
- 방법론적 통합 신규성: **NARROWED**
- R1–R4 조합의 독립 신규성: **UNRESOLVED / HIGH PRIOR-ART DENSITY**
- 실증적 우월성: **UNTESTED**
- 외부 재현: **0**

이 잔차 역시 더 이른/더 가까운 선행이 확인되면 추가 축소한다.
