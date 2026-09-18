"""E031 — Deep-Time Butterfly Optionality synthetic benchmark.

Interpretation boundary
-----------------------
This is a transparent toy model, not a forecast of societies, humans, AI systems,
or literal biological genealogy.

It tests one narrow question:
when current productivity only partially predicts long-horizon branch value, how do
irreversible pruning, exploration slack, patron capture, and central simulation alter
reachable future-function value?

No named historical person or unique-ancestor assumption appears in the model.
"""

from __future__ import annotations

from dataclasses import dataclass
import math
import random
from typing import Dict


@dataclass(frozen=True)
class Config:
    n_branches: int = 2_000
    horizon: int = 200
    seed: int = 20260918
    predictability: float = 0.25
    cull_threshold: float = 0.35
    base_discovery_rate: float = 0.0009
    abundance_discovery_multiplier: float = 2.0
    bare_discovery_multiplier: float = 1.0
    patron_discovery_multiplier: float = 1.8
    patron_shutdown_hazard: float = 0.006
    simulation_fidelity: float = 0.35
    recombination_rate: float = 0.0005
    maintenance_cost_per_branch_generation: float = 0.002
    abundance_cost_multiplier: float = 2.0
    patron_cost_multiplier: float = 1.7
    heavy_tail_alpha: float = 1.65


@dataclass(frozen=True)
class Branch:
    current_productivity: float
    latent_future_propensity: float
    discovery_value: float
    recombination_value: float


@dataclass(frozen=True)
class Outcome:
    policy: str
    branches_preserved: int
    low_productivity_branches_preserved: int
    expected_discoveries: float
    expected_recombination_events: float
    expected_future_value: float
    maintenance_cost: float
    net_value: float
    deep_time_option_loss: float


def _clip(x: float) -> float:
    return max(0.0, min(1.0, x))


def _normal_cdf(x: float) -> float:
    return 0.5 * (1.0 + math.erf(x / math.sqrt(2.0)))


def generate_branches(cfg: Config) -> list[Branch]:
    rng = random.Random(cfg.seed)
    rho = _clip(cfg.predictability)
    out: list[Branch] = []
    for _ in range(cfg.n_branches):
        current_latent = rng.gauss(0.0, 1.0)
        independent_future = rng.gauss(0.0, 1.0)
        future_latent = (
            rho * current_latent
            + math.sqrt(max(0.0, 1.0 - rho * rho)) * independent_future
        )

        productivity = _normal_cdf(current_latent)
        future_propensity = _normal_cdf(future_latent)

        # Heavy-tailed but finite-mean discovery value for alpha > 1.
        u = max(1e-12, 1.0 - rng.random())
        pareto = u ** (-1.0 / cfg.heavy_tail_alpha)
        discovery_value = pareto

        # Separate recombination potential avoids making all future value identical.
        recombination_value = 0.5 + rng.random() * 1.5

        out.append(
            Branch(
                current_productivity=productivity,
                latent_future_propensity=future_propensity,
                discovery_value=discovery_value,
                recombination_value=recombination_value,
            )
        )
    return out


def cumulative_discovery_probability(
    branch: Branch,
    cfg: Config,
    multiplier: float,
    survival_factor: float = 1.0,
) -> float:
    per_gen = _clip(
        cfg.base_discovery_rate
        * multiplier
        * (0.15 + 1.70 * branch.latent_future_propensity)
    )
    p = 1.0 - (1.0 - per_gen) ** cfg.horizon
    return _clip(p * survival_factor)


def patron_survival_factor(cfg: Config) -> float:
    return (1.0 - _clip(cfg.patron_shutdown_hazard)) ** cfg.horizon


def recombination_expectation(
    branches: list[Branch],
    cfg: Config,
    multiplier: float,
    survival_factor: float = 1.0,
) -> tuple[float, float]:
    n = len(branches)
    if n < 2:
        return 0.0, 0.0

    # Expected pair count sampled analytically; no O(n^2) materialization.
    pairs = n * (n - 1) / 2.0
    event_prob = _clip(cfg.recombination_rate * multiplier)
    expected_events = pairs * event_prob * survival_factor

    avg_value = sum(b.recombination_value for b in branches) / n
    expected_value = expected_events * avg_value
    return expected_events, expected_value


def _evaluate_preserved(
    name: str,
    preserved: list[Branch],
    all_branches: list[Branch],
    cfg: Config,
    *,
    discovery_multiplier: float,
    cost_multiplier: float,
    survival_factor: float = 1.0,
    simulated_removed_fidelity: float = 0.0,
) -> Outcome:
    expected_discoveries = 0.0
    discovery_value = 0.0

    preserved_ids = {id(b) for b in preserved}

    for b in preserved:
        p = cumulative_discovery_probability(
            b, cfg, discovery_multiplier, survival_factor=survival_factor
        )
        expected_discoveries += p
        discovery_value += p * b.discovery_value

    # Central simulation can recover only a fraction of removed-branch discovery
    # opportunity; it does not create recombination with branches that no longer exist.
    if simulated_removed_fidelity > 0.0:
        for b in all_branches:
            if id(b) in preserved_ids:
                continue
            p = cumulative_discovery_probability(
                b,
                cfg,
                cfg.bare_discovery_multiplier,
                survival_factor=1.0,
            )
            expected_discoveries += p * simulated_removed_fidelity
            discovery_value += p * b.discovery_value * simulated_removed_fidelity

    recomb_events, recomb_value = recombination_expectation(
        preserved,
        cfg,
        multiplier=discovery_multiplier,
        survival_factor=survival_factor,
    )

    future_value = discovery_value + recomb_value
    maintenance = (
        len(preserved)
        * cfg.horizon
        * cfg.maintenance_cost_per_branch_generation
        * cost_multiplier
    )
    net = future_value - maintenance

    oracle_value = sum(
        cumulative_discovery_probability(
            b, cfg, cfg.abundance_discovery_multiplier, survival_factor=1.0
        )
        * b.discovery_value
        for b in all_branches
    )
    _, oracle_recomb = recombination_expectation(
        all_branches,
        cfg,
        multiplier=cfg.abundance_discovery_multiplier,
        survival_factor=1.0,
    )
    oracle_value += oracle_recomb
    option_loss = max(0.0, oracle_value - future_value)

    return Outcome(
        policy=name,
        branches_preserved=len(preserved),
        low_productivity_branches_preserved=sum(
            b.current_productivity < cfg.cull_threshold for b in preserved
        ),
        expected_discoveries=expected_discoveries,
        expected_recombination_events=recomb_events,
        expected_future_value=future_value,
        maintenance_cost=maintenance,
        net_value=net,
        deep_time_option_loss=option_loss,
    )


def run(cfg: Config = Config()) -> Dict[str, Outcome]:
    branches = generate_branches(cfg)
    culled_preserved = [
        b for b in branches if b.current_productivity >= cfg.cull_threshold
    ]

    return {
        "P0_present_value_cull": _evaluate_preserved(
            "P0_present_value_cull",
            culled_preserved,
            branches,
            cfg,
            discovery_multiplier=cfg.bare_discovery_multiplier,
            cost_multiplier=1.0,
        ),
        "P1_bare_continuity": _evaluate_preserved(
            "P1_bare_continuity",
            branches,
            branches,
            cfg,
            discovery_multiplier=cfg.bare_discovery_multiplier,
            cost_multiplier=1.0,
        ),
        "P2_abundant_sovereignty": _evaluate_preserved(
            "P2_abundant_sovereignty",
            branches,
            branches,
            cfg,
            discovery_multiplier=cfg.abundance_discovery_multiplier,
            cost_multiplier=cfg.abundance_cost_multiplier,
        ),
        "P3_cull_plus_central_simulation": _evaluate_preserved(
            "P3_cull_plus_central_simulation",
            culled_preserved,
            branches,
            cfg,
            discovery_multiplier=cfg.bare_discovery_multiplier,
            cost_multiplier=1.0,
            simulated_removed_fidelity=_clip(cfg.simulation_fidelity),
        ),
        "P4_patron_dependent_abundance": _evaluate_preserved(
            "P4_patron_dependent_abundance",
            branches,
            branches,
            cfg,
            discovery_multiplier=cfg.patron_discovery_multiplier,
            cost_multiplier=cfg.patron_cost_multiplier,
            survival_factor=patron_survival_factor(cfg),
        ),
    }


if __name__ == "__main__":
    print("E031 synthetic deep-time optionality benchmark — NOT empirically calibrated")
    for name, row in run().items():
        print(name, row)
