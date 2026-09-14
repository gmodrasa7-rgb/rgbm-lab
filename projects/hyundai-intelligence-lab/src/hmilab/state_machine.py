from __future__ import annotations
from dataclasses import dataclass

@dataclass
class DynamicLevels:
    panic_low: float
    repair_pivot: float
    reclaim_test: float
    recovery_level: float
    boss_low: float = 410000.0
    boss_high: float = 430000.0
    rebound_high: float = 453000.0


def classify_level_state(price: float, levels: DynamicLevels) -> dict:
    if price < levels.panic_low:
        return {"state":"panic-break","next_up":levels.panic_low,"next_down":None}
    if price < levels.repair_pivot:
        return {"state":"fragile-repair","next_up":levels.repair_pivot,"next_down":levels.panic_low}
    if price < levels.reclaim_test:
        return {"state":"repair","next_up":levels.reclaim_test,"next_down":levels.repair_pivot}
    if price < levels.recovery_level:
        return {"state":"reclaim-test","next_up":levels.recovery_level,"next_down":levels.reclaim_test}
    if price < levels.boss_low:
        return {"state":"recovery-zone","next_up":levels.boss_low,"next_down":levels.recovery_level}
    if price < levels.boss_high:
        return {"state":"recent-toxic-cohort-boss-zone","next_up":levels.boss_high,"next_down":levels.boss_low}
    if price < levels.rebound_high:
        return {"state":"post-boss-transition","next_up":levels.rebound_high,"next_down":levels.boss_high}
    return {"state":"rebound-high-test","next_up":None,"next_down":levels.rebound_high}
