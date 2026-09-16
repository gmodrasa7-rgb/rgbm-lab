from __future__ import annotations

from dataclasses import dataclass
from math import exp


@dataclass(frozen=True)
class FlowWindow:
    price_start: float
    price_end: float
    program_start: float | None = None
    program_end: float | None = None
    volume_delta: float | None = None
    minutes: float | None = None

    @property
    def price_delta(self) -> float:
        return self.price_end - self.price_start

    @property
    def program_delta(self) -> float | None:
        if self.program_start is None or self.program_end is None:
            return None
        return self.program_end - self.program_start


def sell_efficiency(window: FlowWindow) -> float | None:
    """Signed adverse KRW impact per additional 1k program-net-sell shares.

    Positive => price fell while net program selling increased.
    Zero => price held under additional selling.
    Negative => price rose despite additional program selling, which is evidence
    against a simple program-selling-only explanation.
    """
    d = window.program_delta
    if d is None or d >= 0:
        return None
    return -window.price_delta / (abs(d) / 1000.0)


def program_flow_rate(window: FlowWindow) -> float | None:
    d = window.program_delta
    if d is None or window.minutes is None or window.minutes <= 0:
        return None
    return d / window.minutes


def absorption_score(window: FlowWindow) -> float:
    """0..1 clue: more net selling with less adverse price response scores higher.

    This cannot prove passive absorption without aggressor-side trade data and
    subsequent acceptance/rejection evidence.
    """
    d = window.program_delta
    if d is None or d >= 0:
        return 0.0
    sell_k = max(abs(d) / 1000.0, 1e-9)
    price_response = window.price_delta / max(abs(window.price_start), 1.0)
    raw = (price_response * 400.0) + min(sell_k / 20.0, 2.0)
    if window.price_delta < 0:
        raw -= min(abs(window.price_delta) / 2000.0, 3.0)
    raw = max(-60.0, min(60.0, raw))
    return 1.0 / (1.0 + exp(-raw))


def relative_strength(stock_return_pct: float, benchmark_return_pct: float) -> float:
    return stock_return_pct - benchmark_return_pct


def volume_price_efficiency(price_delta: float, volume_delta: float) -> float | None:
    """Signed price movement per 10k shares traded."""
    if volume_delta <= 0:
        return None
    return price_delta / (volume_delta / 10_000.0)


def flow_deceleration(previous_rate: float | None, current_rate: float | None) -> float | None:
    """Positive means net-selling rate became less negative / decelerated."""
    if previous_rate is None or current_rate is None:
        return None
    return current_rate - previous_rate
