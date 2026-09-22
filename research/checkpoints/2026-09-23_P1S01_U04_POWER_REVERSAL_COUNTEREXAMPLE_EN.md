# P1S01-U04 Power Reversal — Role-Symmetry Counterexample to the Four-Variable Boundary

Date: 2026-09-23
Evidence class: logical/synthetic mechanism result; not empirical validation.

## Completed atomic unit

One counterexample: tested the implicit role-symmetry assumption that the U03 `D,F,R,I` boundary can reuse identical numeric inputs after swapping the acting agent.

## Observation

U03 defines `U(X)-U(C)=D-(F+R+I)` from the choosing actor's perspective. If power shifts from A to B, the variables must therefore be re-estimated from B's perspective. Renaming actors while holding the values fixed is not generally justified.

## Hypothesis

The form `D_actor < F_actor+R_actor+I_actor` can be reused after role reversal, but numerical role-invariance of `D,F,R,I` does not follow without additional symmetry conditions.

## Hidden assumption

Reusing identical values requires at least symmetry in domination capacity, future cooperation value, sanction exposure, and the value of the counterpart's non-substitutable information/recovery options. U03 did not establish this.

## Competing hypothesis

`Power reversal is only an A/B label swap, so the same D,F,R,I values can be reused.`

## Strongest counterexample

S1, A is the advantaged chooser:
- `D_A=4,F_A=2,R_A=1,I_A=2`
- `4-(2+1+2)=-1` → C dominates.

S2, power reverses and B becomes the chooser:
- `D_B=8,F_B=2,R_B=0,I_B=2`
- `8-(2+0+2)=+4` → X dominates.

The equation is unchanged, but its inputs depend on actor and power state, so the choice reverses. Copying S1 inputs into S2 erases the asymmetry under test.

## Weakness of the counterexample

The changes 4→8 and 1→0 are synthetic. They do not show that real power reversal necessarily changes D/R in these directions. They only refute a universal claim of numerical role-invariance.

## Testable prediction

Without an independently imposed role-symmetry condition, actor-specific parameterization can represent power-reversal choice transitions that a fixed-identical-input model cannot.

## Minimum-cost experiment

Next add only one state variable `P` (power state), allowing `D(P),R(P)`, and test whether this is the minimal extension needed to represent the reversal. Do not promote it to an empirical model.

## Disposition

- actor-relative boundary form: **KEEP**
- numerical invariance of `D,F,R,I` after power reversal: **KILL**
- mechanism candidate that power state can alter parameter values: **KEEP (synthetic/mechanism candidate)**
- claim that real-world direction/magnitude matches this example: **HOLD**

## Confirmed evidence/counterexample

U03's arithmetic boundary survives. What fails is the symmetry assumption that its inputs can be copied unchanged after power reversal. Power-reversal analysis must therefore test exchange symmetry of the **parameter-generating process**, not merely exchange symmetry of the equation.

## Next single task

Audit one minimal-extension claim using one state variable `P`, with `D(P),R(P)`, to represent power-reversal choice transitions.