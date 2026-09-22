# S08B Validator-Derived Packet Registry — English Original 2

Date: 2026-09-23
Scope: one registry-construction contract

## Observation
The canonical consumer required `validated_packet_refs`, but callers could still supply an arbitrary set. The registry name therefore did not establish validation provenance.

Reinspection also shows that the general `replication_packet.validate_replication_packet()` explicitly returns `positive_support_activated=False` and `independence_verified=False`; it only identifies a structural candidate. `external_replication_packet.validate_packet()` performs the stronger REVIEWED/execution/preregistration/lineage-review structural checks and returns `positive_edge_structurally_eligible`.

## Hypothesis
Deriving the registry only from successful `external_replication_packet.validate_packet()` outputs with structural positive eligibility is stronger than accepting caller-asserted string sets.

## Hidden assumption
The external packet validator itself must not be treated as proof of real independence. An existing regression records a known gap: a semantically shared dependency can evade exact string-alias checks and still pass structural eligibility.

## Competing hypothesis
A true structural-eligibility result means all shared dependencies are safe.

Rejected. A dependency such as `COMMON_EVALUATOR_SERVICE_USED_BY_EXECUTOR_AND_REVIEWER` can represent correlated failure without directly aliasing a declared lineage string.

## Strongest counterexample
A common evaluator/service can correlate executor and reviewer while escaping exact lineage-string matching. Passing such a packet directly into the positive registry could transmit correlated error into positive support.

## Counterexample limitation
The existence of a shared dependency does not itself prove non-independence. Therefore this is a temporary HOLD on registry promotion, not a permanent KILL, until semantic shared-dependency review exists.

## Minimal implementation
Added `build_structurally_eligible_packet_refs()` to `engine/positive_support_packet_binding.py`. It invokes the external packet validator and admits only structurally eligible packets. Because semantic shared-dependency classification is currently incomplete, any packet declaring a non-empty `shared_dependencies` list is conservatively held out of the registry.

Added one regression to the existing known-gap fixture: a packet may remain structurally eligible at the validator layer, but its ref must not enter the registry while a shared dependency is declared.

GitHub storage and readback were confirmed. No pytest/CI execution success was observed in this run, so no runtime PASS is claimed.

## Disposition
**MODIFY / KEEP conservative registry builder / HOLD end-to-end enforcement**

- Treat caller-asserted registry as validation provenance: KILL
- External-validator-derived structural registry builder: KEEP
- Registry promotion with declared shared dependency: HOLD
- Structural eligibility as proof of real external independence: KILL

## Stored
- builder final commit: `8a9a7762`
- regression-test commit: `db8cb3b0`

## Next single task
Remove or isolate the canonical `evaluation_ledger` path that directly accepts arbitrary `validated_packet_refs`, and make the canonical API derive the registry from raw packets through `build_structurally_eligible_packet_refs()` only.
