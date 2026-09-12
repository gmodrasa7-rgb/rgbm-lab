# E006 structural audit and interpretation correction

## Verdict

E006 is a hybrid of a one-step incentive screen and a bounded repeated-damage
stress test. It is NOT a repeated-game equilibrium or voluntary-coexistence
certificate. The 27/36 result counts grid cells, not real-world probabilities.
The five original assertions are regression checks, not independent validation.

## Confirmed structural limitations

1. `rounds` changes accumulated damage but never deviation advantage. There is
   no repeated-payoff accounting, detection-triggered stopping, or policy update.
2. `common_coupling` directly reduces protection, detection, and reserves by
   construction. Decentralization=1 removes this common channel by construction.
   Defense independence is assumed through this functional form, not discovered.
3. Sabotage increases attacker gain but does not change actual exit resources or
   an outside-option state. Outside-option integrity has not been tested.
4. The same surplus supplies participation and attacker continuation value.
   Separate utilities, credible punishment and both parties' consent are absent.
5. There is no exit action, consent state, recovery, adaptive attack, coalition,
   or hidden stakeholder. Survival across selected rounds cannot establish exit.
6. Finite search failure means no witness on this grid, not continuous infeasibility.

## Reproduced factorial comparison (hostile gain 1)

| Coupling | Rounds | Lowest passing grid cost |
|---:|---:|---:|
| 0 | 1 | 0.02750 |
| 1 | 1 | 0.12375 |
| 0 | 3 | 0.13750 |
| 1 | 3 | 0.28250 |

The reported 10.27x change combines two interventions. Coupling alone at one
round is 4.5x; repetition alone without coupling is 5x. These are arbitrary-model
cost ratios, not estimated costs for actual systems. E005 and E006 also use
different coefficients and grids; these figures are comparisons WITHIN E006.

## Executable audit

Run `python3 audit_e006.py` next to `e006_correlated_capture.py`.
Six assertions confirm structural properties, including invariant incentives
across horizons and an independent closed-form worst-resource-margin check.
Their success confirms limitations; it must not be described as safety success.

## Next experiment acceptance criteria

Before adding further attack types, specify a small finite-horizon state game:
resource state, actual exit destination, detection/enforcement state and consent;
separate attacker/defender rewards; attack/wait/exit actions; terminal damage and
credible enforcement transitions. Compute a backward-induction best response
and separately quantify survival over physically feasible attacks. Test declining
cooperation and exit without assuming that either implies elimination.

Include costless-evasion, failed-enforcement, destroyed-exit, finite-horizon,
residual common-capture at maximum decentralization, and asymmetric-utility
counterexamples. Do not fit coefficients to preserve the previous passing count.

No claim is promoted and neither draft PR should be treated as proven safety.
