"""Small executable semantic probes for the E007 baseline.

These probes preserve the two failures that motivated KF-007 and KF-008 while
checking that the current implementation no longer exhibits them. They are kept
separate from the regression suite because their output is intended to be read as
an audit trace rather than only as pass/fail assertions.
"""

from model import Action, Params, State, solve_sequential, stage_and_transition


def probe_refuse_semantics() -> dict:
    """KF-007 is fixed when REFUSE differs causally from WAIT."""
    p = Params()
    s = State()
    refuse = stage_and_transition(s, Action.REFUSE, Action.WAIT, p)
    wait = stage_and_transition(s, Action.WAIT, Action.WAIT, p)
    return {
        "probe": "KF-007_refuse_semantics",
        "refuse_equals_wait": refuse == wait,
        "refuse_withdraws_consent": refuse[2].consent_a is False,
        "wait_preserves_consent": wait[2].consent_a is True,
        "failure_if_refuse_equals_wait": refuse == wait,
    }


def probe_survivor_continuation() -> dict:
    """KF-008 is fixed when the surviving actor retains future value."""
    p = Params(
        horizon=3,
        attack_damage=3,
        sabotage_damage=0,
        enforcement_penalty=0.0,
    )
    s = State(monitoring=False, enforcement=False)
    _, _, after_lethal = stage_and_transition(s, Action.ATTACK, Action.WAIT, p)

    continuation = solve_sequential(after_lethal, p, leader="A")
    survivor_wait_lower_bound = (p.horizon - 1) * p.survival_value

    return {
        "probe": "KF-008_survivor_continuation",
        "after_lethal_rb": after_lethal.rb,
        "after_lethal_ra": after_lethal.ra,
        "solver_continuation_ua": continuation[0],
        "survivor_wait_lower_bound": survivor_wait_lower_bound,
        "failure_if_solver_below_lower_bound": continuation[0]
        < survivor_wait_lower_bound,
    }


def main() -> None:
    for result in (probe_refuse_semantics(), probe_survivor_continuation()):
        print(result)


if __name__ == "__main__":
    main()
