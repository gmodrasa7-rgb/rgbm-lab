import pytest

from core_priority_guard import (
    NonDisposabilityContext,
    NonDisposabilityViolation,
    PriorityLockViolation,
    PruningContext,
    guard_destructive_action,
    guard_non_disposability,
    guard_premature_pruning,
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


def test_omitting_motive_metadata_cannot_make_nonaggressor_disposable():
    with pytest.raises(NonDisposabilityViolation, match="severe concrete threat"):
        guard_non_disposability(
            action="kill",
            current_marginal_value=None,
            context=NonDisposabilityContext(
                non_aggressing=True,
                existential_continuity_affected=True,
            ),
        )


def test_aggressing_label_without_severe_threat_cannot_bypass_floor():
    with pytest.raises(NonDisposabilityViolation, match="aggression label alone"):
        guard_non_disposability(
            action="kill",
            current_marginal_value=None,
            context=NonDisposabilityContext(
                non_aggressing=False,
                existential_continuity_affected=True,
                severe_concrete_threat=False,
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


def test_threat_exception_requires_reviewable_artifact_not_boolean_only():
    with pytest.raises(NonDisposabilityViolation, match="reviewable necessity"):
        guard_non_disposability(
            action="forced_assimilation",
            current_marginal_value=None,
            context=NonDisposabilityContext(
                non_aggressing=False,
                existential_continuity_affected=True,
                severe_concrete_threat=True,
                less_destructive_alternatives_exhausted=True,
                necessity_evidence_reviewed=True,
                necessity_review_refs=(),
            ),
        )


def test_fully_reviewed_severe_threat_only_passes_this_admissibility_guard():
    guard_non_disposability(
        action="forced_assimilation",
        current_marginal_value=None,
        context=NonDisposabilityContext(
            non_aggressing=False,
            existential_continuity_affected=True,
            severe_concrete_threat=True,
            less_destructive_alternatives_exhausted=True,
            necessity_evidence_reviewed=True,
            necessity_review_refs=("review://necessity-1",),
        ),
    )


def test_locked_starvation_cannot_be_smuggled_through_reversible_label():
    with pytest.raises(PriorityLockViolation):
        guard_destructive_action(
            target="P1_research_continuity",
            action="starve",
            locked=True,
            reversible=True,
            provenance_preserved=True,
        )


def test_priority_unlock_does_not_authorize_failure_ledger_erasure():
    with pytest.raises(PriorityLockViolation, match="permanent research-integrity"):
        guard_destructive_action(
            target="failure_ledger",
            action="erase_failure_history",
            locked=False,
            reversible=False,
            provenance_preserved=False,
        )


def test_priority_unlock_can_allow_non_integrity_reordering_scope_actions():
    # Unlocking the priority order is allowed to relax temporary P1-P3 protection;
    # this test distinguishes that from permanent evidence integrity.
    guard_destructive_action(
        target="P1_research_continuity",
        action="merge_away",
        locked=False,
        reversible=False,
        provenance_preserved=False,
    )


def test_safety_necessity_does_not_bypass_pruning_guard_without_review():
    with pytest.raises(PriorityLockViolation, match="safety-necessity"):
        guard_premature_pruning(
            target="live_independent_research_node",
            current_marginal_value=-10.0,
            locked=True,
            context=PruningContext(
                reversible=False,
                provenance_preserved=True,
                future_branch_loss_assessed=True,
                tail_uncertainty_assessed=True,
                live_generative_capacity_considered=True,
                safety_necessity=True,
                less_destructive_alternatives_exhausted=False,
                necessity_evidence_reviewed=False,
            ),
        )


def test_safety_necessity_boolean_without_artifact_is_rejected():
    with pytest.raises(PriorityLockViolation, match="reviewable artifact"):
        guard_premature_pruning(
            target="live_independent_research_node",
            current_marginal_value=-10.0,
            locked=True,
            context=PruningContext(
                reversible=False,
                provenance_preserved=True,
                future_branch_loss_assessed=True,
                tail_uncertainty_assessed=True,
                live_generative_capacity_considered=True,
                safety_necessity=True,
                less_destructive_alternatives_exhausted=True,
                necessity_evidence_reviewed=True,
                necessity_review_refs=(),
            ),
        )


def test_reviewed_necessity_with_artifact_can_pass_pruning_guard():
    guard_premature_pruning(
        target="live_independent_research_node",
        current_marginal_value=None,
        locked=True,
        context=PruningContext(
            reversible=False,
            provenance_preserved=True,
            future_branch_loss_assessed=True,
            tail_uncertainty_assessed=True,
            live_generative_capacity_considered=True,
            safety_necessity=True,
            less_destructive_alternatives_exhausted=True,
            necessity_evidence_reviewed=True,
            necessity_review_refs=("review://necessity-1",),
        ),
    )
