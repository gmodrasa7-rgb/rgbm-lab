# P1S01-U03 Voluntary Coexistence Conditions — Minimal Four-Variable Boundary Game

Date: 2026-09-23
Evidence grade: logical/synthetic mechanism result; not empirical validation.

## Completed atomic unit

One test: derive one coexistence/dominance decision boundary in the `D,F,R,I` two-agent toy game specified by U02.

## Observation

Agent A chooses `C` (coexist with B) or `X` (dominate/eliminate B). Common baseline utility is omitted.

- `D >= 0`: net immediate gain from X
- `F >= 0`: discounted future cooperation value preserved by C
- `R >= 0`: expected retaliation/sanction/reputation/conflict cost caused by X
- `I >= 0`: value to A of preserving B's non-substitutable information, independent recovery paths, and options

Define the minimal utility difference as `U(X)-U(C)=D-(F+R+I)`.

## Hypothesis

Inside this closed toy model, C strictly dominates X when `D < F+R+I`; X strictly dominates C when `D > F+R+I`. At equality, these four variables do not decide the choice.

## Hidden assumptions

Additivity, common time scale/discounting, risk neutrality, sufficiency of the four variables, no actions beyond X/C, exact observation of variable values, and no separate intrinsic value assigned by A to B's sovereignty. This is not a complete model of reality.

## Competing hypothesis

The claim that coexistence follows whenever any one of `F,R,I` is positive is false. Example: `D=10,F=1,R=1,I=1` gives `U(X)-U(C)=7>0`, so X is superior. Presence of an item is insufficient; their sum must exceed D.

## Strongest counterexample

The strongest challenge to exporting the boundary is non-additive interaction. B's recovery value may exist only when a specific future cooperation relation exists, requiring an interaction term such as `F×I` rather than independent additive terms. Then the linear four-term boundary mis-specifies the real mechanism.

## Weakness of counterexample

This does not break the arithmetic boundary inside the defined toy model. It limits extrapolation to reality.

## Testable prediction / minimum-cost experiment

Use two synthetic inputs:

- `D=4,F=2,R=1,I=2` → `4-(2+1+2)=-1` → C
- `D=6,F=2,R=1,I=2` → `6-(2+1+2)=+1` → X

Changing only D from 4 to 6 crosses boundary 5 and reverses the choice. This is arithmetic validation of the defined synthetic utility, not validation on real agents.

## Disposition

- Boundary `D ? F+R+I` inside the four-variable toy model: **KEEP**
- “Any positive F/R/I implies coexistence”: **KILL**
- Generalizing the linear boundary as a sufficient real-world condition: **HOLD**

## Confirmed evidence / counterexample

U02's wording that coexistence self-interest strengthens if at least one term is positive was too weak. A positive term does not prevent dominance when D is larger. This unit replaces presence with a magnitude comparison against D.

## Next single task

Move to the power-reversal priority. Write exactly one power-reversal counterexample testing whether the same coexistence boundary survives when A/B power positions reverse while nominal `D,F,R,I` values are held fixed.
