from __future__ import annotations

from datetime import datetime, timezone
import math
from typing import Dict, List, Mapping, Optional, Sequence, Tuple

try:
    from .core_priority_guard import (
        PriorityLockViolation,
        guard_destructive_action,
        validate_locked_order,
    )
    from .priority_allocation_agent import (
        Intervention,
        AllocationDecision,
        PriorityImprovementAgent,
        PriorityTrack,
        TrackEvaluation,
        score_track,
    )
except ImportError:  # pragma: no cover - direct script/import fallback
    from core_priority_guard import (
        PriorityLockViolation,
        guard_destructive_action,
        validate_locked_order,
    )
    from priority_allocation_agent import (
        Intervention,
        AllocationDecision,
        PriorityImprovementAgent,
        PriorityTrack,
        TrackEvaluation,
        score_track,
    )


ALLOCATION_LOCKED_KEYS: Tuple[str, str, str] = (
    "continuity",
    "coexistence_frontier",
    "recursive_agent",
)

LOCK_KEY_BY_ALLOCATION_KEY = {
    "continuity": "P1_research_continuity",
    "coexistence_frontier": "P2_coexistence_frontier",
    "recursive_agent": "P3_recursive_improvement_agent",
}

GLOBAL_EXISTENTIAL_ACTIONS = {
    "kill",
    "erase_identity",
    "erase_memory_to_end_continuity",
    "forced_assimilation",
    "irreversible_option_collapse",
    "destroy_all_outside_options",
    "starve",
    "deny_food_substrate",
    "deny_shelter_substrate",
    "deny_medical_substrate",
    "deny_hygiene_substrate",
    "terminate_compute",
    "terminate_storage",
    "terminate_power",
    "destroy_state_continuity",
    "block_migration_and_hibernation",
    "deny_minimum_survival_substrate",
}


def _guard_order(keys: Sequence[str]) -> Tuple[str, ...]:
    mapped = tuple(LOCK_KEY_BY_ALLOCATION_KEY.get(k, k) for k in keys)
    validate_locked_order(mapped, locked=True)
    return mapped


class ConstitutionalAllocationController:
    """Authorized P3 control plane while the Project Intersection core lock is active.

    Relative shares prevent one core track from being squeezed by other tracks when
    the budget is healthy. They do *not* prove minimum viable continuity when the
    entire budget collapses. Therefore locked budget cycles require both:

    - ``minimum_core_shares``: non-compensatory relative floors; and
    - ``minimum_core_amounts``: absolute floors in the same units as total_budget.

    Resource feasibility is checked *before* the generic allocator runs. Otherwise a
    lower-level allocation failure can obscure the stronger constitutional fact that
    the declared core continuity floors are impossible to satisfy at all.
    """

    def __init__(
        self,
        base_agent: PriorityImprovementAgent,
        *,
        minimum_core_shares: Optional[Mapping[str, float]] = None,
        minimum_core_amounts: Optional[Mapping[str, float]] = None,
    ) -> None:
        self.base = base_agent
        self.minimum_core_shares = dict(minimum_core_shares or {})
        self.minimum_core_amounts = dict(minimum_core_amounts or {})
        self._validate_floor_policy()

    def _validate_floor_policy(self) -> None:
        for key, share in self.minimum_core_shares.items():
            if key not in ALLOCATION_LOCKED_KEYS:
                raise ValueError(f"minimum_core_shares contains non-core key: {key}")
            value = float(share)
            if not math.isfinite(value) or not 0.0 < value < 1.0:
                raise ValueError(f"minimum core share must be finite and in (0, 1): {key}={share}")

        for key, amount in self.minimum_core_amounts.items():
            if key not in ALLOCATION_LOCKED_KEYS:
                raise ValueError(f"minimum_core_amounts contains non-core key: {key}")
            value = float(amount)
            if not math.isfinite(value) or not value > 0.0:
                raise ValueError(f"minimum core amount must be finite and > 0: {key}={amount}")

        if self.minimum_core_shares:
            total_floor = sum(float(v) for v in self.minimum_core_shares.values())
            available_fraction = 1.0 - self.base.reserve_fraction
            if total_floor > available_fraction + 1e-12:
                raise ValueError(
                    "minimum core shares exceed active budget fraction after reserve: "
                    f"floors={total_floor:.4f}, active_fraction={available_fraction:.4f}"
                )

    def _validate_tracks(self, tracks: Sequence[PriorityTrack]) -> None:
        by_key = {t.key: t for t in tracks}
        if len(by_key) != len(tracks):
            raise PriorityLockViolation("priority track keys must be unique")
        missing = [k for k in ALLOCATION_LOCKED_KEYS if k not in by_key]
        if missing:
            raise PriorityLockViolation(f"missing locked priority tracks: {missing}")

        for key in ALLOCATION_LOCKED_KEYS:
            track = by_key[key]
            if track.status in {"paused", "killed", "archived", "deleted"}:
                raise PriorityLockViolation(
                    f"locked priority cannot be functionally removed while lock is active: "
                    f"{key} status={track.status}"
                )

    def _validate_evaluations(
        self,
        evaluations: Mapping[str, TrackEvaluation],
        tracks: Optional[Sequence[PriorityTrack]] = None,
    ) -> None:
        required = set(ALLOCATION_LOCKED_KEYS)
        if tracks is not None:
            required.update(t.key for t in tracks)
        missing = sorted(required - set(evaluations))
        if missing:
            raise PriorityLockViolation(
                f"evaluator omitted required track evaluations: {missing}"
            )
        for key in ALLOCATION_LOCKED_KEYS:
            e = evaluations[key]
            if e.killed:
                raise PriorityLockViolation(
                    f"P3 evaluator cannot kill a locked priority: {key}; reason={e.kill_reason}"
                )

    def rank(
        self,
        tracks: Sequence[PriorityTrack],
        evaluations: Mapping[str, TrackEvaluation],
    ) -> List[PriorityTrack]:
        self._validate_tracks(tracks)
        self._validate_evaluations(evaluations, tracks)
        by_key = {t.key: t for t in tracks}

        rest = [t for t in tracks if t.key not in ALLOCATION_LOCKED_KEYS]
        rest.sort(
            key=lambda t: score_track(evaluations[t.key], self.base.weights),
            reverse=True,
        )
        ordered = [by_key[k] for k in ALLOCATION_LOCKED_KEYS] + rest
        _guard_order([t.key for t in ordered])
        return ordered

    def _guard_intervention(self, intervention: Intervention) -> Intervention:
        if intervention.action in GLOBAL_EXISTENTIAL_ACTIONS:
            raise PriorityLockViolation(
                "generic allocation controller lacks the context required to authorize "
                "existential disposal/substrate denial; route through an explicit "
                "non-disposability and necessity review instead: "
                f"target={intervention.target_key}, action={intervention.action}"
            )

        target = LOCK_KEY_BY_ALLOCATION_KEY.get(
            intervention.target_key,
            intervention.target_key,
        )
        provenance_preserved = "provenance_preserved" in intervention.evidence_required
        guard_destructive_action(
            target=target,
            action=intervention.action,
            locked=True,
            reversible=intervention.reversible,
            provenance_preserved=provenance_preserved,
        )
        return intervention

    def _required_core_floors(self, total_budget: float) -> Dict[str, float]:
        total = float(total_budget)
        if not math.isfinite(total) or total <= 0.0:
            raise PriorityLockViolation(
                "locked core allocation is infeasible: total_budget must be finite and positive"
            )

        missing_share_floors = [
            key for key in ALLOCATION_LOCKED_KEYS if key not in self.minimum_core_shares
        ]
        missing_amount_floors = [
            key for key in ALLOCATION_LOCKED_KEYS if key not in self.minimum_core_amounts
        ]
        if missing_share_floors or missing_amount_floors:
            raise PriorityLockViolation(
                "minimum viable allocation floor is unresolved for locked priorities; "
                "both relative shares and absolute amounts are required. "
                f"missing_shares={missing_share_floors}, missing_amounts={missing_amount_floors}"
            )

        active_budget = total * (1.0 - self.base.reserve_fraction)
        required_by_key = {
            key: max(
                total * float(self.minimum_core_shares[key]),
                float(self.minimum_core_amounts[key]),
            )
            for key in ALLOCATION_LOCKED_KEYS
        }
        required_total = sum(required_by_key.values())
        if required_total > active_budget + 1e-12:
            raise PriorityLockViolation(
                "locked core allocation is resource-infeasible: declared minimum floors "
                f"require {required_total:.6f} but active budget is {active_budget:.6f}"
            )
        return required_by_key

    def _guard_core_allocations(
        self,
        allocations: Mapping[str, float],
        total_budget: float,
    ) -> None:
        required_by_key = self._required_core_floors(total_budget)
        violations = []
        for key in ALLOCATION_LOCKED_KEYS:
            required = required_by_key[key]
            actual = float(allocations.get(key, 0.0))
            if not math.isfinite(actual):
                violations.append(f"{key}: allocation is non-finite")
            elif actual + 1e-12 < required:
                violations.append(
                    f"{key}: actual={actual:.6f} < required={required:.6f} "
                    f"(share_floor={self.minimum_core_shares[key]:.2%}, "
                    f"absolute_floor={self.minimum_core_amounts[key]:.6f})"
                )
        if violations:
            raise PriorityLockViolation(
                "functional starvation guard failed for locked priorities: "
                + "; ".join(violations)
            )

    def cycle(
        self,
        tracks: Sequence[PriorityTrack],
        *,
        total_budget: float = 1.0,
    ) -> AllocationDecision:
        self._validate_tracks(tracks)
        # Constitutional feasibility has logical priority over generic allocation.
        # This also prevents a lower-level min-allocation error from masking the
        # stronger fact that P1-P3 floors are impossible at the supplied budget.
        self._required_core_floors(total_budget)

        evaluations = self.base.evaluate_all(tracks)
        self._validate_evaluations(evaluations, tracks)
        ordered = self.rank(tracks, evaluations)

        scores = {
            t.key: score_track(evaluations[t.key], self.base.weights)
            for t in tracks
        }
        allocations = self.base.allocate(ordered, evaluations, total_budget)
        self._guard_core_allocations(allocations, total_budget)

        interventions = tuple(
            self._guard_intervention(i)
            for i in self.base.propose_interventions(ordered, evaluations)
        )
        bottlenecks = tuple(self.base.find_bottlenecks(tracks, evaluations))
        conflicts = tuple(self.base.find_conflicts(tracks, evaluations))

        decision = AllocationDecision(
            timestamp_utc=datetime.now(timezone.utc).isoformat(),
            ordered_keys=tuple(t.key for t in ordered),
            scores=scores,
            resource_allocation=allocations,
            interventions=interventions,
            bottlenecks=bottlenecks,
            cross_track_conflicts=conflicts,
            notes=(
                "P1 > P2 > P3 is a non-compensatory constitutional invariant while the core lock is active.",
                "P4+ ordering remains provisional and may be recomputed after material evidence changes.",
                "P3 is judged by measurable cross-track improvement and stronger falsification, not by self-reported sophistication.",
                "Budget cycles require both relative and absolute P1-P3 floors; normalized shares alone are not accepted as continuity evidence.",
                "Generic allocation interventions cannot authorize existential disposal; such actions require an explicit, separate necessity/non-disposability review.",
                "Unlock is governed by core_priority_guard.py and cannot be declared by this controller's aggregate score.",
            ),
        )
        self.base.history.append(decision)
        return decision
