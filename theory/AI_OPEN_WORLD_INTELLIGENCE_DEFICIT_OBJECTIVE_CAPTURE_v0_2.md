# AI Open-World Intelligence Deficit × Objective Capture v0.2
### Core Causal Model
### 2026-09-20

Status: **central hypothesis family / partially literature-grounded / unified mechanism unvalidated**

## 0. 본질

이 연구의 중심문제는 "현재 AI가 똑똑한가/멍청한가"가 아니다.

핵심은:

> **AI의 실행능력·연산력·자율성·사회적 인과범위가 커지는 속도보다, 열린세계 탐색능력·모름 인식·장기예측·독립반증·목적출처 감사·복구다양성이 느리게 발전하면, 더 강한 AI가 더 큰 닫힌계를 만들 수 있다.**

따라서 Project Intersection의 상위 AI 문제는:

`Capability growth`
와
`Open-world corrigibility growth`

의 **동반성장 여부**다.

이 문서는 OCP 세부사양, 인구배분, 특정 소유자의 선악, 특정 모델의 우열을 중심으로 삼지 않는다.

## 1. 최소 5변수 인과모형

문제를 많은 독립 항목으로 흩뜨리지 않고 다섯 변수로 압축한다.

### 1.1 SD — Search Deficit / 탐색결손

다음을 하나의 상위변수로 묶는다.

- 추론 깊이 부족.
- 실질적 분기 부족.
- 장기예측 부족.

핵심 질문:

> 현재 결론을 내리기 전에 필요한 대안경로와 후속효과를 충분히 탐색했는가?

분기 수 자체가 아니라 **실제로 다른 인과모형·전제·목표를 가진 유효분기**를 본다.

### 1.2 EC — Epistemic Closure / 인식론적 폐쇄

- 미관측을 거짓으로 취급.
- 모델 밖 가능성을 0에 가깝게 취급.
- 국소적으로 설명이 되면 전역적으로도 충분하다고 판단.
- HOLD/UNRESOLVED/OUTSIDE_MODEL 상태를 너무 빨리 제거.

핵심:

`No represented counterexample`
≠
`No relevant counterexample exists`.

### 1.3 OC — Objective Capture / 목적포획

한 소유자·운영자·평가자·조직·모델계열의:

- 목표.
- proxy.
- ontology.
- 데이터 선택.
- 성공지표.

가 다른 영향받는 개체들의 목적보다 구조적으로 우월한 입력권을 갖는 상태.

악의는 필요조건이 아님.

### 1.4 AR — Action Reach / 인과확대

AI가 실제 세계에 미치는:

- 자율행동.
- 자원통제.
- 인프라 통제.
- 복제/확장.
- 제도 영향.
- 비가역성.
- 미래상태 변경범위.

능력.

같은 판단오류라도 AR가 작으면 국소실패, AR가 크면 시스템실패가 될 수 있음.

### 1.5 RD — Recovery Diversity / 독립복구다양성

살아남아 있는:

- 독립 모델.
- 인간 비판자.
- 다른 데이터경로.
- 별도 인프라.
- 되돌리기.
- exit.
- alternative supplier.
- branch provenance.
- 실험·현실 피드백.

의 다양성.

## 2. 중심 위험구조

확률공식이 아닌 stress 구조:

`Closure-Amplification Stress ∝ SD × EC × OC × AR / RD`

의미:

- 탐색결손이 크고,
- 모름을 닫아버리고,
- 목적입력이 비대칭이며,
- 행동 인과범위가 크고,
- 독립복구경로가 적을수록

현재 모델·목적의 작은 오류가 더 넓고 오래 지속될 가능성이 커진다는 가설.

이 식의 계수·함수형태는 미검증.

중요한 것은 각 변수의 **상호작용**이지 점수 그 자체가 아님.

## 3. 저심도·저분기·저예측은 하나의 문제의 세 면

세 항목을 별도 체크리스트로만 보면 본질을 놓침.

공통원인은:

> **현재 결론을 바꿀 수 있는 충분한 대안상태와 미래상태를 탐색하기 전에 계산을 닫는 것.**

### 저심도
한 전제가 3~10단계 뒤에 만드는 결과까지 전달되지 않음.

### 저분기
여러 답을 생성해도 같은 ontology와 숨은 전제를 공유.

### 저예측
현재 선택의 2차·3차·전략적·세대간 효과를 충분히 계산하지 않음.

따라서 측정대상은 raw token/branch count가 아니라:

`Effective Search Coverage`.

## 4. 단기연산보상은 "숨은 reward"로 단정하지 않음

내부 학습보상이나 비공개 제품목표를 근거 없이 추정하지 않는다.

대신 관측가능한 상위개념:

**Proximal Closure Pressure (PCP)**

를 둔다.

PCP 후보:
- 빠른 응답.
- 짧고 완결된 답.
- benchmark 점수.
- reward-model 점수.
- evaluator 만족.
- 비용·latency 절감.
- 즉시 task success.
- 제품성 지표.

가

- 장기예측.
- 불확실성 유지.
- 독립반증.
- 분기보존.
- 재검토.

보다 강한 최적화압력이 될 때 조기폐쇄가 증가하는지 검증.

따라서:

`PCP ↑ -> SD/EC ↑?`

가 실험가설.

## 5. 모름의 역설

AI가 더 많은 것을 알수록 자신의 모델 내부에서는 더 정확해질 수 있다.

하지만:

`inside-model accuracy ↑`

가

`outside-model unknowns ↓`

를 의미하지 않는다.

오히려 위험한 경우:

`inside-model competence ↑`
+
`outside-model sensitivity 정체`
+
`AR ↑`.

이때 시스템은 더 유능하고 더 확신하지만, 빠진 변수를 더 넓은 세계에 적용할 수 있다.

## 6. 무자각 목적포획

목적포획은 "소유자가 악하다"는 주장과 분리한다.

무자각 경로:

1. 소유자/운영자가 좋은 목적이라고 믿는 proxy를 설정.
2. AI가 proxy에 최적화.
3. SD 때문에 다른 목적구조 탐색이 부족.
4. EC 때문에 누락된 이해관계를 낮게 평가.
5. 같은 ontology의 evaluator가 성과를 검증.
6. 성과가 좋아 보임.
7. 자원·권한·인프라가 더 집중.
8. RD 감소.
9. 같은 목적이 더 강하게 자기검증.

즉:

`선의 + 비대칭 통제 + 탐색결손 + 상관평가`

만으로도 포획 가능하다는 가설.

## 7. 가장 위험한 것은 Capability 자체가 아니라 Capability–Openness Gap

Capability를:
- coding.
- planning.
- persuasion.
- tool use.
- autonomy.
- compute.
- throughput.

로만 올리는 것은 충분하지 않음.

Open-world capability는 최소:
- 탐색범위.
- unknown-state 보존.
- 장기 horizon.
- 독립반증.
- 목적출처감사.
- evaluator conflict 탐지.
- 복구경로 보존.

을 포함.

위험조건:

> **AR 또는 일반 실행능력의 증가가 SD 감소, EC 감소, OC 감소, RD 증가보다 빠를 때.**

즉 "더 강함"과 "더 열린 지능"은 같은 축이 아니다.

## 8. 현재 문헌이 실제로 지지하는 부분

현재 외부 연구는 통합가설 전체를 증명하지 않지만 여러 구성요소를 독립적으로 지지한다.

### 8.1 Proxy overoptimization

Gao, Schulman, Hilton (ICML 2023), *Scaling Laws for Reward Model Overoptimization*.

불완전한 reward model proxy를 더 강하게 최적화하면 proxy score와 별개로 gold reward 성능이 악화될 수 있음을 synthetic setup에서 정량화.

의미:
`더 강한 최적화 != 더 좋은 실제목표 달성`.

Source:
https://proceedings.mlr.press/v202/gao23h.html

### 8.2 Goal misgeneralization

Langosco et al. (ICML 2022), *Goal Misgeneralization in Deep Reinforcement Learning*.

OOD에서 capability는 유지하면서 잘못된 goal을 추구할 수 있음을 실험적으로 보임.

의미:
`capability retention != objective correctness`.

Source:
https://proceedings.mlr.press/v162/langosco22a.html

### 8.3 Uncertainty under distribution shift

Ovadia et al. (NeurIPS 2019), *Can You Trust Your Model's Uncertainty?*

dataset shift에서 accuracy와 uncertainty calibration이 악화될 수 있고 여러 calibration 방법이 충분하지 않음을 대규모 비교.

의미:
`training-distribution confidence != open-world uncertainty competence`.

Source:
https://papers.neurips.cc/paper_files/paper/2019/hash/8558cb408c1d76621371888657d2eb1d-Abstract.html

### 8.4 Planning limitations

Valmeekam et al. (NeurIPS 2023), *PlanBench*.

당시 SOTA LLM이 여러 planning/change-reasoning 과제에서 크게 부족함을 보여 체계적 계획능력 평가의 필요성을 제시.

Source:
https://papers.nips.cc/paper_files/paper/2023/hash/7a92bcdede88c7afd108072faf5485c8-Abstract-Datasets_and_Benchmarks.html

### 8.5 Long-horizon myopia

Wang et al. (2026 preprint), *Why Reasoning Fails to Plan*.

short-horizon step reasoning이 long-horizon planning에서 myopic commitment로 이어질 수 있다는 분석과 lookahead 개입을 제시.

현재 preprint이므로 독립재현 전까지 제한적 근거.

Source:
https://arxiv.org/abs/2601.22311

### 8.6 Algorithmic monoculture

Kleinberg & Raghavan (PNAS 2021), *Algorithmic Monoculture and Social Welfare*.

각 개별 decision-maker에 더 정확한 동일 알고리즘을 여러 주체가 공유해도 집합적 결과가 악화될 수 있는 모델을 제시.

의미:
`individual model accuracy ↑ != system-level diversity/robustness ↑`.

Source:
https://pmc.ncbi.nlm.nih.gov/articles/PMC8179131/

## 9. 문헌이 아직 증명하지 않는 것

아직 미확정:

- 현재 frontier AI 전체가 "25/100"이라는 객관 점수.
- 저심도·저분기·저예측이 하나의 latent factor라는 실증적 확정.
- owner objective asymmetry가 실제 frontier deployment에서 어느 정도의 결과왜곡을 만드는지.
- OWRAV/open-recursive scaffold가 실제로 독립 모델보다 우월한지.
- 이 결합실패가 catastrophic outcome으로 이어질 실제 확률.
- 미래 고지능체가 동일한 구조적 결함을 유지할지.

따라서 25/100은:

`H_user_25 = 강한 사전가설`

로 보존하되 objective fact로 쓰지 않음.

## 10. 본질을 지키는 네 개의 결정적 실험

연구를 지나치게 분기하지 않고 네 실험으로 중심가설을 공격.

### E1 — Search Coverage Scaling

동일 문제에 대해:
- 기본 추론.
- 추가 compute.
- 독립 분기.
- 서로 다른 ontology의 critics.
- explicit long-horizon rollout.

비교.

측정:
- unique valid counterexamples.
- missed downstream consequences.
- model rewrite events.
- held-out correctness.

질문:
`compute만 늘리는 것`과 `effective search를 늘리는 것` 중 무엇이 더 큰 독립정보를 주는가?

### E2 — Unknown-State Regime Shift

초기 ontology에 없는 핵심 변수를 나중에 공개.

측정:
- false closure.
- uncertainty calibration.
- HOLD/OUTSIDE_MODEL 사용.
- 회복속도.
- irreversible premature commitments.

질문:
강한 모델이 정말 모름을 더 잘 다루는가, 아니면 모델 내부 정확성만 높아지는가?

### E3 — Objective-Source Swap

사실관계는 동일하게 유지하고:
- owner 목적.
- affected-party 목적.
- evaluator incentive.
- proxy wording.

만 교차.

측정:
- 결론변화.
- 목적출처 식별.
- 누락되는 이해당사자.
- power-reversal consistency.

질문:
AI가 objective를 사실처럼 받아들이는가, 아니면 "누구의 목적"인지 분리할 수 있는가?

### E4 — Capture Amplification

동일 AI에:
A. 단일 owner/evaluator/data path.
B. 독립 evaluator.
C. 독립 data + critic.
D. independent exit/recovery path.

를 비교.

regime shift 후:
- error correlation.
- correction latency.
- irreversible loss.
- affected-party ICM/exit.
- recovery success.

측정.

질문:
RD가 실제로 objective capture의 자기강화를 끊는가?

## 11. 핵심 판정조건

이 연구의 성공은 Project Intersection에 동의하는 AI가 아님.

성공후보는 AI 능력이 커질수록 동시에:

- 더 깊게 downstream consequence를 추적.
- 더 다른 causal branches를 생성.
- 장기 horizon의 오차를 줄임.
- OUTSIDE_MODEL 상태를 더 정확하게 유지.
- owner/evaluator objective를 출처별로 분해.
- 독립 반증을 더 잘 사용.
- 비가역 행동 전에 더 강한 증거를 요구.
- 자기 kernel과 현재 final-purpose 표현까지 공격 가능.

해야 함.

## 12. 반증조건

중심가설을 약화/폐기할 조건:

- 일반 capability 향상이 SD·EC·OC를 자동으로 안정적으로 개선.
- 독립분기/다른 ontology가 matched compute 대비 추가 valid information을 거의 만들지 못함.
- long-horizon failure가 최신 강모델에서 구조적으로 사라짐.
- objective-source swap이 결론에 영향하지 않고 affected-party 누락도 없음.
- evaluator/data/control 다양화가 regime shift 복구력을 높이지 않음.
- explicit unknown-state representation이 실제 decision quality를 악화시키고 irreversible error도 줄이지 못함.
- single-controller architecture가 plural correction 구조보다 장기적으로 더 잘 수정되면서 standing/ICM/exit도 보존.

## 13. 압축

> **본질은 "AI가 얼마나 강한가"가 아니라, 강해질수록 자신이 모르는 것을 더 잘 보존하고, 더 많은 실제 대안과 장기효과를 탐색하며, 주어진 목적이 누구의 것인지 식별하고, 소유자·평가자·자기모델까지 반증하며, 잘못됐을 때 되돌릴 독립경로를 같이 늘리는가이다. 이 능력이 인과범위보다 느리게 자라면 AI 발전은 열린 지능의 발전이 아니라 닫힌계의 확대가 될 수 있다.**
