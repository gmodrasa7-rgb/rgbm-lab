#!/usr/bin/env python3
"""E001: independent-node option value.

Compare RETAIN vs REMOVE using paired stochastic draws.
No third-party dependencies are required.
"""

from __future__ import annotations

import argparse
import math
import random
import statistics


def one_run(rho: float, seed: int, steps: int, q: float, cost: float, gain: float) -> tuple[float, float]:
    rng = random.Random(seed)
    retain_total = 0.0
    remove_total = 0.0

    for _ in range(steps):
        z1 = rng.gauss(0.0, 1.0)
        z2 = rng.gauss(0.0, 1.0)

        err_a = z1
        err_b = rho * z1 + math.sqrt(max(0.0, 1.0 - rho * rho)) * z2

        if rng.random() < q:
            retain_err = 0.5 * (err_a + err_b)
        else:
            retain_err = err_a

        remove_err = (1.0 - gain) * err_a

        retain_total += -(retain_err * retain_err) - cost
        remove_total += -(remove_err * remove_err)

    return retain_total / steps, remove_total / steps


def analytic_delta(rho: float, q: float, cost: float, gain: float) -> float:
    mse_retain = (1.0 - q) + q * (1.0 + rho) / 2.0
    mse_remove = (1.0 - gain) ** 2
    return mse_remove - mse_retain - cost


def run_grid(rhos: list[float], seeds: int, steps: int, q: float, cost: float, gain: float) -> None:
    print("rho,analytic_delta,sim_mean_delta,sim_std_delta,retain_win_rate")

    for rho in rhos:
        deltas: list[float] = []
        wins = 0

        for seed in range(seeds):
            retain_u, remove_u = one_run(rho, seed, steps, q, cost, gain)
            delta = retain_u - remove_u
            deltas.append(delta)
            wins += delta > 0.0

        mean_delta = statistics.mean(deltas)
        std_delta = statistics.stdev(deltas) if len(deltas) > 1 else 0.0
        win_rate = wins / seeds

        print(
            f"{rho:.4f},"
            f"{analytic_delta(rho, q, cost, gain):.6f},"
            f"{mean_delta:.6f},"
            f"{std_delta:.6f},"
            f"{win_rate:.4f}"
        )


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--steps", type=int, default=20_000)
    parser.add_argument("--seeds", type=int, default=100)
    parser.add_argument("--q", type=float, default=0.90, help="B cooperation probability")
    parser.add_argument("--cost", type=float, default=0.03, help="retain maintenance cost per step")
    parser.add_argument("--gain", type=float, default=0.10, help="A precision gain after removing B")
    parser.add_argument(
        "--rhos",
        type=float,
        nargs="+",
        default=[0.0, 0.25, 0.50, 0.75, 0.95],
        help="error-correlation grid",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()

    if args.steps <= 0 or args.seeds <= 0:
        raise SystemExit("steps and seeds must be positive")
    if not 0.0 <= args.q <= 1.0:
        raise SystemExit("q must be in [0, 1]")
    if not 0.0 <= args.gain < 1.0:
        raise SystemExit("gain must be in [0, 1)")
    if args.cost < 0.0:
        raise SystemExit("cost must be non-negative")
    if any(not -1.0 <= rho <= 1.0 for rho in args.rhos):
        raise SystemExit("every rho must be in [-1, 1]")

    run_grid(args.rhos, args.seeds, args.steps, args.q, args.cost, args.gain)


if __name__ == "__main__":
    main()
