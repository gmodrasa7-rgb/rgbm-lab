# E017 관찰 — Cycle 1 — 한글 원본1

날짜: 2026-09-13

## 분석 기준선에서 관찰

- Baseline policy ranking: `dormant > live > remove > archive`.
- 이 ranking은 sweep 전체에서 안정적이지 않다.
- 낮은 future-shock probability(샘플 grid에서 `p <= 0.0005`)에서는 `remove`가 최선이다.
- 중간 sampled probability(`p = 0.001 ... 0.003`)에서는 `dormant`가 최선이다.
- `p = 0.005`에서는 `live`가 최선이다.
- baseline parameter에서 horizon `T=30`, `T=100`은 removal을 선호하고, sampled grid에서 `T>=300`은 dormancy를 선호한다.
- discount factor `0.95`, `0.99`는 removal을, `0.999` 이상은 sampled grid에서 dormancy를 선호한다.
- baseline에서 30-period observation window에 novelty event가 하나도 없을 확률은 약 `0.9417`이다.

## 해석 업데이트

유용한 연구 주장은 **“나비효과가 항상 가능하므로 모든 것을 보존하라”가 아니다.**

더 강하고 좁은 주장은 다음이다.

> 비가역적 제거가 미래 적응 branch를 파괴하고 그 가치가 불확실하다면, 관련 의사결정 변수는 active maintenance, low-cost reactivation capacity, static archival, removal 사이의 frontier다. future event/value bound가 독립적으로 충분히 강하지 않다면 짧은 기간의 non-use는 removal의 충분한 증거가 아니다.

따라서 permanent full activity가 아니라 reactivation capacity가 공존과 resource realism 사이의 후보 bridge가 된다.

## 새 실패모드

**Premature Closure by Observation Window:** 짧은 기간 동안 rare novelty event가 없었다는 이유로 독립 node의 future value가 0이라고 추론하고 비가역적으로 제거한다. 이 오류는 단순 bad forecasting이 아니다. 그 행동 자체가 forecast가 틀렸는지 관측할 branch를 파괴한다.

## 다음 반증 gate

1. Heavy-tailed / non-stationary shock
2. Reactivation delay 및 failure probability
3. Security 및 third-party harm cost
4. Strategic/deceptive dormant node
5. Living heterogeneous partner 대 static archive의 future novel-problem generation
6. 성공한 보존과 비용만 큰 useless redundancy를 모두 포함한 역사적 analogue

## 상태

`C003 = open / toy model 안에서만 strengthened; external validity untested.`
