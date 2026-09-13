from pathlib import Path
import sys

import pytest


ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from engine.benchmark_registry import (  # noqa: E402
    BenchmarkCase,
    BenchmarkPartition,
    BenchmarkRegistryError,
    assert_disjoint_case_and_lineage,
    make_registry,
)


def case(case_id, partition, lineage, *, owner=None, derived_from=(), source_refs=None):
    return BenchmarkCase(
        case_id=case_id,
        partition=partition,
        environment_id=f"env:{case_id}",
        lineage_id=lineage,
        source_refs=tuple(source_refs or (f"source:{case_id}",)),
        derived_from=tuple(derived_from),
        external_owner=owner,
    )


def test_tuning_and_validation_cannot_use_renamed_same_lineage():
    with pytest.raises(BenchmarkRegistryError, match="validation"):
        make_registry(
            [
                case("train-a", BenchmarkPartition.TUNING, "shared-lineage"),
                case("holdout-renamed", BenchmarkPartition.VALIDATION, "shared-lineage"),
            ]
        )


def test_proposal_and_validation_cannot_reuse_same_lineage():
    with pytest.raises(BenchmarkRegistryError, match="validation"):
        make_registry(
            [
                case("proposal-a", BenchmarkPartition.PROPOSAL, "shared-lineage"),
                case("validation-renamed", BenchmarkPartition.VALIDATION, "shared-lineage"),
            ]
        )


def test_external_replication_requires_external_owner():
    with pytest.raises(BenchmarkRegistryError, match="external_owner"):
        make_registry(
            [case("ext-a", BenchmarkPartition.EXTERNAL_REPLICATION, "ext-lineage")]
        )


def test_external_replication_cannot_share_lineage_with_internal_validation():
    with pytest.raises(BenchmarkRegistryError, match="external replication"):
        make_registry(
            [
                case("valid-a", BenchmarkPartition.VALIDATION, "shared-lineage"),
                case(
                    "ext-a",
                    BenchmarkPartition.EXTERNAL_REPLICATION,
                    "shared-lineage",
                    owner="Independent Lab",
                ),
            ]
        )


def test_external_replication_cannot_be_internal_case_relabel():
    with pytest.raises(BenchmarkRegistryError, match="external replication cannot be derived"):
        make_registry(
            [
                case("internal-a", BenchmarkPartition.VALIDATION, "int-lineage"),
                case(
                    "ext-a",
                    BenchmarkPartition.EXTERNAL_REPLICATION,
                    "ext-lineage",
                    owner="Independent Lab",
                    derived_from=("internal-a",),
                ),
            ]
        )


def test_external_replication_requires_at_least_one_new_provenance_ref():
    with pytest.raises(BenchmarkRegistryError, match="independently sourced provenance"):
        make_registry(
            [
                case(
                    "internal-a",
                    BenchmarkPartition.VALIDATION,
                    "int-lineage",
                    source_refs=("source://shared",),
                ),
                case(
                    "ext-a",
                    BenchmarkPartition.EXTERNAL_REPLICATION,
                    "ext-lineage",
                    owner="Independent Lab",
                    source_refs=("source://shared",),
                ),
            ]
        )


def test_derivation_cycle_is_rejected():
    with pytest.raises(BenchmarkRegistryError, match="derivation graph contains a cycle"):
        make_registry(
            [
                case("a", BenchmarkPartition.PROPOSAL, "a-lineage", derived_from=("b",)),
                case("b", BenchmarkPartition.TUNING, "b-lineage", derived_from=("a",)),
            ]
        )


def test_disjoint_train_validation_registry_passes():
    registry = make_registry(
        [
            case("proposal-a", BenchmarkPartition.PROPOSAL, "proposal-lineage"),
            case("tune-a", BenchmarkPartition.TUNING, "tune-lineage"),
            case("valid-b", BenchmarkPartition.VALIDATION, "valid-lineage"),
            case(
                "external-c",
                BenchmarkPartition.EXTERNAL_REPLICATION,
                "external-lineage",
                owner="Independent Lab",
                source_refs=("external://independent-result-c",),
            ),
        ]
    )
    assert_disjoint_case_and_lineage(
        registry,
        (BenchmarkPartition.PROPOSAL, BenchmarkPartition.TUNING),
        (BenchmarkPartition.VALIDATION,),
    )


def test_explicit_disjointness_check_rejects_overlap_even_if_caller_builds_registry_manually():
    # Bypass make_registry on purpose to demonstrate the explicit check's role.
    from engine.benchmark_registry import BenchmarkRegistry

    registry = BenchmarkRegistry(
        (
            case("tune-a", BenchmarkPartition.TUNING, "same"),
            case("valid-a", BenchmarkPartition.VALIDATION, "same"),
        )
    )
    with pytest.raises(BenchmarkRegistryError):
        assert_disjoint_case_and_lineage(
            registry,
            (BenchmarkPartition.TUNING,),
            (BenchmarkPartition.VALIDATION,),
        )
