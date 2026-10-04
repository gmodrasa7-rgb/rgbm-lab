# 기여측정·측정권력·가치획득 선행연구 Ledger v0.1
### 2026-10-04

상태: **ACTIVE PRIOR-ART LEDGER / SOURCE ATTRIBUTION FIRST**
역할: 선행출처·겹침·신규성 제거·재평가를 위한 사람이 읽는 ledger.
주의: 아래 요약은 원문 전체를 대체하지 않는다. DOI/공식 출처와 실제 원문을 우선한다.

## 사용 규칙

각 항목은 최소:
- 선행자/연도
- 원출처/식별자
- 이 연구가 빚지는 정확한 부분
- 우리 쪽에서 주장하면 안 되는 넓은 신규성
- 남을 수 있는 잔차
를 분리한다.

새로운 더 이른 선행이 발견되면 항목을 추가하고 과거 판정을 versioned reassessment한다.

## 핵심 선행군

### P01 — Shapley value
- L. S. Shapley (1953), "A Value for n-Person Games", Contributions to the Theory of Games II, pp. 307–318.
- DOI: 10.1515/9781400881970-018
- 귀속: 연합별 한계기여의 공리적 배분.
- 제거: counterfactual marginal contribution을 Project Intersection의 독립 신규성으로 주장하지 않음.

### P02 — Team production / performance non-separability
- Armen A. Alchian & Harold Demsetz (1972), "Production, Information Costs, and Economic Organization", American Economic Review 62(5):777–795.
- 귀속: 팀 생산에서 개인 투입의 분리측정이 어렵고 감시·조직구조가 이에 대응.
- 제거: 공동산출에서 개인기여 측정 자체가 어렵다는 일반론.

### P03 — CRediT
- Contributor Roles Taxonomy, developed 2014; ANSI/NISO Z39.104-2022.
- 공식: https://credit.niso.org/
- DOI: 10.3789/ansi.niso.z39.104-2022
- 귀속: 연구기여를 14개 역할로 투명하게 분류.
- 제거: 연구기여 역할분해 일반론.

### P04 — Role-reversal consistency
- Miguel A. Costa-Gomes, Yuan Ju, Jiawen Li (2019), "Role-Reversal Consistency: An Experimental Study of the Golden Rule", Economic Inquiry 57(1):685–704.
- DOI: 10.1111/ecin.12708
- 귀속: 전략상황에서 자신의 역할을 뒤집었을 때 동일 규칙을 유지하는지 실험.
- 제거: role reversal 자체의 신규성.
- 잔차: 실제 인과차이를 보존하면서 metric/attribution audit에 사용하는 구체적 절차는 별도 검증.

### P05 — Exit / Voice
- Albert O. Hirschman (1970), Exit, Voice, and Loyalty.
- Harvard University Press.
- 귀속: 조직 악화에 대응하는 exit와 voice의 상호작용.
- 제거: exit/voice 일반론.

### P06 — Power-dependence / alternatives
- Richard M. Emerson (1962), "Power-Dependence Relations", American Sociological Review 27(1):31–41.
- 귀속: 대안 부족과 의존이 상대 권력의 기반이 됨.
- 제거: outside option과 권력의 기본 연결.

### P07 — Capability / substantive freedom
- Amartya Sen 및 capability approach 계열.
- 귀속: 명목 자원·권리와 실제 행사가능 자유를 구별.
- 제거: formal exit와 practical exit를 구별해야 한다는 넓은 규범적 직관.

### P08 — Administrative burden
- Donald Moynihan, Pamela Herd, Hope Harvey (2015), "Administrative Burden: Learning, Psychological, and Compliance Costs in Citizen-State Interactions", JPART 25(1):43–69.
- DOI: 10.1093/jopart/muu009
- 귀속: learning, compliance, psychological cost가 명목 권리 접근을 약화.
- 제거: 권리가 존재해도 행사비용 때문에 실효권리가 약해질 수 있다는 일반론.

### P09 — Multitask incentives
- Bengt Holmström & Paul Milgrom (1991) 계열.
- 귀속: 여러 과업 중 측정·보상 가능한 과업에 인센티브가 쏠리면 주의배분이 왜곡될 수 있음.
- 제거: metric-linked incentive가 비측정 활동을 약화할 수 있다는 기본 메커니즘.

### P10 — Ratchet effect
- Weitzman 이후 target-ratcheting 문헌.
- Tae Sik Ahn / Younsik Choi 계열; Korean SOE evidence.
- Pablo Casas-Arce et al. (2018), DOI 10.1111/1911-3846.12385.
- Michal Matejka, Matthias D. Mahlendorf, Utz Schäffer (2024), Management Science, DOI 10.1287/mnsc.2022.4641.
- 귀속: 현재 성과를 미래 목표에 반영할 때 노력 은폐·감소 유인.
- 제거: 고성과→다음 요구상승→역인센티브 일반론.

### P11 — Measurement as governance
- Abigail Z. Jacobs (2021), "Measurement as governance in and for responsible AI", arXiv:2109.05658.
- 귀속: construct measurement 과정 자체에 정치·사회적 가치와 거버넌스 결정이 숨어 있음.
- 제거: 측정이 중립적 관측이 아니라 권력·거버넌스일 수 있다는 주장.

### P12 — Commensuration / reactivity
- Wendy N. Espeland & Mitchell L. Stevens; Espeland & Michael Sauder 계열.
- 귀속: 서로 다른 것을 단일 척도로 바꾸는 행위와 공개지표가 조직행동·현실을 변화.
- 제거: metric이 대상을 수동적으로만 관측한다는 가정.

### P13 — Performative Prediction
- Juan C. Perdomo, Tijana Zrnic, Celestine Mendler-Dünner, Moritz Hardt (2020), "Performative Prediction", ICML/PMLR; arXiv:2002.06673.
- 귀속: 배치된 예측이 의사결정을 통해 다음 데이터분포를 변화.
- 제거: measurement/prediction→behavior/data→retraining의 피드백 일반론.

### P14 — Calculative asymmetry
- Aaron Shapiro (2020), "Dynamic exploits: calculative asymmetries in the on-demand economy", New Technology, Work and Employment.
- DOI: 10.1111/ntwe.12160
- 귀속: 플랫폼이 계산·가격설정 역량을 비대칭적으로 보유해 통제력을 얻는 구조.
- 제거: 계산능력 비대칭→시장/노동 통제 일반론.

### P15 — Labour/data justice
- Deirdre McCann (2022), "Labour/data justice: a new framework for labour/regulatory datafication", Journal of Law and Society 49(4):658–680.
- DOI: 10.1111/jols.12392
- 귀속: 노동의 데이터화가 노동자로부터 추가가치를 추출할 수 있고 agency·권리·규제를 함께 봐야 함.
- 제거: 노동 데이터화와 value extraction의 결합.

### P16 — Data as Labor
- Imanol Arrieta-Ibarra, Leonard Goff, Diego Jiménez-Hernández, Jaron Lanier, E. Glen Weyl (2018), "Should We Treat Data as Labor? Moving beyond 'Free'", AEA Papers and Proceedings 108:38–42.
- DOI: 10.1257/pandp.20181003
- 귀속: 사용자 데이터생산 기여가 무상 자본처럼 취급될 때 분배왜곡과 monopsony 문제가 생길 수 있음.
- 제거: 사용자 데이터기여와 기업 가치획득의 분리 일반론.

### P17 — Surplus extraction / mechanism design
- Jacques Crémer & Richard McLean (1985, 1988) 및 후속 full-surplus-extraction 문헌.
- 귀속: 특정 상관정보 구조에서 설계자가 agent의 information rents를 제거할 수 있음.
- 제거: 더 풍부한 상대정보가 항상 상대방에게 좋은 것은 아니라는 강한 형식적 선행.

### P18 — Hirshleifer effect
- Jack Hirshleifer (1971), "The Private and Social Value of Information and the Reward to Inventive Activity", American Economic Review 61(4):561–574.
- 귀속: 더 많은 사전정보가 위험분담을 해쳐 사회후생을 낮출 수 있는 조건.
- 제거: 투명성/정보 증가가 항상 복지를 높인다는 가정.

### P19 — Matthew effect
- Robert K. Merton (1968), "The Matthew Effect in Science", Science 159(3810):56–63.
- DOI: 10.1126/science.159.3810.56
- 귀속: 같은/공동 성취에서 유명 연구자에게 신용이 더 많이 배분될 수 있는 누적편향.
- 제거: 지위·명성 때문에 실제 기여와 공식 credit이 어긋날 수 있다는 일반론.

### P20 — Matilda effect
- Margaret W. Rossiter 및 후속 과학사/과학계량 문헌.
- 귀속: 여성 과학자의 기여가 체계적으로 저인정되는 역사적 패턴.
- 제거: identity/power가 credit allocation을 왜곡할 수 있다는 일반론.

### P21 — Obliteration by incorporation / hidden citations
- Merton 계보 및 Meng, Varol, Barabási (2023+) hidden-citation 연구.
- 귀속: 발견이 상식으로 흡수될수록 원출처 인용이 사라질 수 있음.
- 제거: 널리 퍼진 아이디어가 후대에 원기여자를 잃는다는 현상.

### P22 — Transitive Credit
- Daniel S. Katz (2014), "Transitive Credit as a Means to Address Social and Technological Concerns Stemming from Citation and Attribution of Digital Products", Journal of Open Research Software 2(1):e20.
- DOI: 10.5334/jors.be
- 귀속: 논문뿐 아니라 소프트웨어·데이터 등 의존 산출물의 기여를 그래프를 따라 전달하는 credit.
- 제거: 미래에 의존관계를 따라 기여를 전파·복원하자는 기본 아이디어.

### P23 — W3C PROV-O
- W3C Recommendation, PROV-O: The PROV Ontology.
- https://www.w3.org/TR/prov-o/
- 귀속: Entity / Activity / Agent 및 provenance 관계의 표준 표현.
- 제거: 기여·생성계보를 기계판독 그래프로 기록하는 기본 구조.

### P24 — RO-Crate
- Research Object Crate community/specification.
- https://www.researchobject.org/ro-crate/
- 귀속: 데이터·사람·조직·소프트웨어·장비·자금·워크플로와 provenance를 JSON-LD 연구객체로 묶음.
- 제거: Project Intersection 독자 provenance container를 처음부터 발명해야 한다는 주장.

### P25 — Nanopublications
- Tobias Kuhn et al. 및 nanopublication community.
- 귀속: 원자적 주장 단위에 provenance와 publication metadata를 결합.
- 제거: claim-level provenance 일반론.

### P26 — Moral Crumple Zone
- Madeleine Clare Elish (2019), "Moral Crumple Zones: Cautionary Tales in Human-Robot Interaction".
- DOI: 10.17351/ests2019.260
- 귀속: 자동화 시스템에서 실제 통제력이 제한된 인간에게 책임이 과도하게 귀속될 수 있음.
- 제거: failure blame이 인간에게 하향집중될 수 있다는 일반론.

### P27 — Problem of Many Hands
- Dennis F. Thompson (1980) 이후 계보.
- 귀속: 복수 행위자가 관여한 조직결과의 책임 귀속 난점.
- 제거: 다중기여 시스템에서 책임을 한 개체에 단순 귀속하면 안 된다는 일반론.

### P28 — Epistemic injustice
- Miranda Fricker (2007), Epistemic Injustice: Power and the Ethics of Knowing.
- 귀속: testimonial credibility deficit과 hermeneutical resource inequality.
- 제거: 특정 지위/정체성 때문에 지식 기여가 신뢰·이해에서 구조적으로 저평가될 수 있다는 일반론.

### P29 — Epistemic exploitation
- Nora Berenstain (2016), "Epistemic Exploitation".
- 귀속: 주변화된 사람이 지배집단에 자신의 억압을 설명·교육하는 무보상 인식노동과 비용.
- 제거: 오류·구조문제를 지적한 사람이 다시 설명·교정노동까지 떠안을 수 있다는 기본현상.

### P30 — CARE Principles
- Stephanie Russo Carroll et al. (2020), "The CARE Principles for Indigenous Data Governance", Data Science Journal 19:43.
- DOI: 10.5334/dsj-2020-043
- 귀속: Collective Benefit, Authority to Control, Responsibility, Ethics.
- 제거: 데이터의 findability/reuse만으로 공정성이 보장되지 않고 benefit/control/responsibility를 별도 봐야 한다는 주장.

### P31 — Leiden Manifesto
- Diana Hicks, Paul Wouters, Ludo Waltman, Sarah de Rijcke, Ismael Rafols (2015), "Bibliometrics: The Leiden Manifesto for research metrics", Nature 520:429–431.
- 공식: https://www.leidenmanifesto.org/
- 귀속: 정량지표를 전문가 판단의 보조로 사용, 분야차 고려, 피평가자의 검증 가능성, 허위 정밀성 회피, 지표의 시스템효과 인식, 지표 정기갱신.
- 제거: metric 자체를 감사·갱신해야 한다는 일반론.

### P32 — Invisible work / social reproduction
- Susan Leigh Star & Anselm Strauss 계열; feminist economics/social reproduction 계열.
- 귀속: 시스템을 유지하는 필수노동이 공식 metric과 시장산출에서 보이지 않을 수 있음.
- 제거: 보이지 않는 유지·돌봄·생활비용을 별도 ledger로 보존해야 한다는 넓은 문제의식.

### P33 — Fissured Workplace
- David Weil, The Fissured Workplace.
- 귀속: 기업이 핵심 통제와 브랜드 가치는 유지하면서 임금·복지·안전책임을 하청망으로 외부화할 수 있음.
- 제거: value capture 주체와 비용부담 주체가 조직적으로 분리될 수 있다는 일반론.

## 현재 source-gap

원전 또는 정확한 DOI/서지사항을 추가 확인할 항목:
- 일부 Goodhart/Campbell 원전의 현재 프레임과 정확한 연결범위
- Holmström–Milgrom 원전의 세부 인용
- Emerson 원전 DOI/페이지 정합성
- Matilda effect의 원전과 최신 계량적 검증
- invisible work의 정확한 원전별 범위
- personalized wage discrimination 최신 실증
- AI attribution/allocation 2026 문헌의 peer-review/정식출판 상태

이 gap을 이유로 이미 확인된 다른 선행기여까지 미확실로 희석하지 않는다.

## 현재 잔차

이 ledger의 목적은 잔차를 키우는 것이 아니다.

2026-10-04 현재 개별 개념 신규성은 대부분 제거됐고, 다음만 좁은 후보로 남는다.

- credit / blame / cost / value capture / voice / practical exit / measurement power를 하나의 동적 인과그래프에서 동시에 추적
- blind role-reversal regression을 attribution/valuation metric 자체에 적용
- provenance/transitive credit과 versioned reassessment를 실험측정에 직접 결합
- 그 감사체계 자체가 감시·행정부담·추출권력을 만드는지 다시 감사

상태: **COMPOSITE RESIDUAL CANDIDATE / HOLD / NOVELTY UNRESOLVED**


## 통합 프레임 직접 공격 — 2026-10-04 추가

### P34 — Algorithmic management systematic integration
- Kadolkar et al. (2025), "Algorithmic management in the gig economy: A systematic review and research integration", Journal of Organizational Behavior.
- DOI: 10.1002/job.2831
- 귀속: algorithmic management를 monitoring, information/power/calculative asymmetries, direct/indirect control, dynamically adjusting prices가 결합된 체계로 정의.
- 제거: 측정→정보·계산권력→통제→가격/보상의 연결을 Project Intersection의 독립 통합발견으로 주장하지 않음.

### P35 — Data Rights for Workers
- Pauline Kim & Rachel Leavitt (forthcoming 2026), "Data Rights for Workers", Boston University Law Review.
- 현재 공개본: Washington University / SSRN.
- 귀속: 노동자 데이터 수집·알고리즘 관리가 deskilling, 불안정 노동시간, 임금·노동조건에 영향을 줄 수 있으며, 개인 privacy가 아니라 collective data interests와 worker participation/voice가 필요하다고 주장.
- 제거: 측정권 증가에 대응하여 피측정자의 집단적 voice·참여·가치공유 권한을 함께 높여야 한다는 노동영역 일반론.

### P36 — Contestable AI by Design
- Alfrink et al. (2023; online 2022), "Contestable AI by Design: Towards a Framework", Minds and Machines.
- DOI: 10.1007/s11023-022-09611-z
- 귀속: sociotechnical system 전체의 traceability, scrutiny, intervention, appeal, stakeholder co-construction, post-deployment QA를 contestability 설계로 결합.
- 제거: explainability만이 아니라 실제 challenge/intervention/traceable decision chain이 필요하다는 일반론.

### P37 — Systemically Mediated Leadership
- 2026, "Systemically Mediated Leadership in AI-Enabled Organizations: A Socio-Technical Systems Theory of Distributed Judgment, Feedback, and Accountability", Systems 14(8):984.
- 귀속: 인간·AI·조직루틴·거버넌스기관·affected stakeholder를 nested system으로 두고 recursive feedback, power asymmetry, responsibility, legitimacy, contestability, exit capacity, accumulated dependency/trust/expertise를 하나의 동역학으로 통합.
- 중요: Project Intersection의 통합 residual과 직접 중첩하는 강한 선행.
- 제거: "AI 매개 측정/판단→권력→피드백→contestability/exit 변화→축적상태→다음 권력"이라는 통합 재귀골격의 신규성 주장을 강하게 축소.

### P38 — Multidimensional Iterative Fairness Framework
- 2026, "A systematic exploration of fairness requirements, modeling, and operationalization in engineering AI-based software systems", Journal of Systems and Software.
- DOI: 10.1016/j.jss.2026.113066
- 귀속: 107개 연구를 바탕으로 fairness를 context-dependent, testable, traceable, revisable lifecycle requirement로 보고 monitoring/revision/ownership/governance를 통합.
- 제거: 공정성 metric·요구사항을 고정하지 않고 lifecycle 전체에서 versioned/iterative reassessment해야 한다는 넓은 주장.

### P39 — Attribution–Allocation discontinuity
- Ray R (2026), "The AI Attribution Trap: Why Current Measurement Regimes cannot Settle who Deserves Value", SSRN preprint.
- SSRN 7321561 / DOI 10.2139/ssrn.7321561.
- 상태 주의: 2026-08 preprint; peer-review 확인되지 않음.
- 귀속: contribution measurement(attribution)과 value distribution(allocation)은 동일 문제의 두 단계가 아니며 측정정밀화만으로 정당한 분배규칙을 결정할 수 없다고 주장.
- 제거: 기여측정과 보상/배분을 분리해야 한다는 AI-agent 경제 맥락의 직접 선행.
- 증거등급: 개념적 직접성 높음 / 출판검증 낮음.

### P40 — Collective-Centered Creation
- "Engaging the many-hands problem of generative-AI outputs: a framework for attributing credit", AI and Ethics.
- DOI: 10.1007/s43681-024-00440-7
- 귀속: GenAI 산출물을 사용자·training-data creators·developers·AI systems 등 many hands의 collective creation으로 보고 contribution/credit/responsibility를 분리.
- 제거: 인간·AI·데이터·개발자 기여를 하나의 'creator'에 흡수하지 말자는 GenAI 영역 일반론.

### P41 — Credit/blame actual + counterfactual effort
- Xiang, Landy, Cushman, Vélez, Gershman (2023), "Actual and counterfactual effort contribute to responsibility attributions in collaborative tasks", Cognition 241:105609.
- DOI: 10.1016/j.cognition.2023.105609
- 귀속: 공동과업 책임판단에서 actual effort와 counterfactual difference-making이 함께 작동함을 실험.
- 제거: 실제 행동량과 반사실적 차이만들기 능력을 함께 봐야 한다는 기본 아이디어.

### P42 — Authorship and justice: credit and responsibility
- "Authorship and justice: Credit and responsibility" (2020).
- PubMed PMID: 32657620.
- 귀속: 서로 다른 기여유형은 단일순위로 commensurate하기 어렵고, credit과 responsibility는 각자의 실제 contribution/error에 맞춰 분리해야 한다는 주장.
- 제거: 서로 다른 기여유형을 하나의 숫자로 강제하고 credit과 blame을 묶는 것에 대한 비판의 일반론.

### P43 — Modern AI stage accountability
- Zhang, Du, Ma, Lakkaraju (ICML 2026), "Who Gets Credit or Blame? Attributing Accountability in Modern AI Systems", PMLR 306.
- 귀속: pretraining/fine-tuning/alignment 등 개발단계별 counterfactual stage effect로 성공·실패 accountability를 추적.
- 제거: AI 파이프라인의 다단계 credit/blame을 counterfactual로 분해하자는 기술적 일반론.

### P44 — AME multi-type contributor attribution
- Shi, Pei, Gao, Zhang (2026), "AME: A Multi-Type Contributor Attribution Framework in Generative AI Markets", arXiv:2606.16075.
- 상태 주의: preprint.
- 귀속: heterogeneous contributor valuation + rights mapping + trustworthy execution을 하나의 value-allocation workflow로 결합.
- 제거: GenAI 시장에서 attribution→rights→revenue allocation을 통합하자는 넓은 방법론 신규성.
- 증거등급: 직접성 높음 / peer-review 미확인.

### P45 — Preserving attribution and accountability in AI-scale systems
- 2026, Discover Artificial Intelligence, "Preserving attribution and accountability in AI-scale systems".
- DOI: 10.1007/s44163-026-01415-9
- 귀속: AI-scale transformation 아래 authorship·temporal priority의 attribution collapse를 provenance infrastructure로 보존하는 문제.
- 제거: AI 시대 attribution continuity를 기계적 provenance로 보존해야 한다는 일반론.

## 통합 신규성 판정 갱신

P34–P45를 추가하면 기존 `COMPOSITE RESIDUAL CANDIDATE`도 더 강하게 축소된다.

특히:
- P34가 measurement/monitoring→asymmetry→control→pricing을 이미 통합.
- P37이 recursive feedback, accumulated states, power, responsibility, contestability, exit capacity를 하나의 sociotechnical system으로 이미 통합.
- P36/P38이 contestability·traceability·iterative reassessment를 이미 통합.
- P39/P40/P42/P43/P44가 attribution·allocation·credit·blame·multi-contributor 문제를 직접 다룸.
- P45가 AI-scale provenance continuity를 다룸.

따라서 현재 남는 후보는 더 이상 "통합 동역학 자체"라고 넓게 부르기 어렵다.

현재 가능한 좁은 잔차는:
1. 위 선행축을 **동일 provenance graph**에서 artifact-level로 함께 운용하는 구체적 연구도구;
2. `blind role-label swap`을 기여·보상·credit/blame 평가의 regression test로 표준화하고 실제 편향감소를 측정하는 실험 프로토콜;
3. 현재 metric이 놓친 unknown contribution을 열린 taxonomy와 future reassessment queue로 연결하는 구현;
4. 감사·provenance 체계 자체가 administrative burden·surveillance·new control power가 되는지를 동일 gate로 역감사하는 실행절차.

이 4개도 신규성은 **UNRESOLVED / HIGH PRIOR-ART DENSITY**다.
