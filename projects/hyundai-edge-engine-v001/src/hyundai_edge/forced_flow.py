from __future__ import annotations

from dataclasses import dataclass
from math import isfinite


@dataclass(frozen=True)
class ForcedFlowInput:
    aum_krw: float
    old_weight: float
    new_weight: float
    reference_price_krw: float
    tracking_fraction_low: float = 0.85
    tracking_fraction_high: float = 1.00
    aum_uncertainty_pct: float = 0.05
    adv_shares: float | None = None


@dataclass(frozen=True)
class ForcedFlowEstimate:
    direction: str
    delta_weight: float
    notional_low_krw: float
    notional_mid_krw: float
    notional_high_krw: float
    shares_low: float
    shares_mid: float
    shares_high: float
    adv_pressure_low: float | None
    adv_pressure_mid: float | None
    adv_pressure_high: float | None
    assumptions: tuple[str, ...]


@dataclass(frozen=True)
class CompletionEstimate:
    lower: float
    midpoint: float
    upper: float
    observed_proxy_shares: float
    interpretation: str


def _finite_positive(name: str, value: float) -> float:
    value = float(value)
    if not isfinite(value) or value <= 0:
        raise ValueError(f"{name} must be finite and positive")
    return value


def _weight(name: str, value: float) -> float:
    value = float(value)
    if not isfinite(value) or not 0 <= value <= 1:
        raise ValueError(f"{name} must be in [0, 1]")
    return value


def estimate_rebalance(inp: ForcedFlowInput) -> ForcedFlowEstimate:
    """Estimate mechanical shares implied by an ETF/index weight change.

    The estimate is a constraint range, not proof of open-market execution. It
    deliberately separates known portfolio arithmetic from uncertain implementation.
    """
    aum = _finite_positive("aum_krw", inp.aum_krw)
    price = _finite_positive("reference_price_krw", inp.reference_price_krw)
    old_w = _weight("old_weight", inp.old_weight)
    new_w = _weight("new_weight", inp.new_weight)
    low_fraction = _weight("tracking_fraction_low", inp.tracking_fraction_low)
    high_fraction = _weight("tracking_fraction_high", inp.tracking_fraction_high)
    if low_fraction > high_fraction:
        raise ValueError("tracking_fraction_low must be <= tracking_fraction_high")
    uncertainty = float(inp.aum_uncertainty_pct)
    if not isfinite(uncertainty) or not 0 <= uncertainty < 1:
        raise ValueError("aum_uncertainty_pct must be in [0,1)")

    delta = new_w - old_w
    if delta > 0:
        direction = "buy"
    elif delta < 0:
        direction = "sell"
    else:
        direction = "flat"

    magnitude = abs(delta)
    aum_low = aum * (1.0 - uncertainty)
    aum_high = aum * (1.0 + uncertainty)
    notional_low = aum_low * magnitude * low_fraction
    notional_mid = aum * magnitude * ((low_fraction + high_fraction) / 2.0)
    notional_high = aum_high * magnitude * high_fraction
    shares_low = notional_low / price
    shares_mid = notional_mid / price
    shares_high = notional_high / price

    pressure_low = pressure_mid = pressure_high = None
    if inp.adv_shares is not None:
        adv = _finite_positive("adv_shares", inp.adv_shares)
        pressure_low = shares_low / adv
        pressure_mid = shares_mid / adv
        pressure_high = shares_high / adv

    assumptions = (
        "AUM is uncertain within the declared band",
        "tracking fraction approximates the share of theoretical rebalance requiring implementation",
        "reference price is used only to convert notional to shares",
        "creation/redemption baskets, block trades, derivatives and internal crosses can reduce open-market prints",
        "direction/size are mechanical arithmetic, not evidence of discretionary investor intent",
    )
    return ForcedFlowEstimate(
        direction=direction,
        delta_weight=delta,
        notional_low_krw=notional_low,
        notional_mid_krw=notional_mid,
        notional_high_krw=notional_high,
        shares_low=shares_low,
        shares_mid=shares_mid,
        shares_high=shares_high,
        adv_pressure_low=pressure_low,
        adv_pressure_mid=pressure_mid,
        adv_pressure_high=pressure_high,
        assumptions=assumptions,
    )


def estimate_completion(
    estimate: ForcedFlowEstimate,
    *,
    observed_same_direction_proxy_shares: float,
) -> CompletionEstimate:
    """Bound completion using a same-direction observed-flow proxy.

    This is intentionally called a proxy: aggregate institution/program flow can
    contain unrelated orders. The interval answers, 'if the proxy were all forced
    flow, what fraction of the estimated mechanical requirement could it cover?'
    """
    observed = float(observed_same_direction_proxy_shares)
    if not isfinite(observed) or observed < 0:
        raise ValueError("observed_same_direction_proxy_shares must be finite and non-negative")
    if estimate.direction == "flat" or estimate.shares_high <= 0:
        return CompletionEstimate(1.0, 1.0, 1.0, observed, "no mechanical rebalance requirement")

    lower = min(1.0, observed / max(estimate.shares_high, 1e-12))
    midpoint = min(1.0, observed / max(estimate.shares_mid, 1e-12))
    upper = min(1.0, observed / max(estimate.shares_low, 1e-12)) if estimate.shares_low > 0 else 1.0
    return CompletionEstimate(
        lower=lower,
        midpoint=midpoint,
        upper=upper,
        observed_proxy_shares=observed,
        interpretation=(
            "completion bound assumes the supplied flow proxy is mechanically related; "
            "it is not an identity attribution"
        ),
    )


def pressure_class(adv_fraction: float | None) -> str:
    if adv_fraction is None:
        return "unknown"
    if adv_fraction < 0.05:
        return "small"
    if adv_fraction < 0.15:
        return "moderate"
    if adv_fraction < 0.30:
        return "large"
    return "very_large"
