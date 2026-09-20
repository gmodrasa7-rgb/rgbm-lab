# Branch Lifecycle Protocol v0.1
### 2026-09-20

Status: **research-governance protocol candidate**

Every nontrivial research branch should preserve:

- `branch_id`
- `RAW`: original idea/problem wording
- `FORMALIZED`: operationalized version
- `DELTA`: semantic additions, removals, or changes introduced by formalization
- assumptions
- strongest supporting mechanism
- strongest falsifier
- affected individuals/classes
- benefits and burdens
- relation to current canon
- cross-branch links
- status: DISCOVERY / TEST / HOLD / PRODUCTIVE_TENSION / KEEP / MODIFY / KILL_UNDER_ASSUMPTIONS
- resurrection conditions
- provenance
- `status_history`: append-only prior status, change time, and change rationale
- `evidence_delta`: new evidence, counterexamples, or assumption changes since the previous transition

Rules:

1. KILL is not deletion. Preserve lineage and assumptions.
2. "Does not fit the current framework" is not a KILL reason.
3. A branch may be invalid for canonical action while remaining valid in Discovery.
4. Compression is allowed only if the original branch remains reconstructable.
5. Resurface at least one older noncanonical/HOLD/KILL-under-old-assumptions branch in each substantial research cycle.
6. Repeated convergence without new **materially independent failure domains** triggers a closure warning. Independence requires more than role renaming: assumptions, data, evaluator, causal model, or error pathway must differ materially enough not to simply share the same common failure.
7. A branch that reveals a missing variable receives **priority for evaluation, not automatic authority to rewrite the higher-level model**. Rewrite only after testing whether the variable materially changes conclusions, predictions, or failure conditions.
8. No branch, including the current kernel, is exempt from future revival or attack.
9. Do not automatically convert current rank, market value, or benchmark success into future value.
10. If a branch removes ICM, exit, re-entry, or a Generativity Floor from the lowest-ranked protected individual, record that as a separate non-compensatory failure.


## State-transition rules

Do not overwrite branch state as a single current label. Append every transition to `status_history`.

Minimum transition conditions:
- `DISCOVERY -> TEST`: a testable claim, prediction, and failure condition exist.
- `TEST -> KEEP`: specified tests provide support, with counterexamples and scope limits recorded.
- `TEST -> MODIFY`: some core survives but assumptions, scope, or mechanism require revision.
- `TEST -> HOLD`: decisive evidence is missing or immediate testing is infeasible.
- `TEST/HOLD -> KILL_UNDER_ASSUMPTIONS`: strong refutation holds under the explicitly recorded assumptions.
- `KILL_UNDER_ASSUMPTIONS -> DISCOVERY/TEST`: assumptions change or new independent evidence satisfies resurrection conditions.

`KEEP` is not permanent approval. New counterexamples, assumption changes, or stronger competitors can return it to TEST/MODIFY/HOLD/KILL consideration.

A state change without new information is recorded as relabeling and does not count as research progress.

Do not ritualize resurfacing. Repeatedly resurfacing the same old branch without new information does not satisfy the rule; prioritize branches not reviewed for a long period or branches capable of materially challenging current canon.

Compact rule:

> **A branch is not merely a winning or losing answer; it is lineage from which future models may be rebuilt. KILL does not erase that lineage.**
