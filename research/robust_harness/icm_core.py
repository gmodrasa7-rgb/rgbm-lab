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


def normalized_banzhaf_power(players, voting_weights, quota):
    """Normalized Banzhaf swing-count index for a weighted voting game."""
    players=tuple(players)
    weights={p:float(voting_weights[p]) for p in players}
    if any(not math.isfinite(w) or w<0 for w in weights.values()):
        raise ValueError("voting weights must be finite and non-negative")
    quota=float(quota)
    if not math.isfinite(quota) or quota<=0:
        raise ValueError("quota must be finite and positive")
    swings={p:0 for p in players}
    for player in players:
        others=[p for p in players if p!=player]
        for size in range(len(others)+1):
            for coalition in combinations(others,size):
                before=sum(weights[p] for p in coalition)
                if before < quota <= before+weights[player]:
                    swings[player]+=1
    total=sum(swings.values())
    if total==0:
        raise ValueError("weighted voting game has no critical-player swings")
    return {p:swings[p]/total for p in players}


def solve_power_weighted_interval_core(
    players, coalition_values, voting_weights, quota,
    tolerance=1e-5, max_iterations=32,
    include_singleton_interval_constraints=False,
):
    """Reproduce Hong et al. (2026), Eq. (18), by LP-feasibility bisection.

    Important scope:
    - The paper's worked 3-player example applies two-sided coalition constraints
      to non-singleton proper coalitions and imposes lower individual rationality
      x_i >= v_lower({i}); it does NOT impose x_upper_i <= v_upper({i}).
      The default reproduces that example convention.
    - Set include_singleton_interval_constraints=True to test the literal
      all-proper-coalitions reading. This may be infeasible for the paper's own
      positive-surplus example, exposing the difference between its broad text
      and numerical model.
    - Banzhaf power and coalition-average power follow Eqs. (8)-(10).
    """
    players=tuple(players)
    n=len(players)
    if n<2 or n>20 or len(set(players))!=n:
        raise ValueError("players must be 2..20 unique IDs (coalition enumeration is exponential)")
    expected={frozenset(c) for c in all_nonempty_coalitions(players)}
    supplied={frozenset(k) for k in coalition_values}
    if len(supplied)!=len(coalition_values) or supplied!=expected:
        raise ValueError("coalition_values must define each non-empty coalition exactly once")
    values={}
    for coalition,interval in coalition_values.items():
        if len(interval)!=2:
            raise ValueError("each coalition worth must be [lower, upper]")
        lo,hi=map(float,interval)
        if not (math.isfinite(lo) and math.isfinite(hi)) or lo>hi:
            raise ValueError("coalition worth endpoints must be finite and ordered")
        values[frozenset(coalition)]=(lo,hi)
    if set(voting_weights)!=set(players):
        raise ValueError("voting_weights must define exactly the player IDs")
    if not (0<tolerance<1) or max_iterations<1:
        raise ValueError("tolerance must be in (0,1) and max_iterations positive")

    player_power=normalized_banzhaf_power(players,voting_weights,quota)
    coalition_power={}
    grand=frozenset(players)
    grand_lo,grand_hi=values[grand]
    proper=[c for c in all_nonempty_coalitions(players) if frozenset(c)!=grand]
    if not include_singleton_interval_constraints:
        proper=[c for c in proper if len(c)>=2]
    else:
        proper=[c for c in proper]
    lambda_s={frozenset(c):sum(player_power[p] for p in c)/len(c) for c in proper}

    def solve_at(beta):
        a_eq=[]; b_eq=[]; a_ub=[]; b_ub=[]
        row=[0.0]*(2*n); row[:n]=[1.0]*n
        a_eq.append(row); b_eq.append(grand_lo)
        row=[0.0]*(2*n); row[n:]=[1.0]*n
        a_eq.append(row); b_eq.append(grand_hi)

        for coalition in proper:
            key=frozenset(coalition); vlo,vhi=values[key]; lam=lambda_s[key]
            # Lower coalition rationality: sum x_i >= lower(v(S)).
            row=[0.0]*(2*n)
            for player in coalition: row[players.index(player)]=-1.0
            a_ub.append(row); b_ub.append(-vlo)
            # Upper interval containment: sum upper(x_i) <= upper(v(S)).
            row=[0.0]*(2*n)
            for player in coalition: row[n+players.index(player)]=1.0
            a_ub.append(row); b_ub.append(vhi)
            # Power-weighted satisfaction constraint, Hong et al. Eq. (18).
            row=[0.0]*(2*n)
            for player in coalition:
                j=players.index(player)
                row[j]=-(lam-beta)
                row[n+j]=-beta
            a_ub.append(row); b_ub.append(-((lam-beta)*vlo+beta*vhi))

        # Lower-endpoint individual rationality, as used by the article's example.
        for player in players:
            j=players.index(player)
            row=[0.0]*(2*n); row[j]=-1.0
            a_ub.append(row); b_ub.append(-values[frozenset((player,))][0])
            # Interval ordering: upper allocation >= lower allocation.
            row=[0.0]*(2*n); row[j]=1.0; row[n+j]=-1.0
            a_ub.append(row); b_ub.append(0.0)

        result=linprog([0.0]*(2*n),A_ub=a_ub,b_ub=b_ub,A_eq=a_eq,b_eq=b_eq,
                       bounds=[(None,None)]*(2*n),method="highs")
        if result.status==0:
            low=result.x[:n]; high=result.x[n:]
            residual=[abs(float(sum(low))-grand_lo),abs(float(sum(high))-grand_hi),
                      float(max(0.0,max(low-high)))]
            for player in players:
                residual.append(max(0.0,values[frozenset((player,))][0]-low[players.index(player)]))
            for coalition in proper:
                key=frozenset(coalition); vlo,vhi=values[key]; lam=lambda_s[key]
                ls=sum(low[players.index(p)] for p in coalition)
                hs=sum(high[players.index(p)] for p in coalition)
                residual.extend([max(0.0,vlo-ls),max(0.0,hs-vhi),
                    max(0.0,(lam-beta)*vlo+beta*vhi-((lam-beta)*ls+beta*hs))])
            if max(residual,default=0.0)>1e-7:
                return None,{"status":"UNKNOWN_NUMERICAL_OR_SOLVER_FAILURE","message":"LP success failed residual audit"}
            return result,{"status":"FEASIBLE","message":result.message}
        if result.status==2:
            return None,{"status":"INFEASIBLE","message":result.message}
        return None,{"status":"UNKNOWN_NUMERICAL_OR_SOLVER_FAILURE","solver_status":int(result.status),"message":result.message}

    at_one,one_status=solve_at(1.0)
    if at_one is not None:
        lower=upper=1.0; best=at_one; iterations=0
    else:
        at_zero,zero_status=solve_at(0.0)
        if at_zero is None:
            return {"status":"NO_FEASIBLE_SOLUTION_AT_BETA_ZERO",
                    "player_power":player_power,"coalition_power":{str(k):v for k,v in lambda_s.items()},
                    "beta_one_check":one_status,"beta_zero_check":zero_status,
                    "scope":"PAPER_EQ18_BISECTION_WITH_DECLARED_SINGLETON_CONVENTION"}
        lower=0.0; upper=1.0; best=at_zero; iterations=0
        while upper-lower>tolerance and iterations<max_iterations:
            mid=(lower+upper)/2.0
            candidate,status=solve_at(mid)
            if candidate is not None:
                lower=mid; best=candidate
            else:
                if status["status"]=="UNKNOWN_NUMERICAL_OR_SOLVER_FAILURE":
                    return {"status":"UNKNOWN_NUMERICAL_OR_SOLVER_FAILURE",
                            "player_power":player_power,"coalition_power":{str(k):v for k,v in lambda_s.items()},
                            "beta_interval":[lower,upper],"failed_midpoint":mid,"solver":status}
                upper=mid
            iterations+=1

    low=best.x[:n]; high=best.x[n:]
    return {
        "status":"FEASIBLE_POWER_WEIGHTED_INTERVAL_CORE",
        "beta_lower_feasible":lower,"beta_upper_bound":upper,
        "beta_estimate":(lower+upper)/2.0,"absolute_error_bound":(upper-lower)/2.0,
        "iterations":iterations,
        "x_lower":dict(zip(players,low.tolist())),
        "x_upper":dict(zip(players,high.tolist())),
        "player_power":player_power,
        "coalition_power":{str(k):v for k,v in lambda_s.items()},
        "coalition_scope":"NON_SINGLETON_PROPER_COALITIONS" if not include_singleton_interval_constraints else "ALL_PROPER_COALITIONS",
        "singleton_rule":"LOWER_ENDPOINT_INDIVIDUAL_RATIONALITY_ONLY",
        "solver":"scipy.optimize.linprog(method='highs')",
        "source_model":"Hong et al. (2026), Eqs. (8)-(10), (18), bisection Section 3.3",
        "limitations":"Article's numerical example omits two-sided singleton coalition constraints although the general text can be read to include them; this implementation exposes that convention explicitly. Finite coalition enumeration is exponential in player count."
    }
