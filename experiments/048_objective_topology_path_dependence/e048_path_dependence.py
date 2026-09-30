import math
import json

def run(h0, k0, T=80, beta=5.0, rho=0.92, gain=0.28):
    H, K = h0, k0
    rows = []
    for t in range(T):
        score_g = 0.5 + gain * H
        score_a = 0.5 + gain * K
        alloc_a = 1.0 / (1.0 + math.exp(-beta * (score_a - score_g)))
        alloc_g = 1.0 - alloc_a
        rows.append({
            "t": t, "H": H, "K": K,
            "score_g": score_g, "score_a": score_a,
            "alloc_g": alloc_g, "alloc_a": alloc_a
        })
        H = rho * H + alloc_g
        K = rho * K + alloc_a
    return rows

cases = {
    "g_seed": run(0.01, 0.0),
    "a_seed": run(0.0, 0.01),
    "exact_tie": run(0.0, 0.0),
}

summary = {name: rows[-1] for name, rows in cases.items()}

assert summary["g_seed"]["alloc_g"] > 0.999
assert summary["a_seed"]["alloc_a"] > 0.999
assert abs(summary["exact_tie"]["alloc_g"] - 0.5) < 1e-12

print(json.dumps(summary, ensure_ascii=False, indent=2))
