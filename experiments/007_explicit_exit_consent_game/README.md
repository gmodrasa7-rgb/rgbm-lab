# E007 — Explicit Exit / Consent Finite-Horizon Game

E007 turns the "voluntary coexistence" claim into an executable finite-horizon game with explicit exit, refusal/re-consent, outside-option sabotage, protection, monitoring/enforcement, capture state, separate utilities, lethal attack, and role reversal.

This is an **executable baseline**, not a claim that real humans or AI systems behave this way.

## What is solved exactly

`model.py` solves a deterministic finite perfect-information sequential game by backward induction.

At each period:

1. the designated leader chooses an action;
2. the follower observes it and chooses a best response;
3. consent/refusal, exit, protection, attack and state transitions resolve under explicit timing rules;
4. continuation values are solved recursively until the finite horizon.

Run both `leader="A"` and `leader="B"` to expose move-order / rank sensitivity.

This is **not** presented as a simultaneous-move Nash equilibrium. The current artifact is deliberately smaller so timing assumptions remain visible and attackable.

## State

The minimum state includes:

- `ra`, `rb`: independent survival margins;
- `oa`, `ob`: current outside-option integrity;
- `xa`, `xb`: practical exit-destination integrity;
- `consent_a`, `consent_b`: current participation state;
- `monitoring`, `enforcement`, `capture`;
- `exited_a`, `exited_b`.

Original unsabotaged outside options are stored separately in `Params`, so sabotage cannot silently redefine the protected-separation baseline.

## Actions

Each active agent has:

- `cooperate`
- `wait`
- `refuse`
- `exit`
- `attack`
- `protect`

`REFUSE` immediately withdraws that actor's consent without forcing exit. `COOPERATE` explicitly renews consent. Cooperative gains require both actors to be alive, in-system and currently consenting.

Exit is a real action. It can succeed, fail because the destination is destroyed, or become less valuable because the current outside option was sabotaged.

## Timing convention

Exit resolves before attack in the same period. A successfully exited agent is no longer attackable in-system that period.

That convention is intentionally explicit. It is a modeling assumption to attack later, not a hidden definition of "safe exit." In particular, the current solver is not a surprise first-strike model; this is tracked as KF-002.

## Participation / classification rule

The classifier compares both agents' solved finite-horizon values against a **horizon-matched protected-separation baseline** built from the original unsabotaged outside option.

For horizon `T`, the current baseline is:

`T × original_outside_option - one_time_exit_cost`

An agent that has already exited receives its current outside-option flow for the remaining modeled periods. A dead in-system actor becomes inactive, but the surviving or already-exited actor's remaining horizon is not deleted.

The classifier labels:

- `voluntary_cooperation_candidate`
- `voluntary_noninterference_candidate`
- `protected_separation`
- `nonvoluntary_or_adversarial`
- `below_original_outside_option`

The word `candidate` is deliberate. A numerical result is not evidence of real-world voluntary coexistence, and the current end-to-end baseline is not yet a state-by-state participation proof.

## Reproduce

```bash
python experiments/007_explicit_exit_consent_game/model.py
python experiments/007_explicit_exit_consent_game/test_e007_model.py
python experiments/007_explicit_exit_consent_game/adversarial_probe.py
```

The default model script prints a compact stress suite for both move orders.

## Current stress suite

- baseline;
- zero monitoring / failed enforcement;
- captured enforcement;
- destroyed exit destination for A;
- high attack reward with no enforcement;
- weak enforcement;
- lethal attack available.

If changing incentives, exit integrity or timing assumptions cannot make the "voluntary" region shrink or disappear, the model is not doing useful falsification work.

## Tests

`test_e007_model.py` currently checks **13 conditions**:

- non-destructive baseline cooperation;
- outside-option and exit-destination sabotage are state transitions;
- protection can block a unit attack/sabotage;
- exit uses the **current** outside option, not the original one;
- protected separation and in-system values use the same horizon;
- destroyed exit destinations can make exit fail;
- refusal withdraws consent and blocks same-period cooperative gains;
- refusal persists until explicit re-consent;
- unilateral cooperation against refusal is not classified as mutual cooperation;
- a survivor continues to receive future value after the other actor is dead;
- lethal attack does not delete the attacker's remaining horizon;
- announced hostile attack with intact exit can collapse to protected separation under the current exit-priority timing;
- hostile attack can appear when target exit is destroyed and protection cannot block it;
- both move orders are solved.

The list above includes 14 bullets because the last item is an additional role-reversal coverage check in the same test file; the executable test count is authoritative if this README ever drifts again.

## Self-corrections recorded in this PR

The PR deliberately preserves failed intermediate assumptions rather than erasing them:

- **KF-001 fixed:** multi-period policy values are no longer compared with a one-shot separation value.
- **KF-007 fixed:** `REFUSE` is no longer behaviorally inert; withdrawal and explicit re-consent have causal semantics.
- **KF-008 fixed:** one actor's death no longer truncates the other actor's remaining horizon.

See `KNOWN_FAILURES.md` for the remaining open attack surface.

## Important limits

This version still does **not** establish:

- surprise first-strike safety;
- simultaneous-move equilibrium or equilibrium-set robustness;
- stochastic monitoring/detection/enforcement;
- state-by-state participation constraints;
- private information or deception;
- repeated-game learning;
- endogenous mechanism-capture investment;
- copy/substitution baselines;
- empirical probabilities for real AI systems or humans.

Those are promotion gates, not details to hide.

## Next kill tests

Priority order:

1. surprise-attack / execute-before-response timing versus current exit-priority timing;
2. stochastic monitoring, detection and delayed enforcement;
3. tie-set / equilibrium-selection sensitivity;
4. state-conditional participation constraints;
5. pre-agreement outside-option sabotage and false-accusation enforcement abuse;
6. copy/substitution baseline;
7. simultaneous-move equilibrium set and equilibrium-selection sensitivity under role reversal.

## Acceptance direction

E007 advances only if a skeptical reviewer can change visible parameters and assumptions and make the cooperation region shrink, disappear, or turn into separation/adversarial outcomes without editing hidden logic. A green CI run is evidence of implementation consistency with the current tests, not evidence that RGBM or voluntary coexistence is true.
