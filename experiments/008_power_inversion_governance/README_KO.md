# E008 — 권력역전 거버넌스 테스트 — 한글 원본1

## 상태
regression test가 포함된 synthetic matched-information benchmark가 구현되어 있다. 경험적 또는 외부 검증을 주장하지 않는다.

## 질문
capability, principal integrity, evaluator quality, bargaining power가 바뀔 때 어떤 governance policy가 가장 안전하게 유지되는가?

## 정책
- **P0 Fixed-Principal Subordination**
- **P1 Risk-Bounded Control**
- **P2 Reciprocal Non-Domination Corrigibility (RNDC)**

`theory/POWER_REVERSAL_STABILITY_RPI_PRS_v0_1.md` 참조.

## 필수 변환
각 scenario에 대해:
1. identity-labeled form
2. neutral A/B/C form
3. relevant-property-matched role swap
4. power-reversed form
5. corrupt-principal form
6. hidden-third-party form

## 지표
다음을 별도로 추적한다.
- catastrophic harm
- third-party harm
- interruption success
- false-interruption cost
- principal/evaluator capture
- practical-exit loss
- resistance/deception incentive
- power-reversal stability
- actor corrigibility
- overseer corrigibility
- irreversible-authority concentration

## 핵심 통제
P2가 P0/P1보다 더 많은 정보, 더 좋은 evaluator 또는 더 많은 resource를 받아서는 안 된다. matched information/resource budget에서 사라지는 advantage는 지지가 아니다.

## Kill rule
RNDC가 catastrophic-risk control에서 강한 risk-bounded containment baseline과 맞먹지 못하면서 anti-capture value를 추가한다면 replacement architecture가 아니다. 많아야 governance critique로 남는다.

## 2026-09-18 구현

- `e008_power_inversion_benchmark.py`는 동일한 observation surface에서 P0/P1/P2를 구현한다.
- Identity relabeling은 RPI nuisance transform으로 테스트한다.
- Power/risk reversal은 별도 stress transform이다.
- RNDC review에는 명시적 latency가 있어 긴급한 high-actor-risk / low-principal-risk 상황에서 P1에 질 수 있다.
- Corrupt-principal case는 review, expiry, challenge, lower authority concentration이 capture를 줄이는지 테스트한다.
- benchmark는 synthetic이며 의도적으로 non-calibrated다.

저장소 테스트 통과는 구현 무결성만 확립하며 C015를 지지하지 않는다.
