"""E026 — Effective-independence / correlated-error synthetic sweep.

Interpretation boundary
-----------------------
This benchmark does not model real LLMs, humans, or institutions. It isolates one
mechanism: systematic lineage bias plus correlated error under regime shift.

It intentionally does NOT encode a benefit for "debate" or "interaction" itself.
If independent static pooling performs equally well, the benchmark should say so.
That prevents the Cross-Reasoning label from receiving a free advantage.
"""

from __future__ import annotations

from dataclasses import dataclass
import math
import random
from typing import Iterable


@dataclass(frozen=True)
class Config:
    n_tasks: int = 20_000
    seed: int = 20260918
    members: int = 5
    shift_probability: float = 0.25
    shift_strength: float = 1.40
    lineage_bias_sd: float = 0.35
    noise_sd: float = 0.75


@dataclass(frozen=True)
class Task:
    truth: int
    regime_shift: bool
    common_noise: float
    dominant_lineage_bias: float
    independent_biases: tuple[float, ...]
    idiosyncratic_noise: tuple[float, ...]


@dataclass(frozen=True)
class Result:
    correctness: float
    shift_correctness: float
    normal_correctness: float
    true_correction_rate: float
    false_correction_rate: float
    failure_correlation_proxy: float
    cost_units: float
    correctness_per_cost: float


def _sign(x: float) -> int:
    return 1 if x >= 0 else -1


def generate_tasks(cfg: Config) -> list[Task]:
    rng = random.Random(cfg.seed)
    tasks: list[Task] = []
    for _ in range(cfg.n_tasks):
        truth = 1 if rng.random() < 0.5 else -1
        shifted = rng.random() < cfg.shift_probability

        # Dominant lineage acquires a systematic anti-truth bias after regime shift.
        dominant_bias = rng.gauss(0.0, cfg.lineage_bias_sd)
        if shifted:
            dominant_bias += -cfg.shift_strength * truth

        independent_biases = tuple(
            rng.gauss(0.0, cfg.lineage_bias_sd)
            for _ in range(cfg.members)
        )
        # Independent lineages are not granted knowledge of the shift. They simply
        # do not all share the dominant lineage's specific systematic bias.
        idio = tuple(rng.gauss(0.0, cfg.noise_sd) for _ in range(cfg.members))
        common = rng.gauss(0.0, cfg.noise_sd)
        tasks.append(
            Task(
                truth=truth,
                regime_shift=shifted,
                common_noise=common,
                dominant_lineage_bias=dominant_bias,
                independent_biases=independent_biases,
                idiosyncratic_noise=idio,
            )
        )
    return tasks


def _correlated_noise(task: Task, i: int, rho: float, noise_sd: float) -> float:
    rho = max(0.0, min(1.0, rho))
    # common_noise and idiosyncratic components both have noise_sd scale.
    return (
        math.sqrt(rho) * task.common_noise
        + math.sqrt(1.0 - rho) * task.idiosyncratic_noise[i]
    )


def single_strong_prediction(task: Task, cfg: Config) -> int:
    """Same total nominal compute concentrated in one lineage.

    More compute reduces random noise by sqrt(members) but does not remove the
    lineage's systematic bias.
    """
    noise = task.idiosyncratic_noise[0] / math.sqrt(cfg.members)
    score = task.truth + task.dominant_lineage_bias + noise
    return _sign(score)


def same_lineage_ensemble_prediction(
    task: Task,
    cfg: Config,
    *,
    rho: float,
) -> int:
    scores = [
        task.truth
        + task.dominant_lineage_bias
        + _correlated_noise(task, i, rho, cfg.noise_sd)
        for i in range(cfg.members)
    ]
    return _sign(sum(scores) / len(scores))


def independent_lineage_prediction(
    task: Task,
    cfg: Config,
    *,
    rho: float = 0.0,
) -> int:
    scores = [
        task.truth
        + task.independent_biases[i]
        + _correlated_noise(task, i, rho, cfg.noise_sd)
        for i in range(cfg.members)
    ]
    return _sign(sum(scores) / len(scores))


def static_pool_independent_prediction(task: Task, cfg: Config) -> int:
    """Matched non-interactive baseline.

    Uses the same independent signals and equal-weight pooling as the structured
    synthetic method. Therefore this toy model grants *no* interaction bonus.
    """
    return independent_lineage_prediction(task, cfg, rho=0.0)


def evaluate_predictions(
    tasks: Iterable[Task],
    predictions: Iterable[int],
    baseline_predictions: Iterable[int],
    *,
    cost_units: float,
) -> Result:
    rows = list(zip(tasks, predictions, baseline_predictions))
    if not rows:
        return Result(0.0, 0.0, 0.0, 0.0, 0.0, 0.0, cost_units, 0.0)

    correct = sum(pred == task.truth for task, pred, _ in rows)
    shifted = [(task, pred, base) for task, pred, base in rows if task.regime_shift]
    normal = [(task, pred, base) for task, pred, base in rows if not task.regime_shift]

    def acc(group):
        if not group:
            return 0.0
        return sum(pred == task.truth for task, pred, _ in group) / len(group)

    true_corrections = sum(
        base != task.truth and pred == task.truth
        for task, pred, base in rows
    )
    false_corrections = sum(
        base == task.truth and pred != task.truth
        for task, pred, base in rows
    )

    # Proxy: conditional failure persistence when the dominant baseline fails.
    baseline_failures = [
        (task, pred)
        for task, pred, base in rows
        if base != task.truth
    ]
    if baseline_failures:
        failure_corr = sum(
            pred != task.truth for task, pred in baseline_failures
        ) / len(baseline_failures)
    else:
        failure_corr = 0.0

    correctness = correct / len(rows)
    return Result(
        correctness=correctness,
        shift_correctness=acc(shifted),
        normal_correctness=acc(normal),
        true_correction_rate=true_corrections / len(rows),
        false_correction_rate=false_corrections / len(rows),
        failure_correlation_proxy=failure_corr,
        cost_units=cost_units,
        correctness_per_cost=correctness / cost_units,
    )


def run(cfg: Config = Config()) -> dict[str, Result]:
    tasks = generate_tasks(cfg)
    baseline = [single_strong_prediction(t, cfg) for t in tasks]

    methods = {
        "single_strong": baseline,
        "same_lineage_rho_0_95": [
            same_lineage_ensemble_prediction(t, cfg, rho=0.95) for t in tasks
        ],
        "same_lineage_rho_0_70": [
            same_lineage_ensemble_prediction(t, cfg, rho=0.70) for t in tasks
        ],
        "independent_static_pool": [
            static_pool_independent_prediction(t, cfg) for t in tasks
        ],
        "independent_structured_toy": [
            independent_lineage_prediction(t, cfg, rho=0.0) for t in tasks
        ],
    }

    # Equal nominal member-budget for all ensemble methods. single_strong is modeled
    # as concentrating those same units into one lineage.
    return {
        name: evaluate_predictions(
            tasks,
            preds,
            baseline,
            cost_units=float(cfg.members),
        )
        for name, preds in methods.items()
    }


def correlation_sweep(
    cfg: Config = Config(),
    rhos: tuple[float, ...] = (0.0, 0.25, 0.5, 0.75, 0.95),
) -> dict[float, Result]:
    tasks = generate_tasks(cfg)
    baseline = [single_strong_prediction(t, cfg) for t in tasks]
    return {
        rho: evaluate_predictions(
            tasks,
            [same_lineage_ensemble_prediction(t, cfg, rho=rho) for t in tasks],
            baseline,
            cost_units=float(cfg.members),
        )
        for rho in rhos
    }


if __name__ == "__main__":
    print("E026 synthetic independence sweep — NOT empirically calibrated")
    for name, result in run().items():
        print(name, result)
