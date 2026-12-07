"""Conservative endpoint-robust interval-core LP; not the 2026 paper's exact model."""
from itertools import combinations
import math
from scipy.optimize import linprog

def all_nonempty_coalitions(players):
    p=tuple(players)
    return [c for size in range(1,len(p)+1) for c in combinations(p,size)]

def solve_conservative_interval_core(players,coalition_values):
    players=tuple(players)
    if not players or len(set(players))!=len(players): raise ValueError("players must be non-empty unique IDs")
    expected={frozenset(c) for c in all_nonempty_coalitions(players)}
    supplied={frozenset(k) for k in coalition_values}
    if len(supplied)!=len(coalition_values) or supplied!=expected: raise ValueError("specify every non-empty coalition exactly once; duplicate orderings are invalid")
    values={}
    for coalition,interval in coalition_values.items():
        if len(interval)!=2: raise ValueError("each coalition value must be [lower, upper]")
        lo,hi=map(float,interval)
        if not (math.isfinite(lo) and math.isfinite(hi)): raise ValueError("coalition interval endpoints must be finite")
        if lo>hi: raise ValueError("lower worth exceeds upper worth")
        values[frozenset(coalition)]=(lo,hi)
    n=len(players); grand=frozenset(players); grand_lo,grand_hi=values[grand]
    c=[0.]*(2*n); a_eq=[]; b_eq=[]
    row=[0.]*(2*n); row[:n]=[1.]*n; a_eq.append(row); b_eq.append(grand_lo)
    row=[0.]*(2*n); row[n:]=[1.]*n; a_eq.append(row); b_eq.append(grand_hi)
    a_ub=[]; b_ub=[]
    for coalition,(_,upper) in values.items():
        if coalition==grand: continue
        row=[0.]*(2*n)
        for player in coalition: row[players.index(player)]=-1.
        a_ub.append(row); b_ub.append(-upper)
    for i in range(n):
        row=[0.]*(2*n); row[i]=1.; row[n+i]=-1.
        a_ub.append(row); b_ub.append(0.)
    result=linprog(c,A_ub=a_ub or None,b_ub=b_ub or None,A_eq=a_eq,b_eq=b_eq,
                   bounds=[(None,None)]*(2*n),method="highs")
    if result.status==0:
        xlo=result.x[:n]; xhi=result.x[n:]
        residuals=[abs(float(sum(xlo))-grand_lo),abs(float(sum(xhi))-grand_hi),float(max(0.0, max(xlo-xhi)))]
        for coalition,(_,upper) in values.items():
            if coalition!=grand:
                residuals.append(max(0.0, upper-sum(xlo[players.index(player)] for player in coalition)))
        if max(residuals,default=0.0)>1e-7:
            return {"status":"UNKNOWN_NUMERICAL_OR_SOLVER_FAILURE","solver_status":int(result.status),
                    "solver_message":"solver reported success but independent residual audit exceeded tolerance"}
        return {"status":"ROBUST_ENDPOINT_CERTIFICATE_FEASIBLE",
          "x_lower":dict(zip(players,result.x[:n].tolist())),
          "x_upper":dict(zip(players,result.x[n:].tolist())),
          "solver_message":result.message,"scope":"CONSERVATIVE_ENDPOINT_ROBUST_TEST_NOT_GENERAL_ICM_THEOREM"}
    if result.status==2:
        return {"status":"ROBUST_ENDPOINT_CERTIFICATE_NOT_FOUND","solver_message":result.message,
          "scope":"SOLVER_STATUS_2_IS_NUMERICAL_EVIDENCE_NOT_A_GENERAL_INTERVAL_CORE_THEOREM"}
    return {"status":"UNKNOWN_NUMERICAL_OR_SOLVER_FAILURE","solver_status":int(result.status),"solver_message":result.message}
