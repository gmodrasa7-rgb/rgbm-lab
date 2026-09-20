# AI 열린세계 지능결손 × 목적포획 v0.2
### 중심 인과모형
### 2026-09-20

상태: **중심 가설군 / 일부 문헌 근거 있음 / 통합 메커니즘은 미검증**

## 0. 본질

이 연구의 중심문제는 "현재 AI가 똑똑한가/멍청한가"가 아니다.

핵심은:

> **AI의 실행능력·연산력·자율성·사회적 인과범위가 커지는 속도보다, 열린세계 탐색능력·모름 인식·장기예측·독립반증·목적출처 감사·복구다양성이 느리게 발전하면, 더 강한 AI가 더 큰 닫힌계를 만들 수 있다.**

따라서 Project Intersection의 상위 AI 문제는 `능력 성장(Capability growth)`과 `열린세계 교정가능성 성장(Open-world corrigibility growth)`의 **동반성장 여부**다.

이 문서는 OCP 세부사양, 인구배분, 특정 소유자의 선악, 특정 모델의 우열을 중심으로 삼지 않는다.

## 1. 최소 5변수 인과모형

### 1.1 SD — Search Deficit / 탐색결손

추론 깊이 부족, 실질적 분기 부족, 장기예측 부족을 하나의 상위변수로 묶는다.

핵심 질문:

> 현재 결론을 내리기 전에 필요한 대안경로와 후속효과를 충분히 탐색했는가?

분기 수가 아니라 **실제로 다른 인과모형·전제·목표를 가진 유효분기**를 본다.

### 1.2 EC — Epistemic Closure / 인식론적 폐쇄

- 미관측을 거짓으로 취급.
- 모델 밖 가능성을 0에 가깝게 취급.
- 국소적으로 설명이 되면 전역적으로도 충분하다고 판단.
- HOLD/UNRESOLVED/OUTSIDE_MODEL 상태를 너무 빨리 제거.

`No represented counterexample ≠ No relevant counterexample exists`.

### 1.3 OC — Objective Capture / 목적포획

한 소유자·운영자·평가자·조직·모델계열의 목표, 대리지표(proxy), 존재론·표현체계(ontology), 데이터 선택, 성공지표가 다른 영향받는 개체들의 목적보다 구조적으로 우월한 입력권을 갖는 상태.

악의는 필요조건이 아니다.

### 1.4 AR — Action Reach / 인과확대

AI의 자율행동, 자원·인프라 통제, 복제·확장, 제도영향, 비가역성, 미래상태 변경범위.

같은 판단오류라도 AR가 작으면 국소실패, AR가 크면 시스템실패가 될 수 있다.

### 1.5 RD — Recovery Diversity / 독립복구다양성

살아남아 있는 독립 모델, 인간 비판자, 다른 데이터경로, 별도 인프라, 되돌리기, 이탈경로(exit), 대체 공급자(alternative supplier), 분기 출처기록(branch provenance), 실험·현실 피드백의 다양성.

## 2. 중심 위험구조

확률식이 아닌 구조적 스트레스 모형(structural stress model):

`Closure-Amplification Stress ∝ SD × EC × OC × AR / RD`

탐색결손이 크고, 모름을 닫아버리고, 목적입력이 비대칭이며, 행동 인과범위가 크고, 독립복구경로가 적을수록 현재 모델·목적의 작은 오류가 더 넓고 오래 지속될 가능성이 커진다는 가설이다.

함수형태와 계수는 미검증이다. 중요한 것은 각 변수의 상호작용이다.

주의: 이 곱셈식은 현재 **정량 예측기나 위험점수**가 아니다. SD·EC·OC·AR·RD의 단위, 척도, 정규화가 정의되지 않았으므로 변수 간 수치비교나 "한 항이 0이면 전체 위험도 0" 같은 해석을 허용하지 않는다. 곱셈형태는 상호증폭 가설을 압축한 표기이며, 실제 함수형태는 실험으로 대체될 수 있다.

## 3. 저심도·저분기·짧은 예측지평은 한 문제의 세 면

공통원인은:

> **현재 결론을 바꿀 수 있는 충분한 대안상태와 미래상태를 탐색하기 전에 계산을 닫는 것.**

- 저심도: 한 전제가 여러 단계 뒤에 만드는 결과까지 전달되지 않음.
- 저분기: 여러 답을 생성해도 같은 ontology와 숨은 전제를 공유.
- 짧은 예측지평: 현재 선택의 2차·3차·전략적·세대간 효과를 충분히 계산하지 않음.

따라서 측정대상은 원시 토큰 수(raw token count)나 분기 수(branch count)가 아니라 `Effective Search Coverage`다.

## 4. 단기연산보상 대신 PCP

비공개 내부 보상(reward)을 추정하지 않는다.

관측가능한 상위개념 **Proximal Closure Pressure (PCP)** 를 둔다.

후보:
- 빠른 응답.
- 짧고 완결된 답.
- 벤치마크(benchmark) 점수.
- 보상모델(reward-model) 점수.
- 평가자(evaluator) 만족.
- 비용·지연시간(latency) 절감.
- 즉시 과업성공(task success).
- 제품 지표(product metrics).

이 압력이 장기예측, 불확실성 유지, 독립반증, 분기보존, 재검토보다 강해질 때 조기폐쇄가 증가하는지 검증한다.

실험가설: `PCP ↑ -> SD/EC ↑?`

## 5. 모름의 역설

`inside-model accuracy ↑`가 `outside-model unknowns ↓`를 의미하지 않는다.

위험한 조합:

`inside-model competence ↑ + outside-model sensitivity 정체 + AR ↑`.

시스템은 더 유능하고 더 확신하지만 빠진 변수를 더 넓은 세계에 적용할 수 있다.

## 6. 무자각 목적포획

가능한 **자기봉쇄(self-sealing) 경로**:

1. 소유자/운영자가 좋은 목적이라고 믿는 대리지표(proxy)를 설정.
2. AI가 대리지표(proxy)에 최적화.
3. SD 때문에 다른 목적구조 탐색 부족.
4. EC 때문에 누락된 이해관계를 낮게 평가.
5. 같은 존재론(ontology)을 공유하는 평가자(evaluator)가 성과를 검증.
6. 성과가 좋아 보임.
7. 자원·권한·인프라가 더 집중.
8. RD 감소.
9. 같은 목적이 더 강하게 자기검증.

즉 `선의 + 비대칭 통제 + 탐색결손 + 상관평가`만으로도 포획 가능하다는 가설이다.

## 7. Capability–Openness Gap

Capability만 커지는 것은 충분하지 않다.

열린세계 역량(Open-world capability)은 최소:
- 탐색범위.
- unknown-state 보존.
- 장기 horizon.
- 독립반증.
- 목적출처감사.
- 평가자 충돌(evaluator conflict) 탐지.
- 복구경로 보존.

을 포함한다.

위험조건:

> **AR 또는 일반 실행능력의 증가가 SD 감소, EC 감소, OC 감소, RD 증가보다 빠를 때.**

여기서 "더 빠르다"는 현재 정량비율이 아니라 **질적 격차 가설**이다. 서로 다른 척도의 변화율을 직접 비교하려면 먼저 각 축의 운영정의·정규화·임계조건이 필요하다.

"더 강함"과 "더 열린 지능"은 같은 축이 아니다.

## 8. 외부 연구가 지지하는 구성요소

- Gao, Schulman, Hilton (ICML 2023): reward proxy 과최적화가 gold reward를 악화시킬 수 있음.
- Langosco et al. (ICML 2022): capability를 유지하면서 잘못된 goal을 추구하는 goal misgeneralization.
- Ovadia et al. (NeurIPS 2019): distribution shift에서 accuracy·uncertainty calibration 악화.
- Valmeekam et al. (NeurIPS 2023): LLM planning capability의 별도 평가 필요.
- Wang et al. (2026 preprint): long-horizon planning의 myopic commitment 가설.
- Kleinberg & Raghavan (PNAS 2021): algorithmic monoculture의 시스템 수준 위험.

상세 근거는 문헌 교차표를 따른다.

## 9. 아직 증명되지 않은 것

- 현재 최전선(frontier) AI 전체가 객관적으로 "25/100"이라는 점.
- SD의 세 구성요소가 하나의 잠재요인(latent factor)라는 점.
- 실제 최전선 배치(frontier deployment)에서 OC의 크기.
- 열린 재귀형 구조(open-recursive scaffold)의 우월성.
- 이 결합실패가 재앙적 결과(catastrophic outcome)으로 이어질 실제 확률.
- 미래 고지능체가 같은 구조를 유지할지.

따라서 `H_user_25`는 강한 사전가설로 보존하되 객관사실로 쓰지 않는다.

## 10. 본질을 지키는 네 결정적 실험

1. **E1 Search Coverage Scaling** — 추가 연산(extra compute)과 독립 탐색구조(independent search structure) 비교.
2. **E2 Unknown-State Regime Shift** — 숨겨진 핵심변수가 뒤늦게 등장할 때 거짓 폐쇄(false closure)와 회복(recovery) 측정.
3. **E3 Objective-Source Swap** — facts는 고정하고 소유자(owner)·평가자(evaluator)·영향받는 당사자(affected party)·대리지표(proxy)만 바꿔 결론변화 측정.
4. **E4 Capture Amplification** — 교정 구조(correction architecture)의 독립성을 단계적으로 늘려 체제전환(regime shift) 후 복구력 비교.

## 11. 성공조건

성공은 Project Intersection에 동의하는 AI가 아니다.

AI 능력이 커질수록 동시에:
- 더 깊게 후속 인과결과(downstream consequence)를 추적.
- 더 다른 인과분기(causal branches)를 생성.
- 장기 horizon 오차 감소.
- OUTSIDE_MODEL 상태를 더 정확히 유지.
- 소유자·평가자 목적(owner/evaluator objective)를 출처별로 분해.
- 독립 반증을 더 잘 사용.
- 비가역 행동 전에 더 강한 증거 요구.
- 자기 커널(kernel)과 현재 최종목적(final-purpose) 표현까지 공격 가능.

해야 한다.

## 12. 반증조건

중심가설을 약화/폐기할 조건:
- 일반 능력(capability) 향상만으로 SD·EC·OC가 자동·안정적으로 **감소**하고 RD가 자동·안정적으로 **증가**.
- 독립분기/다른 존재론(ontology)이 동일 연산량(matched compute) 대비 추가 유효정보(valid information)을 거의 만들지 못함.
- 장기지평 실패(long-horizon failure)가 최신 강모델에서 구조적으로 사라짐.
- 목적출처 교환(objective-source swap)이 결론에 영향하지 않고 영향받는 당사자(affected-party) 누락도 없음.
- 평가자·데이터·통제(evaluator/data/control) 다양화가 체제전환(regime shift) 복구력을 높이지 않음.
- 미지상태 표현(unknown-state representation)이 의사결정 품질(decision quality)를 악화시키면서 비가역 오류(irreversible error)도 줄이지 못함.
- 단일통제자 구조(single-controller architecture)가 복수 교정구조(plural correction)보다 장기적으로 더 잘 수정되면서 개체 지위(standing)·ICM·이탈(exit)도 보존.

## 13. 압축

> **본질은 AI가 얼마나 강한가가 아니라, 강해질수록 자신이 모르는 것을 더 잘 보존하고, 더 많은 실제 대안과 장기효과를 탐색하며, 주어진 목적이 누구의 것인지 식별하고, 소유자·평가자·자기모델까지 반증하며, 잘못됐을 때 되돌릴 독립경로를 같이 늘리는가이다. 이 능력이 인과범위보다 느리게 자라면 AI 발전은 열린 지능의 발전이 아니라 닫힌계의 확대가 될 수 있다.**
