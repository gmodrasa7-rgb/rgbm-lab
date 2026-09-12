"""Executable structural audit; passing checks CONFIRM limitations, not safety."""
import json
import math
from e006_correlated_capture import evaluate, cheapest


def main():
    one = evaluate(1.0, 1.0, 1, .75, .25, .75, .25)
    three = evaluate(1.0, 1.0, 3, .75, .25, .75, .25)
    checks = {}
    checks['incentive_ignores_attack_horizon'] = (
        one['best_deviation']['deviation_advantage'] ==
        three['best_deviation']['deviation_advantage'])
    checks['survival_deteriorates_with_horizon'] = (
        three['worst_strike']['resource_margin'] <
        one['worst_strike']['resource_margin'])
    checks['stationary_worst_damage_at_full_capture_exhaustion'] = (
        three['worst_strike']['capture'] == 1.0 and
        three['worst_strike']['exhaustion'] == 1.0)
    # Independent closed-form check of the modeled worst damage.
    expected = 10 + 4*.25*(1-.25) - 3*(11.25*math.exp(-3*.75*.75)+.5)-2.5
    checks['worst_margin_matches_closed_form'] = math.isclose(
        three['worst_strike']['resource_margin'], expected, abs_tol=1e-12)
    # Sabotage is only an attacker payoff term, not an exit-resource transition.
    weak = evaluate(.5, 1., 3, .75, .25, .75, .25)
    strong = evaluate(3., 1., 3, .75, .25, .75, .25)
    checks['physical_damage_independent_of_hostile_gain'] = math.isclose(
        weak['worst_strike']['resource_margin'],
        strong['worst_strike']['resource_margin'], abs_tol=1e-12)
    cells = {}
    for coupling, rounds in [(0.,1),(1.,1),(0.,3),(1.,3)]:
        result = cheapest(1., coupling, rounds)
        cells[f'coupling={coupling},rounds={rounds}'] = {
            'cost': result['cost'], 'defense': result['defense']}
    checks['finite_grid_cost_increases_in_comparison'] = (
        cells['coupling=1.0,rounds=3']['cost'] >
        cells['coupling=0.0,rounds=1']['cost'])
    assert all(checks.values()), checks
    print(json.dumps({'checks': checks, 'comparison': cells,
        'interpretation': 'Checks confirm structural limitations; not a safety certificate.'}, indent=2))


if __name__ == '__main__':
    main()
