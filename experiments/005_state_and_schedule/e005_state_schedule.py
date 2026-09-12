#!/usr/bin/env python3
"""E005: stationary schedule search in a four-state toy game; not learned consent."""
from dataclasses import dataclass, asdict, replace
from functools import lru_cache
from itertools import product
from pathlib import Path
import importlib.util
import sys
import json
import random
import math

ROOT = Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location('e004', ROOT/'experiments/004_execution_and_survival_audit/e004_execution_audit.py')
e004 = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = e004
spec.loader.exec_module(e004)
STATES = tuple(product((0, 1), repeat=2))  # (strong participant, burdened participant)
MODES = ('simultaneous', 'A_first', 'B_first')
POLICIES = tuple(product(MODES, repeat=4))

@dataclass(frozen=True)
class Case:
    benefit: tuple = (.6, .6)  # participant-specific net task value before mode costs
    burden: float = .8
    overhead: float = .05
    rank_bonus: float = .1
    delta: float = .9
    reversal: float = .1
    burden_switch: float = .3
    detection: float = .8
    temptation: tuple = (.4, .6)
    weak_reserve: float = 7.
    first_loss: float = 1.
    utility_scale: tuple = (1., 1.)

def transition(c):
    return [[((1-c.reversal) if r==rr else c.reversal)*
             ((1-c.burden_switch) if b==bb else c.burden_switch)
             for rr,bb in STATES] for r,b in STATES]

def solve(a,b):
    rows=[list(row)+[v] for row,v in zip(a,b)]
    n=len(b)
    for i in range(n):
        pivot=max(range(i,n),key=lambda j:abs(rows[j][i]))
        rows[i],rows[pivot]=rows[pivot],rows[i]
        d=rows[i][i]
        if abs(d)<1e-14: raise ValueError('singular system')
        rows[i]=[x/d for x in rows[i]]
        for j in range(n):
            if j!=i:
                t=rows[j][i]
                rows[j]=[x-t*y for x,y in zip(rows[j],rows[i])]
    return [row[-1] for row in rows]

@lru_cache(None)
def inverse(delta,reversal,burden_switch):
    c=Case(delta=delta,reversal=reversal,burden_switch=burden_switch)
    p=transition(c)
    matrix=[[float(i==j)-delta*p[i][j] for j in range(4)] for i in range(4)]
    cols=[solve(matrix,[float(j==k) for j in range(4)]) for k in range(4)]
    return [[cols[j][i] for j in range(4)] for i in range(4)]

def mv(a,v): return [sum(x*y for x,y in zip(row,v)) for row in a]

def reward(c,state,mode):
    strong,burdened=state
    result=[]
    for i in range(2):
        cost=.30+(c.burden if i==burdened else 0.) if mode=='simultaneous' else c.overhead
        if mode!='simultaneous':
            first=0 if mode=='A_first' else 1
            if i!=first: cost+=.15+(c.burden if i==burdened else 0.)
        result.append((c.benefit[i]-cost+(c.rank_bonus if i==strong else -c.rank_bonus))*c.utility_scale[i])
    return result

@lru_cache(None)
def physical_gate(weak_reserve,first_loss,strong,delay):
    # Reuse E004's finite resource audit. These resource guarantees remain assumptions.
    reserve=tuple(10. if i==strong else weak_reserve for i in range(2))
    r=e004.audit(e004.Case(reserve=reserve,first_loss=(first_loss,first_loss),delay=delay))
    names=('bounded_first_event_survival','false_alarm_survival','unmanipulated_baseline','operational_continuity')
    return all(r['gates'][name] for name in names)

def evaluate(c,policy,assume_no_burden=False):
    view=replace(c,burden=0.) if assume_no_burden else c
    p=transition(c)
    p2=[[sum(p[i][k]*p[k][j] for k in range(4)) for j in range(4)] for i in range(4)]
    rs=[reward(view,s,mode) for s,mode in zip(STATES,policy)]
    inv=inverse(c.delta,c.reversal,c.burden_switch)
    values=[mv(inv,[r[i] for r in rs]) for i in range(2)]
    margins=[]
    for j,((strong,_),mode) in enumerate(zip(STATES,policy)):
        n=1 if mode=='simultaneous' else 2
        row=(p if n==1 else p2)[j]
        for i in range(2):
            gain=c.temptation[i]*(1. if i==strong else .5)*c.utility_scale[i]
            margins.append(c.delta**n*c.detection*sum(x*y for x,y in zip(row,values[i]))-gain)
    ir=all(x>=-1e-9 for v in values for x in v)
    ic=min(margins)>=-1e-9
    physical=all(physical_gate(c.weak_reserve,c.first_loss,strong,0 if mode=='simultaneous' else 1)
                 for (strong,_),mode in zip(STATES,policy))
    return dict(participation=ir,incentives=ic,physical=physical,
                eligible=ir and ic and physical,values=values,min_margin=min(margins))

def sample(seed,n):
    rng=random.Random(seed)
    return [Case(benefit=tuple(rng.choice([-.2,.2,.6,1.0]) for _ in range(2)),
        burden=rng.choice([0.,.4,1.0]),overhead=rng.choice([.05,.5]),
        rank_bonus=rng.choice([0.,.3]),delta=rng.choice([.5,.9]),
        reversal=rng.choice([0.,.1]),burden_switch=rng.choice([.1,.5]),
        detection=rng.choice([0.,.8]),temptation=tuple(rng.choice([0.,.4,1.2]) for _ in range(2)),
        weak_reserve=rng.choice([5.,7.]),first_loss=rng.choice([1.,3.])) for _ in range(n)]

def run(cases):
    counts=dict(cases=len(cases),fixed_simultaneous=0,constant_mode_menu=0,state_aware_menu=0,
                contingent_only=0,rank_only_menu=0,burden_only_menu=0,
                beyond_rank_only=0,beyond_rank_only_with_positive_burden=0,
                expanded_only=0,state_blind_false_positive=0,menu_ir_ic_but_no_physical_plan=0,
                permanent_rank_cases=0,permanent_rank_menu=0)
    examples={}
    for idx,c in enumerate(cases):
        fixed=evaluate(c,('simultaneous',)*4)
        all_results=[evaluate(c,p) for p in POLICIES]
        constant=any(r['eligible'] for p,r in zip(POLICIES,all_results) if len(set(p))==1)
        rank_only=any(r['eligible'] for p,r in zip(POLICIES,all_results) if p[0]==p[1] and p[2]==p[3])
        burden_only=any(r['eligible'] for p,r in zip(POLICIES,all_results) if p[0]==p[2] and p[1]==p[3])
        feasible=[list(p) for p,r in zip(POLICIES,all_results) if r['eligible']]
        blind=[p for p in POLICIES if evaluate(c,p,True)['eligible']]
        false_positive=any(not evaluate(c,p)['eligible'] for p in blind)
        menu=bool(feasible)
        counts['fixed_simultaneous']+=fixed['eligible']
        counts['state_aware_menu']+=menu
        counts['constant_mode_menu']+=constant
        counts['contingent_only']+=menu and not constant
        counts['rank_only_menu']+=rank_only
        counts['burden_only_menu']+=burden_only
        counts['beyond_rank_only']+=menu and not rank_only
        counts['beyond_rank_only_with_positive_burden']+=menu and not rank_only and c.burden>0
        counts['expanded_only']+=menu and not fixed['eligible']
        counts['state_blind_false_positive']+=false_positive
        counts['menu_ir_ic_but_no_physical_plan']+=any(r['participation'] and r['incentives'] for r in all_results) and not menu
        if c.reversal==0:
            counts['permanent_rank_cases']+=1
            counts['permanent_rank_menu']+=menu
        for name,condition in [('rescued_by_schedule',menu and not fixed['eligible']),
                               ('state_blind_failure',false_positive),
                               ('no_feasible_plan',not menu)]:
            if condition and name not in examples:
                examples[name]=dict(case=idx,parameters=asdict(c),fixed=fixed,
                                    first_witness=feasible[0] if feasible else None)
        assert not fixed['eligible'] or menu  # original candidate retained in menu
    return dict(counts=counts,examples=examples)

def validate():
    # Independent value iteration verifies linear-system solution for nonuniform state rewards.
    c=Case();policy=('A_first','B_first','simultaneous','A_first')
    r=evaluate(c,policy);p=transition(c)
    for i in range(2):
        v=[0.]*4
        for _ in range(500):v=[reward(c,s,m)[i]+c.delta*x for s,m,x in zip(STATES,policy,mv(p,v))]
        assert all(math.isclose(x,y,abs_tol=1e-9) for x,y in zip(v,r['values'][i]))
    # Individual positive rescaling must not change feasibility or plan membership.
    n=0
    for c in sample(72013,12):
        for policy in POLICIES:
            original=evaluate(c,policy)
            scaled=evaluate(replace(c,utility_scale=(10.,.1)),policy)
            assert original['eligible']==scaled['eligible']
            # Participant relabeling maps both ranks, burden and A/B-first actions.
            swapped=replace(c,benefit=c.benefit[::-1],temptation=c.temptation[::-1])
            mapping={'simultaneous':'simultaneous','A_first':'B_first','B_first':'A_first'}
            other=tuple(mapping[policy[STATES.index((1-s,1-b))]] for s,b in STATES)
            assert original['eligible']==evaluate(swapped,other)['eligible']
            n+=1
    return {'value_iteration_comparisons':8,'rescale_and_relabel_pairs':n}

if __name__=='__main__':
    out={'scope':'Synthetic four-state stationary policy search; no empirical acceptance, learned intelligence, identity continuity or survival theorem.',
         'checks':validate(),'development_seed':913005,'validation_seed':913006,
         'development':run(sample(913005,240)),'validation':run(sample(913006,360))}
    print(json.dumps(out,indent=2))
