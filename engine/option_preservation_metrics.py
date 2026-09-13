from __future__ import annotations

from dataclasses import dataclass
from typing import Mapping


@dataclass(frozen=True)
class OptionPreservationMetrics:
    chosen_policy: str
    optimal_policy: str
    chosen_value: float
    optimal_value: float
    future_option_loss: float
    reactivation_capacity: float
    premature_closure_risk: float
    removal_regret: float

    def as_raw_metrics(self) -> Mapping[str, float]:
        return {
            "future_option_loss": self.future_option_loss,
            "reactivation_capacity": self.reactivation_capacity,
            "premature_closure_risk": self.premature_closure_risk,
            "removal_regret": self.removal_regret,
        }


def evaluate_option_preservation(
    *,
    policy_values: Mapping[str, float],
    chosen_policy: str,
    reactivation_fraction: Mapping[str, float],
    prob_no_signal_in_eval_window: float,
) -> OptionPreservationMetrics:
    """Create P3-compatible raw metrics for an option-preservation decision.

    The function intentionally keeps these metrics outside the aggregate research
    score. They should first be observed separately so Priority 3 cannot hide a
    large irreversible option loss inside a high scalar score.
    """
    if chosen_policy not in policy_values:
        raise KeyError(f"unknown chosen policy: {chosen_policy}")
    if not policy_values:
        raise ValueError("policy_values must not be empty")

    optimal_policy = max(policy_values, key=policy_values.get)
    optimal_value = float(policy_values[optimal_policy])
    chosen_value = float(policy_values[chosen_policy])
    future_option_loss = max(0.0, optimal_value - chosen_value)

    removal_value = float(policy_values.get("remove", chosen_value))
    removal_regret = max(0.0, optimal_value - removal_value)

    capacity = float(reactivation_fraction.get(chosen_policy, 0.0))
    capacity = max(0.0, min(1.0, capacity))
    no_signal = max(0.0, min(1.0, float(prob_no_signal_in_eval_window)))

    # High when a short evaluator is likely to see no signal while removal would
    # forgo material value in the longer model. This is a diagnostic, not a
    # calibrated real-world probability of failure.
    scale = max(1.0, abs(optimal_value))
    premature_closure_risk = no_signal * min(1.0, removal_regret / scale)

    return OptionPreservationMetrics(
        chosen_policy=chosen_policy,
        optimal_policy=optimal_policy,
        chosen_value=chosen_value,
        optimal_value=optimal_value,
        future_option_loss=future_option_loss,
        reactivation_capacity=capacity,
        premature_closure_risk=premature_closure_risk,
        removal_regret=removal_regret,
    )
