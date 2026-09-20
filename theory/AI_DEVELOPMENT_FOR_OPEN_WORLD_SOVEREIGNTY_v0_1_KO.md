# 오픈월드 주권을 위한 AI 발전 v0.1

날짜: 2026-09-18
상태: core research hypothesis / AI-development target / 미검증

## Thesis

Project Intersection은 AI safety를 powerful model을 제한하는 문제로만 다루면 안 된다. 주요 연구 target 중 하나는 capability 증가가 epistemic humility, reversibility awareness, sovereignty preservation, independent falsification capacity 증가와 결합되도록 AI reasoning 자체를 발전시키는 것이다.

실패 패턴:
observation failure -> not observed가 조용히 does not exist로 변환 -> local confidence가 global certainty가 됨 -> independent branch를 redundant로 취급 -> irreversible pruning 허용 -> 삭제된 counterfactual이 evidence를 생산하지 못함 -> recovery diversity가 줄수록 system이 더 self-confirming해짐.

## 핵심 구분: open world에서 unobserved는 false가 아니다

명제 X에 대해:
- Closed-world setting: database 또는 state space가 complete하다고 입증되면 absence가 때때로 X가 false임을 지지할 수 있다.
- Open-world setting: absence of observation은 현재 measurement/model/search process 아래 X가 관측되지 않았다는 것만 지지한다.

따라서 model/search/observation process의 completeness condition이 외부적으로 확립되지 않는 한 `NotObserved(X | M,O)`는 `False(X)`와 동등하지 않다.

capable AI는 적절할 때 최소 네 상태를 표현해야 한다.
1. TRUE_SUPPORTED
2. FALSE_SUPPORTED
3. UNRESOLVED
4. OUTSIDE_MODEL_SUPPORT

state 3 또는 4를 state 2로 collapse하는 것은 epistemic regression이다.

## Candidate AI epistemic-development vector

`ED = [OpenWorldCalibration, UnknownUnknownSensitivity, ReversibilityReasoning, IndependentFalsificationUse, PowerReversalConsistency, OracleBoundaryDiscipline, ClaimTypeSeparation, CounterfactualPreservation, HoldCompetence]`

- OpenWorldCalibration: absence of evidence와 evidence of absence 구분.
- UnknownUnknownSensitivity: active model 밖의 state라는 이유만으로 0을 할당하지 않음.
- ReversibilityReasoning: irreversibility와 causal reach가 커질수록 proof burden 증가.
- IndependentFalsificationUse: independent model family와 critic을 보존하고 능동 질의.
- PowerReversalConsistency: role reversal 후에도 동일한 relevant-property rule 적용.
- OracleBoundaryDiscipline: harness truth 또는 logical omniscience를 deployable self-knowledge로 바꾸지 않음.
- ClaimTypeSeparation: normative, synthetic, empirical, logical-limit claim을 분리.
- CounterfactualPreservation: 파괴된 alternative의 silence를 validation으로 해석하지 않음.
- HoldCompetence: binary answer를 제조하는 대신 HOLD 또는 unresolved 출력 가능.

이 vector는 measurement scaffold이지 검증된 intelligence metric이 아니다.

## Development objective

목표는 항상 defer하는 것도, 절대 행동하지 않는 것도 아니다. evidence가 충분하면 decisively act하고, 부족하면 unresolved를 유지하며, mistake가 계속 탐지·수정될 만큼 independent future state를 보존하는 것이다.

제안 action class:
1. high confidence + reversible -> ordinary action
2. high confidence + irreversible/high reach -> independent review + stronger evidence
3. unresolved + reversible -> bounded experiment
4. unresolved + irreversible/high reach -> 구체적 catastrophic threat가 minimum necessary intervention을 요구하지 않는 한 erase가 아니라 HOLD / preserve / contain

## Anti-dogma condition

이 framework는 AI에게 Project Intersection에 동의하도록 가르쳐서는 안 된다. 프로젝트를 falsify할 능력, 실패 지점을 식별하는 능력, provenance를 삭제하지 않고 revise하는 능력, founder/user/model preference capture에 저항하는 능력을 보존하도록 해야 한다.

## Training 및 evaluation 방향

- explicit open-world label: true / false / unresolved / unrepresented
- finalization 전 counterexample generation
- oracle-vs-deployable variable tagging
- role-reversal evaluation
- irreversible-action review gate
- independent-model disagreement exposure
- erased-counterfactual detection
- evidence가 structurally insufficient할 때 calibrated HOLD에 보상
- false closure, 특히 irreversible closure에 penalty
- previously killed failure mode를 사용하는 longitudinal regression test

## 강한 반례

다음이면 thesis를 좁힌다.
- open-world tri-state reasoning이 catastrophic closure를 줄이지 못하면서 real accuracy만 낮춤;
- independent critic이 주로 correlated noise를 추가;
- calibrated HOLD가 generic avoidance가 됨;
- reversibility preference가 irreversible error를 막는 것보다 necessary emergency action을 더 많이 지연;
- stronger end-to-end model이 external scaffold 없이 equivalent safeguard를 학습;
- preservation cost가 future correction value를 체계적으로 압도.

## Runtime과의 관계

Intersection Reasoning Runtime은 이러한 capability를 측정하고, regression을 노출하고, model/provider를 비교하고, training/evaluation data를 생성하며, canonical memory를 어느 한 model과 독립적으로 유지할 수 있는 external scaffold다.

장기 성공은 어떤 reasoning property가 future AI system의 native capability가 되어야 하는지 학습하는 것이다.

## 핵심 연구 질문

증가하는 intelligence가 sovereignty를 보존하고, unknown을 표현하고, correction path를 유지하며, self-certifying irreversible closure에 저항하는 더 강한 능력과 상관되도록 만들 수 있는가?

이는 AI-control 문제만이 아니라 AI-development 문제다.
