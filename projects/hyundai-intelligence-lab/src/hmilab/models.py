from dataclasses import dataclass, field
from typing import Optional

@dataclass
class Level:
    price: float
    name: str
    role: str = "unknown"
    confidence: float = 0.5

@dataclass
class IntradaySnapshot:
    ts: str
    price: float
    prev_close: float
    session_low: float
    session_high: float
    volume: int
    prev_day_volume: Optional[int] = None
    execution_strength: Optional[float] = None
    program_net_shares: Optional[int] = None
    bid_total: Optional[int] = None
    ask_total: Optional[int] = None
    recent_low: Optional[float] = None
    recent_high: Optional[float] = None
    breakout_volume: Optional[int] = None
    last_bar_volume: Optional[int] = None
    levels: list[Level] = field(default_factory=list)
