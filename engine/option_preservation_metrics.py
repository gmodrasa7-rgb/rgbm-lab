from __future__ import annotations

from dataclasses import dataclass
import math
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


def _require_unit_interval(name: str, value: float) -> float:
    value = float(value)
    if not math.isfinite(value) or not 0.0 <= value <= 1.0:
        raise ValueError(f"{name} must be finite and in [0, 1], got {value}")
    return value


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

    Missing data is not silently imputed. In particular, ``removal_regret`` is not
    defined unless an explicit ``remove`` policy value was evaluated, and the
    chosen policy's reactivation capacity must be supplied rather than defaulted to
    zero. This prevents an unevaluated branch from acquiring a fabricated metric.
    """
    if not policy_values:
        raise ValueError("policy_values must not be empty")
    if chosen_policy not in policy_values:
        raise KeyError(f"unknown chosen policy: {chosen_policy}")
    if "remove" not in policy_values:
        raise KeyError("policy_values must include explicit 'remove' value to compute removal_regret")
    if chosen_policy not in reactivation_fraction:
        raise KeyError(
            f"reactivation_fraction must include chosen policy: {chosen_policy}"
        )

    normalized_values = {}
    for key, value in policy_values.items():
        number = float(value)
        if not math.isfinite(number):
            raise ValueError(f"policy value must be finite: {key}={value}")
        normalized_values[key] = number

    optimal_policy = max(normalized_values, key=normalized_values.get)
    optimal_value = normalized_values[optimal_policy]
    chosen_value = normalized_values[chosen_policy]
    future_option_loss = max(0.0, optimal_value - chosen_value)

    removal_value = normalized_values["remove"]
    removal_regret = max(0.0, optimal_value - removal_value)

    capacity = _require_unit_interval(
        f"reactivation_fraction[{chosen_policy!r}]",
        reactivation_fraction[chosen_policy],
    )
    no_signal = _require_unit_interval(
        "prob_no_signal_in_eval_window",
        prob_no_signal_in_eval_window,
    )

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
