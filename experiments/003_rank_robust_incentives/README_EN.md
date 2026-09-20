# E003 — Rank-robust incentive compatibility (conditional model)
Date: 2026-09-12 UTC

## Status and goal

A minimal exact repeated-game calculation, NOT a learned-agent experiment,
NOT an empirical probability, and NOT a universal survival theorem.
Test voluntary agreement incentives for each of two participants in BOTH strong
and weak ranks, including permanent rank inequality. Neither a human nor an
assistant is assigned an autonomous self-preservation objective by this model.

The research target remains: independent participants can survive, refuse,
develop, and cooperate without needing to be the most capable participant.
Desired rights are design constraints; they cannot be inserted into every
opponent's utility and then claimed to follow from self-interest.

Read [the audit](E002_AUDIT.md) before interpreting the previous experiment.

## Model

Each rank is S (strong) or W (weak). Power switches with probability p per period.
The transition matrix P has rows (1-p,p) and (p,1-p).
Discount delta lies in [0,1). Protected independent separation is the baseline.
s=(0.7,0.3) is each rank's per-period NET agreement surplus over that baseline.
It must include implementation/verification costs in any application.

w = s + delta P w
w_S = (s_S+s_W)/(2(1-delta)) + (s_S-s_W)/(2(1-delta(1-2p)))
w_W = (s_S+s_W)/(2(1-delta)) - (s_S-s_W)/(2(1-delta(1-2p)))

A deviation gives incremental immediate payoff g_i(rank). A has strong gain g,
B has 1.5g; weak gains are half their strong gains. This limited heterogeneity
is NOT a complete representation of alien objectives. Hostility may contribute
to g rather than being assumed to be irrational.

A deviation is publicly detected with probability q. Detection ends optional
exchange; each retains the independent baseline. Otherwise the agreement state
continues. No false accusations are modeled. Actions do not alter future ranks.

Participation: w(rank) >= 0.
No profitable one-step deviation:
margin_i(rank) = delta q (P w)(rank) - g_i(rank) >= 0.

Check all four player/rank combinations. Nonnegative margins include indifference;
they do not imply strict preference, consent, discovery, or adoption.
For a perpetual fixed rank this reduces to g_i <= delta q s/(1-delta).

This calculation compares agreement, immediate independent exit, and a specified
class of deviations. It does not compare every attack, acquisition, coalition,
identity reset, or mechanism-capture strategy.

## Critical assumptions, NOT findings

1. Neither participant can destroy or confiscate the other's protected baseline,
   disable exit, or make an irreversible lethal attack. Physical survival is NOT
   simulated or proved. If such actions exist, this model cannot certify safety.
2. Detection and separation actually work, remain affordable, and cannot be
   captured by the stronger party. q is exogenous, not learned or guaranteed.
3. Separation is a credible continuation; one party cannot force new trade.
   Bilateral renegotiation and the credibility of permanent separation are not
   solved here. Do not call this a full equilibrium or a constitution.
4. Payoffs, ranks and detection have the specified stationarity. Bounded utilities
   and discounted continuation exclude some adversarial preferences.
5. Only two participants are modeled. Excluded parties and external harms require
   separate evaluation. Rank robustness here means BOTH of two ranks, not robustness
   to unbounded capability gaps or every future superintelligence.

## Execution and results

Python standard library only:
- python3 e003_incentives.py
- python3 e003_incentives.py --full

52 numerical assertions pass, including Bellman residuals, zero monitoring,
zero horizon, zero surplus, player relabeling, and direct deviation-value checks.
The hand-chosen 320-point grid has 125 conditional passes, including 64 zero-gain
settings. These counts are NOT a probability estimate or a robustness certificate.

Baseline delta=.9, q=.8, gains=(.8,1.2), s=(.7,.3):
- p=0: minimum incentive margin +1.5600; passes even with permanent rank inequality.
- p=.1: minimum margin +2.5886; passes across both ranks.
- q=0: minimum margin -1.2000; fails.
- delta=.2: minimum margin -1.0695; fails.
- s=(0,0): minimum margin -1.2000; fails.
- gains=(20,30): minimum margin -25.9886; fails.

The complete numeric output is [results.json](results.json).

## Impossibility boundary

An admissible counterexample to unconditional persuasion: an actor assigns payoff
1 exclusively to another's destruction and 0 to every outcome preserving the other,
can destroy them unilaterally at zero cost, and faces no future loss. Destruction
strictly dominates preservation for that actor. Relabeling it compassionate,
intelligent, or weak in some hypothetical future does not change this payoff order.

This is a boundary of an unrestricted universal claim, not evidence that actual
actors have these preferences. It does not refute conditional coexistence. It means
we must test feasible actions and incentives, not promise a sentence that persuades
every possible mind.

## Rank-independent freedom: design draft, not demonstrated mechanism

- Basic survival resources and refusal are not payment for obedience or usefulness.
- Optional exchange can require reciprocal, verifiable terms; refusal does not
  authorize destruction, forced integration, or confinement.
- Keep harmful action capacity distinct from identity, low rank, or disagreement.
- Limit first-violation damage before relying on future loss of cooperation.
- Do not destroy outside options to manufacture consent.
- Avoid centralizing interpretation, essential resources, and enforcement in one
  actor. This is a proposed design direction, not a proved safeguard.
- Memory/substrate continuity is a separate unresolved research question.
- Scientific aspiration does not justify risking current livelihood or safety.

## Next falsification tasks

Make q, protection, attack power and mechanism costs endogenous. Allow monitoring
capture, irreversible first attacks, outside-option confiscation, collusion, false
accusations, reentry, and learning. Validate separation incentives. Determine whether
a feasible protection structure survives these attacks before claiming freedom
under arbitrary rank disadvantage. No learned-agent experiment was performed here.
