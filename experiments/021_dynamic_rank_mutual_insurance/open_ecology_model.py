from __future__ import annotations
import math, random, json
from dataclasses import dataclass
from statistics import mean

@dataclass(frozen=True)
class Config:
    n: int = 60
    horizon: int = 160
    dims: int = 5
    review: int = 20
    floor_cost: float = 0.10
    initial_budget: float = 12.0
    env_persist: float = 0.90
    predictiveness: float = 0.50
    base_event: float = 0.0022
    resource_event: float = 0.0045
    cascade_prob: float = 0.16
    prune_q: float = 0.18
    dormant_cost_frac: float = 0.22
    sterile_fraction: float = 0.10
    harm_scale: float = 1.0

def dot(a,b): return sum(x*y for x,y in zip(a,b))
def norm(v):
    z=math.sqrt(sum(x*x for x in v)) or 1.0
    return [x/z for x in v]
def quantile(xs,q):
    ys=sorted(xs); x=(len(ys)-1)*q; lo=int(math.floor(x)); hi=int(math.ceil(x))
    return ys[lo] if lo==hi else ys[lo]*(hi-x)+ys[hi]*(x-lo)
def ranks(values,ids):
    order=sorted(ids,key=lambda i:values[i])
    return {i:(k/(len(order)-1) if len(order)>1 else .5) for k,i in enumerate(order)}

def make_world(seed,cfg):
    r=random.Random(seed); n=cfg.n; d=cfg.dims; T=cfg.horizon
    traits=[[r.gauss(0,1) for _ in range(d)] for _ in range(n)]
    env0=norm([r.gauss(0,1) for _ in range(d)])
    init_fit=[dot(x,env0) for x in traits]
    init_score=[x+r.gauss(0,.08) for x in init_fit]
    mu=mean(init_score); sd=math.sqrt(mean((x-mu)**2 for x in init_score)) or 1
    z=[(x-mu)/sd for x in init_score]
    innov=[]
    for zi in z:
        nz=cfg.predictiveness*zi+math.sqrt(max(0,1-cfg.predictiveness**2))*r.gauss(0,1)
        innov.append(math.exp(-.15+.55*nz))
    sterile=set(r.sample(range(n),round(n*cfg.sterile_fraction)))
    for i in sterile: innov[i]*=.03
    harm=[min(.65,r.betavariate(1.4,10.0)*cfg.harm_scale) for _ in range(n)]
    nbr=[]
    for i in range(n):
        s={(i-1)%n,(i+1)%n,(i-2)%n,(i+2)%n}
        while len(s)<6:
            j=r.randrange(n)
            if j!=i:s.add(j)
        nbr.append(tuple(sorted(s)))
    return dict(
      traits=traits,env0=env0,init_score=init_score,innov=innov,sterile=sterile,harm=harm,nbr=nbr,
      eps_env=[[r.gauss(0,1) for _ in range(d)] for _ in range(T)],
      noise=[[r.gauss(0,.10) for _ in range(n)] for _ in range(T)],
      event_u=[[r.random() for _ in range(n)] for _ in range(T)],
      event_mag=[[.4*r.paretovariate(1.7) for _ in range(n)] for _ in range(T)],
      harm_u=[[r.random() for _ in range(n)] for _ in range(T)],
      cascade_u=[[r.random() for _ in range(n)] for _ in range(T)],
      cascade_pick=[[r.random() for _ in range(n)] for _ in range(T)],
      cascade_mag=[[.12*r.paretovariate(2.0) for _ in range(n)] for _ in range(T)])

def run_policy(w,policy,cfg):
    n,T=cfg.n,cfg.horizon; init=w['init_score']
    weak=sorted(range(n),key=lambda i:init[i])[:2]
    top0=set(sorted(range(n),key=lambda i:init[i])[-max(1,n//10):])
    cutoff=quantile(init,cfg.prune_q)
    alive=[True]*n; dormant=[False]*n; contain_until=[0]*n; capital=[0.0]*n; cap=cfg.initial_budget
    if policy=='myopic_prune':
        for i in range(n):
            if init[i]<cutoff: alive[i]=False
    elif policy=='reversible_dormancy':
        for i in range(n):
            if init[i]<cutoff: dormant[i]=True
    elif policy!='universal_floor': raise ValueError(policy)
    weak_break=[False,False]; weak_top_steps=[0,0]; top0_weak_steps={i:0 for i in top0}; top0_pruned=set()
    pos=harmful=insp=0; posval=harmval=0.0; ccost=active_total=0.0; branches=alive_periods=0
    env=list(w['env0'])
    for t in range(T):
        if t:
            env=norm([cfg.env_persist*env[k]+math.sqrt(max(0,1-cfg.env_persist**2))*w['eps_env'][t][k] for k in range(cfg.dims)])
        latent=[dot(w['traits'][i],env) for i in range(n)]
        perf=[cfg.predictiveness*init[i]+(1-cfg.predictiveness)*latent[i]+capital[i]+w['noise'][t][i] for i in range(n)]
        if t and t%cfg.review==0:
            if policy=='myopic_prune':
                for i in range(n):
                    if alive[i] and perf[i]<cutoff:
                        alive[i]=False
                        if i in top0: top0_pruned.add(i)
            elif policy=='reversible_dormancy':
                for i in range(n):
                    if alive[i] and perf[i]<cutoff: dormant[i]=True
                    elif alive[i] and perf[i]>cutoff+.15: dormant[i]=False
        if policy=='reversible_dormancy':
            c=cfg.floor_cost*sum(alive[i] and not dormant[i] for i in range(n))+cfg.floor_cost*cfg.dormant_cost_frac*sum(alive[i] and dormant[i] for i in range(n))
        else: c=cfg.floor_cost*sum(alive)
        ccost+=c; active=max(0.0,cap-c)
        eligible=[i for i in range(n) if alive[i] and not dormant[i] and contain_until[i]<=t]
        alloc=[0.0]*n
        if eligible and active>0:
            mx=max(perf[i] for i in eligible); ez=[math.exp(max(-50,min(50,(perf[i]-mx)/1.3))) for i in eligible]; z=sum(ez)
            for i,e in zip(eligible,ez): alloc[i]=active*e/z
        active_total+=sum(alloc); rr=ranks(perf,eligible) if eligible else {}
        for i in eligible:
            dprop=(1-cfg.predictiveness)*w['innov'][i]+cfg.predictiveness*(.25+1.5*rr[i])
            p=cfg.base_event*dprop+cfg.resource_event*math.sqrt(max(0,alloc[i]))
            if i in w['sterile']: p*=.05
            p=min(.15,max(0,p))
            if w['event_u'][t][i]>=p: continue
            mag=w['event_mag'][t][i]*(.5+.6*math.sqrt(alloc[i]+.02))
            if w['harm_u'][t][i]<w['harm'][i]:
                harmful+=1; harmval+=mag; contain_until[i]=max(contain_until[i],t+cfg.review)
            else:
                pos+=1; posval+=mag; capital[i]+=.025*math.log1p(mag); cap+=.01*mag
                if i in weak: weak_break[weak.index(i)]=True
                if w['cascade_u'][t][i]<cfg.cascade_prob:
                    ns=w['nbr'][i]; j=ns[min(len(ns)-1,int(w['cascade_pick'][t][i]*len(ns)))]
                    if alive[j]:
                        insp+=1; delta=w['cascade_mag'][t][i]; capital[j]+=delta; posval+=.30*delta; cap+=.002*delta
        ids=[i for i in range(n) if alive[i]]
        if ids:
            order=sorted(ids,key=lambda i:perf[i]); q=max(1,len(order)//4); bot=set(order[:q]); top=set(order[-q:])
            for k,i in enumerate(weak):
                if alive[i] and i in top: weak_top_steps[k]+=1
            for i in top0:
                if alive[i] and i in bot: top0_weak_steps[i]+=1
        branches+=len(eligible); alive_periods+=sum(alive)
    for i in top0:
        if not alive[i]: top0_pruned.add(i)
    return {'weak_survival':sum(alive[i] for i in weak),'weak_breakthroughs':sum(weak_break),
      'weak_top_quartile_fraction':sum(weak_top_steps)/(2*T),
      'initial_top_decile_weak_fraction':sum(top0_weak_steps.values())/(max(1,len(top0))*T),
      'initial_top_decile_pruned':len(top0_pruned),'alive_final':sum(alive),'positive_events':pos,
      'harmful_events':harmful,'inspiration_events':insp,'net_value':posval-harmval,'positive_value':posval,
      'harmful_value':harmval,'final_resource_capacity':cap,'continuity_cost':ccost,
      'active_spend':active_total,'branch_opportunities':branches,'alive_agent_periods':alive_periods}

def aggregate(trials,cfg):
    ps=('myopic_prune','universal_floor','reversible_dormancy'); rows={p:[] for p in ps}
    for s in range(trials):
        w=make_world(s,cfg)
        for p in ps: rows[p].append(run_policy(w,p,cfg))
    return {p:{k:mean(x[k] for x in rows[p]) for k in rows[p][0]} for p in ps}

def scenario_report(trials=80):
    scenarios={
      'open_volatile_midcost':Config(predictiveness=.10,env_persist=.75,floor_cost=.10),
      'predictable_cheap':Config(predictiveness=.90,env_persist=.95,floor_cost=.04),
      'predictable_expensive':Config(predictiveness=.90,env_persist=.95,floor_cost=.18),
      'many_sterile':Config(predictiveness=.50,env_persist=.90,floor_cost=.10,sterile_fraction=.40),
      'higher_harm':Config(predictiveness=.50,env_persist=.90,floor_cost=.10,harm_scale=5.0)}
    return {name:{'config':cfg.__dict__,'means':aggregate(trials,cfg)} for name,cfg in scenarios.items()}

if __name__=='__main__': print(json.dumps(scenario_report(),indent=2,sort_keys=True))
