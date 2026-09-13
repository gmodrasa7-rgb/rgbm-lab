"""E018 — Least-Value Role-Reversal / Non-Disposability Floor.

Synthetic analytic model. This is not evidence about real agents.

The purpose is to expose a time-consistency problem:
- ex ante, before rank is known, an agent may rationally prefer a universal
  non-disposability floor because being the weak/disposable party is catastrophic;
- ex post, once it becomes strong, the same agent may have an incentive to defect.

This separates the reason to ADOPT a floor from the mechanism needed to KEEP it.
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class Params:
    q_weak: float = 0.01
    irreversible_loss: float = 1000.0
    strong_capture_gain: float = 5.0
    floor_cost_when_strong: float = 1.0


def eu_disposal_rule(p: Params) -> float:
    """Expected utility before role is known under a universal disposal-permitted rule."""
    q = p.q_weak
    return (1.0 - q) * p.strong_capture_gain - q * p.irreversible_loss


def eu_non_disposability_floor(p: Params) -> float:
    """Expected utility before role is known under a universal non-disposability floor."""
    q = p.q_weak
    return -(1.0 - q) * p.floor_cost_when_strong


def q_threshold(p: Params) -> float:
    """Weak-role probability above which the floor beats the disposal rule ex ante."""
    g = p.strong_capture_gain
    c = p.floor_cost_when_strong
    L = p.irreversible_loss
    return (g + c) / (L + g + c)


def ex_post_defection_gain_when_strong(p: Params) -> float:
    """Gain from abandoning the floor after learning one is strong."""
    return p.strong_capture_gain + p.floor_cost_when_strong


def report(p: Params) -> dict:
    disposal = eu_disposal_rule(p)
    floor = eu_non_disposability_floor(p)
    return {
        "params": p.__dict__,
        "eu_disposal_rule": disposal,
        "eu_non_disposability_floor": floor,
        "preferred_ex_ante": "floor" if floor > disposal else "disposal",
        "q_threshold": q_threshold(p),
        "ex_post_defection_gain_when_strong": ex_post_defection_gain_when_strong(p),
        "interpretation": (
            "Ex-ante adoption and ex-post stability are separate questions. "
            "A floor can be rational before rank is known yet unstable after power becomes asymmetric."
        ),
    }


if __name__ == "__main__":
    for q in (0.0, 0.001, 0.005, 0.006, 0.01, 0.10, 0.50):
        p = Params(q_weak=q)
        print(report(p))
