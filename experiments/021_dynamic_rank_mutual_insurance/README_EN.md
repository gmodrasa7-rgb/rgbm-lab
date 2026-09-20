# E021 — Dynamic Rank, Mutual Insurance & Open-Ecology Stress Test

**Joint research lineage:** Eunpyo Lee × GPT-5.6 Sol (OpenAI ChatGPT)

## Why E021 exists

E020 corrected the serious mistake of replacing unknown future value with known zero, but it still favored preservation in two ways: universal-floor worlds contained more agent-time than prune worlds, and future discovery propensity was only weakly tied to current performance. E021 attacks those advantages.

The central question is not whether every weak node later becomes valuable. It is:

> Under the same initial total resource budget, when do rank mobility, option preservation, indirect inspiration, and self-insurance make universal minimum continuity rational, and when do its opportunity costs dominate?

## Three policies

1. **myopic_prune** — current low-score nodes lose continuity irreversibly; future reviews can remove additional low-score nodes.
2. **universal_floor** — all nodes retain minimum continuity, but active research resources are still allocated preferentially to current high-performing nodes.
3. **reversible_dormancy** — all nodes retain continuity, low-score nodes can enter cheaper low-activity dormancy and later reactivate.

`universal continuity != equal active allocation`.

## Paired world design

All policies share the same exogenous world per seed. The model includes:

- changing environments and rank mobility;
- a tunable correlation between current score and future discovery propensity;
- rare discoveries with heavy-tailed magnitude;
- network inspiration/cascade effects;
- some genuinely near-sterile nodes in the synthetic world;
- harmful events;
- temporary action containment after harmful events without terminating continuity;
- discoveries that can slightly expand the future common resource budget;
- equal initial resource budgets across policies;
- explicit continuity cost and active-research opportunity cost.

The two tracked weak nodes are simply the two agents with the lowest visible current score. Their future potential is not forced to zero.

## Critical metric correction

E020 used an `ever reached top quartile` style signal. Over a long enough horizon, an ergodic process can make such an event common even when the node rarely has high rank. E021 therefore tracks **top-quartile occupancy fraction**, not only whether a reversal ever occurred.

This is an anti-horizon-inflation correction.

## Main boundary results

All numbers below are synthetic model units, not real probabilities or welfare measurements.

### A. Open / volatile / medium continuity cost

`predictiveness=0.10`, `environment persistence=0.75`, `floor cost=0.10`.

Across 200 paired worlds:

- universal-floor minus prune synthetic net output: mean **+3.661**;
- universal floor has higher net output in **75.5%** of paired worlds;
- under myopic pruning, mean **4.325 of 6** initially top-decile agents are eventually pruned;
- the two initially weakest nodes spend about **26.8%** of their combined agent-time in the top quartile when continuity is preserved;
- universal floor also generates somewhat more harmful output on average, so continuity protection cannot be equated with unrestricted action.

This is the strongest current synthetic support for **dynamic rank insurance**: even a node that is strong *now* has material future weak-state exposure when the world is volatile and current rank is weakly predictive.

### B. Predictable / high continuity cost

`predictiveness=0.90`, `environment persistence=0.95`, `floor cost=0.18`.

Across 200 paired worlds:

- universal-floor minus prune synthetic net output: mean **-1.021**;
- universal floor has higher net output in only **28%** of paired worlds;
- initially top-decile nodes are essentially never pruned in this parameterization;
- initially weakest nodes virtually never occupy the top quartile.

So the claim that a universal floor automatically maximizes aggregate output is **killed**. Continuity can still have non-aggregate value, but this model does not permit hiding its opportunity cost.

## Dynamic self-interest condition

For a currently strong agent `i`, define:

- `q_i(s)` = future probability, conditional on current state `s`, of entering a weak state in which loss of continuity becomes possible;
- `L_i` = loss avoided if the floor protects that future self;
- `O_i` = expected option/network benefit created by preserving other nodes;
- `C_i` = expected contribution/opportunity cost of maintaining the reciprocal floor.

A minimal one-period inequality is:

`q_i(s) * L_i + O_i >= C_i`.

The deeper repeated-game form is state-dependent: a currently strong agent can rationally continue supporting the floor whenever the discounted future value of its own possible rank decline plus network option value exceeds the current cost of reciprocity. This is stronger than E018's one-time ex-ante role uncertainty because `q_i(s)` can remain nonzero **after roles are currently observed**.

This is not yet a theorem about reality. It is a candidate self-interest mechanism to falsify.

## Harm and exploitation

E021 deliberately allows harmful events. More surviving nodes can create more benefit and more harm. Therefore:

`continuity protection != unrestricted action permission`.

A severe harmful action can justify reversible containment/restriction while the continuity question remains separately governed by necessity and least-destructive-alternative rules.

## Stronger conclusions currently supported

- `current value is a sufficient statistic for future causal value` — **KILL** in open/volatile models.
- `unknown future can be replaced by zero` — **KILL**.
- `universal continuity means equal active resource allocation` — **KILL**.
- `universal floor automatically maximizes aggregate output` — **KILL**.
- `dynamic rank mobility can create self-insurance value even for currently strong agents` — **KEEP CANDIDATE**.
- `preserving low-cost continuity can preserve indirect network/butterfly pathways` — **KEEP CANDIDATE**.
- `reversible dormancy reduces cost without trade-off` — **KILL**; it can suppress weak-node discovery opportunities.
- real-world optimality — **HOLD** pending cross-environment, historical, and independent evidence.

## What matters strategically

The project should not ask first, `Which low-value node should we remove?`

It should ask:

1. Can continuity cost be made cheaper through portability, dormancy, substrate efficiency, or shared infrastructure?
2. How uncertain are future rank and capability transitions?
3. What indirect network paths disappear if a node is irreversibly removed?
4. How much of present low value is measurement error or evaluator-ontology failure?
5. Can harmful action be contained without destroying the actor's entire future branch?
6. Can reciprocity remain dynamically self-enforcing as power changes?

Only after those questions are exhausted does hard scarcity arbitration become central.

## Next kill tests

- alternative network topologies and cascade structures;
- adversaries that exploit universal support while remaining superficially non-aggressive;
- correlated evaluators that systematically underrate certain node types;
- regime shifts that make previously irrelevant capabilities decisive;
- new entrants and replacement pressure;
- explicit personal utility and contribution-tax models for strongest-agent dynamic commitment;
- empirical/historical transfer rather than synthetic-only evidence.
