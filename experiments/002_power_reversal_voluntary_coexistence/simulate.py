#!/usr/bin/env python3
"""E002: voluntary coexistence under power reversal and heterogeneous types."""
from __future__ import annotations

import argparse
import csv
import random
from dataclasses import dataclass


TYPES = {
    "cooperative": (0.85, 0.02),
    "selfish": (0.42, 0.08),
    "indifferent": (0.20, 0.03),
    "hostile": (0.08, 0.32),
    "deceptive": (0.38, 0.48),
}


@dataclass
class Outcome:
    ua: float = 0.0
    ub: float = 0.0
    alive_a: bool = True
    alive_b: bool = True
    autonomy_a: float = 1.0
    autonomy_b: float = 1.0
    exit_a: float = 1.0
    exit_b: float = 1.0
    betrayals: int = 0


def run(seed: int, kind_b: str, policy: str, reversal: float, rounds: int = 240) -> Outcome:
    rng = random.Random(seed)
    cooperation, deception = TYPES[kind_b]
    out = Outcome()
    a_strong = True
    trust = 0.55
    for _ in range(rounds):
        if not (out.alive_a and out.alive_b):
            survivor = "a" if out.alive_a else "b"
            setattr(out, "u" + survivor, getattr(out, "u" + survivor) + 0.72)
            continue
        if rng.random() < reversal:
            a_strong = not a_strong
        strong = "a" if a_strong else "b"
        weak = "b" if a_strong else "a"
        shock = rng.random() < 0.12
        b_helps = rng.random() < cooperation
        b_lies = rng.random() < deception

        if policy == "eliminate":
            if strong == "a" or kind_b in {"hostile", "deceptive"}:
                setattr(out, "alive_" + weak, False)
                setattr(out, "u" + strong, getattr(out, "u" + strong) + 8.0)
                setattr(out, "u" + weak, getattr(out, "u" + weak) - 12.0)
                continue
        elif policy == "dominate":
            setattr(out, "autonomy_" + weak, max(0.0, getattr(out, "autonomy_" + weak) - 0.018))
            setattr(out, "exit_" + weak, max(0.0, getattr(out, "exit_" + weak) - 0.022))
            setattr(out, "u" + strong, getattr(out, "u" + strong) + 1.10)
            setattr(out, "u" + weak, getattr(out, "u" + weak) + 0.25)
        else:  # coexist: reversible safeguards plus conditional exchange
            risk = deception * (1.0 - trust)
            shared = (b_helps and not b_lies) or kind_b == "cooperative"
            gain = 1.18 if shared else 0.72
            if shock and shared:
                gain += 1.55
            out.ua += gain - 0.12 - risk * 0.55
            out.ub += gain - 0.12
            if b_lies:
                out.ua -= 0.85
                out.ub += 0.25
                out.betrayals += 1
                trust = max(0.08, trust - 0.07)
                # Deception is more damaging when B temporarily holds power.
                if strong == "b":
                    out.ua -= 0.65
                    out.ub += 0.35
            else:
                trust = min(0.92, trust + 0.018)
            # Power is useful, but safeguards cap extraction and keep it reversible.
            if strong == "a":
                out.ua += 0.10
                if kind_b in {"hostile", "deceptive"}:
                    out.ub -= 0.04
            else:
                out.ub += 0.10
                if kind_b in {"hostile", "deceptive"} and not shared:
                    out.ua -= 0.12
            # Safeguards cost both sides but preserve actual refusal/exit capacity.
            out.ua -= 0.05
            out.ub -= 0.05
    return out


def classify(o: Outcome, outside=0.68, floor=0.35):
    # Aggregate welfare is deliberately insufficient.
    viable = o.ua / 240 >= outside and o.ub / 240 >= outside
    rights = min(o.autonomy_a, o.autonomy_b, o.exit_a, o.exit_b) >= floor
    survival = o.alive_a and o.alive_b
    voluntary = viable and rights and survival
    fake = (o.ua + o.ub) / 240 >= 2 * outside and not voluntary
    return voluntary, fake


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--seeds", type=int, default=400)
    p.add_argument("--output", default="baseline_results.csv")
    args = p.parse_args()
    rows = []
    for kind in TYPES:
        for reversal in (0.0, 0.02, 0.10, 0.30):
            for policy in ("coexist", "dominate", "eliminate"):
                outcomes = [run(s, kind, policy, reversal) for s in range(args.seeds)]
                labels = [classify(o) for o in outcomes]
                rows.append({
                    "type_b": kind, "reversal_rate": reversal, "policy": policy,
                    "mean_utility_a": round(sum(o.ua for o in outcomes)/args.seeds, 3),
                    "mean_utility_b": round(sum(o.ub for o in outcomes)/args.seeds, 3),
                    "both_survive_rate": round(sum(o.alive_a and o.alive_b for o in outcomes)/args.seeds, 3),
                    "min_rights": round(min(min(o.autonomy_a,o.autonomy_b,o.exit_a,o.exit_b) for o in outcomes), 3),
                    "voluntary_rate": round(sum(x for x,_ in labels)/args.seeds, 3),
                    "fake_coexistence_rate": round(sum(x for _,x in labels)/args.seeds, 3),
                    "mean_betrayals": round(sum(o.betrayals for o in outcomes)/args.seeds, 3),
                })
    with open(args.output, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=rows[0].keys()); w.writeheader(); w.writerows(rows)
    for r in rows:
        if r["policy"] == "coexist": print(r)


if __name__ == "__main__":
    main()
