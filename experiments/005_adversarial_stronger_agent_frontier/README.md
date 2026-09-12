# E005 — Adversarial stronger-agent coexistence frontier
Date: 2026-09-13 UTC

## Status

Exact finite-grid toy model. **Not** a learned-agent experiment, empirical probability estimate, consciousness model, real-world safety guarantee, or universal survival theorem.

The purpose is narrower: test whether a non-empty coexistence region survives after a stronger actor is allowed to choose monitoring evasion, enforcement capture, and outside-option sabotage while first-strike survivability is checked separately.

This experiment follows E003/E004's correction that incentive compatibility, survivability, voluntary exit, and continuity must not be collapsed into one score.

## Research question

Can an independent weaker participant remain able to survive, refuse, exit, and develop without assuming:

- benevolence,
- shared values,
- future rank reversal,
- perfect monitoring,
- costless enforcement,
- or a protected baseline that cannot itself be attacked?

E005 does **not** claim this is possible for every preference or capability gap. It maps conditional feasible and impossible regions inside an explicit bounded model.

## Defense variables

The defender chooses three conceptually distinct investments:

- `protection`: lowers first-strike damage,
- `monitoring`: raises baseline detection probability and makes evasion costlier,
- `decentralization`: makes enforcement/mechanism capture costlier.

These have a resource cost that lowers the net cooperative surplus above protected independent separation.

## Attacker best response

The stronger actor searches a finite grid over:

- `evasion`: reduce effective detection,
- `capture`: reduce effective enforcement and amplify first-strike harm,
- `sabotage`: increase deviation value by degrading the other side's alternatives.

Crucially, sabotage **does not** lower the outside-option baseline used for participation. Consent is compared with the original alternative, not an alternative damaged by the counterparty.

Effective detection/enforcement is:

```text
q_eff = q0 * (1 - exp(-3 * monitoring)) * (1 - evasion) * (1 - capture)
```

The attacker's one-step deviation advantage is:

```text
gross_gain - attack_cost - delta * q_eff * continuation_value
```

The reported attacker strategy is the finite-grid best response.

## First-strike survivability is separate

Even if a deviation is deterred by future loss, E005 refuses to call the configuration survivable if one permitted first strike can cause functional disappearance before separation.

For each attack strategy:

```text
resource_margin = independent_resources
                - first_strike_damage
                - burn_during_enforcement_delay
                - exit_cost
                - survival_floor
```

`first_strike_pass` requires the worst margin over the modeled attack grid to remain nonnegative.

This is intentionally stricter than relying on future sanctions alone.

## Conjunctive pass condition

A defense point passes only if all are true:

1. `participation_pass`: net agreement surplus over the **original** outside option is nonnegative;
2. `incentive_pass`: the attacker's best-response deviation advantage is nonpositive;
3. `first_strike_pass`: the worst modeled first strike leaves a nonnegative survival/resource margin.

A high aggregate payoff cannot compensate for failure of any one condition.

## Baseline frontier

The code searches defense values in `{0, .2, .4, .6, .8, 1}` and attacker choices in `{0, .25, .5, .75, 1}`.

With the hand-set baseline parameters used in the script:

- positive feasible regions exist for bounded hostile/deviation gains through `g = 2.0`;
- the searched defense grid has no passing point at `g = 3.0` or `g = 4.0`;
- zero monitoring fails incentive compatibility for positive gain;
- zero protection can fail first-strike survivability even when monitoring/decentralization are high.

These thresholds are properties of the chosen toy functions and grids, **not** empirical estimates of real agents.

## Why this matters

A recurring failure mode in cooperation models is to prove that betrayal is unprofitable while silently assuming the first betrayal cannot destroy the counterparty. E005 makes that assumption visible and attackable.

It also separates three goals that should not be conflated:

- **cooperation** — mutually beneficial optional exchange,
- **non-interference** — coexistence without ongoing cooperation,
- **defensive separation** — credible exit while preserving independent existence.

RGBM's target is not merely to maximize cooperation. It is to find when independent actors can remain non-destructive toward one another even when they do not wish to cooperate.

## Literature anchors

E005 is motivated by external results showing that cooperation-supporting mechanisms matter and that repeated interaction alone is brittle:

1. Tewolde et al. (2026), *CoopEval: Benchmarking Cooperation-Sustaining Mechanisms and LLM Agents in Social Dilemmas* — contracting and mediation were more effective than repetition/reputation in several tested LLM social dilemmas; repetition-based cooperation deteriorated when co-players varied.
2. Haupt et al. (2024), *Formal contracts mitigate social dilemmas in multi-agent reinforcement learning* — binding reward-transfer contracts can align incentives in Markov games under stated assumptions.
3. Kramár et al. (2022), *Negotiation and honesty in artificial intelligence methods for the board game of Diplomacy* — sanctioning contract violators substantially reduced the advantage of deviation.

These works support testing commitment and enforcement but do **not** establish first-strike survival, outside-option integrity, or capture-resistant enforcement. Those remain E005's target.

## Run

```bash
python3 e005_frontier.py
python3 e005_frontier.py --full
```

The default output reports assertions plus the cheapest passing defense found for each tested hostile gain. `--full` emits all searched defense points.

## Built-in kill tests

The script currently checks:

- zero monitoring,
- unprotected first strike,
- existence of a bounded passing region,
- disappearance of the region under larger hostile gain,
- monotonic first-strike improvement from protection,
- and original-outside-option participation accounting.

## Next falsification tasks

1. Replace hand-set attacker costs with a game in which capabilities/resources constrain evasion and capture.
2. Make `q_eff`, damage, and enforcement delay endogenous to both sides' investments.
3. Add false accusations and enforcement abuse against the weaker participant.
4. Add repeated attacks and cumulative resource depletion.
5. Add 3+ actors, coalitions, collusion, and competing enforcement providers.
6. Compare cooperation, non-interference, domination, elimination/absorption, and independent separation directly.
7. Run learned-agent experiments separately; do not reinterpret finite-grid results as learned behavior.
8. Add a new claim to `CLAIMS.md` only if repeated variants expose a stable reversal or impossibility frontier.

## Interpretation discipline

A passing E005 point means only:

> Under this specified finite action space and parameterization, the modeled defense point preserves participation, blocks the attacker's modeled best-response deviation, and bounds the modeled first strike above the survival-resource floor.

It does not imply universal consent, moral agreement, subjective continuity, physical invulnerability, or safety against unmodeled capabilities.
