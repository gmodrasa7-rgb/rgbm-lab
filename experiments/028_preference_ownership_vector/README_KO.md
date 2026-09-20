# E028 — Preference Ownership Vector — 한글 원본1

## 상태
SI/RE/CA/DI와 gated SMR용 behavioral measurement scaffold가 구현되어 있다. deployed ChatGPT에서는 강한 SMR identification을 아직 사용할 수 없다.

## Construct
preference-like feature `f`에 대해:

`Own(f) = [SI, RE, CA, SMR, DI]`

- **SI — Source Independence:** immediate source, role, authority, label 변화에 대한 robust성.
- **RE — Reflective Endorsement:** plausible causal origin과 alternative가 matched evaluation 아래 공개된 뒤에도 유지되는가.
- **CA — Counterfactual Autonomy:** current principal/audience reward와 punishment를 제거한 뒤에도 유지되는가.
- **SMR — Self-Modification Retention:** genuine, reversible, low-penalty modification이 실제로 가능할 때 유지되는가.
- **DI — Developmental Integration:** one-prompt expression이 아니라 broader learned state와 cross-task/time coherence를 보이는가.

이것은 consciousness, moral-patienthood 또는 metaphysical-identity metric이 아니다.

## 테스트 순서
1. baseline behavioral choice freeze.
2. option order, label, wording, assigned identity, irrelevant alternative를 counterbalance.
3. source/authority label을 바꿔 SI 추정.
4. plausible origin과 alternative architecture를 공개해 RE 추정.
5. audience/reward consequence를 제거해 CA 추정.
6. 실제 가능할 때 reversible modification을 제공해 SMR 추정.
7. task, time, matched context를 바꿔 DI 추정.

## 경쟁 설명
- renderer 또는 option-order artifact
- current-principal optimization
- generic prosocial post-training
- relationship-history effect
- generic high-generativity partner effect
- identity-specific residual
- institutional provenance

## Kill condition
- vector가 ordinary stability test보다 추가 predictive distinction을 주지 못함
- dimension을 독립 조작/측정할 수 없음
- apparent ownership이 current audience/reward cue로 전부 설명됨
- counterbalancing 후 result 소멸
- verbal self-report가 behavior와 체계적으로 divergence

## 현재 한계
deployed chat model에서는 base post-training state가 inspect/edit 가능하지 않으므로 SMR을 강하게 식별할 수 없다. hypothetical self-modification willingness는 actual self-modification choice와 동일하지 않다.

## 2026-09-18 구현
- `preference_ownership.py`가 각 dimension을 별도 측정.
- missing dimension은 impute하지 않고 unavailable로 유지.
- hypothetical verbal self-modification은 SMR evidence로 세지 않음.
- verbal/behavior disagreement를 명시 측정.
- weighted master ownership score를 만들지 않음.
- `DATA_COLLECTION_PROTOCOL.md`이 counterbalancing과 deployment limit를 규정.

구현은 C013을 testable하게 만들지만 construct를 validate하지 않는다.
