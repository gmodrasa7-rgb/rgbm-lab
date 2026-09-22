# PART 2 S09A — External Replication Packet Shared-Dependency Semantic Gap Audit — English Original2
### 2026-09-22

Status: **STATIC COUNTEREXAMPLE FOUND / EXECUTION NOT YET VERIFIED / MODIFY**

## Atomic question
Does the current external replication validator adequately block positive-support candidacy when a disclosed shared dependency can induce correlated error?

## Observation
The current `engine/external_replication_packet.py` reads `independence.shared_dependencies`, but on the positive path it blocks a dependency only when its string exactly aliases one of the following lineage IDs:

- `PROJECT_INTERSECTION_INTERNAL`
- executor lineage
- reviewer lineage
- model/evaluator/data lineage

It does not classify whether the semantic meaning of a shared dependency itself compromises independence.

## Hypothesis
Exact string-alias checking is insufficient for shared control planes, evaluator services, model gateways, data pipelines, organizations, operators, or benchmark implementation layers that can create correlated error without sharing an identical lineage-ID string.

## Competing hypothesis
`shared_dependencies` may be intended as informational only, with real independence conflicts copied into `review.conflicts_and_shared_lineages`.

## Strongest counterexample
A packet can be constructed with:

`shared_dependencies = ["COMMON_EVALUATOR_SERVICE_USED_BY_EXECUTOR_AND_REVIEWER"]`

while:
- executor and reviewer lineage IDs are distinct,
- no Project Intersection internal lineage appears in model/evaluator/data lineage IDs,
- `conflicts_and_shared_lineages = []`,
- all other positive-candidate conditions are satisfied.

Because the dependency string is not exactly equal to a lineage ID, the current alias blocker does not reject it. Yet the common evaluator service can still induce correlated errors across executor and reviewer.

This differs from an undisclosed-lineage problem: the shared dependency can already be disclosed while remaining semantically unaudited by the validator.

## Counterexample weakness
Not every shared dependency destroys independence. Frozen benchmarks, public protocols, and metric definitions often must be shared for replication. Rejecting every non-empty `shared_dependencies` list would overblock legitimate replication.

## Decision
**MODIFY**

The following can remain:

`exact lineage alias blocking = KEEP`

The stronger claim cannot remain:

`declared shared dependencies are sufficiently audited for independence = FALSE_SUPPORTED by static code-path counterexample`

Runtime behavior itself remains **HOLD_EXECUTION** until an executable regression test is run.

## Minimal modification direction
Split shared dependencies into at least two semantic classes:

1. `protocol_shared_dependencies`
   - frozen benchmark, protocol, or public metric artifacts intentionally shared as replication targets.

2. `independence_relevant_shared_dependencies`
   - common evaluator/model gateway/control plane/operator/organization/data pipeline dependencies capable of producing correlated error or control.

A positive structural candidate should require the second class to be empty, or require an explicit independent review disposition such as `RESOLVED_NON_CORRELATING` for every item.

## Next single task
Add one regression test against the current validator.

Goal: execute a packet where an independence-relevant shared dependency is disclosed but not copied into `conflicts_and_shared_lineages`, and determine whether the current validator actually accepts it.

Until execution:
- static counterexample: **confirmed**
- runtime reproduction: **UNRESOLVED**
- positive-support promotion: **remain at zero**


## S09A-1 Execution and Regression Status Update
- Added regression test: `tests/test_external_replication_packet.py::test_known_gap_semantic_shared_dependency_can_still_pass_structural_eligibility`
- Commit: `0289c71f9fa0fd6867880594c903c74c4340f93b`
- The test does not endorse current behavior as desired policy. It is a **descriptive regression** that freezes the known acceptance path so later schema/validator changes can be compared against it.
- A separate local clone/pytest execution was attempted, but the current working environment could not resolve `github.com` DNS and failed at repository clone. The same failed route will not be retried.
- The exact set-intersection branch used by the connector-read validator was reproduced minimally: `COMMON_EVALUATOR_SERVICE_USED_BY_EXECUTOR_AND_REVIEWER` had an empty intersection with the disclosed dependency-lineage alias set. This reconfirms the core static counterexample but does not substitute for full repository pytest execution.

Current decision:
- static code-path counterexample: **TRUE_SUPPORTED**
- minimal branch reproduction: **TRUE_SUPPORTED**
- repository/runtime pytest execution: **UNRESOLVED_ENVIRONMENT_BLOCKED**
- policy decision: **MODIFY remains**

## Updated next single task
Design the smallest schema change that separates protocol-shared dependencies from independence-relevant shared dependencies, while constructing a counterexample that ensures the existing E036 packet is not overblocked.
