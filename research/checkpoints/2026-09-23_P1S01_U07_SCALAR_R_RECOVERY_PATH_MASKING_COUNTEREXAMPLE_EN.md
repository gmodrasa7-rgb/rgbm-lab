# P1S01-U07 Counterexample: Scalar R Masks Independent Recovery-Path Loss — English Original 2

Date: 2026-09-23
Evidence grade: logical/synthetic counterexample; not empirical validation.

## Completed atomic unit
One counterexample: test whether aggregating response/recovery cost `R(P)` into one scalar can hide structurally important loss of independent recovery paths under power asymmetry.

## Observation
U06 established that the magnitude of `R` matters in the choice boundary, but did not establish that equal `R` implies equal recoverability.

## Hypothesis
A single total `R` is sufficient to represent the response/recovery effect needed by the choice boundary.

## Hidden assumption
The independence, correlated failure, substitutability, and rebuildability of internal paths producing the same `R` add no decision-relevant information.

## Competing hypothesis
Two states can have the same current expected aggregate response cost while differing in independent recovery paths and common-mode failure. Thus `R` may be useful for current choice cost but is not a sufficient statistic for sovereignty/recovery state.

## Strongest counterexample
Let systems A and B both have current scalar `R=4`.

- A: independent recovery paths `r1=2`, `r2=2`; removal of one leaves the other.
- B: one recovery path `r1=4`; removal of it leaves no recovery path.

The current aggregate is identical, so `Δ=D-R-(F+I)` cannot distinguish A and B. Under a next-state intervention where a dominant actor can remove one path, A retains recovery capacity 2 while B falls to 0. Equal current `R` therefore masks different post-reversal recoverability.

## Weakness of the counterexample
The values are synthetic and do not claim linear additivity in real institutions, AI systems, or societies. Path independence itself requires empirical measurement. The counterexample establishes only the possibility of information loss under scalar aggregation.

## Testable prediction
Two states with the same current `R` can exhibit different residual recoverability after removal of one path when their minimal cut-set size or common-mode failure structure differs.

## Minimum-cost experiment
Hold `R=4` fixed while changing composition from `2+2` to `4`, then apply a synthetic intervention removing one recovery path. Residual capacities 2 versus 0 falsify the claim that `R` alone is a sufficient statistic.

## Disposition
- `R` usable as a cost term in the current toy choice boundary: **KEEP (limited synthetic role)**
- `R` alone is a sufficient statistic for independent recovery-path state: **KILL**
- preserve path independence/common-mode failure structure as separate state: **KEEP (mechanism candidate)**
- which real paths are actually independent: **HOLD / empirical unresolved**

## Confirmed evidence/counterexample
The same `R=4` represented as two independent `2+2` paths versus one `4` path leaves residual recovery 2 versus 0 after one-path removal. Current aggregate cost and future error-correction/recovery capacity are therefore not the same variable.

## Next single task
Test whether recovery-path count itself is insufficient using one strongest counterexample where two nominal paths share the same common cause.