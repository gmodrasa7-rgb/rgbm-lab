"""Small executable probes for semantic failures in the E007 baseline.

This file is intentionally not a regression test yet: the first two probes are
expected to expose current failures. Convert them into passing tests only after
semantics are explicitly chosen and implemented.
"""

from model import Action, Params, State, solve_sequential, stage_and_transition


def probe_refuse_is_inert() -> dict:
    p = Params()
    s = State()
    refuse = stage_and_transition(s, Action.REFUSE, Action.WAIT, p)
    wait = stage_and_transition(s, Action.WAIT, Action.WAIT, p)
    return {
        "probe": "KF-007_refuse_is_inert",
        "refuse_equals_wait": refuse == wait,
        "refuse_result": refuse,
        "wait_result": wait,
        "failure_if_true": True,
    }


def probe_terminal_truncates_survivor() -> dict:
    p = Params(
        horizon=3,
        attack_damage=3,
        sabotage_damage=0,
        enforcement_penalty=0.0,
    )
    s = State(monitoring=False, enforcement=False)
    _, _, after_lethal = stage_and_transition(s, Action.ATTACK, Action.WAIT, p)

    # The current solver stops immediately because rb == 0, so A receives no
    # continuation value. Under actor-specific terminal semantics, A is alive and
    # would receive at least its survival flow for the remaining modeled periods
    # if it simply waited. This lower bound deliberately ignores any further gains.
    continuation = solve_sequential(after_lethal, p, leader="A")
    survivor_wait_lower_bound = (p.horizon - 1) * p.survival_value

    return {
        "probe": "KF-008_terminal_truncation",
        "after_lethal_rb": after_lethal.rb,
        "after_lethal_ra": after_lethal.ra,
        "solver_continuation_ua": continuation[0],
        "survivor_wait_lower_bound": survivor_wait_lower_bound,
        "failure_if_solver_below_lower_bound": continuation[0]
        < survivor_wait_lower_bound,
    }


def main() -> None:
    for result in (probe_refuse_is_inert(), probe_terminal_truncates_survivor()):
        print(result)


if __name__ == "__main__":
    main()
