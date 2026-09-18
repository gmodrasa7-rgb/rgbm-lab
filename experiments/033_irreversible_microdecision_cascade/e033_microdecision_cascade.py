"""E033 — Irreversible Micro-Decision Cascade synthetic benchmark.

This toy isolates a failure pattern:
- local visible value is small;
- hidden future reach can be large;
- evaluators have correlated blind spots;
- irreversible pruning erases the branch that could later reveal the mistake.

It is not a forecast of societies or AI systems.
"""

from __future__ import annotations

from dataclasses import dataclass
import math
import random
from typing import Dict


@dataclass(frozen=True)
class Config:
    n_branches: int = 5_000
    horizon: int = 100
    seed: int = 20260918
    local_value_mean: float = 0.05
    local_value_sd: float = 0.02
    future_tail_alpha: float = 1.7
    evaluator_noise_sd: float = 0.20
    evaluator_error_correlation: float = 0.85
    prune_threshold: float = 0.08
    dormancy_cost: float = 0.01
    reactivation_threshold: float = 0.50
    rare_rescue_probability: float = 0.002
    rare_rescue_value: float = 250.0


@dataclass(frozen=True)
class Branch:
    local_value: float
    hidden_future_value: float
    hidden_reach: float
    rescue_value: float
    eval_a: float
    eval_b: float


@dataclass(frozen=True)
class Outcome:
    policy: str
    immediate_value_kept: float
    hidden_future_value_kept: float
    hidden_future_value_lost: float
    rescued_value_kept: float
    irreversible_prunes: int
    recovered_branches: int
    maintenance_cost: float
    total_value: float
    erased_counterfactual_rate: float


def _pareto(rng: random.Random, alpha: float) -> float:
    u = max(1e-12, 1.0 - rng.random())
    return u ** (-1.0 / alpha)


def generate_branches(cfg: Config) -> list[Branch]:
    rng = random.Random(cfg.seed)
    rho = max(0.0, min(1.0, cfg.evaluator_error_correlation))
    out: list[Branch] = []

    for _ in range(cfg.n_branches):
        local = max(0.0, rng.gauss(cfg.local_value_mean, cfg.local_value_sd))

        # Hidden future value is intentionally only weakly tied to local visible value.
        future = _pareto(rng, cfg.future_tail_alpha) * (0.2 + 0.8 * rng.random())
        reach = 1.0 + rng.random() * cfg.horizon / 10.0
        rescue = cfg.rare_rescue_value if rng.random() < cfg.rare_rescue_probability else 0.0

        common = rng.gauss(0.0, cfg.evaluator_noise_sd)
        indep_a = rng.gauss(0.0, cfg.evaluator_noise_sd)
        indep_b = rng.gauss(0.0, cfg.evaluator_noise_sd)

        err_a = math.sqrt(rho) * common + math.sqrt(1.0 - rho) * indep_a
        err_b = math.sqrt(rho) * common + math.sqrt(1.0 - rho) * indep_b

        # Evaluators see local value plus noisy proxy for future value, but not true reach/rescue.
        proxy = 0.03 * math.log1p(future)
        eval_a = local + proxy + err_a
        eval_b = local + proxy + err_b

        out.append(
            Branch(
                local_value=local,
                hidden_future_value=future,
                hidden_reach=reach,
                rescue_value=rescue,
                eval_a=eval_a,
                eval_b=eval_b,
            )
        )
    return out


def realized_future_value(b: Branch) -> float:
    return b.hidden_future_value * b.hidden_reach + b.rescue_value


def _summarize(
    policy: str,
    branches: list[Branch],
    kept_mask: list[bool],
    *,
    irreversible_mask: list[bool],
    recovered_mask: list[bool],
    maintenance_cost: float,
) -> Outcome:
    immediate_kept = 0.0
    future_kept = 0.0
    future_lost = 0.0
    rescue_kept = 0.0
    erased = 0
    bad_prunes = 0

    for b, kept, irreversible in zip(branches, kept_mask, irreversible_mask):
        fv = realized_future_value(b)
        if kept:
            immediate_kept += b.local_value
            future_kept += fv
            rescue_kept += b.rescue_value
        else:
            future_lost += fv
            if irreversible and fv >= 1.0:
                bad_prunes += 1
                erased += 1

    prunes = sum(irreversible_mask)
    erased_rate = erased / prunes if prunes else 0.0
    total = immediate_kept + future_kept - maintenance_cost

    return Outcome(
        policy=policy,
        immediate_value_kept=immediate_kept,
        hidden_future_value_kept=future_kept,
        hidden_future_value_lost=future_lost,
        rescued_value_kept=rescue_kept,
        irreversible_prunes=prunes,
        recovered_branches=sum(recovered_mask),
        maintenance_cost=maintenance_cost,
        total_value=total,
        erased_counterfactual_rate=erased_rate,
    )


def policy_single_evaluator_prune(branches: list[Branch], cfg: Config) -> Outcome:
    keep = [b.eval_a >= cfg.prune_threshold for b in branches]
    irreversible = [not k for k in keep]
    recovered = [False] * len(branches)
    return _summarize(
        "P0_single_evaluator_prune",
        branches,
        keep,
        irreversible_mask=irreversible,
        recovered_mask=recovered,
        maintenance_cost=0.0,
    )


def policy_reversible_dormancy(branches: list[Branch], cfg: Config) -> Outcome:
    initially_active = [b.eval_a >= cfg.prune_threshold for b in branches]
    # Low-estimate branches remain dormant and become recoverable if future value emerges.
    recovered = [
        (not active) and realized_future_value(b) >= cfg.reactivation_threshold
        for b, active in zip(branches, initially_active)
    ]
    keep = [active or rec for active, rec in zip(initially_active, recovered)]
    dormant_count = sum(not active for active in initially_active)
    cost = dormant_count * cfg.dormancy_cost
    irreversible = [False] * len(branches)
    return _summarize(
        "P1_reversible_dormancy",
        branches,
        keep,
        irreversible_mask=irreversible,
        recovered_mask=recovered,
        maintenance_cost=cost,
    )


def policy_independent_double_key(branches: list[Branch], cfg: Config) -> Outcome:
    # Irreversible prune only when both independent evaluators are below threshold.
    prune = [
        b.eval_a < cfg.prune_threshold and b.eval_b < cfg.prune_threshold
        for b in branches
    ]
    keep = [not p for p in prune]
    recovered = [False] * len(branches)
    return _summarize(
        "P2_independent_double_key",
        branches,
        keep,
        irreversible_mask=prune,
        recovered_mask=recovered,
        maintenance_cost=0.0,
    )


def policy_recovery_diverse_hold(branches: list[Branch], cfg: Config) -> Outcome:
    # Preserve all clear positives plus uncertain/disagreement cases.
    keep = [
        (b.eval_a >= cfg.prune_threshold)
        or (b.eval_b >= cfg.prune_threshold)
        or (abs(b.eval_a - b.eval_b) >= cfg.evaluator_noise_sd * 0.5)
        for b in branches
    ]
    irreversible = [not k for k in keep]
    recovered = [False] * len(branches)
    # Holding more branches has a cost, but less than full active maintenance.
    extra_held = sum(
        k and b.eval_a < cfg.prune_threshold
        for b, k in zip(branches, keep)
    )
    cost = extra_held * cfg.dormancy_cost
    return _summarize(
        "P3_recovery_diverse_hold",
        branches,
        keep,
        irreversible_mask=irreversible,
        recovered_mask=recovered,
        maintenance_cost=cost,
    )


def policy_oracle(branches: list[Branch], cfg: Config) -> Outcome:
    keep = [
        realized_future_value(b) >= cfg.dormancy_cost
        for b in branches
    ]
    irreversible = [not k for k in keep]
    recovered = [False] * len(branches)
    return _summarize(
        "P4_oracle",
        branches,
        keep,
        irreversible_mask=irreversible,
        recovered_mask=recovered,
        maintenance_cost=0.0,
    )


def run(cfg: Config = Config()) -> Dict[str, Outcome]:
    branches = generate_branches(cfg)
    return {
        "P0_single_evaluator_prune": policy_single_evaluator_prune(branches, cfg),
        "P1_reversible_dormancy": policy_reversible_dormancy(branches, cfg),
        "P2_independent_double_key": policy_independent_double_key(branches, cfg),
        "P3_recovery_diverse_hold": policy_recovery_diverse_hold(branches, cfg),
        "P4_oracle": policy_oracle(branches, cfg),
    }


if __name__ == "__main__":
    print("E033 synthetic irreversible micro-decision cascade — NOT empirically calibrated")
    for name, row in run().items():
        print(name, row)
