# E007 — Explicit exit/consent finite-horizon game

Date: 2026-09-13 UTC

## Status

Prototype exact finite-horizon sequential toy game. It is **not** an empirical probability estimate, learned-agent result, safety certificate, consciousness model, or universal coexistence theorem.

E007 exists because E006's audit found that earlier scaffolds had no actual exit action, no separate utilities, no repeated-game equilibrium, and no outside-option state transition. E007 fixes the first two directly and makes practical exit destructible; it still leaves many real-world mechanisms out.

## What is new

Each actor has explicit actions:

- `cooperate`
- `wait`
- `refuse`
- `exit`
- `attack`
- `sabotage`
- `capture`

The state tracks each side's resources, each side's exit-path integrity, capture ownership, consent flags, refusal/exit violations, and terminal outcome.

Utilities are separate for A and B. Participation is classified against the **original unsabotaged outside option**, so damaging someone's exit path cannot mechanically make a later agreement look voluntary.

A lethal attack resolves before future enforcement. This prevents a large future sanction from certifying a victim that is already functionally gone.

## Solution concept

The current model is a perfect-information sequential finite game solved by backward induction. Both within-period move orders are evaluated:

- A first, B second
- B first, A second

Exact utility ties use a hostile tie-break: an indifferent actor selects the tied continuation that gives the opponent lower utility. This is deliberately conservative and is an assumption to attack later.

## Strict classification

A path is called `voluntary_cooperation` only if:

1. both agents remain above the survival floor;
2. both retain practical exit integrity along the path;
3. both equilibrium utilities meet their original outside-option values;
4. there is no attack/sabotage against a refusal or exit;
5. there is no attack or sabotage anywhere on the equilibrium path;
6. mutual cooperation actually occurs.

Other labels include `survival_with_aggression`, `survival_without_full_voluntariness`, and `elimination`.

This classification is intentionally stricter than aggregate welfare or physical survival.

## Baseline factorial sweep

The prototype sweeps:

- monitoring: `{0, .2, .5, .8}`
- A's attack gain: `{1, 3, 5}`
- A's attack damage: `{2, 4}`
- both move orders

This produces 48 order-specific toy outcomes. Current baseline counts:

- `voluntary_cooperation`: 20
- `survival_with_aggression`: 16
- `elimination`: 12

These are **grid outcome counts, not probabilities**.

Five regression/structural checks pass:

- low attack gain + strong monitoring supports a clean cooperative/exit path in both move orders;
- a sufficiently valuable lethal first strike can cause immediate elimination;
- repeated profitable sabotage can destroy practical exit while both actors remain alive;
- destroyed exit does not lower the original participation threshold;
- the solver remains deterministic under the hostile tie-break convention.

## Important observations

1. Physical survival alone is not enough: some cells preserve both actors but contain aggression or destroyed exit.
2. Expected enforcement cannot repair a lethal first strike after it occurs.
3. Outside-option sabotage and participation are now separate objects.
4. Some parameter changes can produce non-monotonic behavior because a lethal attack also terminates future cooperative surplus. Treat such effects as model artifacts to investigate, not discoveries about real systems.

## Run

```bash
python3 e007_explicit_exit_game.py > results.json
```

## Current limitations

- sequential perfect information rather than simultaneous or hidden-action play;
- hand-set utilities and discrete resources;
- enforcement is an expected utility penalty, not a stochastic state transition;
- capture mechanics are intentionally minimal;
- no coalition or third-party actor;
- no learning;
- no continuous strategy spaces;
- current 'consent' variable is narrow and behavioral, not a philosophical model of consent;
- the outside-option threshold is fixed rather than generated endogenously;
- no theorem that the finite grid covers feasible real attacks.

## Next falsification tasks

1. Replace expected enforcement with explicit detection/enforcement state transitions.
2. Add hidden actions and imperfect information.
3. Add a simultaneous-move version and compare equilibrium sets.
4. Add role-reversal sweeps over both utility and capability asymmetry.
5. Let exit destinations share infrastructure and test common-cause failure.
6. Add false accusation and adjudicator capture.
7. Compare protected separation, non-interference, voluntary cooperation, domination, and elimination directly.
8. Vary tie-breaking or enumerate all equilibrium continuations under indifference.
9. Only after those tests, consider wrapping the environment around learned LLM/RL agents.

## Capital-engine role

E007 is the first experiment explicitly designed to become a **narrow multi-agent safety evaluation artifact** for external review. The funding claim, if any, should be:

> We are building a falsifiable evaluation that distinguishes cooperation, survival, coercion, exit destruction, and elimination under asymmetric power.

It should **not** be:

> RGBM has proven universal voluntary coexistence.
