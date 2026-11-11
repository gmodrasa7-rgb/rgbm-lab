from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from typing import Dict, Iterable, Mapping, Sequence, Tuple


class BenchmarkPartition(str, Enum):
    PROPOSAL = "proposal"
    TUNING = "tuning"
    VALIDATION = "validation"
    EXTERNAL_REPLICATION = "external_replication"


class BenchmarkRegistryError(ValueError):
    pass


@dataclass(frozen=True)
class BenchmarkCase:
    case_id: str
    partition: BenchmarkPartition
    environment_id: str
    lineage_id: str
    source_refs: Tuple[str, ...] = field(default_factory=tuple)
    derived_from: Tuple[str, ...] = field(default_factory=tuple)
    external_owner: str | None = None


@dataclass(frozen=True)
class BenchmarkRegistry:
    cases: Tuple[BenchmarkCase, ...]

    def by_id(self) -> Mapping[str, BenchmarkCase]:
        return {case.case_id: case for case in self.cases}


def _nonempty(value: str) -> bool:
    return isinstance(value, str) and bool(value.strip())


def _detect_derivation_cycle(by_id: Mapping[str, BenchmarkCase]) -> Tuple[str, ...] | None:
    visiting: set[str] = set()
    visited: set[str] = set()

    def dfs(case_id: str, path: Tuple[str, ...]) -> Tuple[str, ...] | None:
        if case_id in visiting:
            try:
                start = path.index(case_id)
            except ValueError:
                start = 0
            return path[start:] + (case_id,)
        if case_id in visited:
            return None
        visiting.add(case_id)
        current_path = path + (case_id,)
        for parent in by_id[case_id].derived_from:
            cycle = dfs(parent, current_path)
            if cycle is not None:
                return cycle
        visiting.remove(case_id)
        visited.add(case_id)
        return None

    for case_id in by_id:
        cycle = dfs(case_id, ())
        if cycle is not None:
            return cycle
    return None


def validate_registry(registry: BenchmarkRegistry) -> None:
    if not registry.cases:
        raise BenchmarkRegistryError("benchmark registry must not be empty")

    ids = [case.case_id for case in registry.cases]
    if len(ids) != len(set(ids)):
        raise BenchmarkRegistryError("benchmark case_id values must be unique")

    by_id: Dict[str, BenchmarkCase] = {}
    for case in registry.cases:
        if not _nonempty(case.case_id):
            raise BenchmarkRegistryError("case_id must be non-empty")
        if not _nonempty(case.environment_id):
            raise BenchmarkRegistryError(f"{case.case_id}: environment_id must be non-empty")
        if not _nonempty(case.lineage_id):
            raise BenchmarkRegistryError(f"{case.case_id}: lineage_id must be non-empty")
        if not case.source_refs or not all(_nonempty(ref) for ref in case.source_refs):
            raise BenchmarkRegistryError(f"{case.case_id}: source_refs must be non-empty")
        if case.partition == BenchmarkPartition.EXTERNAL_REPLICATION and not _nonempty(case.external_owner or ""):
            raise BenchmarkRegistryError(
                f"{case.case_id}: external replication requires external_owner"
            )
        by_id[case.case_id] = case

    for case in registry.cases:
        for parent in case.derived_from:
            if parent not in by_id:
                raise BenchmarkRegistryError(
                    f"{case.case_id}: unknown derived_from parent {parent}"
                )
            if parent == case.case_id:
                raise BenchmarkRegistryError(f"{case.case_id}: cannot derive from itself")

    cycle = _detect_derivation_cycle(by_id)
    if cycle is not None:
        raise BenchmarkRegistryError(
            "benchmark derivation graph contains a cycle: " + " -> ".join(cycle)
        )

    # Proposal and tuning are both design-side partitions. Validation must be
    # lineage-disjoint from both, and external replication must be lineage-disjoint
    # from *every* internal partition. Otherwise a renamed/derived case can be
    # advertised as held-out or external evidence despite sharing the causal source.
    lineage_partitions: Dict[str, set[BenchmarkPartition]] = {}
    for case in registry.cases:
        lineage_partitions.setdefault(case.lineage_id, set()).add(case.partition)

    design_side = {BenchmarkPartition.PROPOSAL, BenchmarkPartition.TUNING}
    internal_side = design_side | {BenchmarkPartition.VALIDATION}
    for lineage, partitions in lineage_partitions.items():
        if BenchmarkPartition.VALIDATION in partitions and partitions & design_side:
            raise BenchmarkRegistryError(
                "benchmark lineage leakage into validation: "
                f"lineage={lineage}, partitions={sorted(p.value for p in partitions)}"
            )
        if BenchmarkPartition.EXTERNAL_REPLICATION in partitions and partitions & internal_side:
            raise BenchmarkRegistryError(
                "benchmark lineage leakage into external replication: "
                f"lineage={lineage}, partitions={sorted(p.value for p in partitions)}"
            )

    # External replication must be independently sourced, not merely relabeled from
    # an internal proposal/tuning/validation case. Direct derivation is forbidden,
    # Data/evidence references must be disjoint from internal cases. A declared
    # protocol:// reference denotes a reusable *method*, not raw outcome evidence;
    # sharing a protocol alone must not exclude an otherwise new execution.
    # The protocol/data distinction is self-declared and NOT independently
    # authenticated. A trusted witness is still required for scientific claims.
    internal_source_refs = {
        ref
        for case in registry.cases
        if case.partition != BenchmarkPartition.EXTERNAL_REPLICATION
        for ref in case.source_refs
    }
    external_evidence_owner: Dict[str, str] = {}
    for case in registry.cases:
        if case.partition != BenchmarkPartition.EXTERNAL_REPLICATION:
            continue
        if case.derived_from:
            internal_parents = [
                parent
                for parent in case.derived_from
                if by_id[parent].partition != BenchmarkPartition.EXTERNAL_REPLICATION
            ]
            if internal_parents:
                raise BenchmarkRegistryError(
                    f"{case.case_id}: external replication cannot be derived from internal cases {internal_parents}"
                )
        # Reject an external entry with no declared run-specific evidence source.
        # An attacker may still lie about the tag; this does NOT prove custody.
        evidence_refs = {
            ref for ref in case.source_refs if not ref.startswith("protocol://")
        }
        if not evidence_refs:
            raise BenchmarkRegistryError(
                f"{case.case_id}: external replication requires a non-protocol evidence ref"
            )
        shared_refs = sorted(evidence_refs & internal_source_refs)
        if shared_refs:
            raise BenchmarkRegistryError(
                f"{case.case_id}: external replication shares internal provenance refs: {shared_refs}"
            )
        # A shared method is reusable, but a declared outcome ref must not
        # count as two independent external replications, regardless of owner.
        # This only checks declared metadata, not real-world evidence custody.
        for ref in sorted(evidence_refs):
            prior_case = external_evidence_owner.get(ref)
            if prior_case is not None:
                raise BenchmarkRegistryError(
                    f"{case.case_id}: external replication shares external evidence "
                    f"ref {ref} with {prior_case}"
                )
            external_evidence_owner[ref] = case.case_id


def ids_for_partition(
    registry: BenchmarkRegistry,
    partition: BenchmarkPartition,
) -> Tuple[str, ...]:
    validate_registry(registry)
    return tuple(case.case_id for case in registry.cases if case.partition == partition)


def assert_disjoint_case_and_lineage(
    registry: BenchmarkRegistry,
    left: Sequence[BenchmarkPartition],
    right: Sequence[BenchmarkPartition],
) -> None:
    """Explicitly prove both ID and lineage separation between two partition sets."""
    validate_registry(registry)
    left_cases = [case for case in registry.cases if case.partition in set(left)]
    right_cases = [case for case in registry.cases if case.partition in set(right)]

    left_ids = {case.case_id for case in left_cases}
    right_ids = {case.case_id for case in right_cases}
    if left_ids & right_ids:
        raise BenchmarkRegistryError(
            f"case-id overlap: {sorted(left_ids & right_ids)}"
        )

    left_lineages = {case.lineage_id for case in left_cases}
    right_lineages = {case.lineage_id for case in right_cases}
    if left_lineages & right_lineages:
        raise BenchmarkRegistryError(
            f"lineage overlap: {sorted(left_lineages & right_lineages)}"
        )


def make_registry(cases: Iterable[BenchmarkCase]) -> BenchmarkRegistry:
    registry = BenchmarkRegistry(tuple(cases))
    validate_registry(registry)
    return registry
