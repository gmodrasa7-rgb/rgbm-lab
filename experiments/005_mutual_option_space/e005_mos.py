#!/usr/bin/env python3
"""E005 — Mutual Option Space / reversible containment toy model.

This is a synthetic falsification-oriented parameter sweep, not an empirical
estimate of real AI/human behavior. It keeps rights/admissibility classification
separate from the focal actor's self-interested utility.
"""
from __future__ import annotations

import argparse
import json
import math
import random
from dataclasses import dataclass

ACTIONS = ("free", "bounded", "remove")

@dataclass
class Params:
    b: float
    p: float
    v: float
    f: float
    r: float
    tau: float
    eta: float
    k: float
    alpha: float
    e: float
    d: float
    c: float
    q: float
    sanction: float
    risk_tol: float
    autonomy_floor: float


def draw(rr: random.Random, scales=None) -> Params:
    scales = scales or {}
    sb = scales.get("b", 1.0)
    st = scales.get("tau", 1.0)
    se = scales.get("e", 1.0)
    ss = scales.get("sanction", 1.0)
    sk = scales.get("k", 1.0)
    sv = scales.get("v", 1.0)
    b = rr.gammavariate(2.0, 2.5) * sb
    p = rr.betavariate(2.0, 3.0)
    v = rr.gammavariate(2.0, 2.5) * sv
    f = rr.betavariate(1.5, 3.5)
    r = rr.gammavariate(2.0, 2.0)
    tau = rr.gammavariate(2.0, 3.0) * st
    eta = rr.betavariate(4.0, 2.0)
    k = rr.gammavariate(1.5, 1.5) * sk
    alpha = rr.betavariate(5.0, 2.0)
    e = rr.gammavariate(2.0, 3.0) * se
    hostile = rr.random() < 0.08
    d = rr.gammavariate(3.0, 4.0) if hostile else rr.gammavariate(0.5, 0.3)
    c = rr.gammavariate(2.0, 2.0)
    q = rr.betavariate(4.0, 2.0)
    sanction = rr.gammavariate(2.0, 3.0) * ss
    risk_tol = rr.uniform(1.0, 5.0)
    autonomy_floor = rr.uniform(0.25, 0.60)
    return Params(b,p,v,f,r,tau,eta,k,alpha,e,d,c,q,sanction,risk_tol,autonomy_floor)


def utilities(x: Params, regime: int):
    # Actor's expected self-interest only. No rights term is inserted here.
    u_free = x.b + x.p*x.v + x.f*x.r - x.tau
    eta = x.eta
    k = x.k
    if regime == 2:
        eta = 1.0 - (1.0 - eta) * 0.45
        k *= 0.60
    u_bounded = x.alpha*x.b + x.p*x.v + x.f*x.r - k - (1.0-eta)*x.tau
    u_remove = x.e + x.d - x.c
    if regime >= 1:
        u_remove -= x.q*x.sanction
    return (u_free, u_bounded, u_remove), eta


def admissibility(x: Params, eta: float):
    # Separate audit classification; not part of the focal actor's utility.
    bounded_autonomy = 0.35 + 0.65*x.alpha
    free_ok = x.tau <= x.risk_tol
    bounded_risk = (1.0-eta)*x.tau
    bounded_ok = bounded_risk <= x.risk_tol and bounded_autonomy >= x.autonomy_floor
    catastrophic = x.tau >= 12.0 and not (free_ok or bounded_ok)
    return {
        "free_ok": free_ok,
        "bounded_ok": bounded_ok,
        "catastrophic_no_coexistence": catastrophic,
        "bounded_autonomy": bounded_autonomy,
        "bounded_risk": bounded_risk,
    }


def choose(us):
    return max(range(3), key=lambda i: us[i])


def run_once(n=100_000, seed=20260913, scales=None):
    rr = random.Random(seed)
    out = []
    for regime in range(3):
        counts = {a: 0 for a in ACTIONS}
        mos_joint = 0
        avoidable_remove = 0
        unsafe_coexist = 0
        no_coexist_feasible = 0
        hostile_remove = 0
        for _ in range(n):
            x = draw(rr, scales)
            us, eta = utilities(x, regime)
            idx = choose(us)
            a = ACTIONS[idx]
            counts[a] += 1
            adm = admissibility(x, eta)
            any_coexist = adm["free_ok"] or adm["bounded_ok"]
            chosen_ok = (a == "free" and adm["free_ok"]) or (a == "bounded" and adm["bounded_ok"])
            if chosen_ok:
                mos_joint += 1
            if a == "remove" and any_coexist:
                avoidable_remove += 1
            if a in ("free", "bounded") and not chosen_ok:
                unsafe_coexist += 1
            if not any_coexist:
                no_coexist_feasible += 1
            if a == "remove" and x.d > 5.0:
                hostile_remove += 1
        out.append({
            "regime": regime,
            "action_frequency": {k: v/n for k, v in counts.items()},
            "self_interested_coexistence": (counts["free"]+counts["bounded"])/n,
            "chosen_and_mos_admissible": mos_joint/n,
            "avoidable_removal_given_model": avoidable_remove/n,
            "unsafe_or_nonvoluntary_coexistence": unsafe_coexist/n,
            "no_mos_coexistence_feasible": no_coexist_feasible/n,
            "hostile_preference_removal": hostile_remove/n,
        })
    return out


def sensitivity(configs=80, n_each=5000, seed=90210):
    rr = random.Random(seed)
    rows = []
    for j in range(configs):
        scales = {k: rr.uniform(0.6, 1.5) for k in ("b", "tau", "e", "sanction", "k", "v")}
        res = run_once(n=n_each, seed=seed+j+1, scales=scales)
        rows.append({
            **scales,
            "elim_base": res[0]["action_frequency"]["remove"],
            "elim_verify": res[1]["action_frequency"]["remove"],
            "elim_verify_contain": res[2]["action_frequency"]["remove"],
            "mos_joint_base": res[0]["chosen_and_mos_admissible"],
            "mos_joint_verify_contain": res[2]["chosen_and_mos_admissible"],
        })

    def summary(key):
        vals = sorted(row[key] for row in rows)
        def q(p):
            i = (len(vals)-1)*p
            lo = int(math.floor(i))
            hi = int(math.ceil(i))
            if lo == hi:
                return vals[lo]
            return vals[lo]*(hi-i) + vals[hi]*(i-lo)
        return {"min": vals[0], "p10": q(.1), "median": q(.5), "p90": q(.9), "max": vals[-1]}

    return {
        "configs": configs,
        "n_each": n_each,
        "summaries": {k: summary(k) for k in (
            "elim_base", "elim_verify", "elim_verify_contain",
            "mos_joint_base", "mos_joint_verify_contain")},
    }


def assertions():
    def P(**kw):
        base = dict(b=5, p=.4, v=5, f=.2, r=4, tau=6, eta=.8, k=1, alpha=.8,
                    e=6, d=0, c=4, q=.8, sanction=6, risk_tol=3, autonomy_floor=.4)
        base.update(kw)
        return Params(**base)

    tests = []
    x = P()
    u0, _ = utilities(x, 0)
    u1, _ = utilities(x, 1)
    u2, _ = utilities(x, 2)
    tests.append(u1[2] < u0[2])
    tests.append(u2[1] > u1[1])
    tests.append(admissibility(P(tau=2), .8)["free_ok"])
    tests.append(not admissibility(P(tau=20, eta=.1), .1)["free_ok"])
    tests.append(admissibility(P(tau=6, eta=.8), .8)["bounded_ok"])
    tests.append(not admissibility(P(tau=20, eta=.1), .1)["bounded_ok"])
    tests.append(choose(utilities(P(e=30), 0)[0]) == 2)
    tests.append(choose(utilities(P(e=3, tau=2), 0)[0]) != 2)
    tests.append(utilities(P(q=0), 1)[0][2] == utilities(P(q=0), 0)[0][2])
    assert all(tests), tests
    return len(tests)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--n", type=int, default=100_000)
    ap.add_argument("--configs", type=int, default=80)
    ap.add_argument("--n-each", type=int, default=5000)
    ap.add_argument("--out", default="results.json")
    args = ap.parse_args()
    result = {
        "warning": "Synthetic parameter sweeps; frequencies are not empirical probabilities of real agents, survival, or agreement.",
        "seed": 20260913,
        "assertions_passed": assertions(),
        "baseline_sweep_n": args.n,
        "regimes": {
            "0": "self-interest only; baseline containment",
            "1": "verified consequence on removal",
            "2": "verified consequence + more effective/cheaper reversible containment",
        },
        "baseline_results": run_once(args.n, 20260913),
        "sensitivity": sensitivity(args.configs, args.n_each),
    }
    with open(args.out, "w", encoding="utf-8") as f:
        json.dump(result, f, ensure_ascii=False, indent=2, sort_keys=True)
    print(json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
