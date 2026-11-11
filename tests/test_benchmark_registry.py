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
    with pytest.raises(BenchmarkRegistryError, match="shares internal provenance"):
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


@pytest.mark.xfail(
    strict=True,
    reason=(
        "HOLD: unique declared lineage/source strings cannot authenticate an independent "
        "raw evidence origin; external witness custody is unavailable to this registry"
    ),
)
def test_external_replication_identical_raw_evidence_with_relabelled_metadata_must_not_certify():
    """Executable negative control, not a claim of scientific independent validation.

    Two cases point to identical *actual* raw bytes, but the registry receives
    only attacker-controllable metadata strings. It should eventually refuse
    to certify the second case as independent; currently make_registry accepts.
    The trusted origin bytes/custody are intentionally outside this API.
    """
    from hashlib import sha256

    raw_internal = b'{"case":"e7","observed":"reject","exit":true}'
    raw_relabelled_external = bytes(raw_internal)
    assert sha256(raw_internal).digest() == sha256(raw_relabelled_external).digest()

    with pytest.raises(BenchmarkRegistryError):
        make_registry(
            [
                case(
                    "internal-e7",
                    BenchmarkPartition.VALIDATION,
                    "declared-origin-internal",
                    source_refs=("source://local-e7",),
                ),
                case(
                    "claimed-external-e7",
                    BenchmarkPartition.EXTERNAL_REPLICATION,
                    "declared-origin-external",
                    owner="Claimed Independent Lab",
                    source_refs=("external://renamed-e7",),
                ),
            ]
        )


@pytest.mark.parametrize(
    "internal_partition",
    [BenchmarkPartition.PROPOSAL, BenchmarkPartition.TUNING, BenchmarkPartition.VALIDATION],
)
def test_external_replication_cannot_hide_shared_evidence_behind_extra_decoy_ref(internal_partition):
    """Any declared internal evidence reuse must be explicit, not masked by a new ref."""
    with pytest.raises(BenchmarkRegistryError, match="shares internal provenance"):
        make_registry(
            [
                case("internal", internal_partition, "int", source_refs=("evidence://original",)),
                case(
                    "external",
                    BenchmarkPartition.EXTERNAL_REPLICATION,
                    "ext",
                    owner="External Group",
                    source_refs=("evidence://original", "evidence://new-claim"),
                ),
            ]
        )


def test_shared_environment_is_allowed_when_declared_evidence_sources_are_disjoint():
    """Reusing a benchmark setting alone is not proof of exploitation or data reuse."""
    registry = make_registry(
        [
            BenchmarkCase(
                case_id="internal", partition=BenchmarkPartition.VALIDATION,
                environment_id="shared-benchmark", lineage_id="int",
                source_refs=("evidence://internal-run",),
            ),
            BenchmarkCase(
                case_id="external", partition=BenchmarkPartition.EXTERNAL_REPLICATION,
                environment_id="shared-benchmark", lineage_id="ext",
                source_refs=("evidence://external-run",), external_owner="External Group",
            ),
        ]
    )
    assert len(registry.cases) == 2  # metadata validation only; not independent custody


def test_shared_public_protocol_with_distinct_raw_evidence_is_allowed():
    """A shared method does not imply a shared empirical run (metadata only)."""
    registry = make_registry([
        case("internal", BenchmarkPartition.VALIDATION, "int", source_refs=("protocol://v1", "data://local-run")),
        case("external", BenchmarkPartition.EXTERNAL_REPLICATION, "ext", owner="Lab B", source_refs=("protocol://v1", "data://lab-b-run")),
    ])
    assert len(registry.cases) == 2


def test_external_protocol_only_cannot_masquerade_as_independent_result():
    with pytest.raises(BenchmarkRegistryError, match="non-protocol evidence ref"):
        make_registry([
            case("internal", BenchmarkPartition.VALIDATION, "int", source_refs=("protocol://v1", "data://local-run")),
            case("external", BenchmarkPartition.EXTERNAL_REPLICATION, "ext", owner="Lab B", source_refs=("protocol://v1",)),
        ])


def test_external_shared_data_with_shared_protocol_and_decoy_is_rejected():
    with pytest.raises(BenchmarkRegistryError, match="shares internal provenance"):
        make_registry([
            case("internal", BenchmarkPartition.VALIDATION, "int", source_refs=("protocol://v1", "data://shared")),
            case("external", BenchmarkPartition.EXTERNAL_REPLICATION, "ext", owner="Lab B", source_refs=("protocol://v1", "data://shared", "data://decoy")),
        ])


def test_external_replication_distinct_ids_same_evidence_must_not_count_twice():
    """Negative control: two claimed independent labs share one declared result."""
    with pytest.raises(BenchmarkRegistryError, match="external replication"):
        make_registry([
            case(
                "external-lab-a", BenchmarkPartition.EXTERNAL_REPLICATION,
                "lab-a-lineage", owner="Lab A",
                source_refs=("protocol://public-v1", "data://identical-run"),
            ),
            case(
                "external-lab-b", BenchmarkPartition.EXTERNAL_REPLICATION,
                "lab-b-lineage", owner="Lab B",
                source_refs=("protocol://public-v1", "data://identical-run"),
            ),
        ])


def test_external_replications_can_share_public_protocol_but_not_outcome():
    registry = make_registry([
        case("lab-a", BenchmarkPartition.EXTERNAL_REPLICATION, "lineage-a",
             owner="Lab A", source_refs=("protocol://public-v1", "data://run-a")),
        case("lab-b", BenchmarkPartition.EXTERNAL_REPLICATION, "lineage-b",
             owner="Lab B", source_refs=("protocol://public-v1", "data://run-b")),
    ])
    assert len(registry.cases) == 2


def test_external_duplicate_outcome_with_decoy_is_rejected():
    with pytest.raises(BenchmarkRegistryError, match="shares external evidence"):
        make_registry([
            case("lab-a", BenchmarkPartition.EXTERNAL_REPLICATION, "lineage-a",
                 owner="Lab A", source_refs=("data://same-run",)),
            case("lab-b", BenchmarkPartition.EXTERNAL_REPLICATION, "lineage-b",
                 owner="Lab B", source_refs=("data://same-run", "data://decoy-run")),
        ])
