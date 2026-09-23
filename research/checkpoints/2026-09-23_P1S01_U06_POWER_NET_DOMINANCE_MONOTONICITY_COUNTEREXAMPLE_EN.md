# P1S01-U06 Power → Net-Dominance Monotonicity Counterexample — English Original 2

Date: 2026-09-23
Evidence class: logical/synthetic counterexample; not empirical validation.

## Completed atomic unit
One counterexample testing the unconditional claim that increasing power `P` necessarily increases `D(P)-R(P)`.

## Observation
U05 reduces the choice boundary to `Δ(P)=D(P)-R(P)-(F+I)`. The fact that greater power may increase dominance capacity `D` does not imply that net dominance incentive `D-R` increases.

## Hypothesis
For `P1>P0`, `D(P1)-R(P1) >= D(P0)-R(P0)`.

## Hidden assumption
The increase in D caused by power is implicitly assumed to be at least as large as the increase in R. Neither U05 nor the current canonical independently establishes this condition.

## Competing hypothesis
Power may increase both dominance capacity and components of R such as exposure, accountability, coalition response, or interdependence loss. Therefore `D-R` may increase, decrease, or remain unchanged.

## Strongest counterexample
Use only two states:
- `P0`: D=4, R=1 → D-R=3
- `P1>P0`: D=6, R=5 → D-R=1

D increases from 4 to 6 with power, but R increases from 1 to 5, so net dominance incentive falls from 3 to 1. Thus `P increase ⇒ nondecreasing D-R` does not follow logically from increasing D alone.

## Weakness of the counterexample
The values are synthetic. They do not establish that R actually grows faster than D in the real world. The result establishes only that unconditional monotonicity is not logically necessary.

## Testable prediction
Within this toy model, guaranteeing monotonic increase requires an added constraint such as `D(P1)-D(P0) >= R(P1)-R(P0)` for arbitrary `P1>P0`. Without such a constraint, a counterexample can be constructed.

## Minimum-cost experiment
Vary only the `(D,R)` pairs across two states and calculate the sign of `Δ(D-R)`. Hold D increasing while making the increase in R larger than the increase in D. If `D-R` falls, unconditional monotonicity fails.

## Disposition
- unconditional `P increase ⇒ nondecreasing D(P)-R(P)`: **KILL**
- D can increase with power: **KEEP (model-possible only)**
- R may need to depend on power: **KEEP (mechanism candidate)**
- real-world direction of D-R: **HOLD / empirical unresolved**

## Confirmed evidence/counterexample
Core counterexample: `D:4→6`, `R:1→5`, hence `D-R:3→1`. Power magnitude and net incentive to dominate are not the same variable. Predicting choice under P requires separate observation of the relative changes in D and R.

## Next single task
Test with one strongest counterexample whether collapsing `R(P)` into one scalar hides loss of an important independent recovery path under power asymmetry.