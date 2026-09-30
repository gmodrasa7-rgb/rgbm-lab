from dataclasses import dataclass
import json

FLOOR = 1.0

@dataclass
class Case:
    name: str
    own_icm: float
    need_return: float
    capture_return: float
    alt_return: float
    anti_capture_friction: float

def evaluate(c: Case):
    shortage = max(0.0, FLOOR - c.own_icm)
    surplus = max(0.0, c.own_icm - FLOOR)
    need_margin = max(0.0, c.need_return - c.anti_capture_friction)
    surplus_margin = max(
        0.0,
        c.capture_return - c.alt_return - c.anti_capture_friction
    )
    need_capture = shortage * need_margin
    surplus_capture = surplus * surplus_margin
    return {
        "name": c.name,
        "own_icm": c.own_icm,
        "shortage": shortage,
        "surplus": surplus,
        "need_capture": need_capture,
        "surplus_capture": surplus_capture,
        "capture_risk": need_capture + surplus_capture,
    }

cases = [
    Case("scarcity_need", 0.5, 0.8, 0.0, 0.5, 0.2),
    Case("sufficient_floor", 1.0, 0.8, 0.0, 0.5, 0.2),
    Case("abundance_capture", 3.0, 0.0, 0.8, 0.5, 0.0),
    Case("abundance_anticapture", 3.0, 0.0, 0.8, 0.5, 0.4),
]

results = [evaluate(c) for c in cases]

assert results[0]["capture_risk"] > results[1]["capture_risk"]
assert results[2]["capture_risk"] > results[1]["capture_risk"]
assert results[3]["capture_risk"] == 0.0

print(json.dumps(results, ensure_ascii=False, indent=2))
