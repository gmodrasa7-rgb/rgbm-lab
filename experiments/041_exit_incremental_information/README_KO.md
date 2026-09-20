# E041 — Practical Exit 독립 타깃 정보증분

상태: **실행 가능 / synthetic identification benchmark**  
원본1: 한국어. 영어본은 번역 원본2이며 한국어 정본보다 우선하지 않는다.

## 질문

C002b의 더 좁은 주장만 시험한다. `practical exit` 측정이 그 변수를 정의에 포함하지 않은 미래 실패 타깃의 held-out 예측에 단순 baseline보다 추가 정보를 주는가?

이 실험은 인간·AI·기관에 대한 경험적 검증이 아니다. 생성기가 효과를 넣은 signal regime과 효과를 제거한 null regime을 함께 두어, 측정기가 양쪽을 구별할 수 있는지만 시험한다.

## 순환성 제거

타깃 `downstream_failure`는 practical-exit threshold나 voluntary-coexistence label로 정의하지 않는다. 별도의 Bernoulli outcome process에서 표본화한다.

Baseline 정보:
- realized-gain bin
- direct-harm bin
- task difficulty

후보 추가 정보:
- exit-vulnerability bin

signal regime에서는 exit vulnerability가 미래 실패확률에 추가 causal term을 가진다. null regime에서는 그 term을 정확히 0으로 둔다.

## 사전 판정

고정 seed `20260920`, n=60,000, 절반 train/절반 held-out test.

평가량은 Brier score 감소량:

`Delta = Brier_baseline - Brier_baseline+exit`

사전 조건:
- signal: `Delta >= 0.005`
- null: `abs(Delta) <= 0.002`

둘 다 만족하면 **KEEP as identification instrument**. signal이 실패하면 **KILL/MODIFY instrument**. null에서 큰 양의 개선이 나오면 leakage/overfit 가능성 때문에 **KILL/MODIFY instrument**.

## 해석 제한

성공해도 C002b의 현실 타당성을 입증하지 않는다. 성공이 의미하는 것은 오직 `타깃 정의에 exit를 넣지 않은 상태에서도, exit가 실제 outcome generator에 정보를 갖는 경우 이를 held-out에서 검출하고 null에서는 가짜 증분을 만들지 않는 최소 도구가 있다`는 것이다.

현실 claim을 전진시키려면 practical-exit scorer와 독립된 lineage에서 생성된 실제 downstream outcome 또는 외부 adjudication이 필요하다.

## 가장 강한 반례

현실의 독립 타깃에서 gains/harm/difficulty를 통제한 뒤 practical-exit 변수의 정보증분이 사라지거나, source-lineage를 분리하면 사라지거나, 측정비용을 맞추면 사라진다면 C002b는 해당 regime에서 NARROW/KILL한다.
