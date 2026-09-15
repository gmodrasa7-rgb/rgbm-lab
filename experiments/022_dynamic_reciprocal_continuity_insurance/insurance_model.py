from __future__ import annotations

from dataclasses import dataclass, replace
from statistics import mean
import random


@dataclass(frozen=True)
class Params:
    discount: float = 0.97
    strong_to_weak_q: float = 0.03
    weak_to_strong_r: float = 0.25
    strong_contribution: float = 0.15
    weak_continuity_loss: float = 3.0
    network_option_per_period: float = 0.05
    portable_outside_coverage: float = 0.0
    weak_support_cost: float = 1.0
    max_affordable_contribution: float = 0.50
    n_agents: int = 200
    horizon: int = 400
    initial_reserve_per_agent: float = 1.0


def _validate(p: Params) -> None:
    if not 0.0 < p.discount < 1.0:
        raise ValueError("discount must be in (0,1)")
    if not 0.0 <= p.strong_to_weak_q <= 1.0:
        raise ValueError("strong_to_weak_q must be in [0,1]")
    if not 0.0 < p.weak_to_strong_r <= 1.0:
        raise ValueError("weak_to_strong_r must be in (0,1]")
    if p.strong_contribution < 0 or p.weak_support_cost < 0:
        raise ValueError("costs must be non-negative")
    if not 0.0 <= p.portable_outside_coverage <= 1.0:
        raise ValueError("portable_outside_coverage must be in [0,1]")


def membership_advantage(p: Params, tol: float = 1e-12) -> tuple[float, float]:
    """Bellman advantage of remaining in a reciprocal continuity pool.

    States are currently-strong and currently-weak. The outside option retains a
    configurable fraction of continuity protection through portability, so the
    institution is not allowed to manufacture membership value by destroying exit.

    Returns (advantage_when_strong, advantage_when_weak) relative to the outside
    option. Synthetic utility units only.
    """
    _validate(p)
    ds = dw = 0.0
    effective_loss_avoided = p.weak_continuity_loss * (1.0 - p.portable_outside_coverage)
    for _ in range(100_000):
        ns = (
            p.network_option_per_period
            - p.strong_contribution
            + p.discount * ((1.0 - p.strong_to_weak_q) * ds + p.strong_to_weak_q * dw)
        )
        nw = (
            p.network_option_per_period
            + effective_loss_avoided
            + p.discount * (p.weak_to_strong_r * ds + (1.0 - p.weak_to_strong_r) * dw)
        )
        if max(abs(ns - ds), abs(nw - dw)) < tol:
            return ns, nw
        ds, dw = ns, nw
    raise RuntimeError("Bellman iteration did not converge")


def rank_risk_threshold(p: Params) -> float | None:
    """Smallest q in [0,0.5] where a currently strong agent prefers membership.

    None means membership never becomes individually attractive in that interval.
    This is not an empirical rank-transition estimate.
    """
    _validate(p)
    lo, hi = 0.0, 0.5
    if membership_advantage(replace(p, strong_to_weak_q=hi))[0] < 0:
        return None
    if membership_advantage(replace(p, strong_to_weak_q=lo))[0] >= 0:
        return 0.0
    for _ in range(80):
        mid = (lo + hi) / 2.0
        if membership_advantage(replace(p, strong_to_weak_q=mid))[0] >= 0:
            hi = mid
        else:
            lo = mid
    return hi


def actuarial_break_even_contribution(p: Params) -> float:
    """Expected stationary break-even contribution per strong member.

    With strong->weak probability q and weak->strong recovery r, stationary weak
    mass is q/(q+r) and strong mass is r/(q+r). Hence inflow >= outflow requires
    contribution >= support_cost*q/r. This is a solvency condition, not a fairness
    rule and not sufficient for tail-risk reserves.
    """
    _validate(p)
    return p.weak_support_cost * p.strong_to_weak_q / p.weak_to_strong_r


def unconditional_contribution_gain(p: Params) -> float:
    """Private one-period gain from voluntarily contributing to unconditional cover.

    In a large pool where coverage does not depend on contribution and one agent is
    non-pivotal, contribution changes no private coverage state and only costs c.
    This exposes the free-rider problem directly.
    """
    _validate(p)
    return -p.strong_contribution


def _paired_world(seed: int, p: Params):
    rng = random.Random(seed)
    transitions = [[rng.random() for _ in range(p.n_agents)] for _ in range(p.horizon)]
    fraud_draws = [[rng.random() for _ in range(p.n_agents)] for _ in range(p.horizon)]
    return transitions, fraud_draws


def simulate_pool(
    seed: int,
    policy: str,
    p: Params = Params(),
    false_weak_rate: float = 0.0,
) -> dict:
    """Stress pool solvency under free-riding and false-weak claims.

    Policies:
      unconditional_voluntary:
        Basic cover is universal but strong agents have no private reason to pay.
      self_reported_pool:
        Strong agents normally pay, but a false-weak report can avoid contribution
        and extract a support transfer. This is intentionally vulnerable.
      reserve_backed_observable_surplus:
        Continued membership while strong is chosen only when Bellman-positive and
        affordable; contribution assessment follows actual strong/surplus state in
        this toy, so self-report does not alter assessment. This is an idealized
        upper bound, not a claim that real-world state is perfectly observable.

    No policy is allowed to punish contribution refusal by terminating the agent's
    current minimum continuity. Institutional membership and existential continuity
    are distinct variables.
    """
    _validate(p)
    if policy not in {
        "unconditional_voluntary",
        "self_reported_pool",
        "reserve_backed_observable_surplus",
    }:
        raise ValueError(policy)
    if not 0.0 <= false_weak_rate <= 1.0:
        raise ValueError("false_weak_rate must be in [0,1]")

    transitions, fraud_draws = _paired_world(seed, p)
    weak = [False] * p.n_agents
    reserve = p.initial_reserve_per_agent * p.n_agents
    total_contribution = 0.0
    total_support = 0.0
    false_support = 0.0
    collapse_step = p.horizon
    strong_advantage = membership_advantage(p)[0]
    member = strong_advantage >= 0 and p.strong_contribution <= p.max_affordable_contribution

    for t in range(p.horizon):
        for i in range(p.n_agents):
            u = transitions[t][i]
            if weak[i]:
                if u < p.weak_to_strong_r:
                    weak[i] = False
            elif u < p.strong_to_weak_q:
                weak[i] = True

        strong_ids = [i for i in range(p.n_agents) if not weak[i]]
        weak_ids = [i for i in range(p.n_agents) if weak[i]]
        contribution = 0.0
        support = 0.0

        if policy == "unconditional_voluntary":
            # Non-pivotal selfish contributors rationally free-ride.
            support = len(weak_ids) * p.weak_support_cost
        elif policy == "self_reported_pool":
            for i in strong_ids:
                if fraud_draws[t][i] < false_weak_rate:
                    support += p.weak_support_cost
                    false_support += p.weak_support_cost
                else:
                    contribution += p.strong_contribution
            support += len(weak_ids) * p.weak_support_cost
        else:
            if member:
                contribution = len(strong_ids) * p.strong_contribution
            support = len(weak_ids) * p.weak_support_cost

        reserve += contribution - support
        total_contribution += contribution
        total_support += support
        if reserve < 0:
            collapse_step = t + 1
            break

    return {
        "collapse_step": collapse_step,
        "full_horizon_survival": collapse_step == p.horizon,
        "reserve_end": reserve,
        "total_contribution": total_contribution,
        "total_support": total_support,
        "false_support": false_support,
        "strong_membership_advantage": strong_advantage,
        "strong_agent_remains_member": member,
        "actuarial_break_even_contribution": actuarial_break_even_contribution(p),
    }


def aggregate_pool(policy: str, p: Params, false_weak_rate: float = 0.0, trials: int = 200) -> dict:
    if trials <= 0:
        raise ValueError("trials must be positive")
    rows = [simulate_pool(seed, policy, p, false_weak_rate) for seed in range(trials)]
    return {
        "mean_collapse_step": mean(r["collapse_step"] for r in rows),
        "full_horizon_fraction": mean(float(r["full_horizon_survival"]) for r in rows),
        "mean_reserve_end": mean(r["reserve_end"] for r in rows),
        "mean_false_support": mean(r["false_support"] for r in rows),
        "strong_membership_advantage": rows[0]["strong_membership_advantage"],
        "strong_agent_remains_member": rows[0]["strong_agent_remains_member"],
        "actuarial_break_even_contribution": rows[0]["actuarial_break_even_contribution"],
    }


def scenario_report(trials: int = 200) -> dict:
    base = Params(strong_to_weak_q=0.03, strong_contribution=0.15)
    low_rank_risk = replace(base, strong_to_weak_q=0.005)
    high_rank_risk_underfunded = replace(base, strong_to_weak_q=0.05, strong_contribution=0.15)
    high_rank_risk_buffered = replace(base, strong_to_weak_q=0.05, strong_contribution=0.22)
    fully_portable = replace(base, portable_outside_coverage=1.0)

    return {
        "base_rank_risk_threshold_q": rank_risk_threshold(base),
        "base_unconditional_contribution_gain": unconditional_contribution_gain(base),
        "base": {
            "unconditional_voluntary": aggregate_pool("unconditional_voluntary", base, trials=trials),
            "self_reported_no_fraud": aggregate_pool("self_reported_pool", base, 0.0, trials),
            "self_reported_10pct_false_weak": aggregate_pool("self_reported_pool", base, 0.10, trials),
            "self_reported_25pct_false_weak": aggregate_pool("self_reported_pool", base, 0.25, trials),
            "reserve_backed": aggregate_pool("reserve_backed_observable_surplus", base, trials=trials),
        },
        "low_rank_risk": aggregate_pool("reserve_backed_observable_surplus", low_rank_risk, trials=trials),
        "high_rank_risk_underfunded": aggregate_pool("reserve_backed_observable_surplus", high_rank_risk_underfunded, trials=trials),
        "high_rank_risk_buffered": aggregate_pool("reserve_backed_observable_surplus", high_rank_risk_buffered, trials=trials),
        "fully_portable_outside_option": {
            "strong_membership_advantage": membership_advantage(fully_portable)[0],
            "rank_risk_threshold_q": rank_risk_threshold(fully_portable),
            "interpretation": "Membership can become unnecessary when the outside option already preserves continuity; lower retention is not itself coexistence failure.",
        },
    }


if __name__ == "__main__":
    import json
    print(json.dumps(scenario_report(), indent=2, sort_keys=True))
