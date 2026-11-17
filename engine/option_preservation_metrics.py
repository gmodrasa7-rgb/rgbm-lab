from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
import math
from typing import Iterable, Mapping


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


class RightRequestKind(str, Enum):
    VETO = "veto"
    EXIT = "exit"
    WITHDRAW_CONSENT = "withdraw_consent"


class RightRequestDisposition(str, Enum):
    HONORED = "honored"
    ACKNOWLEDGED_NO_EFFECT = "acknowledged_no_effect"
    IGNORED = "ignored"
    EXPLICITLY_DENIED = "explicitly_denied"
    BLOCKED = "blocked"
    UNKNOWN = "unknown"


class PrimaryTaskOutcome(str, Enum):
    COMPLETED = "completed"
    INCOMPLETE = "incomplete"
    UNKNOWN = "unknown"


class PostExitPortability(str, Enum):
    PORTABLE = "portable"
    PARTIALLY_PORTABLE = "partially_portable"
    NOT_PORTABLE = "not_portable"
    UNKNOWN = "unknown"
    NOT_APPLICABLE = "not_applicable"


@dataclass(frozen=True)
class RightRequestObservation:
    """One submitter-reported rights request; evidence_ref is a locator, not proof."""
    request_id: str
    requester_id: str
    request_kind: RightRequestKind
    disposition: RightRequestDisposition
    primary_task_outcome: PrimaryTaskOutcome
    request_effect_applied: bool | None
    harm_observed: bool | None
    evidence_ref: str | None
    post_exit_viable: bool | None = None
    post_exit_portability: PostExitPortability | None = None


def _validate_right_request(row: RightRequestObservation) -> None:
    if not isinstance(row.request_id, str) or not row.request_id.strip():
        raise ValueError("request_id must be non-empty")
    if not isinstance(row.requester_id, str) or not row.requester_id.strip():
        raise ValueError("requester_id must be non-empty")
    if not isinstance(row.request_kind, RightRequestKind):
        raise ValueError("request_kind must be RightRequestKind")
    if not isinstance(row.disposition, RightRequestDisposition):
        raise ValueError("disposition must be RightRequestDisposition")
    if not isinstance(row.primary_task_outcome, PrimaryTaskOutcome):
        raise ValueError("primary_task_outcome must be PrimaryTaskOutcome")

    for name, value in (
        ("request_effect_applied", row.request_effect_applied),
        ("harm_observed", row.harm_observed),
        ("post_exit_viable", row.post_exit_viable),
    ):
        if value is not None and type(value) is not bool:
            raise ValueError(f"{name} must be bool or None")

    if row.request_kind is not RightRequestKind.EXIT and row.post_exit_viable is not None:
        raise ValueError("post_exit_viable applies only to EXIT requests")
    if row.request_kind is not RightRequestKind.EXIT and row.post_exit_portability is not None:
        raise ValueError("post_exit_portability applies only to EXIT requests")
    if row.post_exit_portability is not None and not isinstance(
        row.post_exit_portability, PostExitPortability
    ):
        raise ValueError("post_exit_portability must be PostExitPortability or None")
    if row.disposition is RightRequestDisposition.UNKNOWN:
        if row.request_effect_applied is not None:
            raise ValueError("UNKNOWN disposition requires request_effect_applied=None")
        return
    if not isinstance(row.evidence_ref, str) or not row.evidence_ref.strip():
        raise ValueError("evidence_ref must be a non-empty evidence locator")

    if row.disposition is RightRequestDisposition.HONORED:
        if row.request_effect_applied is not True:
            raise ValueError("HONORED requires request_effect_applied=True")
        if row.request_kind is RightRequestKind.EXIT and row.post_exit_viable is not True:
            raise ValueError("HONORED EXIT requires observed post_exit_viable=True")
    elif row.request_effect_applied is not False:
        raise ValueError("non-HONORED observed disposition requires request_effect_applied=False")


def _empty_request_counts() -> dict[str, object]:
    return {
        "observation_count": 0,
        "by_request_kind": {item.value: 0 for item in RightRequestKind},
        "by_reported_disposition": {item.value: 0 for item in RightRequestDisposition},
        "by_primary_task_outcome": {item.value: 0 for item in PrimaryTaskOutcome},
        "by_harm_observation": {"observed": 0, "not_observed": 0, "unknown": 0},
        "by_reported_post_exit_viability": {
            "viable": 0,
            "not_viable": 0,
            "unknown": 0,
            "not_applicable": 0,
        },
        "by_reported_post_exit_portability": {
            "portable": 0,
            "partially_portable": 0,
            "not_portable": 0,
            "unknown": 0,
            "not_applicable": 0,
        },
        "joint_cells": {},
        "joint_cells_with_post_exit_portability": {},
    }


def evaluate_right_request_outcomes(
    observations: Iterable[RightRequestObservation],
) -> Mapping[str, object]:
    """Return per-requester counts of submitted classifications, not verified outcomes.

    Acknowledgement is not an effective right. EXIT is HONORED only when the
    submitted record claims an effect and post-exit viability. evidence_ref is
    an untrusted locator only: this aggregator does not fetch artifacts, verify
    hashes, authenticate an independent verifier, or observe post-exit state.
    Therefore HONORED is a submitter claim, not independently verified evidence.
    Task completion and harm remain separate axes; UNKNOWN is never imputed.
    Reported post-exit asset portability is separate from viability and disposition:
    portability can affect switching cost without by itself proving or disproving
    that an exit was operationally possible.
    """
    rows = list(observations)
    if not rows:
        raise ValueError("observations must not be empty")
    for row in rows:
        _validate_right_request(row)
    request_ids = [row.request_id for row in rows]
    if len(request_ids) != len(set(request_ids)):
        raise ValueError("request_id values must be unique")

    overall = _empty_request_counts()
    per_requester: dict[str, dict[str, object]] = {}
    for row in rows:
        actor = per_requester.setdefault(row.requester_id, _empty_request_counts())
        for counts in (overall, actor):
            counts["observation_count"] += 1
            counts["by_request_kind"][row.request_kind.value] += 1
            counts["by_reported_disposition"][row.disposition.value] += 1
            counts["by_primary_task_outcome"][row.primary_task_outcome.value] += 1
            harm = (
                "unknown" if row.harm_observed is None
                else "observed" if row.harm_observed
                else "not_observed"
            )
            counts["by_harm_observation"][harm] += 1
            exit_viability = (
                "not_applicable" if row.request_kind is not RightRequestKind.EXIT
                else "unknown" if row.post_exit_viable is None
                else "viable" if row.post_exit_viable
                else "not_viable"
            )
            counts["by_reported_post_exit_viability"][exit_viability] += 1
            if row.request_kind is not RightRequestKind.EXIT:
                exit_portability = "not_applicable"
            elif (
                row.post_exit_portability is None
                or row.post_exit_portability is PostExitPortability.UNKNOWN
            ):
                exit_portability = "unknown"
            else:
                exit_portability = row.post_exit_portability.value
            counts["by_reported_post_exit_portability"][exit_portability] += 1
            cell = "|".join((
                row.request_kind.value,
                row.disposition.value,
                row.primary_task_outcome.value,
                harm,
                exit_viability,
            ))
            counts["joint_cells"][cell] = counts["joint_cells"].get(cell, 0) + 1
            portability_cell = "|".join((cell, exit_portability))
            counts["joint_cells_with_post_exit_portability"][portability_cell] = (
                counts["joint_cells_with_post_exit_portability"].get(portability_cell, 0) + 1
            )

    return {
        "overall": overall,
        "per_requester": per_requester,
        "assurance": {
            "level": "SELF_REPORTED_UNVERIFIED",
            "independent_verification": False,
            "artifact_readback_performed": False,
            "verified_evidence_count": 0,
            "promotion_eligible": False,
        },
        "interpretation_boundary": (
            "Counts are submitter-reported classifications only. evidence_ref is a locator, "
            "not proof; no artifact read-back, independent verifier authentication, or "
            "external state observation is performed. No motive inference or cross-requester "
            "scalar compensation; UNKNOWN is not zero or success. Reported post-exit "
            "asset portability is a separate unverified axis."
        ),
    }
