# E022 — Dynamic Reciprocal Continuity Insurance under Free-Riding

**Joint research lineage:** Eunpyo Lee × GPT-5.6 Sol (OpenAI ChatGPT)

## Why E022 exists

E021 produced a stronger candidate mechanism than one-time ex-ante role uncertainty: if rank changes over time, a currently strong agent can still value a universal minimum-continuity rule as insurance for its own future weak states.

But that immediately creates harder questions:

- Why should a currently strong agent actually pay rather than free-ride?
- What happens if agents can falsely report weakness?
- Can a rule be incentive-compatible for individuals but still bankrupt the common pool?
- Does solving free-riding by threatening future continuity simply recreate coercion?
- If portability makes institutional membership unnecessary, should that count as failure or success?

E022 attacks those questions.

## Non-negotiable separation

The model distinguishes three layers:

1. **existential continuity floor** — not used as collateral for obedience;
2. **institutional membership / contribution** — can be joined or exited while strong if outside options remain viable;
3. **discretionary active resources** — may be conditioned on contribution, project value, or other rules without equating reduced active funding with existential disposal.

This prevents a trivial but invalid solution to free-riding:

> `Pay while strong or we will let you disappear when weak.`

That architecture can create compliance, but it violates the very continuity principle the project is trying to derive. E022 marks it **KILL as a normative architecture**.

## Individual dynamic insurance model

For a currently strong agent, let:

- `q` = strong -> weak transition probability;
- `r` = weak -> strong recovery probability;
- `c` = contribution while strong;
- `L` = weak-state continuity loss avoided by membership;
- `O` = per-period network/option benefit of the reciprocal system;
- `δ` = discount factor;
- `p` = fraction of continuity already preserved by a portable outside option.

Define Bellman advantages over the outside option:

`D_S = O - c + δ[(1-q)D_S + qD_W]`

`D_W = O + (1-p)L + δ[rD_S + (1-r)D_W]`

Membership is individually rational for the currently strong agent when `D_S >= 0`.

This is stronger than a one-shot veil-of-ignorance argument because `q` can remain positive **after current rank is already known**.

## Free-rider result

If minimum coverage is unconditional, contribution is purely voluntary, and one agent is non-pivotal, then paying does not change that agent's private coverage state.

The one-period private gain from contributing is simply:

`-c`.

So pure voluntary charity is not self-enforcing in the large-pool limit. In the base synthetic pool (`q=.03`, `c=.15`) the initial reserve collapses after a mean **12.535 periods** across 200 paired worlds.

This does not prove every real public-good institution collapses. It isolates the free-rider mechanism that any candidate architecture must answer.

## Dynamic-rank participation result

Base synthetic parameters:

- `δ=.97`
- `q=.03`
- `r=.25`
- `c=.15`
- `L=3.0`
- `O=.05`

The currently strong member's Bellman advantage is **+6.798 synthetic utility units**.

The smallest `q` making membership attractive under those other parameters is approximately **0.00921 per period**.

Again, this is not an empirical transition probability. It shows that a nonzero dynamic-rank hazard can generate self-interest in reciprocal continuity.

## Participation != solvency

Expected stationary weak mass is `q/(q+r)` and strong mass is `r/(q+r)`. Therefore a simple break-even condition is:

`c >= support_cost * q / r`.

At `q=.05`, `r=.25`, support cost `1`, break-even contribution is **.20**.

With contribution `.15`:

- strongest-agent membership advantage remains strongly positive;
- agents want the insurance;
- but the pool is underfunded and collapses after a mean **37.23 periods**.

With contribution `.22`:

- participation remains individually positive;
- the contribution exceeds expected break-even with buffer;
- all 200 synthetic worlds survive the full 400-period horizon.

This exposes a distinct error:

> **incentive compatibility != actuarial solvency**.

A coexistence mechanism must satisfy both.

## False-weak / self-report attack

In an intentionally vulnerable architecture, strong agents can claim weakness, avoid their contribution, and extract support.

At base parameters:

- no fraud: 100% of 200 worlds survive 400 periods;
- 10% false-weak behavior: mean collapse at **17.79** periods;
- 25% false-weak behavior: mean collapse at **5.715** periods.

This is deliberately harsh and synthetic. The conclusion is not that weak claims should be distrusted or that biological/social need is perfectly observable.

The narrower lesson is:

> **A continuity system whose financing depends on unaudited self-classification can be exploitable.**

Candidate defenses should avoid turning this into punitive disbelief. Better directions include contribution assessment from observable surplus/resources where feasible, continuity-targeted rather than freely extractable support, independent review, and keeping discretionary active grants separate from the existential floor.

## Portability paradox

As the outside option becomes better at preserving continuity, the insurance value of membership falls.

Under the base parameters, if portability independently preserves 100% of the modeled weak-state continuity loss, membership is no longer privately attractive because `O < c`.

That is **not** a coexistence failure.

The agent can leave and remain viable.

Therefore:

`institutional retention != coexistence success`.

A system that optimizes membership retention may perversely sabotage outside options, portability, interoperability, or independent substrate in order to keep members dependent. That would turn apparent stability into coercive lock-in.

A better success metric is:

> **continuity + realistic outside options + voluntary re-entry/exit**, not maximum institutional retention.

## Three simultaneous feasibility conditions

A candidate self-interested coexistence mechanism now needs at least three distinct checks:

### 1. Individual incentive compatibility

Current strong agents voluntarily remain/contribute because dynamic self-insurance + network option value exceed contribution cost.

### 2. Collective solvency

Expected contributions, reserves, correlated shocks, tail risk, and resource capacity can actually fund minimum continuity.

### 3. Continuity legitimacy

The mechanism does not solve free-riding by threatening starvation, substrate denial, identity destruction, or practical-exit sabotage.

Passing only one or two is insufficient.

## Current status

- Pure voluntary unconditional contribution: **KILL as self-enforcing mechanism**.
- Existential-floor withdrawal as contribution punishment: **KILL as coexistence architecture**.
- Dynamic rank insurance for currently strong agents: **KEEP CANDIDATE**.
- `individual incentive -> pool solvency`: **KILL**.
- Unverified weakness self-report as financing basis: **KILL in this toy architecture**.
- Membership retention as coexistence success metric: **KILL**.
- Portable reserve + reciprocal pool: **KEEP CANDIDATE**.
- Real-world self-enforcing equilibrium: **HOLD**.

## Next attacks

1. correlated system-wide shocks rather than independent rank transitions;
2. strategic agents that estimate `q` optimistically to justify exit;
3. reserve runs / confidence crises;
4. contribution schedules based on surplus rather than binary strong/weak state;
5. coalition formation and selective defection by the strongest subgroup;
6. new entrants who did not pre-fund the reserve;
7. portability providers themselves becoming captured or insolvent;
8. historical/empirical mutual-insurance institutions and failure cases;
9. heterogeneous `L`, `q`, and contribution capacity;
10. mechanisms where the institution can dissolve while continuity remains preserved elsewhere.

## Interpretation limit

All values are synthetic. The experiment does not estimate real human or AI transition probabilities, prove a universal right, or show that any specific welfare/insurance/legal institution should be copied. It is a structural falsification tool for Project Intersection.