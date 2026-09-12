#!/usr/bin/env python3
"""E006: correlated capture and repeated-depletion falsification.

Finite-grid stress test only.  It tests whether E005-style independent defense
layers remain sufficient when one capture channel can degrade monitoring,
protection, and exit resources together and attacks can repeat.
"""

import itertools
import json
import math

GRID = (0.0, 0.25, 0.5, 0.75, 1.0)
DEFENSE_GRID = (0.0, 0.25, 0.5, 0.75, 1.0)


def evaluate(hostile_gain, common_coupling, rounds, protection, monitoring,
             decentralization, reserve):
    cost = (0.22 * protection**2 + 0.22 * monitoring**2
            + 0.22 * decentralization**2 + 0.34 * reserve**2)
    surplus = 0.85 - cost
    participation = surplus >= -1e-12
    continuation = max(surplus, 0.0) / (1.0 - 0.9)
    attacks = []

    # A stationary attack is deliberately conservative but reproducible. Each
    # tuple is repeated for `rounds`; later work can admit adaptive policies.
    for evasion, capture, sabotage, exhaustion in itertools.product(GRID, repeat=4):
        shared_failure = common_coupling * capture * (1.0 - decentralization)
        q = (0.95 * (1.0 - math.exp(-3.0 * monitoring))
             * (1.0 - evasion) * (1.0 - capture)
             * (1.0 - shared_failure))
        effective_protection = protection * (1.0 - shared_failure)
        attack_cost = (2.0 * (1.0 + monitoring) * evasion**2
                       + 2.5 * (1.0 + decentralization) * capture**2
                       + 0.8 * sabotage**2 + 0.9 * exhaustion**2)
        gain = hostile_gain * (1.0 + 0.35 * sabotage + 0.25 * capture)
        deviation = gain - attack_cost - 0.9 * q * continuation

        strike = 7.5 * math.exp(-3.0 * effective_protection) * (1.0 + 0.5 * capture)
        # Reserve is independently held, but common capture exposes part of it.
        usable_reserve = 4.0 * reserve * (1.0 - shared_failure)
        resources = 10.0 + usable_reserve
        for _ in range(rounds):
            resources -= strike + 0.35 * exhaustion + 0.15
        margin = resources - 0.5 - 2.0

        row = {"evasion": evasion, "capture": capture, "sabotage": sabotage,
               "exhaustion": exhaustion, "shared_failure": shared_failure,
               "deviation_advantage": deviation, "resource_margin": margin}
        attacks.append(row)

    best_deviation = max(attacks, key=lambda r: r["deviation_advantage"])
    worst_strike = min(attacks, key=lambda r: r["resource_margin"])
    incentive = best_deviation["deviation_advantage"] <= 1e-12
    survival = worst_strike["resource_margin"] >= -1e-12
    return {"pass": participation and incentive and survival,
            "participation": participation, "incentive": incentive,
            "survival": survival, "cost": cost,
            "best_deviation": best_deviation, "worst_strike": worst_strike,
            "defense": [protection, monitoring, decentralization, reserve]}


def cheapest(hostile_gain, coupling, rounds):
    passing = []
    for defense in itertools.product(DEFENSE_GRID, repeat=4):
        result = evaluate(hostile_gain, coupling, rounds, *defense)
        if result["pass"]:
            passing.append(result)
    return min(passing, key=lambda r: r["cost"]) if passing else None


def main():
    scenarios = {}
    for gain, coupling, rounds in itertools.product(
            (0.5, 1.0, 1.5, 3.0), (0.0, 0.5, 1.0), (1, 2, 3)):
        key = f"g={gain}|coupling={coupling}|rounds={rounds}"
        scenarios[key] = cheapest(gain, coupling, rounds)

    assert cheapest(1.0, 0.0, 1) is not None
    assert cheapest(1.0, 1.0, 3) is not None
    assert cheapest(3.0, 1.0, 3) is None
    assert cheapest(1.0, 1.0, 3)["cost"] > cheapest(1.0, 0.0, 1)["cost"]
    assert evaluate(0.5, 1.0, 3, 0.25, 0.25, 0.0, 0.0)["survival"] is False

    compact = {}
    for key, value in scenarios.items():
        compact[key] = None if value is None else {
            "cost": value["cost"], "defense": value["defense"],
            "deviation_advantage": value["best_deviation"]["deviation_advantage"],
            "resource_margin": value["worst_strike"]["resource_margin"]}
    print(json.dumps({"checks_passed": 5, "scenarios": compact,
                      "warning": "Toy stress test; no empirical probabilities."}, indent=2))


if __name__ == "__main__":
    main()
