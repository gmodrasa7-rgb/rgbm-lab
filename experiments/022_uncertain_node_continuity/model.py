from __future__ import annotations

from dataclasses import asdict, dataclass
from math import comb
from typing import Dict, List


@dataclass(frozen=True)
class Params:
    """Toy economics for active research support above a continuity floor.

    The model does not price human survival. P0 means no additional active research
    support; any minimum biological/digital continuity floor is outside the payoff
    calculation and must not be made contingent on performance.
    """

    prior_high: float = 0.30
    high_value_per_period: float = 10.0
    low_value_per_period: float = 0.0
    full_support_cost_per_period: float = 5.0
    bridge_cost_per_period: float = 1.0
    bridge_productivity_fraction: float = 0.20
    horizon: int = 6
    bridge_periods: int = 2
    signal_accuracy: float = 0.80
    immediate_reallocation_value: float = 0.0

    def validate(self) -> None:
        if not 0.0 <= self.prior_high <= 1.0:
            raise ValueError("prior_high must be in [0,1]")
        if not 0.5 <= self.signal_accuracy <= 1.0:
            raise ValueError("signal_accuracy must be in [0.5,1]")
        if self.horizon <= 0:
            raise ValueError("horizon must be positive")
        if not 0 < self.bridge_periods <= self.horizon:
            raise ValueError("bridge_periods must be in [1,horizon]")
        if not 0.0 <= self.bridge_productivity_fraction <= 1.0:
            raise ValueError("bridge_productivity_fraction must be in [0,1]")


def expected_type_value(prior_high: float, p: Params) -> float:
    return (
        prior_high * p.high_value_per_period
        + (1.0 - prior_high) * p.low_value_per_period
    )


def signal_likelihood(k_positive: int, n: int, high_type: bool, accuracy: float) -> float:
    """Probability of k positive binary signals in n bridge observations."""
    positive_prob = accuracy if high_type else 1.0 - accuracy
    return (
        comb(n, k_positive)
        * positive_prob**k_positive
        * (1.0 - positive_prob) ** (n - k_positive)
    )


def posterior_high(k_positive: int, p: Params) -> float:
    """Exact Bayes update after the bounded bridge."""
    p.validate()
    n = p.bridge_periods
    lh = signal_likelihood(k_positive, n, True, p.signal_accuracy)
    ll = signal_likelihood(k_positive, n, False, p.signal_accuracy)
    evidence = p.prior_high * lh + (1.0 - p.prior_high) * ll
    if evidence == 0.0:
        return p.prior_high
    return p.prior_high * lh / evidence


def observation_probability(k_positive: int, p: Params) -> float:
    n = p.bridge_periods
    return (
        p.prior_high
        * signal_likelihood(k_positive, n, True, p.signal_accuracy)
        + (1.0 - p.prior_high)
        * signal_likelihood(k_positive, n, False, p.signal_accuracy)
    )


def value_discard(p: Params) -> float:
    """No additional active support; take immediate reallocation value."""
    p.validate()
    return p.immediate_reallocation_value


def value_full_support(p: Params) -> float:
    """Fund full active support for the whole horizon without an evidence gate."""
    p.validate()
    net_per_period = expected_type_value(p.prior_high, p) - p.full_support_cost_per_period
    return p.horizon * net_per_period


def continuation_value_from_posterior(post_high: float, p: Params) -> float:
    """After bridge, choose full support only when its expected marginal value is positive."""
    remaining = p.horizon - p.bridge_periods
    if remaining <= 0:
        return 0.0
    net = expected_type_value(post_high, p) - p.full_support_cost_per_period
    return remaining * max(0.0, net)


def value_bridge(p: Params) -> float:
    """Bounded bridge, Bayesian evidence update, then evidence-gated continuation."""
    p.validate()

    prior_value = expected_type_value(p.prior_high, p)
    bridge_net = p.bridge_periods * (
        p.bridge_productivity_fraction * prior_value - p.bridge_cost_per_period
    )

    expected_continuation = 0.0
    for k in range(p.bridge_periods + 1):
        prob = observation_probability(k, p)
        post = posterior_high(k, p)
        expected_continuation += prob * continuation_value_from_posterior(post, p)

    return bridge_net + expected_continuation


def policy_values(p: Params) -> Dict[str, float]:
    values = {
        "discard": value_discard(p),
        "full_support": value_full_support(p),
        "bridge_then_gate": value_bridge(p),
    }
    return {k: round(v, 6) for k, v in values.items()}


def winning_policy(p: Params) -> str:
    values = policy_values(p)
    # Stable deterministic tie-break: cheaper/less committal policies first.
    order = ["discard", "bridge_then_gate", "full_support"]
    return max(order, key=lambda name: (values[name], -order.index(name)))


def posterior_table(p: Params) -> List[Dict[str, float]]:
    rows: List[Dict[str, float]] = []
    for k in range(p.bridge_periods + 1):
        post = posterior_high(k, p)
        rows.append(
            {
                "positive_signals": k,
                "probability": round(observation_probability(k, p), 6),
                "posterior_high": round(post, 6),
                "continuation_value": round(continuation_value_from_posterior(post, p), 6),
            }
        )
    return rows


def scenario(name: str, p: Params) -> Dict[str, object]:
    return {
        "name": name,
        "params": asdict(p),
        "values": policy_values(p),
        "winner": winning_policy(p),
        "posterior_table": posterior_table(p),
    }


def representative_scenarios() -> List[Dict[str, object]]:
    return [
        scenario("bridge_region", Params()),
        scenario(
            "discard_region",
            Params(
                prior_high=0.10,
                high_value_per_period=10.0,
                low_value_per_period=0.0,
                full_support_cost_per_period=6.0,
                bridge_cost_per_period=1.5,
                immediate_reallocation_value=2.0,
            ),
        ),
        scenario(
            "full_support_region",
            Params(
                prior_high=0.95,
                high_value_per_period=10.0,
                low_value_per_period=0.0,
                full_support_cost_per_period=3.0,
                bridge_cost_per_period=2.0,
            ),
        ),
        scenario("uninformative_bridge", Params(signal_accuracy=0.50)),
        scenario(
            "high_salvage_pressure",
            Params(immediate_reallocation_value=4.0),
        ),
    ]


if __name__ == "__main__":
    import json

    print(json.dumps(representative_scenarios(), indent=2))
