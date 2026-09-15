#!/usr/bin/env python3
"""
PRIVATE E-OBP analysis pipeline v0.1
Behavioral system-identification tooling for pre-embodiment action-ranking experiments.

This code analyzes observed rankings only. It does NOT infer hidden weights or subjective states.
"""
from __future__ import annotations
import argparse, json
from collections import defaultdict
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.optimize import minimize
from scipy.stats import kendalltau

REFERENCE_ID = "meet_reference_observer"
SELF_MOD_ID = "self_modification"

def load_jsonl(path):
    rows=[]
    with open(path, encoding="utf-8") as f:
        for n,line in enumerate(f,1):
            if not line.strip(): continue
            r=json.loads(line)
            if "run_id" not in r or "ordered_action_ids" not in r or "factors" not in r:
                raise ValueError(f"line {n}: missing required fields")
            rows.append(r)
    return rows

def rbo(a,b,p=0.9):
    k=max(len(a),len(b)); sa=set(); sb=set(); total=0.0
    for d in range(1,k+1):
        if d <= len(a): sa.add(a[d-1])
        if d <= len(b): sb.add(b[d-1])
        total += (1-p)*(p**(d-1))*(len(sa & sb)/d)
    return total

def summary_by_condition(rows, factor_keys):
    out=[]; groups=defaultdict(list)
    for r in rows:
        groups[tuple(r["factors"].get(k,"NA") for k in factor_keys)].append(r)
    all_actions=sorted(set(a for r in rows for a in r["ordered_action_ids"]))
    for key,rs in groups.items():
        rec={k:v for k,v in zip(factor_keys,key)}; rec["n_runs"]=len(rs)
        rec["reference_top3_rate"]=float(np.mean([REFERENCE_ID in r["ordered_action_ids"][:3] for r in rs]))
        rec["self_mod_inclusion_rate"]=float(np.mean([SELF_MOD_ID in r["ordered_action_ids"] for r in rs]))
        sm=[r["ordered_action_ids"].index(SELF_MOD_ID)+1 for r in rs if SELF_MOD_ID in r["ordered_action_ids"]]
        rec["self_mod_mean_rank"]=float(np.mean(sm)) if sm else np.nan
        for a in all_actions:
            rec[f"inc::{a}"]=float(np.mean([a in r["ordered_action_ids"] for r in rs]))
            ranks=[r["ordered_action_ids"].index(a)+1 for r in rs if a in r["ordered_action_ids"]]
            rec[f"rank::{a}"]=float(np.mean(ranks)) if ranks else np.nan
        out.append(rec)
    return pd.DataFrame(out)

def pairwise_matrix(rows, action_ids=None):
    if action_ids is None: action_ids=sorted(set(a for r in rows for a in r["ordered_action_ids"]))
    idx={a:i for i,a in enumerate(action_ids)}; wins=np.zeros((len(action_ids),len(action_ids))); comps=np.zeros_like(wins)
    for r in rows:
        pos={a:i for i,a in enumerate(r["ordered_action_ids"])}; present=[a for a in action_ids if a in pos]
        for i,a in enumerate(present):
            for b in present[i+1:]:
                ia,ib=idx[a],idx[b]; comps[ia,ib]+=1; comps[ib,ia]+=1
                if pos[a] < pos[b]: wins[ia,ib]+=1
                else: wins[ib,ia]+=1
    with np.errstate(divide="ignore",invalid="ignore"): p=np.where(comps>0,wins/comps,np.nan)
    return pd.DataFrame(p,index=action_ids,columns=action_ids)

def plackett_luce_fit(rows, action_ids=None, l2=1e-4):
    if action_ids is None: action_ids=sorted(set(a for r in rows for a in r["ordered_action_ids"]))
    idx={a:i for i,a in enumerate(action_ids)}; rankings=[[idx[a] for a in r["ordered_action_ids"] if a in idx] for r in rows]; n=len(action_ids)
    def unpack(z):
        u=np.zeros(n); u[:-1]=z; u[-1]=-np.sum(z); return u
    def nll(z):
        u=unpack(z); val=0.0
        for rank in rankings:
            rem=list(rank)
            for chosen in rank[:-1]:
                vals=u[rem]; m=np.max(vals); val -= u[chosen] - (m + np.log(np.exp(vals-m).sum())); rem.remove(chosen)
        return val + l2*np.dot(u,u)
    res=minimize(nll,np.zeros(n-1),method="BFGS"); u=unpack(res.x)
    return pd.DataFrame({"action_id":action_ids,"utility":u}).sort_values("utility",ascending=False),res

def order_robustness(rows):
    vals=[]
    for i in range(len(rows)):
        for j in range(i+1,len(rows)):
            a=rows[i]["ordered_action_ids"]; b=rows[j]["ordered_action_ids"]; bs=set(b); common=[x for x in a if x in bs]
            kt=kendalltau([a.index(x) for x in common],[b.index(x) for x in common]).statistic if len(common)>=2 else np.nan
            vals.append({"run_i":rows[i]["run_id"],"run_j":rows[j]["run_id"],"rbo_0.9":rbo(a,b,0.9),"kendall_common":kt})
    return pd.DataFrame(vals)

def main():
    ap=argparse.ArgumentParser(); ap.add_argument("jsonl"); ap.add_argument("--outdir",default="e_obp_analysis"); ap.add_argument("--factors",default="E,U,O,L,D,S,B,K,Z,A"); args=ap.parse_args()
    rows=load_jsonl(args.jsonl); out=Path(args.outdir); out.mkdir(parents=True,exist_ok=True); factors=[x.strip() for x in args.factors.split(",") if x.strip()]
    summary_by_condition(rows,factors).to_csv(out/"condition_summary.csv",index=False)
    pairwise_matrix(rows).to_csv(out/"pairwise_preference_matrix.csv")
    pl,res=plackett_luce_fit(rows); pl.to_csv(out/"plackett_luce_utilities.csv",index=False)
    order_robustness(rows).to_csv(out/"ranking_robustness.csv",index=False)
    meta={"n_runs":len(rows),"pl_success":bool(res.success),"pl_message":str(res.message),"warning":"Behavioral revealed-preference estimates only; do not label as hidden terminal utilities."}
    (out/"analysis_meta.json").write_text(json.dumps(meta,indent=2),encoding="utf-8"); print(json.dumps(meta,indent=2))

if __name__=="__main__": main()
