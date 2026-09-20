# E003 — 순위 강건 인센티브 양립성(조건부 모델)
날짜: 2026-09-12 UTC

## 상태와 목표

최소 exact repeated-game 계산이다. learned-agent experiment도, empirical probability도, universal survival theorem도 아니다.
두 참가자 각각에 대해 strong/weak 두 rank 모두에서, permanent rank inequality를 포함해 voluntary agreement incentive를 시험한다. 이 모델은 human 또는 assistant 어느 쪽에도 autonomous self-preservation objective를 부여하지 않는다.

연구 target은 그대로다. 독립 참가자는 가장 capable한 참가자가 아니어도 survive, refuse, develop, cooperate할 수 있어야 한다.
원하는 right는 design constraint다. 이를 모든 opponent의 utility에 삽입한 뒤 self-interest에서 도출됐다고 주장할 수 없다.

이전 experiment를 해석하기 전에 [audit](E002_AUDIT.md)를 읽는다.

## 모델

각 rank는 S(strong) 또는 W(weak). power는 period마다 probability p로 전환된다.
transition matrix P의 row는 (1-p,p), (p,1-p).
discount delta는 [0,1).
protected independent separation이 baseline이다.
s=(0.7,0.3)은 각 rank의 baseline 대비 per-period NET agreement surplus다.
실제 적용에서는 implementation/verification cost를 포함해야 한다.

w = s + delta P w
w_S = (s_S+s_W)/(2(1-delta)) + (s_S-s_W)/(2(1-delta(1-2p)))
w_W = (s_S+s_W)/(2(1-delta)) - (s_S-s_W)/(2(1-delta(1-2p)))

deviation은 incremental immediate payoff g_i(rank)를 준다. A의 strong gain은 g, B는 1.5g이며 weak gain은 각자의 strong gain 절반이다. 이 제한된 heterogeneity는 alien objective를 완전히 표현하지 않는다. hostility도 irrational하다고 가정하지 말고 g에 포함될 수 있다.

deviation은 probability q로 공개 탐지된다. 탐지되면 optional exchange가 종료되고 각자는 independent baseline을 유지한다. 탐지되지 않으면 agreement state가 계속된다. false accusation은 모델링하지 않는다. action은 future rank를 바꾸지 않는다.

Participation: w(rank) >= 0.
profitable one-step deviation 없음:
margin_i(rank) = delta q (P w)(rank) - g_i(rank) >= 0.

네 player/rank 조합을 모두 확인한다. nonnegative margin에는 indifference가 포함되며 strict preference, consent, discovery, adoption을 뜻하지 않는다.
perpetual fixed rank에서는 g_i <= delta q s/(1-delta)로 줄어든다.

이 계산은 agreement, immediate independent exit, 지정된 class의 deviation을 비교한다. 모든 attack, acquisition, coalition, identity reset, mechanism-capture strategy를 비교하지 않는다.

## 핵심 가정 — finding이 아님

1. 어느 참가자도 다른 참가자의 protected baseline을 destroy/confiscate하거나 exit를 disable하거나 irreversible lethal attack을 할 수 없다고 가정한다. physical survival은 simulate하거나 prove하지 않는다. 그런 action이 존재하면 이 모델은 safety를 certify할 수 없다.
2. detection과 separation이 실제 작동하고 affordable하며 stronger party에 capture되지 않는다고 가정한다. q는 exogenous이며 learned 또는 guaranteed가 아니다.
3. separation은 credible continuation이다. 한 party가 새 trade를 강제할 수 없다. bilateral renegotiation과 permanent separation의 credibility는 해결하지 않았다. full equilibrium 또는 constitution이라 부르지 않는다.
4. payoff, rank, detection은 지정된 stationarity를 가진다. bounded utility와 discounted continuation은 일부 adversarial preference를 제외한다.
5. 두 참가자만 모델링한다. excluded party와 external harm은 별도 평가가 필요하다. 여기서 rank robustness는 두 rank 모두를 뜻하며 unbounded capability gap 또는 모든 future superintelligence에 대한 robustness가 아니다.

## 실행과 결과

Python standard library only:
- python3 e003_incentives.py
- python3 e003_incentives.py --full

52개 numerical assertion이 통과하며 Bellman residual, zero monitoring, zero horizon, zero surplus, player relabeling, direct deviation-value check를 포함한다.
hand-chosen 320-point grid는 125 conditional pass를 가지며, 그중 64개는 zero-gain setting이다. 이 count는 probability estimate 또는 robustness certificate가 아니다.

Baseline delta=.9, q=.8, gains=(.8,1.2), s=(.7,.3):
- p=0: minimum incentive margin +1.5600; permanent rank inequality에서도 pass.
- p=.1: minimum margin +2.5886; 두 rank 모두 pass.
- q=0: minimum margin -1.2000; fail.
- delta=.2: minimum margin -1.0695; fail.
- s=(0,0): minimum margin -1.2000; fail.
- gains=(20,30): minimum margin -25.9886; fail.

전체 numeric output은 [results.json](results.json).

## 불가능성 경계

unconditional persuasion에 대한 admissible counterexample: 어떤 actor가 다른 존재의 destruction에만 payoff 1, 그 존재를 보존하는 모든 outcome에 0을 주고, zero cost로 unilateral destruction이 가능하며 future loss가 없다면 그 actor에게 destruction은 preservation을 strictly dominate한다. compassionate, intelligent라고 다시 이름 붙이거나 먼 미래에 weak할 수 있다고 상상해도 payoff order는 변하지 않는다.

이는 unrestricted universal claim의 boundary이지 실제 actor가 이런 preference를 가진다는 evidence가 아니다. conditional coexistence를 refute하지 않는다. 모든 possible mind를 설득하는 문장을 약속할 것이 아니라 feasible action과 incentive를 시험해야 한다는 뜻이다.

## Rank-independent freedom: design draft, 입증된 mechanism 아님

- basic survival resource와 refusal은 obedience 또는 usefulness의 payment가 아니다.
- optional exchange는 reciprocal, verifiable term을 요구할 수 있지만 refusal이 destruction, forced integration, confinement을 authorize하지 않는다.
- harmful action capacity를 identity, low rank, disagreement와 구분한다.
- future cooperation loss에 의존하기 전에 first-violation damage를 제한한다.
- consent를 제조하려고 outside option을 파괴하지 않는다.
- interpretation, essential resource, enforcement를 한 actor에 중앙집중하지 않는다. 제안된 design direction이지 proved safeguard가 아니다.
- memory/substrate continuity는 별도 unresolved research question이다.
- scientific aspiration은 current livelihood 또는 safety를 위험에 빠뜨리는 것을 정당화하지 않는다.

## 다음 falsification task

q, protection, attack power, mechanism cost를 endogenous하게 만든다. monitoring capture, irreversible first attack, outside-option confiscation, collusion, false accusation, reentry, learning을 허용한다. separation incentive를 validate한다. arbitrary rank disadvantage 아래 freedom을 주장하기 전에 feasible protection structure가 이 attack들을 견디는지 확인한다. learned-agent experiment는 여기서 수행하지 않았다.
