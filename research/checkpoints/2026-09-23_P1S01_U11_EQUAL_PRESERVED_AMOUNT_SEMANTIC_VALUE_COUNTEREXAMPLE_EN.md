# P1S01-U11 Equal Preserved-State Amount: Substitutability and Semantic-Value Counterexample — English Original 2

Date: 2026-09-23
Evidence class: logical/synthetic counterexample; not empirical validation.

## Completed atomic unit
One counterexample: tested the claim that equal amounts of preserved state are sufficient to treat recovery/deep-time optionality as equivalent.

## Observation
U10 showed that equal `T_rebuild` can hide loss of rollback-critical state. Raw preserved-state quantity likewise does not identify which state survived.

## Hypothesis
Two systems preserving the same amount of state can be treated as equivalent in recovery optionality.

## Hidden assumption
Preserved state units are sufficiently homogeneous in substitutability and in their contribution to future reachable options.

## Competing hypothesis
Equal state quantity can yield different reachable option sets when one system preserves non-substitutable branch information, verification provenance, or recovery keys and the other preserves reconstructible state.

## Strongest counterexample
A and B each preserve two state tokens.

- A preserves `{branch_key, provenance}`. These are required to reconstruct a prior branch and its verification basis.
- B preserves `{cache_1, cache_2}`. These can be recomputed elsewhere and do not restore the prior branch.

Both preserve quantity 2, but under the same rollback request A can identify, verify, and restore the prior branch while B cannot. Preserved-state quantity is therefore not a sufficient statistic for optionality.

## Counterexample weakness
The roles of `branch_key`, `provenance`, and `cache` are synthetically defined. In real systems some state may be reconstructed from other data, agents, or models, and substitutability may change over time. Open-world analysis cannot convert an unobserved substitute path into proven absence.

## Testable prediction
In two toy state machines preserving the same number of state tokens, retaining rollback-critical non-substitutable tokens only in A will produce different reachable branch sets under the same rollback query.

## Minimum-cost experiment
Create a toy state machine with branches `x/y` and verification provenance. Preserve `branch_key+provenance` in A and the same number of recomputable cache tokens in B. Hold other conditions fixed and request verified restoration of historical branch `x`. If only A succeeds, the quantity-sufficiency claim fails.

## Disposition
- preserved-state quantity as a limited descriptor: **KEEP**
- equal preserved-state quantity implies equal recovery/deep-time optionality: **KILL**
- separately represent state substitutability and functional role for future options: **KEEP (mechanism candidate)**
- real-world non-substitutability/semantic importance: **HOLD / empirical-operational unresolved**

## Confirmed evidence/counterexample
Equal preservation of two tokens does not imply equal options: A retains non-substitutable `branch_key+provenance`, while B retains only recomputable cache. Quantity and functional optionality are not identical.

## Next single task
Test whether labeling current `substitutability` is itself sufficient, using one counterexample where a state is substitutable now but its substitute path disappears after a future environmental change.
