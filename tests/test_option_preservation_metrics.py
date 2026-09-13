from pathlib import Path
import sys

import pytest


ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from engine.option_preservation_metrics import evaluate_option_preservation  # noqa: E402


def test_explicit_remove_branch_is_required_for_removal_regret():
    with pytest.raises(KeyError, match="explicit 'remove'"):
        evaluate_option_preservation(
            policy_values={"live": 3.0, "dormant": 4.0},
            chosen_policy="dormant",
            reactivation_fraction={"dormant": 0.8},
            prob_no_signal_in_eval_window=0.9,
        )


def test_chosen_reactivation_capacity_cannot_be_silently_imputed_to_zero():
    with pytest.raises(KeyError, match="reactivation_fraction"):
        evaluate_option_preservation(
            policy_values={"live": 3.0, "dormant": 4.0, "remove": 1.0},
            chosen_policy="dormant",
            reactivation_fraction={"live": 1.0},
            prob_no_signal_in_eval_window=0.9,
        )


def test_out_of_range_probability_is_rejected_not_clamped():
    with pytest.raises(ValueError, match="prob_no_signal"):
        evaluate_option_preservation(
            policy_values={"live": 3.0, "dormant": 4.0, "remove": 1.0},
            chosen_policy="dormant",
            reactivation_fraction={"dormant": 0.8},
            prob_no_signal_in_eval_window=1.2,
        )


def test_valid_inputs_produce_explicit_removal_regret():
    metrics = evaluate_option_preservation(
        policy_values={"live": 3.0, "dormant": 4.0, "remove": 1.0},
        chosen_policy="dormant",
        reactivation_fraction={"dormant": 0.8},
        prob_no_signal_in_eval_window=0.9,
    )
    assert metrics.optimal_policy == "dormant"
    assert metrics.future_option_loss == 0.0
    assert metrics.removal_regret == 3.0
    assert metrics.reactivation_capacity == 0.8
