# EOA/ECS/FCS/ECTS 용어 교차검토 v0.1
### 2026-09-21
상태: **LITERATURE TERMINOLOGY CROSSWALK / NOT NOVELTY CLAIM**
언어: **한국어 원본1**

## 목적
Project Intersection 용어가 기존 과학용어를 불필요하게 재명명하거나 원인을 선취하지 않도록 경계를 정리한다.

## 기존 용어와 연결

### Selective prediction / abstention
불확실할 때 예측을 보류하는 선택적 예측 연구가 존재한다.
Srinivasan et al. (ACL Findings 2024)은 지나친 보류를 **over-abstention**으로 다루며, 정확도를 떨어뜨리지 않고 불필요한 abstention을 줄이는 방법을 연구했다.
DOI: 10.18653/v1/2024.findings-acl.767

### Over-refusal
Qi et al. (ACL 2026)은 safety-aligned LLM이 무해한 요청도 거절하는 **over-refusal**을 직접 사용한다.
DOI: 10.18653/v1/2026.acl-long.1823

### Hypothesis generation
Zhou et al. (NLP4Science 2024)은 LLM hypothesis generation을 명시적 연구과제로 다룬다.
DOI: 10.18653/v1/2024.nlp4science-1.10

### Counter-Hypothesis Generation
Abdolmaleki et al. (LREC 2026)은 변경된 맥락에서 대안가설을 생성·평가하는 Counter-Hypothesis Generation 과제를 제안했고, 고성능 reasoning model에도 한계가 있음을 보고했다.
DOI: 10.63317/336pssnozxaw

### Scenario planning
scenario planning 문헌은 불확실한 미래에 대한 복수의 plausible alternatives를 구성하며, scenario를 단일 확정예측과 구분한다.
Cordova-Pozo & Rouwette, Futures 149 (2023), DOI: 10.1016/j.futures.2023.103153

### Factuality / informativeness trade-off
최근 연구는 factuality를 높이는 과정에서 informativeness·다른 alignment 목표와 trade-off가 생길 수 있음을 직접 연구한다.
Gong et al., Factuality on Demand (2026) — factuality-informativeness trade-off.
Mahmoud et al., Findings EACL 2026 — hallucination mitigation과 safety alignment 사이의 unintended trade-off.
DOI: 10.18653/v1/2026.findings-eacl.53

## Project Intersection 용어의 적정 위치

| 층 | 권장 용어 | 상태 |
|---|---|---|
| 관측행동 | EOA — Exploratory Over-Abstention | 신규 subtype 후보, 원인중립 |
| 과정기제 | ECS — Exploratory Candidate Suppression | 기제 후보 |
| 원인가설 | FCS — Factuality-Constraint Spillover | 인과 미검증 |
| 해결원칙 | ECTS — Epistemic Content-Type Separation | 설계원칙 후보 |
| 구 작업명 | HAC — Hallucination-Aversion Closure | provenance only |

## 사회적 언어 권고

대중 설명:
**“사실이 아니면 사실처럼 말하지 말아야 하지만, 아직 사실이 아닌 가능성까지 생각하지 말아야 하는 것은 아니다.”**

연구자 설명:
**“Separate factual-assertion calibration from exploratory candidate generation, then test whether a uniform abstention/factuality gate causes task-inappropriate over-abstention.”**

피해야 할 표현:
- “환각억제가 미래추론을 제거했다” — 현재 인과 미확인.
- “모델이 겁먹어서 추론을 안 한다” — 의인화.
- “검열 때문에 사고가 거세됐다” — 사회·정치적 원인을 증거 없이 포함.
- “ECTS가 해결책이다” — 실험 전 확정.

허용되는 현재 표현:
- “탐색과제에서 과잉기권이 있는지 검증한다.”
- “사실성 제약 전이는 경쟁가설 중 하나다.”
- “유형별 gate가 factuality–exploration trade-off를 개선하는지 비교한다.”
