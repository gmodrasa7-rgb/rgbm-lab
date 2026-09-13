from __future__ import annotations

from dataclasses import replace
from typing import Dict, List, Mapping, Sequence, Tuple

try:
    from .core_priority_guard import (
        LOCKED_ORDER,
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
        LOCKED_ORDER,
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


def _guard_order(keys: Sequence[str]) -> Tuple[str, ...]:
    mapped = tuple(LOCK_KEY_BY_PORTFOLIO_KEY.get(k, k) for k in keys)
    validate_locked_order(mapped, locked=True)
    return mapped


class ConstitutionalPortfolioController:
    """Authorized P3 control plane while the Project Intersection core lock is active.

    The underlying PriorityImprovementAgent may score every track, but its scalar
    score is subordinate to the temporary constitutional invariant P1 > P2 > P3.
    It may dynamically rank/reallocate P4+ only.

    This wrapper exists because compensatory aggregate optimization is exactly the
    failure mode the lock is designed to prevent: no gain elsewhere can compensate
    for deleting, starving, merging-away, or silently redefining the substrate that
    keeps P1-P3 and their correction/provenance lineage alive.
    """

    def __init__(self, base_agent: PriorityImprovementAgent) -> None:
        self.base = base_agent

    def _validate_tracks(self, tracks: Sequence[PriorityTrack]) -> None:
        by_key = {t.key: t for t in tracks}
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
    ) -> None:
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
        self._validate_evaluations(evaluations)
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
        target = LOCK_KEY_BY_PORTFOLIO_KEY.get(intervention.target_key, intervention.target_key)
        provenance_preserved = "provenance_preserved" in intervention.evidence_required
        guard_destructive_action(
            target=target,
            action=intervention.action,
            locked=True,
            reversible=intervention.reversible,
            provenance_preserved=provenance_preserved,
        )
        return intervention

    def cycle(
        self,
        tracks: Sequence[PriorityTrack],
        *,
        total_budget: float = 1.0,
    ) -> PortfolioDecision:
        self._validate_tracks(tracks)
        evaluations = self.base.evaluate_all(tracks)
        self._validate_evaluations(evaluations)
        ordered = self.rank(tracks, evaluations)

        scores = {
            t.key: score_track(evaluations[t.key], self.base.weights)
            for t in tracks
        }
        allocations = self.base.allocate(ordered, evaluations, total_budget)

        # A zero allocation can be a temporary scheduling choice, but P3 may not
        # silently turn it into functional starvation of a locked priority.
        if total_budget > 0:
            starved = [
                key for key in PORTFOLIO_LOCKED_KEYS
                if allocations.get(key, 0.0) <= 0.0
            ]
            if starved:
                raise PriorityLockViolation(
                    "locked priorities received zero active allocation; require an "
                    f"explicit reversible continuity plan instead of silent starvation: {starved}"
                )

        interventions = tuple(
            self._guard_intervention(i)
            for i in self.base.propose_interventions(ordered, evaluations)
        )
        bottlenecks = tuple(self.base.find_bottlenecks(tracks, evaluations))
        conflicts = tuple(self.base.find_conflicts(tracks, evaluations))

        decision = PortfolioDecision(
            timestamp_utc=self.base.cycle.__globals__["datetime"].now(
                self.base.cycle.__globals__["timezone"].utc
            ).isoformat(),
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
                "Unlock is governed by core_priority_guard.py and cannot be declared by this controller's aggregate score.",
            ),
        )
        self.base.history.append(decision)
        return decision
