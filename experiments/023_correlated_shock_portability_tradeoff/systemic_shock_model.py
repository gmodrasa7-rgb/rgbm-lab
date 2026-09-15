from __future__ import annotations

from dataclasses import dataclass
from statistics import mean
import numpy as np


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
    rng = np.random.default_rng(seed)
    max_n = p.n + int(p.n * p.entrant_frac)
    return {
        "common": rng.random(p.horizon) < p.common_shock_p,
        "local": rng.random((p.horizon, p.groups)) < p.local_shock_p,
        "weak_u": rng.random((p.horizon, max_n)),
        "recover_u": rng.random((p.horizon, max_n)),
    }


def run_trial(
    seed: int,
    architecture: str,
    p: Params = Params(),
    coalition_exit: bool = False,
    new_entrants: bool = False,
) -> dict:
    """Paired-world stress test for reserve architecture under correlated shocks.

    The same exogenous arrays are reused across architectures for a given seed.
    Exit is never blocked. In the portable architecture, personal reserves remain
    with an exiting agent. This intentionally exposes the tradeoff between genuine
    portability and common-pool contribution stability instead of hiding it through
    coercive lock-in.
    """
    if architecture not in {"central", "portable", "federated", "none"}:
        raise ValueError(architecture)

    w = _world(seed, p)
    n0 = p.n
    max_n = w["weak_u"].shape[1]
    ids = np.arange(max_n)
    group_id = ids % p.groups
    active = np.zeros(max_n, dtype=bool)
    active[:n0] = True
    member = active.copy()
    weak = np.zeros(max_n, dtype=bool)

    initial_total = p.init_reserve_per_agent * n0
    central = 0.0
    personal = np.zeros(max_n, dtype=float)
    group = np.zeros(p.groups, dtype=float)

    if architecture == "central":
        central = initial_total
    elif architecture == "portable":
        central = initial_total * p.reinsurance_share
        personal[:n0] = initial_total * p.portable_share / n0
    elif architecture == "federated":
        central = initial_total * (1.0 - p.federated_local_share)
        group[:] = initial_total * p.federated_local_share / p.groups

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
            active[n0 : n0 + entrants] = True
            member[n0 : n0 + entrants] = True
            # Deliberately no historical reserve pre-funding.

        recover = active & weak & (w["recover_u"][t] < p.recover_r)
        weak[recover] = False

        strong = active & ~weak
        shocked = np.array(
            [w["common"][t] or w["local"][t, g] for g in group_id],
            dtype=bool,
        )
        q = np.where(shocked, p.shock_weak_p, p.idio_weak_q)
        become_weak = strong & (w["weak_u"][t] < q)
        weak[become_weak] = True

        # Opportunistic strong-coalition exit after the first sufficiently-late
        # common shock. This is a deliberate stressor, not a calibrated behavioral
        # prediction or a claim of realistic perfect forecasting.
        if coalition_exit and w["common"][t] and t >= p.horizon // 4 and exited == 0:
            candidates = np.where(active & member & ~weak)[0]
            k = max(1, int(len(candidates) * p.coalition_frac))
            chosen = candidates[:k]
            member[chosen] = False
            exited = k
            portable_cov = p.outside_coverage + (0.40 if architecture == "portable" else 0.0)
            portable_cov = min(1.0, portable_cov)
            per_agent = (
                p.contribution * 20
                - (1.0 - portable_cov) * p.idio_weak_q * p.support_cost * 20
            )
            exit_private_gain = exited * per_agent

        strong_members = np.where(active & member & ~weak)[0]
        if architecture == "central":
            central += len(strong_members) * p.contribution
        elif architecture == "portable":
            personal[strong_members] = np.minimum(
                p.personal_cap,
                personal[strong_members] + p.contribution * p.portable_share,
            )
            central += len(strong_members) * p.contribution * p.reinsurance_share
        elif architecture == "federated":
            for g in range(p.groups):
                count = int(np.sum(group_id[strong_members] == g))
                group[g] += count * p.contribution * p.federated_local_share
            central += (
                len(strong_members)
                * p.contribution
                * (1.0 - p.federated_local_share)
            )

        step_unsupported = 0.0
        for i in np.where(active & weak)[0]:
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
        if w["common"][t]:
            systemic_unsupported += step_unsupported
        elif np.any(w["local"][t]):
            local_shock_unsupported += step_unsupported

        reserve_now = central + float(personal.sum()) + float(group.sum())
        peak_reserve = max(peak_reserve, reserve_now)
        max_drawdown = max(max_drawdown, peak_reserve - reserve_now)

    return {
        "unsupported": unsupported,
        "systemic_unsupported": systemic_unsupported,
        "local_shock_unsupported": local_shock_unsupported,
        "reserve_end": central + float(personal.sum()) + float(group.sum()),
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
