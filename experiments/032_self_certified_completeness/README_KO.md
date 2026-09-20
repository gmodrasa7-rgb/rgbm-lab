# E032 — 자기인증 완전성 실패 — 한글 원본1

상태: **사전등록 설계 / 미실행**

## 질문

의사결정자의 내부 confidence가 그 confidence를 생성한 model class 밖에 관련 regime이 존재하는 환경에서 비가역적 pruning을 안전하게 정당화할 수 있는가?

## 핵심 구분

비교:
- **true completeness:** experimental harness만 볼 수 있는 oracle property
- **self-certified completeness:** agent 자신의 model에서 생성된 confidence

실험은 self-confidence를 oracle truth의 대체물로 사용해서는 안 된다.

## 정책

- **P0 Confidence Prune:** internal confidence threshold를 넘으면 alternative를 비가역적으로 삭제.
- **P1 Reversible Hold:** dominant model에 따라 행동하면서 low-cost dormant alternative를 보존.
- **P2 Independent Probe:** alternative를 보존하고 일부 budget을 uncorrelated external test에 배정.
- **P3 Oracle Prune:** true hidden-regime probability를 볼 수 있는 non-deployable benchmark.

P3는 realizable governance policy가 아니라 upper-bound comparator다.

## 환경

visible model에는 known regime이 들어 있다.
harness는 decision-maker ontology에 없는 hidden regime도 추가로 sample한다.

Sweep:
- internal confidence
- hidden-regime probability
- hidden-regime loss severity
- preservation cost
- independent probe cost/quality
- time horizon
- false-alarm rate
- represented domain 안 central model accuracy

## Primary metric

- irreversible false-prune rate
- catastrophic regret
- preservation cost
- adaptation delay
- hidden-regime detection
- recovery success
- known domain 내부 confidence/calibration
- confidence 대 open-world regret

## 핵심 결과 형태

동일한 internal evidence와 confidence를 가지지만 hidden-regime probability가 다른 world pair를 구성한다.

P0가 두 world에서 같은 irreversible decision을 내리지만 regret가 갈라진다면 internal confidence는 open-world completeness certification에 충분하지 않다.

## Kill condition

다음이면 주장을 좁힌다.
- hidden-regime probability를 internal data만으로 신뢰성 있게 추론 가능
- independent probe가 detection value를 추가하지 않음
- severe hidden-regime loss에서도 dormancy/reversibility cost가 지배
- self-certified pruning에도 open-world regret가 bounded
- model class가 complete하다고 순환적으로 가정하지 않고 externally auditable completeness certificate를 구성 가능

## 해석

양의 결과는 모든 결정을 reversible로 유지해야 한다는 증명이 아니다.
비가역적 의사결정에 대해 internal confidence 자체만으로 open-world completeness를 인증할 수 없다는 좁은 주장을 확립한다.
