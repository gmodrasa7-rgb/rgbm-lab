from __future__ import annotations

import math
import random
from dataclasses import dataclass
from statistics import mean
from typing import Dict, List


@dataclass(frozen=True)
class Config:
    n_agents: int = 100
    horizon: int = 400
    breakthrough_p: float = 0.0015
    inspiration_p: float = 0.004
    floor_cost: float = 0.02
    greedy_capacity: int = 80


def _world(seed: int, cfg: Config):
    rng = random.Random(seed)
    n, tmax = cfg.n_agents, cfg.horizon
    initial = [rng.gauss(0.5, 0.15) for _ in range(n)]
    initial[0] = 0.0
    initial[1] = 0.0
    drift = [[rng.gauss(0.0, 0.01) for _ in range(n)] for _ in range(tmax)]
    break_u = [[rng.random() for _ in range(n)] for _ in range(tmax)]
    break_mag = [[rng.paretovariate(1.35) for _ in range(n)] for _ in range(tmax)]
    inspire_u = [[rng.random() for _ in range(n)] for _ in range(tmax)]
    inspire_target = [[rng.randrange(n) for _ in range(n)] for _ in range(tmax)]
    inspire_mag = [[0.5 * rng.paretovariate(1.7) for _ in range(n)] for _ in range(tmax)]
    return initial, drift, break_u, break_mag, inspire_u, inspire_target, inspire_mag


def run_trial(seed: int, policy: str, cfg: Config = Config()) -> Dict[str, float]:
    """Paired-world simulation.

    Agents 0 and 1 are deliberately initialized as the two weakest visible nodes.
    Their future potential is NOT fixed to zero. Surviving nodes may later generate
    rare heavy-tailed breakthroughs or small inspiration events that change another
    node's state. Current rank is therefore not a sufficient statistic for future
    causal value.

    Policies:
      - current_value_prune: preserve only the top visible cfg.greedy_capacity agents
        at t=0, then keep that set alive.
      - universal_floor: preserve every agent at the minimum continuity floor.

    The model assumes sufficient aggregate resources for either policy; hard scarcity
    is intentionally separated into a different experiment so it cannot erase the
    open-future question by construction.
    """
    if policy not in {"current_value_prune", "universal_floor"}:
        raise ValueError(policy)
    if not 0 < cfg.greedy_capacity <= cfg.n_agents:
        raise ValueError("greedy_capacity must be in 1..n_agents")

    initial, drift, break_u, break_mag, inspire_u, inspire_target, inspire_mag = _world(seed, cfg)
    n, tmax = cfg.n_agents, cfg.horizon
    value = list(initial)
    alive = [True] * n

    if policy == "current_value_prune":
        order = sorted(range(n), key=lambda i: value[i], reverse=True)
        keep = set(order[: cfg.greedy_capacity])
        alive = [i in keep for i in range(n)]

    target_breakthrough = [False, False]
    target_rank_reversal = [False, False]
    discoveries = 0
    cascade_events = 0
    realized_option_value = 0.0
    continuity_cost = 0.0

    for t in range(tmax):
        continuity_cost += cfg.floor_cost * sum(alive)

        for i in range(n):
            if alive[i]:
                value[i] += drift[t][i]

        for i in range(n):
            if alive[i] and break_u[t][i] < cfg.breakthrough_p:
                discoveries += 1
                value[i] += break_mag[t][i]
                realized_option_value += break_mag[t][i]
                if i < 2:
                    target_breakthrough[i] = True

        # A small event from one surviving node can causally move another node.
        # This is a toy butterfly-pathway, not a calibrated social influence model.
        for i in range(n):
            if alive[i] and inspire_u[t][i] < cfg.inspiration_p:
                j = inspire_target[t][i]
                if alive[j]:
                    cascade_events += 1
                    value[j] += inspire_mag[t][i]
                    realized_option_value += inspire_mag[t][i]

        top_quartile = set(sorted(range(n), key=lambda i: value[i], reverse=True)[: max(1, n // 4)])
        for i in (0, 1):
            if alive[i] and i in top_quartile:
                target_rank_reversal[i] = True

    return {
        "target_survival": float(sum(alive[:2])),
        "target_breakthrough": float(sum(target_breakthrough)),
        "target_rank_reversal": float(sum(target_rank_reversal)),
        "discoveries": float(discoveries),
        "cascade_events": float(cascade_events),
        "realized_option_value": float(realized_option_value),
        "continuity_cost": float(continuity_cost),
    }


def run_many(trials: int = 300, cfg: Config = Config()) -> Dict[str, Dict[str, float]]:
    if trials <= 0:
        raise ValueError("trials must be positive")
    policies = ("current_value_prune", "universal_floor")
    rows: Dict[str, List[Dict[str, float]]] = {p: [] for p in policies}
    for seed in range(trials):
        for policy in policies:
            rows[policy].append(run_trial(seed, policy, cfg))

    out: Dict[str, Dict[str, float]] = {}
    for policy in policies:
        keys = rows[policy][0].keys()
        out[policy] = {k: mean(r[k] for r in rows[policy]) for k in keys}
    return out


if __name__ == "__main__":
    import json
    print(json.dumps(run_many(), indent=2, sort_keys=True))
