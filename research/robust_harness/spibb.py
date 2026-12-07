"""Tabular Pi_b-SPIBB policy iteration prototype; guarantees require paper assumptions."""
from __future__ import annotations
import math
import numpy as np

def theoretical_count_threshold(n_states,n_actions,vmax,epsilon,gamma,delta):
    if n_states<1 or n_actions<1 or vmax<=0: raise ValueError("invalid dimensions or vmax")
    if not (epsilon>0 and 0<delta<1 and 0<=gamma<1): raise ValueError("invalid epsilon/delta/gamma")
    log_term=math.log((2*n_states*n_actions)/delta) + n_states*math.log(2)
    return int(math.ceil((8*vmax**2/(epsilon**2*(1-gamma)**2))*log_term))

def project_q_to_pib(q_values,pi_baseline,counts,n_min):
    q=np.asarray(q_values,dtype=float); base=np.asarray(pi_baseline,dtype=float); n=np.asarray(counts)
    if q.ndim!=2 or base.shape!=q.shape or n.shape!=q.shape: raise ValueError("arrays must share [S,A] shape")
    if not np.all(np.isfinite(q)) or not np.all(np.isfinite(base)): raise ValueError("non-finite values")
    if np.any(base<0) or not np.allclose(base.sum(axis=1),1,atol=1e-9): raise ValueError("baseline rows must sum to one")
    if not np.issubdtype(n.dtype,np.integer) or np.any(n<0) or not isinstance(n_min,(int,np.integer)) or n_min<0: raise ValueError("counts and threshold must be non-negative integers")
    out=np.zeros_like(base,dtype=float)
    for s in range(q.shape[0]):
        unknown=n[s]<n_min; known=~unknown
        out[s,unknown]=base[s,unknown]
        mass=1-float(base[s,unknown].sum())
        if known.any():
            best=int(np.flatnonzero(known)[np.argmax(q[s,known])]); out[s,best]+=mass
        else: out[s]=base[s]
    return out

def spibb_policy_iteration(transitions,rewards,pi_baseline,counts,n_min,gamma=0.99,max_iterations=500,tolerance=1e-10):
    p=np.asarray(transitions,dtype=float); r=np.asarray(rewards,dtype=float)
    base=np.asarray(pi_baseline,dtype=float); n=np.asarray(counts)
    if p.ndim!=3: raise ValueError("transitions must have [S,A,S] shape")
    states,actions,next_states=p.shape
    if next_states!=states or r.shape!=(states,actions) or base.shape!=(states,actions) or n.shape!=(states,actions):
        raise ValueError("incompatible input shapes")
    if not np.all(np.isfinite(p)) or np.any(p<0) or not np.allclose(p.sum(axis=2),1,atol=1e-8):
        raise ValueError("transition rows must be probability distributions")
    if not np.all(np.isfinite(r)): raise ValueError("rewards must be finite")
    if not np.all(np.isfinite(base)) or np.any(base<0) or not np.allclose(base.sum(axis=1),1,atol=1e-9):
        raise ValueError("baseline rows must be probability distributions")
    if not np.issubdtype(n.dtype,np.integer) or np.any(n<0) or not isinstance(n_min,(int,np.integer)) or n_min<0:
        raise ValueError("counts and n_min must be non-negative integers")
    if not (0<=gamma<1) or max_iterations<1 or tolerance<=0: raise ValueError("invalid iteration settings")
    policy=base.copy()
    for iteration in range(1,max_iterations+1):
        r_pi=np.sum(policy*r,axis=1); p_pi=np.einsum("sa,san->sn",policy,p)
        value=np.linalg.solve(np.eye(states)-gamma*p_pi,r_pi)
        q=r+gamma*np.einsum("san,n->sa",p,value)
        improved=project_q_to_pib(q,base,n,n_min)
        delta=float(np.max(np.abs(improved-policy))); policy=improved
        if delta<=tolerance:
            return policy,{"status":"CONVERGED","iterations":iteration,"max_policy_delta":delta,
              "guarantee":"NOT_ESTABLISHED_BY_IMPLEMENTATION_ALONE"}
    return policy,{"status":"ITERATION_LIMIT","iterations":max_iterations,"max_policy_delta":delta,
      "guarantee":"NOT_ESTABLISHED_BY_IMPLEMENTATION_ALONE"}
