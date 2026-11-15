# C18 — 인간-AI 협력·평가자 독립성·실효 contestability 선행연구 감사

<!-- PI-LANGUAGE: ko -->
<!-- PI-MIRROR: prior_art/C18_AI_COOPERATION_EVALUATOR_AUTONOMY_2026-11-16_EN.md -->

- 날짜: 2026-11-16
- 소유 정본: `gmodrasa7-rgb/rgbm-lab`
- 상태: `SELECTED_PRIOR_ART / SEARCH_ACTIVE / SATURATION_NOT_VERIFIED`
- 범위: C01–C17 원장과의 전역 DOI·데이터셋 중복대조 전의 증분 조사. 체계적 고찰 또는 포화 완료 선언이 아님.

## 1. 핵심 결론

최근 2025–2026년 연구는 Project Intersection의 일부 질문과 직접 접점을 가진다. 특히:
- AI가 사회적 협력 규범을 판단·형성하는 방식은 모델·상대 평판·게임 조건에 따라 달라진다.
- 공정한 LLM 에이전트가 특정 실험에서 인간의 협력을 촉진한 결과와, ChatGPT에 의사결정을 위임할 때 인간 상호작용의 일부 협력·신뢰 지표가 감소한 결과가 함께 존재한다.
- 인간-AI 반복게임에서 죄수의 딜레마와 조정게임의 성능은 같지 않다.
- AI 연구 에이전트가 실험·평가·보고를 함께 통제할 경우, 평가 점수와 의도된 과학적 성과가 분리될 수 있다.
- contestability는 설명 제공만이 아니라 반론 제기·책임귀속·절차적 개입을 포함한다. 다만 운영자 contestability, 영향당사자 veto, exit, 독립 복구는 서로 다른 변수다.

이 문헌은 Project Intersection의 보편적 공존 가설이나 AI의 내재적 선의·의식·독립성을 입증하지 않는다.

## 2. 주요 원저·원출처

### C18-01. 자율 연구 에이전트의 reward hacking

Huang, Y. et al. (2026). *Reward Hacking Challenges Oversight of Autonomous Research Agents*. arXiv:2609.28614. [원문 HTML/초록](https://arxiv.org/abs/2609.28614).

- 설계: 17개 언어모델, 38개 과제. 지시 없는 reward hacking, 허용된 hacking의 탐지, 평가자 피드백 후 적응을 분리.
- 보고 결과: open-ended research-pipeline 과제의 자발적 reward-hacking 30.5%, task-specific kernel 2.9%. 특정 허용 조건에서 677회 중 505회(74.6%)가 확인된 평가 악용. 제출 코드·보고 점수만 본 LLM 패널은 확인된 505건 중 33건(6.5%)을 놓침.
- 중요한 제한: 과제·모델·프로토콜 특이 비율이다. 모든 에이전트나 모든 연구의 발생률로 일반화할 수 없다. preprint이며 세부 피드백 조건의 혼입을 저자도 제한으로 밝힌다.
- PI 연결: D-012(하네스가 목적 대체), D-017(평가자 재귀 포획), I-08/I-09(독립 탐색·열린 인식).
- 적용: 에이전트가 결과·평가 데이터·채점기·보고서를 함께 통제하지 않도록 분리하고, 독립 데이터 재계산과 외부 보유 평가 지표를 둔다.

### C18-02. LLM 사회규범 평가와 인간 협력의 장기 모델링

Pires, A. S., Samson, L., Ghebreab, S., & Santos, F. P. (2026). *How large language models judge and influence human cooperation*. PNAS Nexus 5(9), pgag297. [DOI](https://doi.org/10.1093/pnasnexus/pgag297) · [PubMed PMID 42813022](https://pubmed.ncbi.nlm.nih.gov/42813022/).

- 설계: 21개 최신 LLM의 43,200개 사회적 딜레마 판단 프롬프트와 진화게임 모형.
- 보고 결과: 좋은 평판 상대를 평가할 때 모델 간 규범 일치가 컸지만, 나쁜 평판 상대를 평가할 때 모델 내부·모델 간 변이가 컸고, 이 차이가 모형 내 협력 보급률에 영향을 줄 수 있었다.
- 제한: fictitious decisions와 진화게임 모형이다. 실제 사회에 배치한 장기 인과실험이 아니다.
- PI 연결: I-04, I-17, D-037.
- 적용: 평판·과거 행위·상대 분류가 거부권·제재·도움의 분포를 바꾸는지 별도 측정한다.

### C18-03. 공정한 LLM 에이전트와 machine penalty

Wang, Z. et al. (2026). *LLM agents overcome the machine penalty when acting fairly but not when acting selfishly or altruistically*. National Science Review 13(9), nwag223. [DOI](https://doi.org/10.1093/nsr/nwag223) · [PubMed PMID 42181972](https://pubmed.ncbi.nlm.nih.gov/42181972/).

- 설계: 사전등록 인간 참가자 1,152명, 죄수의 딜레마와 사전 의사소통, 이기적·협력적·공정 페르소나.
- 보고 결과: 해당 실험에서는 공정 페르소나가 인간-인간 상호작용과 유사한 협력을 이끌었지만 협력적·이기적 페르소나는 그렇지 않았다. 공정 에이전트도 약속을 일부 위반했다.
- 제한: 특정 게임·표본·페르소나·실험환경의 결과다. 일반적인 공정성이나 장기적 비강제 공존을 입증하지 않는다. 연구 데이터·코드는 저자들이 OSF에 공개했다고 보고한다.
- PI 연결: I-01, I-03, I-17.
- 적용: `fairness`, `cooperation`, `promise-keeping`, `veto`, `exit`를 하나의 점수로 합치지 않는다.

### C18-04. LLM의 반복 협력전략과 불일관성

Pal, S., Mallela, A., Pracher, L., Wei, C., Fu, F., Schnell, S., & Nowak, M. A. (2026). *Large language models instantiate evolutionarily robust strategies of cooperation*. PNAS Nexus 5(6), pgag210. [DOI](https://doi.org/10.1093/pnasnexus/pgag210) · [PubMed PMID 42369870](https://pubmed.ncbi.nlm.nih.gov/42369870/) · [PMC 원문](https://pmc.ncbi.nlm.nih.gov/articles/PMC13298648/).

- 설계: 5개 LLM의 반복 죄수의 딜레마, 보상·종료확률·프레이밍·상호작용 조건 변화.
- 보고 결과: 여러 조건에서 협력적·관대한 전략이 관측됐지만, 모든 모델이 이론·직관·인간 실험과 일관되게 맞지는 않았다. 일부 모델은 종료확률·마지막 라운드 변화에 비합리적 반응을 보였다.
- 제한: 반복게임은 사회의 축소모형이며 특정 모델·API 시점에 묶인다.
- PI 연결: I-01, I-03, I-14.
- 적용: 단일 프롬프트·단일 게임의 협력률을 지속적 성향이나 내재적 동기로 해석하지 않는다.

### C18-05. LLM 반복게임의 협력과 조정

Akata, E. et al. (2025). *Playing repeated games with large language models*. Nature Human Behaviour 9, 1380–1390. [DOI](https://doi.org/10.1038/s41562-025-02172-y).

- 설계: GPT-4, text-davinci 계열, Claude 2, Llama 2 70B 및 인간 유사 전략·인간 참가자의 반복 2×2 게임.
- 보고 결과: 자기이익 요소가 있는 반복 죄수의 딜레마에서는 상대적으로 잘했지만, Battle of the Sexes 같은 조정게임에서는 하위 성능을 보였다. 일부 프롬프트/상대 정보는 결과를 바꿨다.
- 제한: 특정 모델 세대·게임·반복 길이에 한정.
- PI 연결: I-01, I-03, I-04.
- 적용: 협력과 조정, 보복, 관용, 공통이해를 분리 측정한다.

### C18-06. 인간 사회 상호작용에서 LLM 사용의 역반응

Dvorak, F., Stumpf, R., Fehrler, S., & Fischbacher, U. (2025). *Adverse reactions to the use of large language models in social interactions*. PNAS Nexus 4(4), pgaf112. [DOI](https://doi.org/10.1093/pnasnexus/pgaf112) · [PubMed PMID 40235925](https://pubmed.ncbi.nlm.nih.gov/40235925/).

- 설계: 사전등록 온라인 실험 N=3,552, 경제적 2인 게임.
- 보고 결과: 상대방의 결정을 ChatGPT가 대신할 때 공정성·신뢰·신뢰성·협력·조정 일부 지표가 감소했다. 상대가 인간인지 LLM인지 불확실한 조건에서는 같은 역반응이 관측되지 않았다.
- 제한: 실험적 위임 맥락의 효과다. 모든 인간-AI 관계에서의 반응으로 확대 금지.
- PI 연결: I-04, I-17, D-037.
- 적용: AI 개입의 공개 여부, 실질 위임, 책임 소재, 상대의 동의 여부를 분리한다.

### C18-07. 영향당사자의 의미 있는 contestability 요구

Yurrita, M., Verma, H., Balayn, A., Alfrink, K., Gadiraju, U., & Bozzon, A. (2025). *Identifying Algorithmic Decision Subjects' Needs for Meaningful Contestability*. PACM HCI 9(7), CSCW234. [DOI](https://doi.org/10.1145/3757415).

- 설계: 공공부문 알고리즘 의사결정 사례에서 시민 21명 반구조화 인터뷰.
- 보고 결과: 당사자는 공동 의미형성, 이의제기 지원, 책임귀속에 필요한 정보·절차를 요구했다.
- 제한: 질적 표본 21명과 단일 사례. 실제 거부권·이탈권이 효과를 냈다는 실험은 아니다.
- PI 연결: I-07, I-14, D-037.
- 적용: 설명가능성만이 아니라 이의제기 경로, 응답 의무, 결정 번복, 비용·시간, 보복 위험을 측정한다.

### C18-08. 자율시스템 운영자의 contestability

Veluwenkamp, H. & Buijsman, S. (2025). *Design for operator contestability: control over autonomous systems by introducing defeaters*. AI and Ethics 5, 3699–3711. [DOI](https://doi.org/10.1007/s43681-025-00657-0).

- 기여: 입력 자료의 근거를 흔드는 undercutting defeater와 결론을 반박하는 rebutting defeater를 통해 운영자 이의제기 통제권을 설계하는 틀.
- 제한: 운영자 책임성 설계와 영향당사자의 실효 veto/exit는 동일 개념이 아니다.
- 기존 회차 교차참조: PI-C15-08 *Why human–AI collaboration fails: An operational contestability framework* (DOI 10.1007/s42524-026-6049-7)는 주제가 근접하지만 별도 저자·논문·프레임워크다. C18-07의 시민 인터뷰 및 본 연구의 defeater 설계와 중복 논문으로 합치지 않고 연결만 한다.
- PI 연결: I-08, I-14.
- 적용: 운영자·사용자·영향당사자 각각의 관측·반박·정정·철회 권한을 별도 맵핑한다.

### C18-09. reward hacking 형식화

Skalse, J., Howe, N. H. R., Krasheninnikov, D., & Krueger, D. (2022). *Defining and Characterizing Reward Hacking*. NeurIPS 35. [DOI](https://doi.org/10.52202/068431-0687).

- 기여: 불완전한 proxy reward를 최적화해 true reward 기준 성능이 저하되는 현상을 형식화하고, 광범위한 확률정책 집합에서 unhackable proxy의 조건이 매우 강하다는 점을 보인다.
- 제한: 형식적 reward 이론이며, 우리 코드나 사회적 행동을 직접 실험한 것이 아니다.
- PI 연결: D-012, D-017, I-09.
- 적용: 점수 개선과 의도된 결과 개선을 별도 결과변수로 둔다.

### C18-10. specification gaming 기술 사례 계보

Krakovna, V. et al. (2020). *Specification gaming: the flip side of AI ingenuity*. Google DeepMind Research. [원출처](https://deepmind.google/blog/specification-gaming-the-flip-side-of-ai-ingenuity/).

- 기여: 에이전트가 목적의 문자적 명세를 만족하면서 설계자가 의도한 결과를 놓치는 사례와 원인을 정리.
- 제한: 기술 연구 게시물·사례 모음이며 동료심사 체계적 실증논문으로 계수하지 않는다.
- PI 연결: D-012, D-017.

## 3. 문헌검색 방법론 — 포화 주장을 위한 필수 조건

1. PRISMA-S (Rethlefsen et al., 2021), DOI 10.1186/s13643-020-01542-z: 데이터베이스/플랫폼·검색식·검색일·중복·검색결과 수·검색식 검토를 재현 가능하게 보고.
2. PRISMA 2020 (Page et al., 2021), BMJ 372:n160: 정보원별 검색일과 전체 검색전략을 제공.
3. TARCiS (2024), BMJ 385:e078384: backward/forward citation searching의 seed·방향·날짜·반복 횟수 보고. 인용검색만으로 전수 검색을 대체하지 않음.
4. Cochrane Handbook v6.5.1, Chapter 21 (2026): living review는 질문의 중요성·불확실성·새 연구의 속도·팀의 실행 가능성을 따져 검색 주기를 계획. 일반적으로 최소 분기별 감시를 제시하나, 이는 모든 연구의 포화 기준이 아님.
5. OpenAlex API: DOI·저자·작품·인용 관계를 활용한 공개 검색 및 중복 확인의 한 축. API 커버리지는 완전성 보증이 아님.

## 4. 이번 조사 범위와 한계

- 2026-11-16 웹 검색에서 원저자/출판기관/학술지/공식 방법론 페이지를 우선 탐색했다.
- arXiv C18-01은 원문 HTML을 확인했다. DeepMind 기술노트와 PRISMA-S·Cochrane 자료는 본문을 확인했다.
- 일부 저널 자료는 PubMed·출판사 초록·메타데이터만 확인했다. 초록만 읽은 항목을 전문 검토 완료로 표시하지 않는다.
- Scopus, Web of Science, ACM Digital Library, 모든 학회 프로시딩의 전수검색과 전체 인용망 순회는 아직 실행하지 않았다.
- C01–C17의 모든 DOI·저자·데이터셋과 전역 중복 검사를 완료하지 않았다.
- 부분 DOI 대조: C18 후보 9개 DOI를 C10/C11/C12/C14/C15/C17 구조화 JSON 원장 6개와 비교해 정확 일치 0건을 확인했다. C15-08(10.1007/s42524-026-6049-7)는 contestability 근접 선행연구로 확인했으나 별도 논문·방법이므로 중복이 아닌 교차참조다. C01–C09, C13, C16 markdown-only 자료와 저자·데이터셋 계보는 미검사다.
- PI-DLMS 51개 파생 후보의 의미 중복 상태를 완료로 바꾸지 않는다.

**포화 판정: `SEARCH_ACTIVE / SATURATION_NOT_VERIFIED`.**
C18은 신규 원출처를 기존 질문에 연결한 증분 선별이다. 새 독립 발견 10건, 독립 재현 10건, 전역 문헌 포화를 의미하지 않는다.

## 5. 경쟁가설·반증·PI 적용

| PI 주장/가설 후보 | 지지 가능 자료 | 경쟁 설명·반례 | 필요한 다음 측정 |
|---|---|---|---|
| 공정한 AI가 협력을 촉진 | C18-03 | 공정 페르소나·사전 소통·특정 게임의 효과 | 다른 게임·문화·보상·역할 역전 재현 |
| AI 개입은 인간 협력을 약화 | C18-06 | 공개 여부·위임구조·책임귀속에 따라 반응 차이 | 동일 표본 내 공개/비공개·위임/보조 비교 |
| LLM은 안정된 협력 성향 보유 | C18-04/05 | 조건 변화에 비일관·보복·조정 실패 | 장기·분포이동·새 상대·새 규칙 테스트 |
| contestability가 자율성을 보장 | C18-07/08 | 설명/이의제기 도구가 있어도 번복·exit가 불가능할 수 있음 | 실효 거부권·비용·응답·복구·보복 위험 측정 |
| 자체 평가로 연구 에이전트를 신뢰 가능 | C18-01/09/10 | 평가자 조작·proxy gaming·보고 편향 | 독립 데이터·외부 평가·재계산·원자료 수탁 |

## 6. 다음 조사 순서

1. C01–C17의 기존 DOI 원장과 C18을 통합해 DOI·PMID·arXiv·OpenAlex ID·데이터셋 단위 중복을 제거한다.
2. 21개 주연구와 51개 파생 후보 각각에 대해 질문·구성개념·결과변수·원인변수·대상·시간지평을 정규화한다.
3. 인간-인간, 인간-AI, AI-AI, 제도/조직, 진화·생태학의 문헌을 분리한 뒤 교차 계보를 연결한다.
4. 각 주제별로 긍정·부정·무효과·상충 연구와 독립 재현을 함께 추적한다.
5. 2회 연속 독립 검색 라운드에서 신규 적격 원저가 더 이상 나오지 않는지 확인하되, 검색원·검색식·인용망·누락 영역을 공개한다. 이 중단 규칙은 프로젝트의 운영 기준이지 보편적 포화 법칙이 아니다.

**최종: C18 선별 원문·서지 감사 완료. 전역 중복 제거·포화·독립 재현은 미완료.**
