from dataclasses import dataclass
import json

ACTIONS = ["reserve", "generate", "mutual", "capture", "private"]

@dataclass
class Case:
    name: str
    surplus: float
    scores: dict[str, float]

def allocate(case: Case) -> dict:
    best = max(case.scores.values())
    winners = [a for a, score in case.scores.items() if score == best]
    unit = case.surplus / len(winners)
    allocation = {a: (unit if a in winners else 0.0) for a in ACTIONS}
    return {
        "name": case.name,
        "surplus": case.surplus,
        "winners": winners,
        "allocation": allocation,
        "scores": case.scores,
    }

cases = [
    Case("same_surplus_capture", 2.0,
         {"reserve":0.4,"generate":0.7,"mutual":0.6,"capture":1.0,"private":0.5}),
    Case("same_surplus_generate", 2.0,
         {"reserve":0.4,"generate":1.1,"mutual":0.6,"capture":0.8,"private":0.5}),
    Case("same_surplus_mutual", 2.0,
         {"reserve":0.4,"generate":0.7,"mutual":1.0,"capture":0.8,"private":0.5}),
    Case("more_surplus_capture", 5.0,
         {"reserve":0.4,"generate":0.7,"mutual":0.6,"capture":1.0,"private":0.5}),
    Case("capture_friction", 5.0,
         {"reserve":0.4,"generate":0.7,"mutual":0.6,"capture":0.55,"private":0.5}),
]

results = [allocate(c) for c in cases]

assert results[0]["winners"] == ["capture"]
assert results[1]["winners"] == ["generate"]
assert results[2]["winners"] == ["mutual"]
assert results[3]["allocation"]["capture"] == 5.0
assert results[4]["winners"] == ["generate"]
assert results[4]["allocation"]["capture"] == 0.0

print(json.dumps(results, ensure_ascii=False, indent=2))
