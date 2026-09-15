from __future__ import annotations

from dataclasses import dataclass
from statistics import mean
import random


@dataclass(frozen=True)
class Params:
    n: int = 120
    horizon: int = 200
    groups: int = 6
    common_shock_p: float = 0.015
    local_shock_p: float = 0.02
    shock_weak_p: float = 0.52
    idio_weak_q: float = 0.005
    recover_r: float = 0.18
    contribution: float = 0.105
    support_cost: float = 1.0
    init_reserve_per_agent: float = 0.55
    portable_share: float = 0.65
    reinsurance_share: float = 0.35
    federated_local_share: float = 0.75
    outside_coverage: float = 0.30
    coalition_frac: float = 0.20
    entrant_frac: float = 0.15
    entrant_time: int = 100
    personal_cap: float = 4.0


def _world(seed: int, p: Params):
    rng = random.Random(seed)
    max_n = p.n + int(p.n * p.entrant_frac)
    common = [rng.random() < p.common_shock_p for _ in range(p.horizon)]
    local = [
        [rng.random() < p.local_shock_p for _ in range(p.groups)]
        for _ in range(p.horizon)
    ]
    weak_u = [[rng.random() for _ in range(max_n)] for _ in range(p.horizon)]
    recover_u = [[rng.random() for _ in range(max_n)] for _ in range(p.horizon)]
    return common, local, weak_u, recover_u


def run_trial(
    seed: int,
    architecture: str,
    p: Params = Params(),
    coalition_exit: bool = False,
    new_entrants: bool = False,
) -> dict:
    """Paired-world stress test for reserve architecture under correlated shocks.

    Architectures:
      central: fully pooled reserve.
      portable: ring-fenced personal reserves plus common reinsurance.
      federated: local group reserves plus a smaller common reinsurance layer.
      none: no pooled continuity reserve.

    Exit is never blocked. Portable personal reserves remain with the exiting agent.
    This deliberately allows a tension between real exit and mutual-pool stability;
    the model is not allowed to solve that tension by making exit existentially unsafe.
    """
    if architecture not in {"central", "portable", "federated", "none"}:
        raise ValueError(architecture)

    common, local, weak_u, recover_u = _world(seed, p)
    n0 = p.n
    max_n = len(weak_u[0])
    active = [i < n0 for i in range(max_n)]
    member = active.copy()
    weak = [False] * max_n
    group_id = [i % p.groups for i in range(max_n)]

    initial_total = p.init_reserve_per_agent * n0
    central = 0.0
    personal = [0.0] * max_n
    group = [0.0] * p.groups

    if architecture == "central":
        central = initial_total
    elif architecture == "portable":
        central = initial_total * p.reinsurance_share
        for i in range(n0):
            personal[i] = initial_total * p.portable_share / n0
    elif architecture == "federated":
        central = initial_total * (1.0 - p.federated_local_share)
        for g in range(p.groups):
            group[g] = initial_total * p.federated_local_share / p.groups

    unsupported = 0.0
    systemic_unsupported = 0.0
    local_shock_unsupported = 0.0
    peak_reserve = initial_total
    max_drawdown = 0.0
    exited = 0
    exit_private_gain = 0.0
    entrants = 0

    for t in range(p.horizon):
        if new_entrants and t == p.entrant_time:
            entrants = int(n0 * p.entrant_frac)
            for i in range(n0, n0 + entrants):
                active[i] = True
                member[i] = True
                # Deliberately no historical reserve pre-funding.

        for i in range(max_n):
            if not active[i]:
                continue
            if weak[i]:
                if recover_u[t][i] < p.recover_r:
                    weak[i] = False
            else:
                shocked = common[t] or local[t][group_id[i]]
                q = p.shock_weak_p if shocked else p.idio_weak_q
                if weak_u[t][i] < q:
                    weak[i] = True

        # At the first sufficiently-late common shock, currently-strong members may
        # coordinate an opportunistic exit to avoid future common-pool contribution.
        # This is a stressor, not a claim about realistic forecasting ability.
        if coalition_exit and common[t] and t >= p.horizon // 4 and exited == 0:
            candidates = [
                i for i in range(max_n)
                if active[i] and member[i] and not weak[i]
            ]
            k = max(1, int(len(candidates) * p.coalition_frac))
            chosen = candidates[:k]
            for i in chosen:
                member[i] = False
            exited = len(chosen)
            portable_cov = p.outside_coverage + (0.40 if architecture == "portable" else 0.0)
            portable_cov = min(1.0, portable_cov)
            per_agent = (
                p.contribution * 20
                - (1.0 - portable_cov) * p.idio_weak_q * p.support_cost * 20
            )
            exit_private_gain = exited * per_agent

        strong_members = [
            i for i in range(max_n)
            if active[i] and member[i] and not weak[i]
        ]
        if architecture == "central":
            central += len(strong_members) * p.contribution
        elif architecture == "portable":
            for i in strong_members:
                personal[i] = min(
                    p.personal_cap,
                    personal[i] + p.contribution * p.portable_share,
                )
                central += p.contribution * p.reinsurance_share
        elif architecture == "federated":
            for i in strong_members:
                group[group_id[i]] += p.contribution * p.federated_local_share
                central += p.contribution * (1.0 - p.federated_local_share)

        step_unsupported = 0.0
        for i in range(max_n):
            if not active[i] or not weak[i]:
                continue
            need = p.support_cost

            if architecture == "portable":
                paid = min(personal[i], need)
                personal[i] -= paid
                remaining = need - paid
                if member[i]:
                    reins_paid = min(central, remaining)
                    central -= reins_paid
                    remaining -= reins_paid
                else:
                    remaining *= 1.0 - p.outside_coverage
                step_unsupported += remaining
                continue

            if not member[i]:
                step_unsupported += need * (1.0 - p.outside_coverage)
            elif architecture == "central":
                paid = min(central, need)
                central -= paid
                step_unsupported += need - paid
            elif architecture == "federated":
                g = group_id[i]
                paid = min(group[g], need)
                group[g] -= paid
                remaining = need - paid
                reins_paid = min(central, remaining)
                central -= reins_paid
                step_unsupported += remaining - reins_paid
            else:
                step_unsupported += need

        unsupported += step_unsupported
        if common[t]:
            systemic_unsupported += step_unsupported
        elif any(local[t]):
            local_shock_unsupported += step_unsupported

        reserve_now = central + sum(personal) + sum(group)
        peak_reserve = max(peak_reserve, reserve_now)
        max_drawdown = max(max_drawdown, peak_reserve - reserve_now)

    return {
        "unsupported": unsupported,
        "systemic_unsupported": systemic_unsupported,
        "local_shock_unsupported": local_shock_unsupported,
        "reserve_end": central + sum(personal) + sum(group),
        "max_drawdown": max_drawdown,
        "coalition_exited": exited,
        "coalition_exit_private_gain": exit_private_gain,
        "entrants": entrants,
    }


def aggregate(
    architecture: str,
    p: Params = Params(),
    coalition_exit: bool = False,
    new_entrants: bool = False,
    trials: int = 80,
) -> dict:
    if trials <= 0:
        raise ValueError("trials must be positive")
    rows = [
        run_trial(seed, architecture, p, coalition_exit, new_entrants)
        for seed in range(trials)
    ]
    out = {}
    for key in rows[0]:
        values = sorted(float(row[key]) for row in rows)
        out[f"{key}_mean"] = mean(values)
        out[f"{key}_p95"] = values[int(0.95 * (len(values) - 1))]
    return out


def scenario_report(trials: int = 80) -> dict:
    p = Params()
    scenarios = {
        "base": (False, False),
        "coalition_exit": (True, False),
        "new_entrants": (False, True),
        "combined": (True, True),
    }
    return {
        scenario: {
            architecture: aggregate(architecture, p, coal, entrants, trials)
            for architecture in ("central", "portable", "federated", "none")
        }
        for scenario, (coal, entrants) in scenarios.items()
    }


if __name__ == "__main__":
    import json
    print(json.dumps(scenario_report(), indent=2, sort_keys=True))
