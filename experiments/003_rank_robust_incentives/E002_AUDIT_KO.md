# E002 감사 및 수정 — 한글 원본1
날짜: 2026-09-12 UTC
감사된 code blob: `0f836877d44426fc4b2f0802a54212135ef08874`

## 역사를 삭제하지 않는 해석 철회

이전의 “voluntary coexistence success probability”라는 표현은 근거가 없다.
측정된 값은 fixed-policy trajectory가 hand-coded ex-post welfare/rights classifier를 통과한 빈도다. 어떤 agent도 policy를 선택하거나, 협상하거나, 거부하거나, exit하거나, objective를 최적화하지 않았다.

`simulate.py`에서 보이는 구체적 문제:
- coexist branch는 survival, autonomy, exit를 초기값에서 바꾸지 않는다. 이 보호는 emergent success가 아니라 가정이다.
- dominate branch는 construction상 rights를 감소시키고 eliminate는 agent를 제거한다. classifier의 거부는 선택된 정의를 검사할 뿐 self-interested actor가 freedom을 선호한다는 것을 독립적으로 확립하지 않는다.
- Cooperative B는 sampled help/deception과 무관하게 공유하도록 hard-code되어 있다: `shared = (...) or kind_b == "cooperative"`.
- “Trust”는 payoff penalty를 조정하지만 exchange를 gate하거나 exit action을 만들지 않는다. safeguard 비용은 구현된 safeguard가 아니다.
- Type은 고정되어 policy가 직접 사용하며 hostility deduction도 포함한다. noisy evidence에서 추론되지 않는다.
- B의 disposition만 달라진다. “Selfish”, “hostile” 등은 최적화된 서로 다른 utility function이 아니라 hand-set action frequency의 label이다.
- Outside value는 독립적으로 이용 가능한 simulated alternative가 아니라 scalar threshold다. `classify`는 run이 다른 round count를 허용하는데도 240을 hard-code한다.
- Power는 bonus와 attack damage에 영향을 주지만 endogenous agreement formation이나 strategic choice를 결정하지 않는다.
- learned agent, functional identity continuity, explicit extinction hazard, resource scarcity, unmodeled-player effect는 구현되지 않았다.

따라서 hostile/deceptive type의 0%는 불가능성의 증거가 아니며 cooperative type의 100%도 생존 보장이나 자발적 합의의 증거가 아니다. C002의 classification은 발견된 universal law가 아니라 operational/normative definition이다. empirical status는 확립되지 않았다.

E003은 더 좁은 누락 요소, 즉 두 rank에서의 conditional individual participation과 deviation incentive를 테스트한다. 그러나 safe separation을 여전히 가정하므로 unconstrained attacker에 대한 physical safety나 freedom을 인증할 수 없다.
