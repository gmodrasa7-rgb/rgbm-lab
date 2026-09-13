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

    # Exact ID separation is necessary but not sufficient. A renamed clone from the
    # same lineage must not be split between TUNING and VALIDATION and then counted
    # as held-out evidence.
    lineage_partitions: Dict[str, set[BenchmarkPartition]] = {}
    for case in registry.cases:
        lineage_partitions.setdefault(case.lineage_id, set()).add(case.partition)

    forbidden_pairs = (
        {BenchmarkPartition.TUNING, BenchmarkPartition.VALIDATION},
        {BenchmarkPartition.TUNING, BenchmarkPartition.EXTERNAL_REPLICATION},
        {BenchmarkPartition.PROPOSAL, BenchmarkPartition.EXTERNAL_REPLICATION},
    )
    for lineage, partitions in lineage_partitions.items():
        for forbidden in forbidden_pairs:
            if forbidden.issubset(partitions):
                raise BenchmarkRegistryError(
                    "benchmark lineage leakage across partitions: "
                    f"lineage={lineage}, partitions={sorted(p.value for p in partitions)}"
                )

    # External replication must be independently sourced, not merely relabeled from
    # an internal proposal/tuning/validation case.
    for case in registry.cases:
        if case.partition == BenchmarkPartition.EXTERNAL_REPLICATION and case.derived_from:
            internal_parents = [
                parent
                for parent in case.derived_from
                if by_id[parent].partition != BenchmarkPartition.EXTERNAL_REPLICATION
            ]
            if internal_parents:
                raise BenchmarkRegistryError(
                    f"{case.case_id}: external replication cannot be derived from internal cases {internal_parents}"
                )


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
