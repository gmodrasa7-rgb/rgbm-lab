import math
import json

def run(T=100, start=20, end=None, friction=0.0, g_bonus=0.0):
    H, K = 0.0, 0.01
    beta, rho, gain = 5.0, 0.92, 0.28
    rows = []
    for t in range(T):
        active = t >= start and (end is None or t < end)
        score_g = 0.5 + gain * H + (g_bonus if active else 0.0)
        score_a = 0.5 + gain * K - (friction if active else 0.0)
        alloc_a = 1.0 / (1.0 + math.exp(-beta * (score_a - score_g)))
        alloc_g = 1.0 - alloc_a
        rows.append({"t":t,"H":H,"K":K,"alloc_g":alloc_g,"alloc_a":alloc_a})
        H = rho * H + alloc_g
        K = rho * K + alloc_a
    return rows

thresholds = {}
for start in [1,5,10,15,20,30,40]:
    threshold = None
    for n in range(81):
        friction = n * 0.05
        final = run(start=start, friction=friction, g_bonus=0.20)[-1]
        if final["alloc_g"] > 0.90:
            threshold = friction
            break
    thresholds[str(start)] = threshold

temporary = {}
for start in [5,10,15,20,30]:
    temporary[str(start)] = {}
    for duration in [2,5,10,20]:
        final = run(start=start,end=start+duration,friction=1.0,g_bonus=0.20)[-1]
        temporary[str(start)][str(duration)] = (
            "G" if final["alloc_g"] > 0.90 else
            "A" if final["alloc_g"] < 0.10 else "MIX"
        )

assert thresholds["5"] == 0.0
assert thresholds["15"] == 0.95
assert thresholds["20"] == 1.60
assert thresholds["30"] == 2.25
assert temporary["15"]["5"] == "A"
assert temporary["15"]["10"] == "G"
assert temporary["20"]["20"] == "A"

print(json.dumps({"thresholds":thresholds,"temporary":temporary},ensure_ascii=False,indent=2))
