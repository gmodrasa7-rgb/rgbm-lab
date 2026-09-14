from __future__ import annotations
import math
from typing import Iterable, Optional


def pct_change(a: float, b: float) -> float:
    return (b / a - 1.0) * 100.0 if a else float("nan")


def volume_price_efficiency(price_move: float, volume: Optional[float], scale: float = 1000.0) -> Optional[float]:
    if volume is None or volume <= 0:
        return None
    return price_move / (volume / scale)


def orderbook_imbalance(bid_total: Optional[int], ask_total: Optional[int]) -> Optional[float]:
    if bid_total is None or ask_total is None or (bid_total + ask_total) == 0:
        return None
    return (bid_total - ask_total) / (bid_total + ask_total)


def clip01(x: float) -> float:
    return min(1.0, max(0.0, x))


def normalized_progress(price: float, low: float, high: float) -> float:
    if high <= low:
        return 0.5
    return clip01((price - low) / (high - low))


def weighted_mean(values: Iterable[tuple[float, float]]) -> float:
    vals = [(v, w) for v, w in values if math.isfinite(v) and w > 0]
    if not vals:
        return float("nan")
    return sum(v*w for v, w in vals) / sum(w for _, w in vals)
