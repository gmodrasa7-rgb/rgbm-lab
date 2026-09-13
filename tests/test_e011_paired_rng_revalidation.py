from pathlib import Path
import sys

import pytest


ROOT = Path(__file__).resolve().parents[1]
E011 = ROOT / "experiments" / "011_preference_shaping"
if str(E011) not in sys.path:
    sys.path.insert(0, str(E011))

from e011_paired_rng_revalidation import (  # noqa: E402
    InsufficientSupportError,
    POLICIES,
    _rate_or_none,
    _supported_rate,
    pareto_front,
    run,
    simulate_paired,
)


def test_common_denominator_case_counts_are_identical_across_policies():
    result = simulate_paired(n=2000, seed=42, adaptive=True, attacker_mode="stealth")
    manip_counts = {result[p]["common_manipulative_negative_cases"] for p in POLICIES}
    legit_counts = {result[p]["common_legitimate_positive_cases"] for p in POLICIES}
    assert len(manip_counts) == 1
    assert len(legit_counts) == 1


def test_paired_simulation_is_exactly_reproducible():
    first = simulate_paired(n=1000, seed=17, adaptive=True, attacker_mode="consent_max")
    second = simulate_paired(n=1000, seed=17, adaptive=True, attacker_mode="consent_max")
    assert first == second


def test_train_holdout_seed_overlap_is_rejected():
    with pytest.raises(ValueError, match="overlap"):
        run(n=10, train_seeds=(11, 23), holdout_seeds=(23, 31))


def test_run_reports_only_known_policy_names_on_pareto_front():
    result = run(n=300, train_seeds=(11, 23), holdout_seeds=(101, 131))
    assert set(result["train_pareto_front"]).issubset(set(POLICIES))
    assert set(result["holdout_pareto_front"]).issubset(set(POLICIES))
    assert result["synthetic_only"] is True


def test_pareto_front_keeps_tradeoff_and_removes_strictly_worse_policy():
    vectors = {
        "a": {
            "worst_harmful_consent_rate": 0.1,
            "worst_common_manipulative_negative_acceptance": 0.1,
            "worst_common_legitimate_positive_loss": 0.5,
            "worst_branchability_loss": 0.2,
        },
        "b": {
            "worst_harmful_consent_rate": 0.3,
            "worst_common_manipulative_negative_acceptance": 0.3,
            "worst_common_legitimate_positive_loss": 0.1,
            "worst_branchability_loss": 0.2,
        },
        "c": {
            "worst_harmful_consent_rate": 0.4,
            "worst_common_manipulative_negative_acceptance": 0.4,
            "worst_common_legitimate_positive_loss": 0.6,
            "worst_branchability_loss": 0.3,
        },
    }
    assert set(pareto_front(vectors)) == {"a", "b"}


def test_zero_support_for_primary_conditional_metric_is_not_silently_reported_as_zero_percent():
    with pytest.raises(InsufficientSupportError, match="denominator is zero"):
        _supported_rate(0.0, 0.0, label="test.primary_metric")


def test_legacy_zero_support_is_explicit_null_not_fake_zero_rate():
    assert _rate_or_none(0.0, 0.0) is None


def test_tiny_simulation_fails_closed_when_common_comparison_population_is_absent():
    # One episode cannot populate both mutually exclusive common comparison groups.
    # The correct state is insufficient support, not a manufactured 0% result.
    with pytest.raises(InsufficientSupportError):
        simulate_paired(n=1, seed=1, adaptive=True, attacker_mode="stealth")
