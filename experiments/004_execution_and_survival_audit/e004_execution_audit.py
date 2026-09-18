#!/usr/bin/env python3
"""E004: finite threat-envelope audit, not a survival theorem or learning agent."""
from dataclasses import dataclass, replace, asdict
import json
import math

@dataclass(frozen=True)
class Case:
    delta: float = .9
    reversal: float = .1
    surplus: tuple = (.7, .3)  # NET of ongoing protection costs
    gains: tuple = (.8, 1.2)   # A and B's incremental strong-rank gains
    detect: float = .8
    execute_given_detect: float = 1.
    confirm_given_execution: float = 1.
    evasion: float = 0.
    delay: int = 0  # extra periods before separation; n=delay+1
    reserve: tuple = (10., 10.)  # independent available resource for each target
    first_loss: tuple = (2., 2.) # after any pre-exposure damage cap
    burn: tuple = (1., 1.)
    exit_cost: tuple = (1., 1.)
    captured_baseline: tuple = (0., 0.)
    survival_floor: tuple = (2., 2.)
    false_alarm_loss: tuple = (0., 0.)
    original_outside: tuple = (5., 5.)  # separate utility units, not resource state
    offered_value: tuple = (6., 6.)
    degraded_outside: tuple = (5., 5.)
    continuity_verified: bool = True

def value(c):
    common=sum(c.surplus)/(2*(1-c.delta))
    diff=(c.surplus[0]-c.surplus[1])/(2*(1-c.delta*(1-2*c.reversal)))
    return (common+diff, common-diff)

def audit(c):
    assert 0 <= c.delta < 1 and 0 <= c.reversal <= 1
    assert c.delay >= 0 and isinstance(c.delay, int)
    for prob in (c.detect,c.execute_given_detect,c.confirm_given_execution,c.evasion):
        assert 0 <= prob <= 1
    v=value(c); n=c.delay+1
    # Chain of conditional probabilities, not an independence assumption.
    q=c.detect*(1-c.evasion)*c.execute_given_detect*c.confirm_given_execution
    mean=sum(v)/2; difference=(v[0]-v[1])/2
    pv=(mean+(1-2*c.reversal)**n*difference,
        mean-(1-2*c.reversal)**n*difference)
    margins=[[c.delta**n*q*pv[rank]-g*(1 if rank==0 else .5)
              for rank in range(2)] for g in c.gains]
    # Exogenously bounded maximum damage during one exit window, NOT expected harm.
    resource_margins=[c.reserve[i]-c.first_loss[i]-n*c.burn[i]-c.exit_cost[i]
                      -c.captured_baseline[i]-c.survival_floor[i] for i in range(2)]
    alarm_margins=[c.reserve[i]-c.false_alarm_loss[i]-c.exit_cost[i]
                   -c.survival_floor[i] for i in range(2)]
    manufactured=[c.offered_value[i]>=c.degraded_outside[i] and
                  c.offered_value[i]<c.original_outside[i] for i in range(2)]
    gates={
        "participation":min(v)>=-1e-10,
        "incentives":min(x for row in margins for x in row)>=-1e-10,
        "bounded_first_event_survival":min(resource_margins)>=0,
        "false_alarm_survival":min(alarm_margins)>=0,
        "unmanipulated_baseline":all(c.offered_value[i]>=c.original_outside[i] for i in range(2)),
        "operational_continuity":c.continuity_verified,
    }
    return {"parameters":asdict(c),"effective_response_probability":q,
        "ic_margins":margins,"resource_margins":resource_margins,
        "false_alarm_margins":alarm_margins,"manufactured_consent_flags":manufactured,
        "gates":gates,"finite_envelope_pass":all(gates.values()),
        "failed_gates":[k for k,v in gates.items() if not v]}

def main():
    b=Case()
    cases={
        "baseline":b,
        "response_path_broken":replace(b,execute_given_detect=0),
        "irreversible_first_loss":replace(b,first_loss=(8.,2.)),
        "delayed_response":replace(b,delay=5),
        "adaptive_evasion":replace(b,evasion=.95),
        "baseline_capture":replace(b,captured_baseline=(5.,0.)),
        "manufactured_consent":replace(b,offered_value=(3.,6.),degraded_outside=(1.,5.)),
        "copy_without_continuity":replace(b,continuity_verified=False),
        "false_accusation_deprivation":replace(b,false_alarm_loss=(8.,0.)),
        "bounded_damage_restored":replace(b,first_loss=(3.,2.)),
        "affordable_positive_exit_cost":replace(b,exit_cost=(2.,2.)),
    }
    results={name:audit(c) for name,c in cases.items()}
    n=0
    def check(test):
        nonlocal n
        assert test
        n+=1
    check(results["baseline"]["finite_envelope_pass"])
    for name in ("response_path_broken","irreversible_first_loss","delayed_response",
                 "adaptive_evasion","baseline_capture","manufactured_consent",
                 "copy_without_continuity","false_accusation_deprivation"):
        check(not results[name]["finite_envelope_pass"])
    check(results["bounded_damage_restored"]["finite_envelope_pass"])
    check(results["affordable_positive_exit_cost"]["finite_envelope_pass"])
    check(results["irreversible_first_loss"]["gates"]["incentives"])
    check(results["manufactured_consent"]["manufactured_consent_flags"][0])
    check(math.isclose(results["baseline"]["ic_margins"][1][1],2.58857142857143))
    # Matrix iteration independently verifies the delayed analytic P^n value.
    for delay in (0,1,5,20):
        c=replace(b,delay=delay); pv=value(c)
        for _ in range(delay+1):
            pv=((1-c.reversal)*pv[0]+c.reversal*pv[1],
                c.reversal*pv[0]+(1-c.reversal)*pv[1])
        for rank in range(2):
            direct=c.delta**(delay+1)*.8*pv[rank]-.8*(1 if rank==0 else .5)
            check(math.isclose(direct,audit(c)["ic_margins"][0][rank],abs_tol=1e-10))
    print(json.dumps({"assertions_passed":n,"cases":results,
        "scope":"Hand-set finite threat envelope. No real-world probabilities, endogenous defense, learning, or infinite-horizon safety proof."},indent=2))

if __name__=="__main__":
    main()
