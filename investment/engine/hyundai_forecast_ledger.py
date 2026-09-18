from __future__ import annotations

from dataclasses import asdict, dataclass
from datetime import datetime, timedelta
from hashlib import sha256
import json
from statistics import mean
from typing import Iterable, Literal

Direction = Literal["up", "down", "flat", "unspecified"]
ERROR_CLASSES = (
    "missing_factor",
    "wrong_sign",
    "wrong_magnitude",
    "wrong_horizon",
    "duplicated_evidence",
    "stale_evidence",
    "regime_shift",
    "none",
)


def _iso(dt: datetime) -> str:
    if dt.tzinfo is None:
        raise ValueError("timestamps must be timezone-aware")
    return dt.isoformat()


@dataclass(frozen=True)
class ForecastTicket:
    ticket_id: str
    created_at: datetime
    as_of_price: float
    horizon_days: int
    event_name: str
    probability: float | None = None
    expected_low: float | None = None
    expected_high: float | None = None
    direction: Direction = "unspecified"
    benchmark: str = "KOSPI"
    invalidation: str = ""
    state_version: str = "hyundai-factor-v0.2"

    def __post_init__(self) -> None:
        _iso(self.created_at)
        if self.as_of_price <= 0:
            raise ValueError("as_of_price must be > 0")
        if self.horizon_days <= 0:
            raise ValueError("horizon_days must be > 0")
        if self.probability is not None and not 0.0 <= self.probability <= 1.0:
            raise ValueError("probability must be in [0,1]")
        if (self.expected_low is None) != (self.expected_high is None):
            raise ValueError("expected_low and expected_high must be supplied together")
        if (
            self.expected_low is not None
            and self.expected_high is not None
            and self.expected_low > self.expected_high
        ):
            raise ValueError("expected_low must be <= expected_high")

    @property
    def due_at(self) -> datetime:
        return self.created_at + timedelta(days=self.horizon_days)

    def canonical_payload(self) -> dict:
        payload = asdict(self)
        payload["created_at"] = _iso(self.created_at)
        payload["due_at"] = _iso(self.due_at)
        return payload

    def ticket_hash(self) -> str:
        blob = json.dumps(
            self.canonical_payload(),
            sort_keys=True,
            separators=(",", ":"),
            ensure_ascii=False,
        ).encode("utf-8")
        return sha256(blob).hexdigest()


@dataclass(frozen=True)
class ForecastOutcome:
    observed_at: datetime
    final_price: float
    event_outcome: int | None = None
    benchmark_return: float | None = None
    max_favorable_excursion: float | None = None
    max_adverse_excursion: float | None = None

    def __post_init__(self) -> None:
        _iso(self.observed_at)
        if self.final_price <= 0:
            raise ValueError("final_price must be > 0")
        if self.event_outcome is not None and self.event_outcome not in (0, 1):
            raise ValueError("event_outcome must be 0 or 1")


@dataclass(frozen=True)
class ForecastScore:
    ticket_id: str
    ticket_hash: str
    scored_at: datetime
    brier: float | None
    direction_hit: bool | None
    range_hit: bool | None
    absolute_return: float
    relative_return: float | None
    max_favorable_excursion: float | None
    max_adverse_excursion: float | None
    error_class: str = "none"

    def __post_init__(self) -> None:
        _iso(self.scored_at)
        if self.error_class not in ERROR_CLASSES:
            raise ValueError(f"unknown error_class: {self.error_class}")


def score_ticket(
    ticket: ForecastTicket,
    outcome: ForecastOutcome,
    *,
    flat_band: float = 0.0025,
    error_class: str = "none",
) -> ForecastScore:
    if outcome.observed_at < ticket.due_at:
        raise ValueError("forecast window has not closed")
    ret = outcome.final_price / ticket.as_of_price - 1.0

    brier = None
    if ticket.probability is not None and outcome.event_outcome is not None:
        brier = (ticket.probability - outcome.event_outcome) ** 2

    direction_hit = None
    if ticket.direction != "unspecified":
        realized_direction: Direction
        if ret > flat_band:
            realized_direction = "up"
        elif ret < -flat_band:
            realized_direction = "down"
        else:
            realized_direction = "flat"
        direction_hit = realized_direction == ticket.direction

    range_hit = None
    if ticket.expected_low is not None and ticket.expected_high is not None:
        range_hit = ticket.expected_low <= outcome.final_price <= ticket.expected_high

    rel = None
    if outcome.benchmark_return is not None:
        rel = ret - outcome.benchmark_return

    return ForecastScore(
        ticket_id=ticket.ticket_id,
        ticket_hash=ticket.ticket_hash(),
        scored_at=outcome.observed_at,
        brier=brier,
        direction_hit=direction_hit,
        range_hit=range_hit,
        absolute_return=ret,
        relative_return=rel,
        max_favorable_excursion=outcome.max_favorable_excursion,
        max_adverse_excursion=outcome.max_adverse_excursion,
        error_class=error_class,
    )


def calibration_summary(scores: Iterable[ForecastScore]) -> dict[str, float | int | None]:
    rows = list(scores)
    if not rows:
        raise ValueError("scores cannot be empty")

    briers = [s.brier for s in rows if s.brier is not None]
    directions = [s.direction_hit for s in rows if s.direction_hit is not None]
    ranges = [s.range_hit for s in rows if s.range_hit is not None]
    relatives = [s.relative_return for s in rows if s.relative_return is not None]

    return {
        "n": len(rows),
        "mean_brier": mean(briers) if briers else None,
        "direction_hit_rate": mean(int(x) for x in directions) if directions else None,
        "range_hit_rate": mean(int(x) for x in ranges) if ranges else None,
        "mean_relative_return": mean(relatives) if relatives else None,
    }


def ticket_json(ticket: ForecastTicket) -> str:
    payload = ticket.canonical_payload()
    payload["ticket_hash"] = ticket.ticket_hash()
    return json.dumps(payload, ensure_ascii=False, sort_keys=True)
