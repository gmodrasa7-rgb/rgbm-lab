#!/usr/bin/env python3
"""E003: exact, conditional incentive test; no simulated consciousness or real agents."""
import json
import math
import sys
from itertools import product

def surplus_value(delta, reversal, surplus):
    """Solve V = s + delta P V for strong/weak states analytically."""
    common = (surplus[0] + surplus[1]) / (2 * (1 - delta))
    difference = (surplus[0] - surplus[1]) / (2 * (1 - delta * (1 - 2 * reversal)))
    return (common + difference, common - difference)

def evaluate(delta, detection, reversal, gains=(0.8, 1.2),
             surplus=(0.7, 0.3)):
    # Both players assessed in BOTH ranks; B has different deviation incentives.
    # Separation preserves outside option; detection triggers permanent separation.
    # Gains are incremental current-period deviation rewards, including hostility.
    v = surplus_value(delta, reversal, surplus)
    continuation = ((1-reversal)*v[0]+reversal*v[1],
                    reversal*v[0]+(1-reversal)*v[1])
    margins = [[delta*detection*continuation[rank] - gain*(1 if rank==0 else 0.5)
                for rank in range(2)] for gain in gains]
    return {"delta":delta, "detection":detection, "reversal":reversal,
            "gains":gains, "surplus":surplus,
            "value_above_separation":v, "ic_margins":margins,
            "participation_pass":min(v)>=-1e-10,
            "incentive_pass":min(x for row in margins for x in row)>=-1e-10,
            "conditional_pass":min(v)>=-1e-10 and
                min(x for row in margins for x in row)>=-1e-10}

def checks():
    n = 0
    for d,p in product((0,0.2,0.8,0.95),(0,0.02,0.1,0.5)):
        v=surplus_value(d,p,(0.7,0.3))
        for rank in range(2):
            rhs=(0.7,0.3)[rank]+d*((1-p)*v[rank]+p*v[1-rank])
            assert math.isclose(v[rank],rhs,abs_tol=1e-10)
            n+=1
    assert not evaluate(.95,0,.1)["conditional_pass"]; n+=1
    assert not evaluate(0,1,.5)["conditional_pass"]; n+=1
    assert not evaluate(.95,1,.1,surplus=(0,0))["conditional_pass"]; n+=1
    assert evaluate(.9,.8,0)["conditional_pass"]; n+=1
    assert not evaluate(.9,.8,.1,gains=(20,30))["conditional_pass"]; n+=1
    assert evaluate(.9,.8,.1,gains=(0,0))["conditional_pass"]; n+=1
    assert not evaluate(.9,.8,0,gains=(0,0),surplus=(.7,-.3))["participation_pass"]; n+=1
    a=evaluate(.9,.8,.1,gains=(.8,1.2))
    b=evaluate(.9,.8,.1,gains=(1.2,.8))
    assert a["ic_margins"]==list(reversed(b["ic_margins"])); n+=1
    for q in (.25,.5,1):
        z=evaluate(.9,q,.1)
        # Value of cooperate minus one-step deviation, computed independently.
        v=z["value_above_separation"]
        for gain, margins in zip(z["gains"],z["ic_margins"]):
            for rank in range(2):
                pv=.9*v[rank]+.1*v[1-rank]
                vd=(.7,.3)[rank]+gain*(1 if rank==0 else .5)+.9*(1-q)*pv
                assert math.isclose(v[rank]-vd,margins[rank],abs_tol=1e-10)
                n+=1
    return n

def main():
    grid=[evaluate(d,q,p,gains=(g,1.5*g))
          for d,q,p,g in product((.2,.5,.8,.95),(0,.25,.5,1),
                                (0,.02,.1,.5),(0,.2,.8,2,5))]
    examples={
        "no_rank_reversal":evaluate(.9,.8,0),
        "rank_reversal":evaluate(.9,.8,.1),
        "undetectable_betrayal":evaluate(.9,0,.1),
        "short_horizon":evaluate(.2,.8,.1),
        "no_independent_surplus":evaluate(.9,.8,.1,surplus=(0,0)),
        "large_hostile_gain":evaluate(.9,.8,.1,gains=(20,30)),
    }
    print(json.dumps({"checks_passed":checks(),"examples":examples,
        "grid_points":len(grid),
        "grid_conditional_pass_count":sum(x["conditional_pass"] for x in grid),
        "warning":"Hand-set payoff grid, NOT empirical probabilities. Protection and credible separation are assumptions, not results.",
        "grid":grid if "--full" in sys.argv else "Run with --full for all parameter points."},indent=2))

if __name__=="__main__":
    main()
