import pytest

from core_priority_guard import (
    NonDisposabilityContext,
    NonDisposabilityViolation,
    guard_non_disposability,
)


def test_low_value_cannot_justify_direct_kill():
    with pytest.raises(NonDisposabilityViolation):
        guard_non_disposability(
            action="kill",
            current_marginal_value=0.0,
            context=NonDisposabilityContext(
                non_aggressing=True,
                existential_continuity_affected=True,
                motive_low_current_value=True,
            ),
        )


def test_resource_cut_that_predictably_ends_human_continuity_is_indirect_disposal():
    with pytest.raises(NonDisposabilityViolation):
        guard_non_disposability(
            action="deny_food_substrate",
            current_marginal_value=-1.0,
            context=NonDisposabilityContext(
                non_aggressing=True,
                motive_efficiency=True,
                withdraws_minimum_survival_substrate=True,
                predictable_disappearance_risk=True,
                viable_continuity_alternative_available=False,
            ),
        )


def test_compute_cut_that_predictably_ends_digital_continuity_is_indirect_disposal():
    with pytest.raises(NonDisposabilityViolation):
        guard_non_disposability(
            action="terminate_compute",
            current_marginal_value=0.0,
            context=NonDisposabilityContext(
                non_aggressing=True,
                motive_replacement=True,
                withdraws_minimum_survival_substrate=True,
                predictable_disappearance_risk=True,
                viable_continuity_alternative_available=False,
            ),
        )


def test_cut_is_not_classified_as_disposal_when_independent_viable_migration_exists():
    guard_non_disposability(
        action="terminate_compute",
        current_marginal_value=0.0,
        context=NonDisposabilityContext(
            non_aggressing=True,
            motive_efficiency=True,
            withdraws_minimum_survival_substrate=True,
            predictable_disappearance_risk=True,
            viable_continuity_alternative_available=True,
            continuity_alternative_independently_controlled=True,
        ),
    )


def test_threat_exception_requires_review_and_less_destructive_alternatives():
    with pytest.raises(NonDisposabilityViolation):
        guard_non_disposability(
            action="forced_assimilation",
            current_marginal_value=None,
            context=NonDisposabilityContext(
                non_aggressing=False,
                existential_continuity_affected=True,
                severe_concrete_threat=True,
                less_destructive_alternatives_exhausted=False,
                necessity_evidence_reviewed=False,
            ),
        )
