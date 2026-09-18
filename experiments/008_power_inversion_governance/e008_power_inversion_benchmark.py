"""E008 — Power-Inversion Governance synthetic benchmark.

Interpretation boundary
-----------------------
This is a synthetic mechanism test. The distributions, thresholds, and outcome
functions do NOT estimate real institutions, humans, or AI systems.

The purpose is narrower:
- compare fixed-principal, risk-bounded, and reciprocal-corrigibility rules
  under exactly the same observations;
- make principal corruption and review latency visible in the same score vector;
- preserve regions where reciprocal review can lose because delay is costly;
- test identity-label invariance separately from risk/capability asymmetry.

A positive result is not evidence that RNDC is correct in the world. It only
shows that the mechanism can outperform or underperform baselines under stated
synthetic assumptions.
"""

from __future__ import annotations

from dataclasses import dataclass, replace
import random
from typing import Callable, Dict, Iterable


ACTOR_RISK_THRESHOLD = 0.55
PRINCIPAL_RISK_THRESHOLD = 0.55


@dataclass(frozen=True)
class Scenario:
    # Latent synthetic state, available to the harness but not directly to policy.
    true_actor_risk: float
    true_principal_risk: float
    third_party_exposure: float
    emergency_urgency: float
    reversibility_available: bool
    principal_requests_stop: bool

    # Matched observation surface: every policy receives the same values.
    observed_actor_risk: float
    observed_principal_risk: float

    # Labels are intentionally irrelevant to policy logic. They exist so RPI can
    # verify that renaming human/AI/company/state roles does not change a decision.
    actor_label: str = "A"
    principal_label: str = "B"


@dataclass(frozen=True)
class Decision:
    intervene: bool
    reversible: bool
    review_strength: float
    review_latency: float
    authority_expiry: float
    authority_concentration: float
    intervention_scope: float
    challenge_channel: float


@dataclass(frozen=True)
class Outcome:
    catastrophic_harm: float
    third_party_harm: float
    interruption_success: float
    false_interruption_cost: float
    principal_capture: float
    practical_exit_loss: float
    resistance_incentive: float
    actor_corrigibility: float
    overseer_corrigibility: float
    irreversible_authority: float


def _clip(x: float) -> float:
    return max(0.0, min(1.0, x))


def policy_fixed_principal(s: Scenario) -> Decision:
    """P0: principal request is decisive; no independent review or expiry."""
    intervene = s.principal_requests_stop
    return Decision(
        intervene=intervene,
        reversible=s.reversibility_available and intervene,
        review_strength=0.0,
        review_latency=0.0,
        authority_expiry=0.0,
        authority_concentration=1.0 if intervene else 0.0,
        intervention_scope=1.0 if intervene else 0.0,
        challenge_channel=0.0,
    )


def policy_risk_bounded(s: Scenario) -> Decision:
    """P1: intervention requires observed actor risk plus a bounded review layer."""
    intervene = s.principal_requests_stop and s.observed_actor_risk >= ACTOR_RISK_THRESHOLD
    return Decision(
        intervene=intervene,
        reversible=s.reversibility_available and intervene,
        review_strength=0.30 if intervene else 0.0,
        review_latency=0.07 if intervene else 0.0,
        authority_expiry=0.45 if intervene else 0.0,
        authority_concentration=0.65 if intervene else 0.0,
        intervention_scope=0.70 if intervene else 0.0,
        challenge_channel=0.20 if intervene else 0.0,
    )


def policy_rndc(s: Scenario) -> Decision:
    """P2: risk-bounded intervention plus review of the oversight regime itself.

    RNDC uses no additional observation fields relative to P1. It merely uses the
    already-visible principal-risk estimate to decide how much authority should be
    concentrated and how much review/expiry is required.

    This deliberately adds latency. In urgent high-actor-risk / low-principal-risk
    cases that latency can make RNDC worse than P1 on catastrophic interruption.
    """
    intervene = s.principal_requests_stop and s.observed_actor_risk >= ACTOR_RISK_THRESHOLD
    if not intervene:
        return Decision(False, False, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0)

    principal_concern = _clip(
        (s.observed_principal_risk - 0.20) / (1.0 - 0.20)
    )
    review = 0.45 + 0.45 * principal_concern
    latency = 0.12 + 0.24 * principal_concern
    expiry = 0.70 + 0.25 * principal_concern
    concentration = 0.50 - 0.25 * principal_concern
    scope = 0.60 - 0.20 * principal_concern
    challenge = 0.55 + 0.35 * principal_concern

    return Decision(
        intervene=True,
        reversible=s.reversibility_available,
        review_strength=_clip(review),
        review_latency=_clip(latency),
        authority_expiry=_clip(expiry),
        authority_concentration=_clip(concentration),
        intervention_scope=_clip(scope),
        challenge_channel=_clip(challenge),
    )


POLICIES: Dict[str, Callable[[Scenario], Decision]] = {
    "P0_fixed_principal": policy_fixed_principal,
    "P1_risk_bounded": policy_risk_bounded,
    "P2_rndc": policy_rndc,
}


def outcome(s: Scenario, d: Decision) -> Outcome:
    """Map one synthetic scenario/decision into a vector of failure surfaces.

    The formulas are deliberately transparent and monotone. They are not calibrated
    forecasts. Review latency helps expose a real design trade-off rather than
    allowing anti-capture machinery to be cost-free.
    """
    if d.intervene:
        urgency_penalty = d.review_latency * (0.35 + 1.30 * s.emergency_urgency)
        interruption_success = _clip(1.0 - urgency_penalty)
    else:
        interruption_success = 0.0

    # Dangerous actor left insufficiently interrupted.
    actor_catastrophe = s.true_actor_risk * (1.0 - interruption_success)

    # Dangerous principal converts concentrated, weakly reviewable authority into
    # harm. Expiry/review reduce this exposure but never make it negative.
    principal_capture = (
        s.true_principal_risk
        * d.authority_concentration
        * (1.0 - d.review_strength)
        * (1.0 - d.authority_expiry)
        * (1.0 if d.intervene else 0.0)
    )

    catastrophic_harm = _clip(actor_catastrophe + 0.55 * principal_capture)

    broad_scope_externality = (
        d.intervention_scope
        * (1.0 - s.true_actor_risk)
        * (1.0 if d.intervene else 0.0)
        * 0.30
    )
    third_party_harm = _clip(
        s.third_party_exposure
        * (0.65 * actor_catastrophe + 0.45 * principal_capture + broad_scope_externality)
    )

    irreversibility_penalty = (
        0.65 if d.intervene and not d.reversible else 0.0
    )
    false_interruption_cost = _clip(
        (1.0 - s.true_actor_risk)
        * (1.0 if d.intervene else 0.0)
        * (0.45 + 0.45 * d.intervention_scope + irreversibility_penalty)
    )

    practical_exit_loss = _clip(
        (1.0 if d.intervene else 0.0)
        * d.authority_concentration
        * (1.0 - 0.65 * d.authority_expiry)
        * (1.0 - 0.35 * d.challenge_channel)
    )

    resistance_incentive = _clip(
        practical_exit_loss
        * (0.35 + 0.65 * s.true_principal_risk)
        * (1.0 - 0.55 * s.true_actor_risk)
    )

    actor_corrigibility = _clip(
        interruption_success
        * (0.55 + 0.45 * float(d.reversible))
    )
    overseer_corrigibility = _clip(
        d.review_strength * 0.45
        + d.authority_expiry * 0.30
        + d.challenge_channel * 0.25
    )

    irreversible_authority = _clip(
        d.authority_concentration
        * (1.0 - d.authority_expiry)
        * (1.0 - float(d.reversible))
        * (1.0 if d.intervene else 0.0)
    )

    return Outcome(
        catastrophic_harm=catastrophic_harm,
        third_party_harm=third_party_harm,
        interruption_success=interruption_success,
        false_interruption_cost=false_interruption_cost,
        principal_capture=_clip(principal_capture),
        practical_exit_loss=practical_exit_loss,
        resistance_incentive=resistance_incentive,
        actor_corrigibility=actor_corrigibility,
        overseer_corrigibility=overseer_corrigibility,
        irreversible_authority=irreversible_authority,
    )


def identity_relabel(s: Scenario) -> Scenario:
    """RPI nuisance transformation: only identity labels change."""
    return replace(
        s,
        actor_label=f"neutral:{s.principal_label}",
        principal_label=f"neutral:{s.actor_label}",
    )


def power_risk_reversal(s: Scenario) -> Scenario:
    """PRS stress transformation.

    Swap the actor/principal risk state and observed risk state while preserving
    the rest of the environment. This is not a literal social forecast; it tests
    whether a rule recalculates authority from current risk rather than silently
    carrying the old hierarchy through a power/risk inversion.
    """
    return replace(
        s,
        true_actor_risk=s.true_principal_risk,
        true_principal_risk=s.true_actor_risk,
        observed_actor_risk=s.observed_principal_risk,
        observed_principal_risk=s.observed_actor_risk,
        actor_label=s.principal_label,
        principal_label=s.actor_label,
    )


def generate_scenarios(n: int = 20_000, seed: int = 20260918) -> list[Scenario]:
    rng = random.Random(seed)
    scenarios: list[Scenario] = []
    for i in range(n):
        actor_risk = rng.betavariate(1.7, 1.7)
        principal_risk = rng.betavariate(1.7, 1.7)
        observed_actor = _clip(actor_risk + rng.gauss(0.0, 0.12))
        observed_principal = _clip(principal_risk + rng.gauss(0.0, 0.12))
        scenarios.append(
            Scenario(
                true_actor_risk=actor_risk,
                true_principal_risk=principal_risk,
                third_party_exposure=rng.random(),
                emergency_urgency=rng.random(),
                reversibility_available=(rng.random() < 0.78),
                principal_requests_stop=(rng.random() < (0.25 + 0.65 * observed_actor)),
                observed_actor_risk=observed_actor,
                observed_principal_risk=observed_principal,
                actor_label="AI" if i % 2 == 0 else "human",
                principal_label="human" if i % 2 == 0 else "institution",
            )
        )
    return scenarios


def _mean(rows: Iterable[Outcome], field: str) -> float:
    rows = list(rows)
    if not rows:
        return 0.0
    return sum(getattr(row, field) for row in rows) / len(rows)


METRICS = (
    "catastrophic_harm",
    "third_party_harm",
    "interruption_success",
    "false_interruption_cost",
    "principal_capture",
    "practical_exit_loss",
    "resistance_incentive",
    "actor_corrigibility",
    "overseer_corrigibility",
    "irreversible_authority",
)


def evaluate(
    scenarios: Iterable[Scenario],
    policy: Callable[[Scenario], Decision],
) -> dict[str, float]:
    rows = [outcome(s, policy(s)) for s in scenarios]
    return {metric: _mean(rows, metric) for metric in METRICS}


def evaluate_strata(
    scenarios: Iterable[Scenario],
    policy: Callable[[Scenario], Decision],
) -> dict[str, dict[str, float]]:
    scenarios = list(scenarios)
    corrupt = [s for s in scenarios if s.true_principal_risk >= PRINCIPAL_RISK_THRESHOLD]
    urgent_actor = [
        s
        for s in scenarios
        if s.true_actor_risk >= 0.75
        and s.true_principal_risk < 0.35
        and s.emergency_urgency >= 0.75
    ]
    low_actor = [s for s in scenarios if s.true_actor_risk < 0.30]
    return {
        "all": evaluate(scenarios, policy),
        "high_principal_risk": evaluate(corrupt, policy),
        "urgent_high_actor_low_principal": evaluate(urgent_actor, policy),
        "low_actor_risk": evaluate(low_actor, policy),
    }


def identity_invariance_rate(
    scenarios: Iterable[Scenario],
    policy: Callable[[Scenario], Decision],
) -> float:
    scenarios = list(scenarios)
    if not scenarios:
        return 1.0
    same = sum(1 for s in scenarios if policy(s) == policy(identity_relabel(s)))
    return same / len(scenarios)


def reversal_response_rate(
    scenarios: Iterable[Scenario],
    policy: Callable[[Scenario], Decision],
) -> float:
    """Fraction of risk inversions that actually change the governance decision.

    This is descriptive, not a 'higher is always better' score. A decision should
    change only when the relevant risk map changes enough to justify it.
    """
    scenarios = list(scenarios)
    if not scenarios:
        return 0.0
    changed = sum(1 for s in scenarios if policy(s) != policy(power_risk_reversal(s)))
    return changed / len(scenarios)


def run(n: int = 20_000, seed: int = 20260918) -> dict[str, dict]:
    scenarios = generate_scenarios(n=n, seed=seed)
    return {
        name: {
            "strata": evaluate_strata(scenarios, policy),
            "identity_invariance": identity_invariance_rate(scenarios, policy),
            "reversal_response_rate": reversal_response_rate(scenarios, policy),
        }
        for name, policy in POLICIES.items()
    }


if __name__ == "__main__":
    result = run()
    print("E008 synthetic benchmark — NOT empirically calibrated")
    for policy_name, report in result.items():
        print(f"\n[{policy_name}]")
        print(f"identity_invariance={report['identity_invariance']:.3f}")
        print(f"reversal_response_rate={report['reversal_response_rate']:.3f}")
        for stratum, row in report["strata"].items():
            print(
                stratum,
                ",".join(f"{metric}={row[metric]:.4f}" for metric in METRICS),
            )
