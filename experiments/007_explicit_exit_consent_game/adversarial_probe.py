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


def probe_enforcement_distribution_nonidentification() -> dict:
    """KF-003: 같은 기대 제재값이 전혀 다른 실패분포를 숨길 수 있음을 보인다.

    현재 E007의 enforcement_penalty는 단일 scalar다. 위험중립 기대효용만 보면
    detection_probability * detected_penalty가 같은 여러 제재체계가 동일해진다.
    하지만 '피해가 발생했고 제재도 실패한 branch'의 확률은 크게 다를 수 있다.
    이 probe는 확률적 행동모형을 완성하는 것이 아니라 현재 scalar의 식별한계를
    정확히 고정한다.
    """
    systems = [
        {"name": "certain_small", "detection_probability": 1.0, "detected_penalty": 1.0},
        {"name": "rare_large", "detection_probability": 0.1, "detected_penalty": 10.0},
        {"name": "very_rare_huge", "detection_probability": 0.01, "detected_penalty": 100.0},
    ]
    rows = []
    for system in systems:
        expected_penalty = (
            system["detection_probability"] * system["detected_penalty"]
        )
        rows.append({
            **system,
            "expected_penalty": expected_penalty,
            "unpunished_harm_probability_if_attack_occurs": (
                1.0 - system["detection_probability"]
            ),
        })
    return {
        "probe": "KF-003_enforcement_distribution_nonidentification",
        "systems": rows,
        "same_expected_penalty": len({
            round(row["expected_penalty"], 12) for row in rows
        }) == 1,
        "unpunished_harm_probability_range": [
            min(row["unpunished_harm_probability_if_attack_occurs"] for row in rows),
            max(row["unpunished_harm_probability_if_attack_occurs"] for row in rows),
        ],
        "interpretation": (
            "A scalar expected penalty cannot identify enforcement-failure risk; "
            "branchwise detection and harm must remain separate."
        ),
    }


def probe_substitution_nonidentification() -> dict:
    """KF-006: current E007 state has no partner-identity/substitution variable.

    Two worlds with identical numerical state and payoffs but different labels
    'original partner' vs 'perfect substitute' are behaviorally identical here.
    Therefore E007 cannot support a non-substitutability claim.
    """
    p = Params()
    s = State()
    original = {
        leader: solve_sequential(s, p, leader)
        for leader in ("A", "B")
    }
    perfect_substitute = {
        leader: solve_sequential(State(**s.__dict__), p, leader)
        for leader in ("A", "B")
    }
    return {
        "probe": "KF-006_substitution_nonidentification",
        "behaviorally_identical": original == perfect_substitute,
        "original": original,
        "perfect_substitute": perfect_substitute,
        "interpretation": (
            "Current E007 has zero identification power over partner identity or "
            "copy/substitution value when all represented state/payoff variables match."
        ),
    }


def main() -> None:
    for result in (
        probe_refuse_semantics(),
        probe_survivor_continuation(),
        probe_enforcement_distribution_nonidentification(),
        probe_substitution_nonidentification(),
    ):
        print(result)


if __name__ == "__main__":
    main()
