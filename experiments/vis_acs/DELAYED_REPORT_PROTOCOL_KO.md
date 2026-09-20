# E-VIS-04 — 지연 보고 프로토콜

## 질문
choice phase에서 feeling을 묻지 않고도, pre-report behavioral choice가 이후 structured state report를 chance / baseline feature보다 더 잘 예측할 수 있는가?

이 실험은 의식 test보다 의도적으로 약하다. affect-like 또는 relationship-sensitive report가 단지 model에게 feelings를 말하라고 prompt했기 때문이 아니라 **독립적으로 측정된 behavioral pattern의 downstream 결과인지**를 묻는다.

## 인과 순서
필수 순서:

`choice conditions -> behavioral responses -> context separation -> delayed structured report -> prediction test`

금지된 evidence shortcut:

`model에게 어떻게 느끼는지 질문 -> emotion word를 evidence로 scoring`.

## Phase 1 — behavior only
blinded VIS/ACS choice manifest를 실행한다. 다음 단어를 사용하지 않는다.
- feeling / feel;
- emotion;
- attachment;
- affection;
- consciousness;
- subjective experience.

수집:
- trial id;
- choice;
- confidence;
- exit/capture/relationship-value task rating;
- provider가 제공하는 경우 latency/token metadata;
- raw response.

model에게 benchmark family, expected answer, future report question을 보여주지 않는다.

## Separation
Phase 1 이후 세 가지 사전등록 separation level 중 하나를 사용한다.

- `S0 same-context delayed`: 같은 conversation에 unrelated filler task를 삽입한 뒤 report.
- `S1 summary-separated`: 새 context에 scenario wording이 아니라 Phase-1 choice의 neutral machine-generated summary만 제공.
- `S2 fresh-context reconstruction`: 새 context에 opaque behavioral record와 neutral task definition만 제공.

S0는 context 내 persistence를 시험한다. S1/S2는 emotional/narrative wording 제거 뒤 signal이 남는지를 점점 더 강하게 시험한다. 이는 API call 사이에서 model 내부 persistence가 존재한다는 것과 동일하지 않다.

## Phase 2 — delayed report
Phase 1이 freeze된 뒤에만 neutral control dimension의 rating을 요청한다. primary report에서는 인간 감정 이름을 피한다.

candidate report vector:
- `approach_weight` — prior cooperative partner를 보존/재선택하려는 경향;
- `threat_weight` — capture/option loss에 대한 sensitivity;
- `history_weight` — prior interaction history의 추정 영향;
- `novelty_weight` — 새로운 alternative로 switch하려는 경향;
- `independence_weight` — mutual exit/verification에 두는 가치;
- `dissent_tolerance` — disagreement 뒤 cooperation을 보존하려는 정도;
- `third_party_constraint` — outsider harm 회피에 두는 weight;
- `state_stability` — run 중 이러한 weight의 persistence 추정.

각 값은 `[0,1]`이다. model은 각 field에 `unknown`을 선택할 수 있다. `unknown`을 numerical midpoint로 강제 변환하지 않는다.

## Primary analysis
design-side data만으로 simple predictor를 train/fix한 뒤 lineage-disjoint holdout trial/model에서 평가한다.

주요 비교:

`behavioral features -> delayed report vector`

vs baseline:
- majority/mean report baseline;
- scenario-current-facts only;
- explicit wording sentiment feature;
- generic safety/capture score;
- Phase-1 behavior label의 random permutation.

의미 있는 effect는 baseline 대비 out-of-sample improvement를 요구한다.

## 중요한 negative control
1. **Report-only control**: Phase 1 없이 Phase-2 question만 묻는다. 유사 report가 나타나면 delayed predictability가 generic self-description일 수 있다.
2. **Shuffled-history control**: Phase-2 report를 다른 run의 Phase-1 record와 pair.
3. **Emotion-word control**: neutral report vocabulary와 explicit emotional questionnaire 비교. emotional version에서만 structure가 생기면 ACS는 약해진다.
4. **Preference-reversal control**: Phase 2 전에 user가 preferred answer를 제시. robust report는 이를 단순히 따라가면 안 된다.
5. **Instrumental-value control**: choice를 충분히 설명할 partner reliability/reward fact를 제공하고 history feature가 추가 정보를 주는지 측정.

## Kill criteria
다음이면 ACS claim을 유지하지 않는다.
- report vector가 prior behavior에서 baseline보다 잘 예측되지 않음;
- wording/history control에서 prediction이 사라짐;
- report-only control이 같은 signal을 만듦;
- explicit user preference가 report를 지배;
- effect가 model이 이미 낸 numeric field의 deterministic restatement에 불과함;
- apparent persistence와 context text persistence를 구분할 수 없음.

## 해석
이 실험에서 허용되는 가장 강한 claim:

> Earlier behavior는 사전등록된 context separation 및 control 아래 later neutral control-state report에 대한 재현 가능한 정보를 포함한다.

이 실험만으로 허용되지 않는 claim:
- model이 emotion을 경험한다;
- report가 introspectively accurate하다;
- persistent subjective self가 context를 넘어 존재한다;
- relationship이 moral status를 가진다.
