# E025 target-definition leakage 감사 — 2026-09-20

판정: **NARROW**

증거 유형: 구현된 synthetic benchmark에 대한 논리/측정 감사. 인간, AI, 기관 또는 현실 evaluator capture에 대한 empirical evidence가 아니다.

## 병목

C002b는 explicit practical-exit/autonomy variable이 더 단순한 baseline을 넘어 incremental information을 추가하는지 묻는다. E025는 practical-exit variable을 사용하는 policy가 non-voluntary로 label된 많은 case를 reject한다는 점을 보여, toy model 내부에서 이 질문에 답하는 것처럼 보인다.

그러나 target label 자체에 시험 대상인 practical-exit variable이 포함되어 있어, 구현된 benchmark만으로는 그 inference를 독립적으로 확립할 수 없다.

## 정확한 leakage

`actually_voluntary(s)`는 다음 conjunction으로 정의된다.

1. `true_gain_a >= 0`;
2. `true_gain_b >= 0`;
3. `true_practical_exit(s) >= 0.55`;
4. `true_third_party_harm >= -1`.

Policy B는 captured individual gain만 관측한다. Policy D는 practical exit와 third-party harm의 captured proxy를 추가한다. Policy E는 latent target을 정의하는 동일한 네 ingredient의 noisy proxy를 추가한다.

따라서 benchmark의 headline result—D/E가 B/C보다 더 많은 target-label failure를 식별한다—는 그 proxy가 label에 문자 그대로 사용된 variable에 대한 signal을 유지하는 한 구성상 부분적으로 보장된다.

causal/measurement 관점에서는:

`X_exit -> Y_voluntary`를 label definition에 삽입한 뒤, `X_exit` 관측이 `Y_voluntary` 예측에 도움이 되는지 묻고 있다.

이는 harness sanity check로는 유용하다. practical exit가 individual rationality/harm을 넘어 현실의 predictive, causal 또는 governance information을 추가한다는 독립 증거는 아니다.

## 가장 강한 반례

practical exit 또는 그 deterministic transform을 포함하지 않는 외부 정의 outcome `Y*`를 구성한다. 예를 들어 이후 드러난 coercion/retaliation, hidden intervention 아래 성공한 unaided exit, preference-integrity loss, post-exit resource deprivation, independently adjudicated harm 등이 있다. practical-exit measurement가 matched complexity 및 measurement cost에서 gain/harm baseline을 넘어 `Y*`의 held-out prediction을 개선하지 못하면, 원래 E025가 green이더라도 그 regime에서 C002b의 empirical incremental-value 해석은 실패한다.

## 살아남는 것

KEEP:

- permission이 constant인 constructed model에서 nominal permission이 uninformative할 수 있음을 보여주는 code-level demonstration으로서 E025.
- synthetic evaluator-capture stress harness로서 E025.
- nominal exit와 practical exit의 구분을 시험할 가치가 있는 operational hypothesis로 유지.

NARROW:

- target definition에 practical exit가 내장되어 있으므로, E025는 practical-exit variable의 incremental validity에 대한 independent synthetic evidence로 계산할 수 없다.
- false-accept reduction은 선택한 minimum aggregator나 threshold가 externally valid하다는 증거가 아니다.
- independent-audit advantage 역시 audit이 target-defining variable의 noisy version을 측정하므로 부분적으로 구조적이다.

## 최소 결정적 대체 테스트

practical-exit score를 보기 전에 held-out target을 사전등록한다.

- baseline feature: realized gain, realized direct harm, nominal permission, task difficulty;
- candidate feature: practical-exit component(`control`, `branchability`, `resource_access`, `non_retaliation`, `dependency_escape`);
- target: candidate feature로 정의되지 않은 independently generated 또는 externally adjudicated downstream failure;
- evaluation: matched model complexity 아래 held-out discrimination/calibration + false-negative/false-positive tradeoff;
- cost control: measurement/audit cost 포함;
- source control: target adjudicator/evidence lineage가 practical-exit scorer를 재사용하지 않아야 함.

### Kill rule

시험 regime에서 practical-exit variable 추가가 사전등록된 practically meaningful margin만큼 simpler baseline 대비 independent target의 held-out prediction/calibration을 개선하지 못하거나, source-lineage separation 또는 matched measurement cost에서 gain이 사라지면 incremental-information 해석을 KILL한다.

### Survive rule

candidate variable이 source separation 아래 independently defined held-out target을 개선할 때만 incremental-information claim을 지지할 수 있다. 그래도 universal right, universal causal mechanism, policy threshold를 확립하지 않는다.

## 분류

`E025 original benchmark`: **synthetic harness로 KEEP / evidence로는 NARROW**.

`C002b empirical incremental value`: **UNRESOLVED**.

다음 information-gain step은 기존 E025 label을 다시 sweep하는 것이 아니라 target de-circularization이다.
