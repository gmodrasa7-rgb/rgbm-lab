from __future__ import annotations

from pathlib import Path
from typing import Iterable, Mapping

from .forced_flow import ForcedFlowEstimate, ForcedFlowInput, estimate_rebalance
from .integrity import IntegrityReport, assert_research_integrity, integrity_check
from .ledger import PredictionSpec, add_prediction
from .normalization import infer_with_provenance
from .schema import init_db
from .scoring import DeterministicScore, store_deterministic_outcome_from_observations
from .short_reconstruction import ShortStateResult, TimedSignal, reconstruct_short_state


class ResearchRuntime:
    """Canonical entry point for research-grade HMILab v0.01 operations.

    Lower-level functions remain available for tests/exploration, but promotion and
    calibration should only consume artifacts produced through provenance-aware paths.
    """

    def __init__(self, db_path: str | Path):
        self.db = init_db(db_path)

    def infer_hidden_state(
        self,
        values: Mapping[str, float],
        normalization_versions: Mapping[str, str],
        *,
        support_threshold: float = 0.55,
    ):
        return infer_with_provenance(
            self.db,
            values,
            normalization_versions,
            support_threshold=support_threshold,
            model_version="v0.01-r7",
            store_run=True,
        )

    def create_prediction(
        self,
        spec: PredictionSpec,
        *,
        prediction_id: str | None = None,
        observation_ids: Iterable[int] = (),
    ) -> str:
        return add_prediction(
            self.db,
            spec,
            prediction_id=prediction_id,
            observation_ids=observation_ids,
        )

    def finalize_prediction(
        self,
        prediction_id: str,
        observation_ids: Iterable[int],
        *,
        metric: str = "price",
        evaluation_as_of: str | None = None,
    ) -> DeterministicScore:
        return store_deterministic_outcome_from_observations(
            self.db,
            prediction_id,
            observation_ids,
            metric=metric,
            strict_same_venue=True,
            evaluation_as_of=evaluation_as_of,
        )

    def estimate_forced_flow(self, inp: ForcedFlowInput) -> ForcedFlowEstimate:
        return estimate_rebalance(inp)

    def reconstruct_short_state(self, signals: Mapping[str, TimedSignal]) -> ShortStateResult:
        return reconstruct_short_state(signals)

    def integrity(self) -> IntegrityReport:
        return integrity_check(self.db)

    def assert_integrity(self) -> IntegrityReport:
        return assert_research_integrity(self.db)
