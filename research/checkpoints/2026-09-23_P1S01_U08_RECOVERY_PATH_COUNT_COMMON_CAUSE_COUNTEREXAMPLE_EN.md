# P1S01-U08 Recovery-Path Count Common-Cause Counterexample — English Original 2

Date: 2026-09-23
Evidence grade: logical/synthetic counterexample; not empirical validation.

## Completed atomic unit
One counterexample: test the claim that recovery-path count alone sufficiently represents independent error-correction and recovery capacity.

## Observation
U07 showed that equal scalar R can hide different recovery structures. It remained untested whether preserving path count separately is sufficient.

## Hypothesis
Preserving recovery-path count N is sufficient to distinguish recoverability.

## Hidden assumption
Distinctly named paths are failure-independent, or path count adequately proxies common-cause dependence.

## Competing hypothesis
Even with equal N, paths sharing one common cause can disappear simultaneously, so N is not a sufficient statistic for recoverability.

## Strongest counterexample
Systems A and B each have two nominal recovery paths.

- A: r1 and r2 depend on distinct authorities/infrastructure/operators and, within this toy model, share no single common failure cause.
- B: r1 and r2 appear as separate interfaces but both depend on the same authentication root c.

Both have N=2. Under a synthetic intervention removing c, both B paths become unavailable simultaneously, while A can be constructed so at least one path remains. Path count alone therefore cannot identify common-cause vulnerability.

## Weakness
Independence in A and common cause in B are stipulated toy structures. Which dependencies are genuine common causes in real systems requires empirical investigation. The counterexample establishes insufficiency of N, not real-world risk magnitude.

## Testable prediction
For two structures with N=2, removing one cause can leave zero paths in the common-cause structure while leaving at least one in the independent structure.

## Minimum-cost experiment
Construct two four-node dependency graphs: A with r1→c1 and r2→c2; B with r1→c and r2→c. Remove one cause node and compare surviving source-to-recovery paths. Different outcomes at equal N falsify path-count sufficiency.

## Disposition
- Preserve N as a limited descriptor rather than omit it: **KEEP**
- Claim that N is a sufficient statistic for independent recoverability: **KILL**
- Preserve common-cause/dependency graph or minimal-cut-set information separately: **KEEP (mechanism candidate)**
- Actual common-cause structure in real systems: **HOLD / empirical unresolved**

## Confirmed evidence/counterexample
Two nominal paths can both depend on one cause c and disappear together when c is removed. Therefore `path count = 2` does not imply `independent recovery paths = 2`.

## Next single task
Test with one counterexample whether minimal cut-set size k is sufficient when equal-k systems differ in recovery reconstruction cost or time, changing deep-time optionality.