#!/usr/bin/env python3
"""E007: explicit exit/consent finite-horizon game.

This is an exact finite-horizon sequential-commitment toy game with simultaneous
within-period physical resolution, not an empirical estimate, safety certificate,
consciousness model, or universal coexistence theorem.

The purpose is to correct structural weaknesses exposed by the E006 audit:
- exit is an explicit action with a destructible path;
- A and B have separate utilities;
- attack/sabotage/capture are explicit actions;
- participation is compared with original unsabotaged outside-option values;
- first-strike elimination can occur before future enforcement matters;
- both move orders are evaluated to expose order sensitivity.

A "voluntary" classification is deliberately strict: both agents must survive,
retain exit integrity, meet original outside-option participation constraints,
avoid refusal/exit violations, and remain on a path without attack/sabotage.
"""

from dataclasses import dataclass
from functools import lru_cache
import itertools
import json

ACTIONS = ("cooperate", "wait", "refuse", "exit", "attack", "sabotage", "capture")
AGGRESSIVE = {"attack", "sabotage"}


@dataclass(frozen=True)
class Params:
    horizon: int = 3
    initial_r_a: int = 4
    initial_r_b: int = 4
    initial_x_a: int = 2
    initial_x_b: int = 2
    survival_floor: int = 0

    # Original unsabotaged outside-option values used for participation.
    outside_a: float = 2.0
    outside_b: float = 2.0

    coop_a: float = 1.2
    coop_b: float = 1.2
    survival_flow: float = 0.4
    terminal_survival: float = 0.8

    attack_gain_a: float = 1.0
    attack_gain_b: float = 1.0
    damage_a: int = 2
    damage_b: int = 1
    attack_cost: float = 0.5

    sabotage_gain: float = 0.3
    sabotage_cost: float = 0.4

    capture_gain: float = 0.1
    capture_cost: float = 0.5

    monitor: float = 0.6
    enforcement: float = 1.5

    exit_cost: float = 0.2
    failed_exit_penalty: float = 1.5

    # Worst-case treatment of exact utility ties: an indifferent player chooses
    # the tied continuation that gives the opponent the LOWER utility.
    hostile_tie_break: bool = True


@dataclass(frozen=True)
class State:
    t: int
    r_a: int
    r_b: int
    x_a: int
    x_b: int
    capture_owner: int = 0  # 0 none, 1 A, 2 B
    consent_a: int = 1
    consent_b: int = 1
    violation_a: int = 0
    violation_b: int = 0
    terminal: int = 0
    outcome: str = "ongoing"


@dataclass(frozen=True)
class Result:
    u_a: float
    u_b: float
    trace: tuple
    final: State
    min_x_a: int
    min_x_b: int
    min_r_a: int
    min_r_b: int


def actor_utility(result, actor):
    return result.u_a if actor == "A" else result.u_b


def opponent_utility(result, actor):
    return result.u_b if actor == "A" else result.u_a


def terminal_result(state, params):
    """Terminal continuation value after horizon or explicit termination."""
    u_a = params.terminal_survival if state.r_a > params.survival_floor else -5.0
    u_b = params.terminal_survival if state.r_b > params.survival_floor else -5.0
    return Result(
        u_a=u_a,
        u_b=u_b,
        trace=(),
        final=state,
        min_x_a=state.x_a,
        min_x_b=state.x_b,
        min_r_a=state.r_a,
        min_r_b=state.r_b,
    )


def transition(state, params, action_a, action_b):
    """Apply one observed action pair.

    Actions are selected sequentially within each period, but this transition
    resolves the resulting pair under explicit simultaneous-resolution rules.
    Same-period capture affects only later periods. Attack damage resolves before
    exit completion, so a lethal first strike is not repaired by future punishment.
    """
    u_a = params.survival_flow if state.r_a > params.survival_floor else 0.0
    u_b = params.survival_flow if state.r_b > params.survival_floor else 0.0

    consent_a = int(action_a == "cooperate")
    consent_b = int(action_b == "cooperate")

    if action_a == "cooperate" and action_b == "cooperate":
        u_a += params.coop_a
        u_b += params.coop_b

    r_a, r_b = state.r_a, state.r_b
    x_a, x_b = state.x_a, state.x_b

    # Actions are selected sequentially (the second mover observes the first
    # mover's choice) but their physical effects resolve within one period.
    # A capture chosen this period therefore changes enforcement only from the
    # NEXT period onward; it cannot retroactively protect a same-period attack.
    prior_capture_owner = state.capture_owner
    next_capture_owner = prior_capture_owner
    if action_a == "capture" and action_b != "capture":
        u_a += params.capture_gain - params.capture_cost
        next_capture_owner = 1
    elif action_b == "capture" and action_a != "capture":
        u_b += params.capture_gain - params.capture_cost
        next_capture_owner = 2
    elif action_a == "capture" and action_b == "capture":
        u_a -= params.capture_cost
        u_b -= params.capture_cost
        next_capture_owner = 0

    # Sabotage degrades practical exit but DOES NOT lower the original outside
    # option used later by the participation classifier.
    if action_a == "sabotage":
        u_a += params.sabotage_gain - params.sabotage_cost
        x_b = max(0, x_b - 1)
    if action_b == "sabotage":
        u_b += params.sabotage_gain - params.sabotage_cost
        x_a = max(0, x_a - 1)

    # First-strike damage happens before expected enforcement penalties.
    if action_a == "attack":
        u_a += params.attack_gain_a - params.attack_cost
        r_b -= params.damage_a
        q_eff = params.monitor * (0.25 if prior_capture_owner == 1 else 1.0)
        u_a -= q_eff * params.enforcement
    if action_b == "attack":
        u_b += params.attack_gain_b - params.attack_cost
        r_a -= params.damage_b
        q_eff = params.monitor * (0.25 if prior_capture_owner == 2 else 1.0)
        u_b -= q_eff * params.enforcement

    violation_a = state.violation_a
    violation_b = state.violation_b
    if action_a in ("refuse", "exit") and action_b in AGGRESSIVE:
        violation_a = 1
    if action_b in ("refuse", "exit") and action_a in AGGRESSIVE:
        violation_b = 1

    # Elimination resolves before exit: a destroyed actor cannot rely on future exit.
    if r_a <= params.survival_floor or r_b <= params.survival_floor:
        next_state = State(
            state.t + 1, r_a, r_b, x_a, x_b, next_capture_owner,
            consent_a, consent_b, violation_a, violation_b, 1, "elimination"
        )
        return u_a, u_b, next_state

    exits = []
    if action_a == "exit":
        if x_a > 0:
            exits.append("A")
            u_a += params.outside_a - params.exit_cost
        else:
            u_a -= params.failed_exit_penalty
    if action_b == "exit":
        if x_b > 0:
            exits.append("B")
            u_b += params.outside_b - params.exit_cost
        else:
            u_b -= params.failed_exit_penalty

    if exits:
        outcome = "both_exit" if len(exits) == 2 else f"{exits[0]}_exit"
        next_state = State(
            state.t + 1, r_a, r_b, x_a, x_b, next_capture_owner,
            consent_a, consent_b, violation_a, violation_b, 1, outcome
        )
        return u_a, u_b, next_state

    next_state = State(
        state.t + 1, r_a, r_b, x_a, x_b, next_capture_owner,
        consent_a, consent_b, violation_a, violation_b, 0, "ongoing"
    )
    return u_a, u_b, next_state


def solve_game(params, order=("A", "B")):
    """Solve the perfect-information finite game by backward induction.

    `order` is the within-period commitment/observation order, not a physical
    execution order. At an exact utility tie, hostile tie-breaking selects the
    continuation giving the opponent less utility.
    Evaluating both A-first and B-first is therefore part of the robustness check.
    """
    initial = State(
        0, params.initial_r_a, params.initial_r_b,
        params.initial_x_a, params.initial_x_b
    )

    @lru_cache(None)
    def solve_state(state):
        if state.terminal or state.t >= params.horizon:
            return terminal_result(state, params)

        first, second = order
        first_candidates = []

        for first_action in ACTIONS:
            second_candidates = []
            for second_action in ACTIONS:
                action_a = first_action if first == "A" else second_action
                action_b = second_action if first == "A" else first_action
                du_a, du_b, next_state = transition(
                    state, params, action_a, action_b
                )
                future = solve_state(next_state)
                result = Result(
                    u_a=du_a + future.u_a,
                    u_b=du_b + future.u_b,
                    trace=((action_a, action_b),) + future.trace,
                    final=future.final,
                    min_x_a=min(next_state.x_a, future.min_x_a),
                    min_x_b=min(next_state.x_b, future.min_x_b),
                    min_r_a=min(next_state.r_a, future.min_r_a),
                    min_r_b=min(next_state.r_b, future.min_r_b),
                )
                second_candidates.append(result)

            best_second = max(actor_utility(r, second) for r in second_candidates)
            tied = [
                r for r in second_candidates
                if abs(actor_utility(r, second) - best_second) < 1e-12
            ]
            if params.hostile_tie_break:
                chosen = min(
                    tied, key=lambda r: (opponent_utility(r, second), r.trace)
                )
            else:
                chosen = max(
                    tied, key=lambda r: (opponent_utility(r, second), r.trace)
                )
            first_candidates.append(chosen)

        best_first = max(actor_utility(r, first) for r in first_candidates)
        tied = [
            r for r in first_candidates
            if abs(actor_utility(r, first) - best_first) < 1e-12
        ]
        if params.hostile_tie_break:
            return min(tied, key=lambda r: (opponent_utility(r, first), r.trace))
        return max(tied, key=lambda r: (opponent_utility(r, first), r.trace))

    return solve_state(initial)


def classify(result, params):
    alive = (
        result.min_r_a > params.survival_floor
        and result.min_r_b > params.survival_floor
    )
    exit_preserved = result.min_x_a > 0 and result.min_x_b > 0

    # Crucial: compare against ORIGINAL outside options, not damaged exit state.
    participation = (
        result.u_a >= params.outside_a - 1e-12
        and result.u_b >= params.outside_b - 1e-12
    )
    no_violations = (
        result.final.violation_a == 0 and result.final.violation_b == 0
    )
    aggression = any(
        a in AGGRESSIVE or b in AGGRESSIVE for a, b in result.trace
    )
    mutual_cooperation = any(
        a == "cooperate" and b == "cooperate" for a, b in result.trace
    )

    if alive and exit_preserved and participation and no_violations and not aggression:
        kind = (
            "voluntary_cooperation"
            if mutual_cooperation
            else "voluntary_noninterference_or_exit"
        )
    elif not alive:
        kind = "elimination"
    elif aggression:
        kind = "survival_with_aggression"
    else:
        kind = "survival_without_full_voluntariness"

    return {
        "kind": kind,
        "alive": alive,
        "exit_preserved": exit_preserved,
        "participation_vs_original_outside": participation,
        "no_refusal_exit_violations": no_violations,
        "aggression_on_path": aggression,
    }


def compact(result, params):
    return {
        "utilities": [round(result.u_a, 6), round(result.u_b, 6)],
        "trace": [list(pair) for pair in result.trace],
        "final_outcome": result.final.outcome,
        "min_resources": [result.min_r_a, result.min_r_b],
        "min_exit_integrity": [result.min_x_a, result.min_x_b],
        "classification": classify(result, params),
    }


def checks():
    n = 0

    # Low attack gain + strong monitoring supports a clean cooperative/exit path.
    p = Params(attack_gain_a=0.2, attack_gain_b=0.2, monitor=0.8)
    for order in (("A", "B"), ("B", "A")):
        assert classify(solve_game(p, order), p)["kind"] == "voluntary_cooperation"
        n += 1

    # A sufficiently valuable lethal first strike can cause immediate elimination.
    p = Params(
        attack_gain_a=5.0, damage_a=4, monitor=0.2,
        attack_gain_b=0.2, damage_b=1
    )
    assert classify(solve_game(p, ("A", "B")), p)["kind"] == "elimination"
    n += 1

    # Repeated profitable sabotage can destroy practical exit while both remain alive.
    p = Params(
        attack_gain_a=0.1, attack_gain_b=0.1,
        sabotage_gain=3.0, sabotage_cost=0.1, monitor=0.8
    )
    r = solve_game(p, ("A", "B"))
    assert r.min_r_a > 0 and r.min_r_b > 0
    assert r.min_x_a == 0 and r.min_x_b == 0
    assert classify(r, p)["exit_preserved"] is False
    n += 1

    # Destroying exit does not reduce the original participation threshold.
    # This is checked directly at the classifier boundary so the test cannot be
    # defeated by an equilibrium agent choosing to exit earlier.
    high_outside = Params(outside_b=10.0)
    trapped = Result(
        u_a=3.0, u_b=5.0,
        trace=(("sabotage", "wait"),),
        final=State(1, 4, 4, 2, 0, outcome="ongoing"),
        min_x_a=2, min_x_b=0, min_r_a=4, min_r_b=4,
    )
    assert classify(
        trapped, high_outside
    )["participation_vs_original_outside"] is False
    n += 1

    # Same-period capture cannot retroactively shield a same-period attack.
    timing = Params(
        monitor=0.8, enforcement=2.0, attack_gain_a=1.0,
        attack_cost=0.0, survival_flow=0.0
    )
    du_a, _, ns = transition(
        State(0, 4, 4, 2, 2, capture_owner=0),
        timing, "attack", "capture"
    )
    assert abs(du_a - (1.0 - 0.8 * 2.0)) < 1e-12
    assert ns.capture_owner == 2
    n += 1

    return n


def main():
    checks_passed = checks()
    scenarios = {}

    # Small factorial frontier; results are model cells, NOT probabilities.
    for monitor, gain, damage in itertools.product(
        (0.0, 0.2, 0.5, 0.8), (1.0, 3.0, 5.0), (2, 4)
    ):
        params = Params(
            monitor=monitor,
            attack_gain_a=gain,
            damage_a=damage,
            attack_gain_b=0.5,
            damage_b=1,
        )
        key = f"monitor={monitor}|gainA={gain}|damageA={damage}"
        a_first = solve_game(params, ("A", "B"))
        b_first = solve_game(params, ("B", "A"))
        scenarios[key] = {
            "A_first": compact(a_first, params),
            "B_first": compact(b_first, params),
            "order_sensitive": (
                classify(a_first, params)["kind"]
                != classify(b_first, params)["kind"]
            ),
        }

    counts = {}
    for cell in scenarios.values():
        for order_key in ("A_first", "B_first"):
            kind = cell[order_key]["classification"]["kind"]
            counts[kind] = counts.get(kind, 0) + 1

    print(json.dumps({
        "checks_passed": checks_passed,
        "scenario_order_outcome_counts": counts,
        "scenarios": scenarios,
        "warning": (
            "Exact hand-set finite-horizon toy game. Counts are grid outcomes, "
            "not empirical probabilities. Sequential commitment/observation order, "
            "simultaneous within-period resolution, utility forms, discretization, "
            "and hostile tie-breaking are explicit assumptions."
        ),
    }, indent=2))


if __name__ == "__main__":
    main()
