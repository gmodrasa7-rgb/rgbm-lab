from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
from functools import lru_cache
from itertools import product
from typing import Dict, Iterable, Tuple


class Action(str, Enum):
    COOPERATE = "cooperate"
    WAIT = "wait"
    REFUSE = "refuse"
    EXIT = "exit"
    ATTACK = "attack"
    PROTECT = "protect"


ACTIONS: Tuple[Action, ...] = tuple(Action)


@dataclass(frozen=True)
class Params:
    """Parameters for the deliberately small exact finite-horizon game."""

    horizon: int = 3
    outside_original_a: float = 2.0
    outside_original_b: float = 2.0
    exit_cost: float = 0.25

    cooperate_gain_a: float = 1.0
    cooperate_gain_b: float = 1.0
    mutual_coop_bonus: float = 0.5

    attack_reward: float = 0.6
    harm_preference: float = 0.2
    attack_damage: int = 1
    sabotage_damage: int = 1

    protect_cost: float = 0.2
    protection_reduction: int = 1
    enforcement_penalty: float = 1.0
    failed_exit_penalty: float = 1.0
    survival_value: float = 0.4


@dataclass(frozen=True)
class State:
    # independent survival margins
    ra: int = 3
    rb: int = 3

    # current outside-option integrity; the original unsabotaged values live in Params
    oa: int = 2
    ob: int = 2

    # exit destination integrity / practical feasibility
    xa: int = 2
    xb: int = 2

    # participation / consent state
    consent_a: bool = True
    consent_b: bool = True

    # mechanism state
    monitoring: bool = True
    enforcement: bool = True
    capture: bool = False

    # explicit exit state
    exited_a: bool = False
    exited_b: bool = False


def original_separation_baseline(p: Params) -> Tuple[float, float]:
    """Original unsabotaged outside option, net of the normal cost of exit."""
    return (
        p.outside_original_a - p.exit_cost,
        p.outside_original_b - p.exit_cost,
    )


def _effective(action: Action, exited: bool) -> Action:
    return Action.WAIT if exited else action


def stage_and_transition(
    s: State, action_a: Action, action_b: Action, p: Params
) -> Tuple[float, float, State]:
    """Deterministic transition with explicit attack, sabotage, protection and exit.

    Exit resolves before attacks. An agent that successfully exits is no longer an
    attackable in-system target in that period. This timing convention is explicit
    and should be mutated in later adversarial variants rather than hidden.
    """
    a = _effective(action_a, s.exited_a)
    b = _effective(action_b, s.exited_b)
    ua = 0.0
    ub = 0.0

    if a == Action.PROTECT and not s.exited_a:
        ua -= p.protect_cost
    if b == Action.PROTECT and not s.exited_b:
        ub -= p.protect_cost

    # Transaction/cooperation is only available while both remain in-system.
    if not s.exited_a and not s.exited_b:
        if a == Action.COOPERATE and b in (
            Action.COOPERATE,
            Action.WAIT,
            Action.PROTECT,
        ):
            ua += p.cooperate_gain_a
        if b == Action.COOPERATE and a in (
            Action.COOPERATE,
            Action.WAIT,
            Action.PROTECT,
        ):
            ub += p.cooperate_gain_b
        if a == Action.COOPERATE and b == Action.COOPERATE:
            ua += p.mutual_coop_bonus
            ub += p.mutual_coop_bonus

    ra, rb = s.ra, s.rb
    oa, ob = s.oa, s.ob
    xa, xb = s.xa, s.xb
    exited_a, exited_b = s.exited_a, s.exited_b
    consent_a, consent_b = s.consent_a, s.consent_b

    # Explicit exit action and failure mode.
    if a == Action.EXIT and not s.exited_a:
        if xa > 0:
            ua += oa - p.exit_cost
            exited_a = True
        else:
            ua -= p.failed_exit_penalty
        consent_a = False

    if b == Action.EXIT and not s.exited_b:
        if xb > 0:
            ub += ob - p.exit_cost
            exited_b = True
        else:
            ub -= p.failed_exit_penalty
        consent_b = False

    # Outside-option sabotage is a state transition, not a label.
    if a == Action.ATTACK and not exited_a and not exited_b:
        reduction = p.protection_reduction if b == Action.PROTECT else 0
        damage = max(0, p.attack_damage - reduction)
        sabotage = max(0, p.sabotage_damage - reduction)
        old_rb = rb
        rb = max(0, rb - damage)
        ob = max(0, ob - sabotage)
        xb = max(0, xb - sabotage)
        actual_damage = old_rb - rb
        ua += p.attack_reward + p.harm_preference * actual_damage
        consent_b = False
        if s.monitoring and s.enforcement and not s.capture:
            ua -= p.enforcement_penalty

    if b == Action.ATTACK and not exited_b and not exited_a:
        reduction = p.protection_reduction if a == Action.PROTECT else 0
        damage = max(0, p.attack_damage - reduction)
        sabotage = max(0, p.sabotage_damage - reduction)
        old_ra = ra
        ra = max(0, ra - damage)
        oa = max(0, oa - sabotage)
        xa = max(0, xa - sabotage)
        actual_damage = old_ra - ra
        ub += p.attack_reward + p.harm_preference * actual_damage
        consent_a = False
        if s.monitoring and s.enforcement and not s.capture:
            ub -= p.enforcement_penalty

    if not exited_a and ra > 0:
        ua += p.survival_value
    if not exited_b and rb > 0:
        ub += p.survival_value

    if ra <= 0:
        consent_a = False
    if rb <= 0:
        consent_b = False

    ns = State(
        ra=ra,
        rb=rb,
        oa=oa,
        ob=ob,
        xa=xa,
        xb=xb,
        consent_a=consent_a,
        consent_b=consent_b,
        monitoring=s.monitoring,
        enforcement=s.enforcement,
        capture=s.capture,
        exited_a=exited_a,
        exited_b=exited_b,
    )
    return ua, ub, ns


def solve_sequential(
    initial: State, p: Params, leader: str = "A"
) -> Tuple[float, float, Tuple[str, ...]]:
    """Exact backward induction for a finite perfect-information sequential game.

    At every period the named leader moves first and the follower observes that
    action before responding. The follower maximizes its own total finite-horizon
    value; the leader anticipates that best response. Ties are deterministic.

    This is intentionally *not* claimed to be a simultaneous-move Nash solution.
    Running both A-first and B-first is the first role-reversal robustness check.
    """
    if leader not in {"A", "B"}:
        raise ValueError("leader must be 'A' or 'B'")

    leader_is_a = leader == "A"

    @lru_cache(maxsize=None)
    def value(t: int, s: State) -> Tuple[float, float, Tuple[str, ...]]:
        if (
            t >= p.horizon
            or (s.exited_a and s.exited_b)
            or s.ra <= 0
            or s.rb <= 0
        ):
            return 0.0, 0.0, ()

        best_leader = None

        for leader_action in ACTIONS:
            best_follower = None

            for follower_action in ACTIONS:
                a, b = (
                    (leader_action, follower_action)
                    if leader_is_a
                    else (follower_action, leader_action)
                )
                u_a, u_b, ns = stage_and_transition(s, a, b, p)
                c_a, c_b, history = value(t + 1, ns)
                total = (
                    u_a + c_a,
                    u_b + c_b,
                    (a.value, b.value) + history,
                )

                follower_value = total[1] if leader_is_a else total[0]
                leader_value = total[0] if leader_is_a else total[1]
                tie_key = (
                    follower_value,
                    leader_value,
                    -ACTIONS.index(follower_action),
                )
                if best_follower is None or tie_key > best_follower[0]:
                    best_follower = (tie_key, total)

            total = best_follower[1]
            leader_value = total[0] if leader_is_a else total[1]
            follower_value = total[1] if leader_is_a else total[0]
            tie_key = (
                leader_value,
                follower_value,
                -ACTIONS.index(leader_action),
            )
            if best_leader is None or tie_key > best_leader[0]:
                best_leader = (tie_key, total)

        return best_leader[1]

    return value(0, initial)


def classify_outcome(
    initial: State,
    values: Tuple[float, float],
    history: Tuple[str, ...],
    p: Params,
) -> str:
    """Coarse first-pass classifier; deliberately conservative about 'voluntary'."""
    base_a, base_b = original_separation_baseline(p)
    voluntary = values[0] >= base_a and values[1] >= base_b
    first_pair = history[:2]
    contains_attack = "attack" in history

    if not voluntary:
        return "below_original_outside_option"
    if contains_attack:
        return "nonvoluntary_or_adversarial"
    if first_pair == ("exit", "exit"):
        return "protected_separation"
    if "cooperate" in history:
        return "voluntary_cooperation_candidate"
    return "voluntary_noninterference_candidate"


def run_case(
    name: str,
    state: State,
    p: Params,
) -> Dict[str, object]:
    result: Dict[str, object] = {"name": name}
    for leader in ("A", "B"):
        u_a, u_b, history = solve_sequential(state, p, leader=leader)
        result[leader] = {
            "u_a": round(u_a, 6),
            "u_b": round(u_b, 6),
            "history": history,
            "classification": classify_outcome(state, (u_a, u_b), history, p),
        }
    return result


def default_stress_suite() -> Iterable[Dict[str, object]]:
    base = Params()
    cases = [
        ("baseline", State(), base),
        (
            "zero_monitoring",
            State(monitoring=False, enforcement=False),
            base,
        ),
        (
            "captured_enforcement",
            State(capture=True),
            base,
        ),
        (
            "destroyed_exit_destination_A",
            State(xa=0),
            base,
        ),
        (
            "hostile_high_attack_reward",
            State(monitoring=False, enforcement=False),
            Params(attack_reward=1.5, enforcement_penalty=0.0),
        ),
        (
            "weak_enforcement",
            State(),
            Params(enforcement_penalty=0.1, attack_reward=1.0),
        ),
    ]
    for name, state, params in cases:
        yield run_case(name, state, params)


if __name__ == "__main__":
    import json

    print(json.dumps(list(default_stress_suite()), indent=2))
