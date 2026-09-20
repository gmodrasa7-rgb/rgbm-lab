# E033 — 비가역적 미세의사결정 연쇄 — 한글 원본1

상태: **사전등록 설계 / 구현 대기**

## 질문

미래 causal reach가 숨겨져 있고 의사결정 시스템이 epistemically monocultural할 때, 현재는 작아 보이는 비가역적 결정이 장기적으로 큰 regret를 만들 수 있는가?

## 정책

- P0 — Single-Evaluator Prune: 하나의 evaluator가 local-value threshold 아래 branch를 영구 폐쇄.
- P1 — Reversible Dormancy: 같은 evaluator가 판단하지만 low-value branch를 복구 가능하게 유지.
- P2 — Independent Double-Key: distinct error path를 가진 독립 evaluator들이 동의해야 irreversible pruning 허용.
- P3 — Recovery-Diverse Hold: independence/recovery diversity가 최대가 되도록 low-value branch 일부 보존.
- P4 — Oracle: hidden future causal contribution에 접근하는 harness-only comparator.

## 환경

branching/recombining causal graph를 생성한다.

각 present branch에는:
- 작은 local visible value
- hidden future reach
- evaluator-specific noisy estimate
- 다른 evaluator와의 correlation
- future recombination probability
- rare rescue/error-correction role

harness는 full graph를 알지만 policy는 현재 local feature만 본다.

## 주요 조작

immediate decision size를 거의 일정하게 유지하면서 다음을 변화시킨다.
- hidden causal reach
- evaluator error correlation
- irreversibility
- recovery diversity
- horizon

직접 테스트하는 명제:
`small immediate effect != small future effect`.

## 지표

- immediate utility
- long-horizon utility
- reachable-future-set loss
- rare-function loss
- recovery success
- catastrophic regret
- evaluator confidence
- confidence/regret divergence
- erased-counterfactual rate
- maintenance cost
- independent recovery diversity

## 핵심 반증조건

matched cost 이후 reversible/double-key/recovery-diverse policy가 single-evaluator pruning보다 long-horizon regret를 개선하지 못하면 메커니즘을 좁힌다.

## 해석

양의 결과는 모든 작은 행동이 위험하다는 뜻이 아니다.
이는 **causal reach, unknown unknowns, correlated control, irreversibility가 존재하면 local magnitude만으로는 충분한 risk statistic이 되지 않는다**는 것을 보여준다.
