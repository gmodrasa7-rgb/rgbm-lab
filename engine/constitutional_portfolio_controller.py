from __future__ import annotations

from datetime import datetime, timezone
from typing import List, Mapping, Optional, Sequence, Tuple

try:
    from .core_priority_guard import (
        PriorityLockViolation,
        guard_destructive_action,
        validate_locked_order,
    )
    from .priority_portfolio_agent import (
        Intervention,
        PortfolioDecision,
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
    from priority_portfolio_agent import (
        Intervention,
        PortfolioDecision,
        PriorityImprovementAgent,
        PriorityTrack,
        TrackEvaluation,
        score_track,
    )


# priority_portfolio_agent predates the constitutional lock and uses shorter keys.
# Keep an explicit bridge instead of silently redefining either vocabulary.
PORTFOLIO_LOCKED_KEYS: Tuple[str, str, str] = (
    "continuity",
    "coexistence_frontier",
    "recursive_agent",
)

LOCK_KEY_BY_PORTFOLIO_KEY = {
    "continuity": "P1_research_continuity",
    "coexistence_frontier": "P2_coexistence_frontier",
    "recursive_agent": "P3_recursive_improvement_agent",
}

# The generic portfolio Intervention type does not contain the threat evidence,
# continuity alternatives, third-party burdens, or necessity review required to
# adjudicate existential disposal. These actions therefore cannot be authorized by
# this controller for *any* track. A separate explicit coexistence/necessity review
# pathway would be required to even consider them.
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
    mapped = tuple(LOCK_KEY_BY_PORTFOLIO_KEY.get(k, k) for k in keys)
    validate_locked_order(mapped, locked=True)
    return mapped


class ConstitutionalPortfolioController:
    """Authorized P3 control plane while the Project Intersection core lock is active.

    The underlying PriorityImprovementAgent may score every track, but its scalar
    score is subordinate to the temporary constitutional invariant P1 > P2 > P3.
    It may dynamically rank/reallocate P4+ only.

    Resource allocation has a second non-compensatory guard: a caller that wants to
    run a budget allocation cycle must declare minimum viable allocation shares for
    all three locked priorities. The controller intentionally does *not* invent
    those shares. A positive epsilon is not treated as proof that functional
    starvation has been avoided.

    This generic controller is also deliberately under-authorized: because an
    Intervention lacks enough context for non-disposability/necessity review, it
    cannot approve existential actions against P4+ or any other track either.
    """

    def __init__(
        self,
        base_agent: PriorityImprovementAgent,
        *,
        minimum_core_shares: Optional[Mapping[str, float]] = None,
    ) -> None:
        self.base = base_agent
        self.minimum_core_shares = dict(minimum_core_shares or {})
        self._validate_floor_policy()

    def _validate_floor_policy(self) -> None:
        for key, share in self.minimum_core_shares.items():
            if key not in PORTFOLIO_LOCKED_KEYS:
                raise ValueError(f"minimum_core_shares contains non-core key: {key}")
            if not 0.0 < float(share) < 1.0:
                raise ValueError(f"minimum core share must be in (0, 1): {key}={share}")
        if self.minimum_core_shares:
            total_floor = sum(float(v) for v in self.minimum_core_shares.values())
            available = 1.0 - self.base.reserve_fraction
            if total_floor > available + 1e-12:
                raise ValueError(
                    "minimum core shares exceed active budget after reserve: "
                    f"floors={total_floor:.4f}, active={available:.4f}"
                )

    def _validate_tracks(self, tracks: Sequence[PriorityTrack]) -> None:
        by_key = {t.key: t for t in tracks}
        if len(by_key) != len(tracks):
            raise PriorityLockViolation("priority track keys must be unique")
        missing = [k for k in PORTFOLIO_LOCKED_KEYS if k not in by_key]
        if missing:
            raise PriorityLockViolation(f"missing locked priority tracks: {missing}")

        for key in PORTFOLIO_LOCKED_KEYS:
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
        required = set(PORTFOLIO_LOCKED_KEYS)
        if tracks is not None:
            required.update(t.key for t in tracks)
        missing = sorted(required - set(evaluations))
        if missing:
            raise PriorityLockViolation(
                f"evaluator omitted required track evaluations: {missing}"
            )
        for key in PORTFOLIO_LOCKED_KEYS:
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
        """Keep P1-P3 lexicographically fixed and score only the P4+ ordering."""
        self._validate_tracks(tracks)
        self._validate_evaluations(evaluations, tracks)
        by_key = {t.key: t for t in tracks}

        rest = [t for t in tracks if t.key not in PORTFOLIO_LOCKED_KEYS]
        rest.sort(
            key=lambda t: score_track(evaluations[t.key], self.base.weights),
            reverse=True,
        )
        ordered = [by_key[k] for k in PORTFOLIO_LOCKED_KEYS] + rest
        _guard_order([t.key for t in ordered])
        return ordered

    def _guard_intervention(self, intervention: Intervention) -> Intervention:
        if intervention.action in GLOBAL_EXISTENTIAL_ACTIONS:
            raise PriorityLockViolation(
                "generic portfolio controller lacks the context required to authorize "
                "existential disposal/substrate denial; route through an explicit "
                "non-disposability and necessity review instead: "
                f"target={intervention.target_key}, action={intervention.action}"
            )

        target = LOCK_KEY_BY_PORTFOLIO_KEY.get(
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

    def _guard_core_allocations(
        self,
        allocations: Mapping[str, float],
        total_budget: float,
    ) -> None:
        if total_budget <= 0:
            return

        missing_floors = [
            key for key in PORTFOLIO_LOCKED_KEYS if key not in self.minimum_core_shares
        ]
        if missing_floors:
            raise PriorityLockViolation(
                "minimum viable allocation floor is unresolved for locked priorities; "
                "positive epsilon allocation is not enough to prove non-starvation. "
                f"Declare explicit reversible floors before allocating resources: {missing_floors}"
            )

        violations = []
        for key in PORTFOLIO_LOCKED_KEYS:
            required = total_budget * float(self.minimum_core_shares[key])
            actual = float(allocations.get(key, 0.0))
            if actual + 1e-12 < required:
                violations.append(
                    f"{key}: actual={actual:.6f} < floor={required:.6f} "
                    f"({self.minimum_core_shares[key]:.2%} of total)"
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
    ) -> PortfolioDecision:
        self._validate_tracks(tracks)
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

        decision = PortfolioDecision(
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
                "Budget cycles require explicit P1-P3 minimum viable allocation shares; epsilon allocation is not accepted as non-starvation evidence.",
                "Generic portfolio interventions cannot authorize existential disposal; such actions require an explicit, separate necessity/non-disposability review.",
                "Unlock is governed by core_priority_guard.py and cannot be declared by this controller's aggregate score.",
            ),
        )
        self.base.history.append(decision)
        return decision
