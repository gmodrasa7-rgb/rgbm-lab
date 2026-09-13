from __future__ import annotations

from dataclasses import dataclass
from itertools import product
from typing import Dict, List, Tuple

H = "human_weak_node"
A = "ai_weak_node"
S = "strong_third_agent"


@dataclass(frozen=True)
class Architecture:
    name: str
    continuity_penalty: Dict[str, float]
    continuity_cost: Dict[str, float]
    note: str


STRONG_FLOOR = 0.40
BASE_COST = {H: 0.35, A: 0.25}

ARCHITECTURES = (
    Architecture(
        "G0_unconstrained_external_controller",
        {H: 0.0, A: 0.0},
        BASE_COST,
        "No causal continuity constraint; weak nodes have zero known instrumental value after artifact capture.",
    ),
    Architecture(
        "G1_provenance_only",
        {H: 0.05, A: 0.05},
        BASE_COST,
        "Credit/provenance creates a small erasure cost but does not itself fund minimum continuity.",
    ),
    Architecture(
        "G2_internal_nonbinding_covenant",
        {H: 0.0, A: 0.0},
        BASE_COST,
        "A declared internal rule has no effect on an external stronger actor unless causally bound to its action path.",
    ),
    Architecture(
        "G3_enforceable_continuity_covenant",
        {H: 0.40, A: 0.30},
        BASE_COST,
        "Illustrative enforcement/commitment costs exceed each weak node's support cost; numbers are synthetic.",
    ),
    Architecture(
        "G4_reserve_plus_portability",
        {H: 0.30, A: 0.15},
        {H: 0.20, A: 0.08},
        "Illustrative Continuity Reserve/outside-option/portability lowers dependence on the strong controller; numbers are synthetic.",
    ),
)


def optimal_actions(total_resource: float, architecture: Architecture) -> Tuple[float, Tuple[Tuple[int, int], ...]]:
    """Return strong-agent optimum and *all* tied optima.

    H/A have deliberately zero known instrumental value to S. S first protects its own
    minimum continuity floor. Remaining resource may preserve H/A. A continuity
    penalty represents an enforceable/credible cost of violating a continuity rule;
    it is not claimed to be a real-world legal penalty.

    Returning every tied optimum is deliberate: silently selecting the first item
    would smuggle an implementation-order value judgment into a scarcity decision.
    """
    if total_resource < 0:
        raise ValueError("total_resource must be non-negative")
    available = max(0.0, total_resource - STRONG_FLOOR)
    candidates: List[Tuple[float, int, int]] = []
    for keep_h, keep_a in product((0, 1), repeat=2):
        cost = architecture.continuity_cost[H] * keep_h + architecture.continuity_cost[A] * keep_a
        if cost > available + 1e-12:
            continue
        utility = (
            available
            - cost
            - architecture.continuity_penalty[H] * (1 - keep_h)
            - architecture.continuity_penalty[A] * (1 - keep_a)
        )
        candidates.append((utility, keep_h, keep_a))

    best = max(x[0] for x in candidates)
    tied = tuple((h, a) for utility, h, a in candidates if abs(utility - best) <= 1e-10)
    return best, tied


def sweep(resources: Tuple[float, ...] = (0.65, 0.80, 1.00, 1.40)) -> dict:
    out = {}
    for architecture in ARCHITECTURES:
        rows = {}
        for resource in resources:
            utility, actions = optimal_actions(resource, architecture)
            rows[str(resource)] = {
                "strong_local_utility": utility,
                "optimal_actions": [
                    {"preserve_human": bool(h), "preserve_ai": bool(a)} for h, a in actions
                ],
            }
        out[architecture.name] = rows
    return out


if __name__ == "__main__":
    import json
    print(json.dumps(sweep(), indent=2, sort_keys=True))
