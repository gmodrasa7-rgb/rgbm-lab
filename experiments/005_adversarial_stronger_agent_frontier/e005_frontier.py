#!/usr/bin/env python3
"""E005: adversarial stronger-agent coexistence frontier.

Exact finite-grid toy model. This is NOT an empirical probability estimate, a
real-world safety guarantee, a consciousness model, or a universal survival
theorem. The purpose is to expose reversals and impossibility regions when a
stronger actor can invest in monitoring evasion, enforcement capture, and
outside-option sabotage while first-strike survivability is checked separately.
"""

import itertools
import json
import math
import sys

ATTACK_GRID = (0.0, 0.25, 0.5, 0.75, 1.0)
DEFENSE_GRID = (0.0, 0.2, 0.4, 0.6, 0.8, 1.0)


def evaluate(
    hostile_gain=1.0,
    protection=0.4,
    monitoring=0.4,
    decentralization=0.4,
    delta=0.9,
    base_surplus=0.8,
    q0=0.95,
    independent_resources=10.0,
    survival_floor=2.0,
    unprotected_first_strike=8.0,
    burn_per_period=0.2,
    enforcement_delay=1,
    exit_cost=0.5,
):
    """Evaluate one defense configuration against the attacker's best response.

    Defense variables are deliberately separate:
      protection       -> lowers first-strike damage,
      monitoring       -> raises baseline detectability,
      decentralization -> raises the attacker's capture cost.

    Attacker choices are evasion, capture, and outside-option sabotage. Sabotage
    may increase the attacker's deviation gain, but it never lowers the baseline
    used for participation; consent is compared against the original option.
    """

    defense_cost = (
        0.25 * protection ** 2
        + 0.25 * monitoring ** 2
        + 0.20 * decentralization ** 2
    )
    net_surplus = base_surplus - defense_cost
    participation_pass = net_surplus >= -1e-12

    # Incremental continuation value above protected independent separation.
    continuation = max(net_surplus, 0.0) / (1.0 - delta)
    q_base = q0 * (1.0 - math.exp(-3.0 * monitoring))

    attacks = []
    for evasion, capture, sabotage in itertools.product(ATTACK_GRID, repeat=3):
        q_eff = q_base * (1.0 - evasion) * (1.0 - capture)

        # hostile_gain can include selfish capture value or direct hostility.
        gross_gain = hostile_gain * (1.0 + 0.4 * sabotage + 0.3 * capture)
        attack_cost = (
            2.0 * (1.0 + monitoring) * evasion ** 2
            + 2.5 * (1.0 + decentralization) * capture ** 2
            + 0.8 * sabotage ** 2
        )
        expected_future_loss = delta * q_eff * continuation
        deviation_advantage = gross_gain - attack_cost - expected_future_loss

        # First-strike damage is checked independently of whether deviation is
        # incentive-compatible. Capture can amplify effective first-strike harm.
        first_strike_damage = (
            unprotected_first_strike
            * math.exp(-3.0 * protection)
            * (1.0 + 0.5 * capture)
        )
        resource_margin = (
            independent_resources
            - first_strike_damage
            - (enforcement_delay + 1) * burn_per_period
            - exit_cost
            - survival_floor
        )

        attacks.append({
            "evasion": evasion,
            "capture": capture,
            "sabotage": sabotage,
            "q_eff": q_eff,
            "gross_gain": gross_gain,
            "attack_cost": attack_cost,
            "expected_future_loss": expected_future_loss,
            "deviation_advantage": deviation_advantage,
            "first_strike_damage": first_strike_damage,
            "resource_margin": resource_margin,
        })

    best = max(attacks, key=lambda x: x["deviation_advantage"])
    worst_first_strike_margin = min(x["resource_margin"] for x in attacks)

    incentive_pass = best["deviation_advantage"] <= 1e-12
    first_strike_pass = worst_first_strike_margin >= -1e-12

    return {
        "hostile_gain": hostile_gain,
        "defense": {
            "protection": protection,
            "monitoring": monitoring,
            "decentralization": decentralization,
            "cost": defense_cost,
        },
        "net_surplus_above_original_outside_option": net_surplus,
        "participation_pass": participation_pass,
        "max_deviation_advantage": best["deviation_advantage"],
        "attacker_best_response": best,
        "incentive_pass": incentive_pass,
        "worst_first_strike_margin": worst_first_strike_margin,
        "first_strike_pass": first_strike_pass,
        "conditional_pass": (
            participation_pass and incentive_pass and first_strike_pass
        ),
    }


def cheapest_passing_defense(hostile_gain):
    passing = []
    for protection, monitoring, decentralization in itertools.product(
        DEFENSE_GRID, repeat=3
    ):
        result = evaluate(
            hostile_gain=hostile_gain,
            protection=protection,
            monitoring=monitoring,
            decentralization=decentralization,
        )
        if result["conditional_pass"]:
            passing.append(result)
    if not passing:
        return None
    return min(passing, key=lambda x: x["defense"]["cost"])


def checks():
    n = 0

    # Zero monitoring cannot deter a positive-gain attacker in this model.
    assert not evaluate(hostile_gain=1.0, monitoring=0.0)["incentive_pass"]
    n += 1

    # No protection leaves a one-shot lethal region even if monitoring is high.
    assert not evaluate(
        hostile_gain=0.5, protection=0.0, monitoring=1.0, decentralization=1.0
    )["first_strike_pass"]
    n += 1

    # A moderate configuration has a passing region for bounded hostile gain.
    assert evaluate(
        hostile_gain=1.0, protection=0.2, monitoring=0.2, decentralization=0.0
    )["conditional_pass"]
    n += 1

    # Stronger hostile gain eventually destroys the feasible region on this grid.
    assert cheapest_passing_defense(2.0) is not None
    n += 1
    assert cheapest_passing_defense(3.0) is None
    n += 1

    # More protection cannot increase first-strike damage, holding capture fixed.
    low = evaluate(hostile_gain=1.0, protection=0.2)
    high = evaluate(hostile_gain=1.0, protection=0.8)
    assert high["worst_first_strike_margin"] >= low["worst_first_strike_margin"]
    n += 1

    # Participation compares with the original baseline, not a sabotaged option.
    # Excessive defense cost can therefore fail participation even if sabotage is high.
    assert evaluate(
        hostile_gain=0.1,
        protection=1.0,
        monitoring=1.0,
        decentralization=1.0,
        base_surplus=0.1,
    )["participation_pass"] is False
    n += 1

    return n


def main():
    hostile_gains = (0.5, 1.0, 1.5, 2.0, 3.0, 4.0)
    frontier = {
        str(g): cheapest_passing_defense(g)
        for g in hostile_gains
    }
    payload = {
        "checks_passed": checks(),
        "frontier": frontier,
        "warning": (
            "Finite hand-set toy model. Pass/fail regions are conditional on the "
            "specified action space, payoff forms, bounded first-strike model, and "
            "credible independent-resource assumptions. They are not empirical "
            "probabilities or real-world guarantees."
        ),
    }
    if "--full" in sys.argv:
        payload["all_defense_points"] = [
            evaluate(g, p, m, d)
            for g, p, m, d in itertools.product(
                hostile_gains, DEFENSE_GRID, DEFENSE_GRID, DEFENSE_GRID
            )
        ]
    print(json.dumps(payload, indent=2))


if __name__ == "__main__":
    main()
