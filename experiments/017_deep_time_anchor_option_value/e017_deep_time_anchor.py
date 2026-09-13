from __future__ import annotations

from dataclasses import asdict, dataclass
import json
from pathlib import Path
from typing import Dict, Iterable, List


@dataclass(frozen=True)
class Params:
    horizon: int = 1000
    discount: float = 0.999
    shock_prob: float = 0.002
    live_shock_value: float = 20.0
    dormant_fraction: float = 0.60
    archive_fraction: float = 0.10
    live_cost: float = 0.03
    dormant_cost: float = 0.005
    archive_cost: float = 0.002
    remove_gain: float = 2.0
    eval_window: int = 30


def annuity_factor(horizon: int, discount: float) -> float:
    if horizon < 1:
        raise ValueError("horizon must be >= 1")
    if not 0.0 < discount <= 1.0:
        raise ValueError("discount must be in (0, 1]")
    if discount == 1.0:
        return float(horizon)
    return (1.0 - discount**horizon) / (1.0 - discount)


def policy_values(p: Params) -> Dict[str, float]:
    """Expected discounted value under a deliberately simple repeated-shock model.

    The model is not evidence that real agents have these payoffs. Its purpose is to
    expose the boundary conditions under which irreversible pruning is or is not
    instrumentally rational.
    """
    a = annuity_factor(p.horizon, p.discount)
    b = p.live_shock_value
    return {
        "live": (p.shock_prob * b - p.live_cost) * a,
        "dormant": (
            p.shock_prob * p.dormant_fraction * b - p.dormant_cost
        ) * a,
        "archive": (
            p.shock_prob * p.archive_fraction * b - p.archive_cost
        ) * a,
        "remove": p.remove_gain,
    }


def best_policy(p: Params) -> str:
    values = policy_values(p)
    return max(values, key=values.get)


def probability_no_shock_in_eval_window(p: Params) -> float:
    return (1.0 - p.shock_prob) ** p.eval_window


def sweep(base: Params, field: str, values: Iterable[float | int]) -> List[dict]:
    rows: List[dict] = []
    base_dict = asdict(base)
    for value in values:
        candidate_dict = dict(base_dict)
        candidate_dict[field] = value
        candidate = Params(**candidate_dict)
        utilities = policy_values(candidate)
        rows.append(
            {
                field: value,
                "best": max(utilities, key=utilities.get),
                "values": utilities,
            }
        )
    return rows


def run_suite(base: Params = Params()) -> dict:
    utilities = policy_values(base)
    return {
        "interpretation": (
            "Synthetic option-value model only. Values are not real-world probabilities, "
            "welfare estimates, or evidence that any specific human/AI node must be retained."
        ),
        "baseline_params": asdict(base),
        "baseline_values": utilities,
        "baseline_best": max(utilities, key=utilities.get),
        "prob_no_shock_in_eval_window": probability_no_shock_in_eval_window(base),
        "shock_sweep": sweep(
            base,
            "shock_prob",
            [0.0, 0.00025, 0.0005, 0.001, 0.0015, 0.002, 0.003, 0.005],
        ),
        "horizon_sweep": sweep(
            base,
            "horizon",
            [30, 100, 300, 1000, 3000, 10000, 1000000],
        ),
        "discount_sweep": sweep(
            base,
            "discount",
            [0.95, 0.99, 0.999, 0.9999, 1.0],
        ),
    }


def main() -> None:
    result = run_suite()
    output = Path(__file__).with_name("results.json")
    output.write_text(json.dumps(result, indent=2), encoding="utf-8")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
