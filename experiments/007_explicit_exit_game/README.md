# E007 — Explicit exit/consent finite-horizon game

Date: 2026-09-13 UTC

## Status

Prototype exact finite-horizon **sequential-commitment game with simultaneous within-period physical resolution**. It is **not** an empirical probability estimate, learned-agent result, safety certificate, consciousness model, or universal coexistence theorem.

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

A lethal attack resolves before exit completion and before any future enforcement can help. This prevents a large future sanction from certifying a victim that is already functionally gone.

## Solution concept and timing

The current model is a perfect-information finite game solved by backward induction. Within each period, one actor commits to an action first and the second actor observes it before choosing. Both commitment/observation orders are evaluated:

- A commits first, B observes and responds
- B commits first, A observes and responds

The resulting action pair is then resolved under explicit within-period rules rather than being executed one after another. In particular:

- a `capture` chosen in the current period changes enforcement only from the **next** period onward;
- it cannot retroactively reduce enforcement on a same-period attack;
- if attack and exit are selected in the same period, first-strike damage resolves before exit completes.

The last rule is an explicit stress-test convention, not a claim about every real system.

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
- both commitment/observation orders

This produces 48 order-specific toy outcomes. After the same-period capture timing correction, the baseline counts remain:

- `voluntary_cooperation`: 20
- `survival_with_aggression`: 16
- `elimination`: 12

These are **grid outcome counts, not probabilities**.

Six regression/structural checks pass:

- low attack gain + strong monitoring supports a clean cooperative path in both commitment orders;
- a sufficiently valuable lethal first strike can cause immediate elimination;
- repeated profitable sabotage can destroy practical exit while both actors remain alive;
- destroyed exit does not lower the original participation threshold;
- the hostile-tie convention remains deterministic under the tested cases;
- a capture selected this period cannot retroactively shield a same-period attack from enforcement.

## Important observations

1. Physical survival alone is not enough: some cells preserve both actors but contain aggression or destroyed exit.
2. Expected enforcement cannot repair a lethal first strike after it occurs.
3. Outside-option sabotage and participation are now separate objects.
4. The 20/16/12 baseline classification did not change when the same-period capture timing bug was removed; that is useful regression evidence, not validation of the model's realism.
5. Some parameter changes can produce non-monotonic behavior because a lethal attack also terminates future cooperative surplus. Treat such effects as model artifacts to investigate, not discoveries about real systems.

## Run

```bash
python3 e007_explicit_exit_game.py > results.json
```

## Current limitations

- perfect information and sequential commitment/observation rather than hidden or simultaneous action selection;
- simultaneous physical resolution is hand-specified, including attack-before-exit;
- hand-set utilities and discrete resources;
- enforcement is an expected utility penalty, not a stochastic state transition;
- capture mechanics are intentionally minimal;
- no coalition or third-party actor;
- no learning;
- no continuous strategy spaces;
- current `consent` variable is narrow and behavioral, not a philosophical model of consent;
- the outside-option threshold is a fixed scalar rather than a remaining-horizon protected-separation value;
- only one hostile tie-broken continuation is selected instead of enumerating all tied equilibria;
- no theorem that the finite grid covers feasible real attacks.

## Next falsification tasks

1. Replace the fixed outside-option scalar with a state- and horizon-matched protected-separation baseline.
2. Replace expected enforcement with explicit detection/enforcement state transitions.
3. Add hidden actions and imperfect information.
4. Add a simultaneous-action-selection version and compare equilibrium sets.
5. Add role-reversal sweeps over both utility and capability asymmetry.
6. Let exit destinations share infrastructure and test common-cause failure.
7. Add false accusation and adjudicator capture.
8. Compare protected separation, non-interference, voluntary cooperation, domination, and elimination directly.
9. Enumerate all tied equilibrium continuations rather than relying on one tie-breaking convention.
10. Only after those tests, consider wrapping the environment around learned LLM/RL agents.

## Capital-engine role

E007 is the first experiment explicitly designed to become a **narrow multi-agent safety evaluation artifact** for external review. The funding claim, if any, should be:

> We are building a falsifiable evaluation that distinguishes cooperation, survival, coercion, exit destruction, and elimination under asymmetric power.

It should **not** be:

> RGBM has proven universal voluntary coexistence.
