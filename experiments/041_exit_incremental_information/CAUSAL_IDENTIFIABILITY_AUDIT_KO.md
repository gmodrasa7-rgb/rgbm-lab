# E041 인과 식별성 감사 — 한글 원본1

날짜: 2026-09-21
판정: **NARROW**

## 관찰

E041은 target-definition leakage를 제거했고, held-out 예측기가 생성기에 주입된 exit 신호와 null을 구별할 수 있음을 보였다. 그러나 signal 생성기에서 `exit_vulnerability`가 결과확률에 직접 들어간다. 따라서 E041의 양의 ΔBrier는 측정기의 검출 능력은 시험하지만, 현실에서 practical exit가 결과의 원인인지 아니면 다른 잠재 취약성의 proxy인지 식별하지 못한다.

## 경쟁가설

H1 causal-exit: practical-exit 상태 X가 downstream failure Y에 직접 영향을 준다.

H2 proxy-only: 잠재 취약성 U가 X와 Y를 함께 만들며 X 자체의 개입효과는 0이다.

## 결정적 반례

X=U로 관측되는 환경을 구성하면 다음 두 생성과정은 관측자료 `(baseline, X, Y)`를 완전히 동일하게 만들 수 있다.

- H1: `P(Y)=baseline + 0.12*(2-X)`
- H2: `P(Y)=baseline + 0.12*(2-U)`, 단 X에는 causal arrow가 없음

동일 seed와 동일 난수열을 사용하면 두 과정의 관측행은 정확히 같으므로 Brier 증분, held-out accuracy, 상관, calibration 같은 관측 예측량으로 H1/H2를 구별할 수 없다. 그러나 `do(X=x)` 개입에서는 두 모델의 예측이 다르다.

## 의미

따라서 E041 성공에서 정당화되는 것은:

**KEEP:** exit 측정이 baseline 밖의 추가 예측정보를 포착할 수 있는 synthetic identification instrument.

정당화되지 않는 것은:

**KILL as inference:** `ΔBrier > 0 -> practical exit 자체가 downstream failure의 원인`.

**UNRESOLVED:** 현실에서 practical exit가 독립적인 causal variable인지, 잠재 power/resource/dependency 변수의 proxy인지.

C002b가 원래 'incremental information' 주장에 머무르는 한 E041은 그 좁은 측정 목적과 정합한다. 다만 이를 causal mechanism 또는 intervention justification으로 승격하면 안 된다.

## 최소 다음 kill test

관측 예측 benchmark를 반복하지 않는다. 다음 단계는 practical exit를 변화시키되 핵심 잠재 취약성을 가능한 한 고정하는 intervention/natural-experiment 설계다.

필수 비교:
1. exit 비용/이동성/탈출 가능성만 변화시키는 개입
2. gain/harm/power/resource dependence의 사전·사후 측정
3. intervention 전후 downstream failure
4. negative-control outcome과 negative-control exposure
5. evaluator/source lineage 분리

개입 후에도 Y가 예측 방향으로 변하지 않으면 causal-exit 해석을 NARROW/KILL한다.

## 증거등급

논리적 비식별성 반례 + synthetic construction. 인간·AI·기관에 대한 경험증거가 아니며 독립 재현도 아니다.
