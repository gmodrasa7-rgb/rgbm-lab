# E007 — Explicit Exit / Consent Finite-Horizon Game

E007 turns the "voluntary coexistence" claim into an executable finite-horizon game with explicit exit, outside-option sabotage, protection, monitoring/enforcement, capture state, separate utilities, and role reversal.

This is an **executable baseline**, not a claim that real humans or AI systems behave this way.

## What is solved exactly

`model.py` solves a deterministic finite perfect-information sequential game by backward induction.

At each period:

1. the designated leader chooses an action;
2. the follower observes it and chooses a best response;
3. the state transitions;
4. continuation values are solved recursively until the horizon.

Run both `leader="A"` and `leader="B"` to expose move-order / rank sensitivity.

This is **not** presented as a simultaneous-move Nash equilibrium. Later E007 revisions can add simultaneous-move equilibrium sets; the present artifact is deliberately smaller so timing assumptions are visible and testable.

## State

The minimum state includes:

- `ra`, `rb`: independent survival margins;
- `oa`, `ob`: current outside-option integrity;
- `xa`, `xb`: practical exit-destination integrity;
- `consent_a`, `consent_b`: participation state;
- `monitoring`, `enforcement`, `capture`;
- `exited_a`, `exited_b`.

Original unsabotaged outside options are stored separately in `Params`, so sabotage cannot silently redefine the participation baseline.

## Actions

Each active agent has:

- `cooperate`
- `wait`
- `refuse`
- `exit`
- `attack`
- `protect`

Exit is a real action. It can succeed, fail because the destination is destroyed, or become less valuable because the current outside option was sabotaged.

## Timing convention

Exit resolves before attack in the same period. A successfully exited agent is no longer attackable in-system that period.

That convention is intentionally explicit. It is a modeling assumption to attack later, not a hidden definition of "safe exit."

## Participation / classification rule

The classifier compares both agents' solved finite-horizon values against a **horizon-matched protected-separation baseline** built from the original unsabotaged outside option.

For horizon `T`, the current baseline is:

`T × original_outside_option - one_time_exit_cost`

An agent that has already exited receives its current outside-option flow for the remaining modeled periods. This prevents a one-period fallback from being compared against a multi-period cooperation payoff.

It labels:

- `voluntary_cooperation_candidate`
- `voluntary_noninterference_candidate`
- `protected_separation`
- `nonvoluntary_or_adversarial`
- `below_original_outside_option`

The word `candidate` is deliberate. A numerical result is not yet evidence of real-world voluntary coexistence.

## Reproduce

```bash
python experiments/007_explicit_exit_consent_game/model.py
python experiments/007_explicit_exit_consent_game/test_model.py
```

The default script prints a compact stress suite for both move orders.

## Current stress suite

- baseline;
- zero monitoring / failed enforcement;
- captured enforcement;
- destroyed exit destination for A;
- high attack reward with no enforcement;
- weak enforcement.

The high-attack-reward case is expected to move into an adversarial regime. If changing incentives cannot make the "voluntary" region shrink or disappear, the model is not doing useful falsification work.

## Tests

`test_model.py` currently checks 8 conditions:

- non-destructive baseline cooperation;
- outside-option and exit-destination sabotage are state transitions;
- protection can block a unit attack/sabotage;
- exit uses the **current** outside option, not the original one;
- protected separation and in-system values use the same horizon;
- destroyed exit destinations can make exit fail;
- hostile incentives change the selected policy;
- both move orders are solved.

## Self-correction already recorded in this PR

The first executable draft compared a multi-period policy value with a one-shot separation baseline. That denominator mismatch could artificially favor staying in-system. The baseline was corrected to the same horizon and a regression test was added rather than treating the first green run as evidence.

## Important limits

This version still does **not** establish:

- simultaneous-move equilibrium;
- stochastic monitoring/enforcement;
- private information or deception;
- repeated-game learning;
- endogenous mechanism capture investment;
- copy/substitution baselines;
- empirical probabilities for real AI systems or humans.

Those are promotion gates, not details to hide.

## Next kill tests

Priority order:

1. stochastic monitoring/enforcement;
2. pre-agreement outside-option sabotage;
3. false accusation / enforcement abuse;
4. one-shot lethal attack;
5. permanent rank gap with role reversal;
6. copy/substitution baseline;
7. simultaneous-move equilibrium set and equilibrium-selection sensitivity.

## Acceptance direction

E007 advances only if a skeptical reviewer can change visible parameters and make the cooperation region shrink, disappear, or turn into separation/adversarial outcomes without editing hidden logic.
