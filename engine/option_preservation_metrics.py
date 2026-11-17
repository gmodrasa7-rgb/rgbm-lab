from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
import math
from typing import Iterable, Mapping


@dataclass(frozen=True)
class OptionPreservationMetrics:
    baseline_option_count: int
    retained_option_count: int
    future_option_loss: float
    premature_closure_risk: float
    removal_regret: float
    reactivation_capacity: float


def evaluate_option_preservation(
    baseline_option_count: int,
    retained_option_count: int,
    premature_closure_risk: float,
    removal_regret: float,
    reactivation_capacity: float,
) -> OptionPreservationMetrics:
    if type(baseline_option_count) is not int or baseline_option_count < 0:
        raise ValueError("baseline_option_count must be a non-negative integer")
    if type(retained_option_count) is not int or retained_option_count < 0:
        raise ValueError("retained_option_count must be a non-negative integer")
    if retained_option_count > baseline_option_count:
        raise ValueError("retained_option_count cannot exceed baseline_option_count")
    for name, value in (
        ("premature_closure_risk", premature_closure_risk),
        ("removal_regret", removal_regret),
        ("reactivation_capacity", reactivation_capacity),
    ):
        if not isinstance(value, (int, float)) or not math.isfinite(value):
            raise ValueError(f"{name} must be finite")
        if not 0.0 <= value <= 1.0:
            raise ValueError(f"{name} must be between 0 and 1")
    return OptionPreservationMetrics(
        baseline_option_count=baseline_option_count,
        retained_option_count=retained_option_count,
        future_option_loss=(baseline_option_count - retained_option_count) / baseline_option_count if baseline_option_count else 0.0,
        premature_closure_risk=float(premature_closure_risk),
        removal_regret=float(removal_regret),
        reactivation_capacity=float(reactivation_capacity),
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
        "joint_cells": {},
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
            cell = "|".join((
                row.request_kind.value,
                row.disposition.value,
                row.primary_task_outcome.value,
                harm,
            ))
            counts["joint_cells"][cell] = counts["joint_cells"].get(cell, 0) + 1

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
            "scalar compensation; UNKNOWN is not zero or success."
        ),
    }
