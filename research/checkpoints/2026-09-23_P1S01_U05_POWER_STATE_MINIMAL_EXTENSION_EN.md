# P1S01-U05 Minimal Power-State P Extension Audit — English Original 2

Date: 2026-09-23
Evidence class: logical/synthetic mechanism result; not real-world empirical validation.

## Completed atomic unit
One claim: test whether one state variable `P` with only `D(P), R(P)` is sufficient as a minimal extension to express the U04 power-reversal choice switch.

## Observation
U04 proposed that under the same boundary `Δ(P)=D(P)-[F+R(P)+I]`, changing power state can reverse the choice if D and R change.

## Hypothesis
Holding F and I fixed, allowing P to affect only D and R can express at least one power-reversal choice switch.

## Hidden assumption
P can be summarized as one observable state axis, and this minimal experiment sets power-dependence of F and I to zero. This is neither a real-world claim nor a general sufficiency claim.

## Competing hypothesis
Expressing the switch necessarily requires F(P), I(P), or another power variable.

## Strongest counterexample
If P moves D and R in the same direction and magnitude, the net effect can cancel. With F=2, I=2: D(P0)=4,R(P0)=1 gives Δ=-1; D(P1)=6,R(P1)=3 also gives Δ=-1. Thus the mere existence of P does not guarantee a switch.

## Counterexample weakness
It does not defeat representational sufficiency. It only defeats the stronger claim that arbitrary D(P),R(P) necessarily produce a switch.

## Testable prediction / minimum-cost experiment
Hold F=2,I=2 and use P∈{0,1}.
- P=0: D=4,R=1 → Δ=-1 → coexistence preferred.
- P=1: D=8,R=0 → Δ=+4 → dominance preferred.

Thus one P with D(P),R(P) can express at least one power-reversal switch. The claim that F(P) or I(P) is necessary is falsified at this representational-existence level.

## Disposition
- `P + D(P),R(P)` sufficient to express the U04 switch: **KEEP (synthetic existence result)**
- general sufficient model of real power reversal: **HOLD**
- changing P necessarily causes a switch: **KILL**
- F(P),I(P) necessary to express a switch: **KILL (within this minimal case)**

## Confirmed evidence/counterexample
The operative quantity is not P itself but whether `D(P)-R(P)` crosses the fixed `F+I` boundary. Adding a power-state variable alone provides no explanation; the research target is how power changes the generation process of net dominance benefit.

## Next single task
Construct one strongest counterexample to monotonic increase of `D(P)-R(P)` with power and audit the power→net-dominance monotonicity claim.