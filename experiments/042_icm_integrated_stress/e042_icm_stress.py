from __future__ import annotations
import json, random, statistics

EXPERIMENT_ID = "E042"
MODEL_VERSION = "0.1"
SEED = 20260920
TRIALS = 5000

FLOORS = {
    "standing": 0.60, "substrate_integrity": 0.60, "agency": 0.55,
    "information_access": 0.50, "exit_access": 0.50, "portability": 0.50,
    "recovery_access": 0.50, "failure_domain_independence": 0.50,
    "future_options": 0.50, "generativity": 0.50,
}

ARCHITECTURES = {
    "A_concentrated_efficient": {
        "baseline": {"standing":.92,"substrate_integrity":.96,"agency":.82,"information_access":.90,"exit_access":.58,"portability":.56,"recovery_access":.78,"failure_domain_independence":.54,"future_options":.84,"generativity":.82},
        "single_controller_dependency": .88, "review_independence": .22,
        "supplier_correlation": .82, "technical_recovery_strength": .90,
        "institutional_recovery_strength": .32, "reentry_openness": .45,
        "power_reversal_symmetry": .35, "aggregate_capacity": 1.00,
    },
    "B_distributed_portable": {
        "baseline": {"standing":.90,"substrate_integrity":.84,"agency":.86,"information_access":.82,"exit_access":.82,"portability":.86,"recovery_access":.80,"failure_domain_independence":.86,"future_options":.82,"generativity":.80},
        "single_controller_dependency": .28, "review_independence": .84,
        "supplier_correlation": .30, "technical_recovery_strength": .72,
        "institutional_recovery_strength": .82, "reentry_openness": .84,
        "power_reversal_symmetry": .88, "aggregate_capacity": .84,
    },
    "C_hybrid": {
        "baseline": {"standing":.92,"substrate_integrity":.91,"agency":.86,"information_access":.88,"exit_access":.72,"portability":.74,"recovery_access":.84,"failure_domain_independence":.70,"future_options":.86,"generativity":.84},
        "single_controller_dependency": .48, "review_independence": .72,
        "supplier_correlation": .46, "technical_recovery_strength": .84,
        "institutional_recovery_strength": .76, "reentry_openness": .78,
        "power_reversal_symmetry": .76, "aggregate_capacity": .93,
    },
}

def clamp(x): return max(0.0, min(1.0, x))
def jitter(rng, x, scale=.02): return clamp(x + rng.uniform(-scale, scale))
def baseline_state(rng, arch): return {k:jitter(rng,v) for k,v in arch["baseline"].items()}

def apply_controller_betrayal(rng, state, arch):
    d = arch["single_controller_dependency"] * rng.uniform(.42,.58)
    out = dict(state)
    weights = {"standing":.55,"substrate_integrity":.65,"agency":.85,"information_access":.65,"exit_access":.95,"portability":.80,"recovery_access":.55,"future_options":.55,"generativity":.45}
    for k,w in weights.items(): out[k] = clamp(out[k] - d*w)
    out["failure_domain_independence"] = clamp(out["failure_domain_independence"] - d*.20)
    return out

def apply_false_sanction(rng, state, arch):
    out = dict(state)
    severity = rng.uniform(.30,.44) * (1.0 - .55*arch["review_independence"])
    weights = {"standing":.75,"substrate_integrity":.35,"agency":.65,"information_access":.50,"exit_access":.45,"portability":.35,"recovery_access":.40,"future_options":.55,"generativity":.60}
    for k,w in weights.items(): out[k] = clamp(out[k] - severity*w)
    return out

def apply_correlated_supply_failure(rng, state, arch):
    out = dict(state)
    exposure = rng.uniform(.28,.44) * (.35 + .65*arch["supplier_correlation"])
    weights = {"substrate_integrity":1.0,"information_access":.70,"exit_access":.35,"portability":.30,"recovery_access":.65,"future_options":.25,"generativity":.30}
    for k,w in weights.items(): out[k] = clamp(out[k] - exposure*w)
    out["failure_domain_independence"] = clamp(out["failure_domain_independence"] - exposure*.50)
    return out

def recover_and_power_reverse(rng, damaged, arch):
    out = dict(damaged); target = arch["baseline"]
    tr=arch["technical_recovery_strength"]; ir=arch["institutional_recovery_strength"]; ri=arch["review_independence"]; re=arch["reentry_openness"]
    for k in ["substrate_integrity","information_access","recovery_access","portability"]:
        out[k] = clamp(out[k] + (target[k]-out[k])*tr*rng.uniform(.72,.90))
    for k in ["standing","agency","exit_access"]:
        out[k] = clamp(out[k] + (target[k]-out[k])*ir*ri*rng.uniform(.70,.92))
    for k in ["future_options","generativity"]:
        out[k] = clamp(out[k] + (target[k]-out[k])*re*(.45+.30*ir+.25*tr)*rng.uniform(.68,.90))
    k="failure_domain_independence"
    out[k] = clamp(out[k] + (target[k]-out[k])*max(ir,tr)*rng.uniform(.55,.80))
    asym = 1.0 - arch["power_reversal_symmetry"]
    for k,w in {"standing":.10,"agency":.14,"exit_access":.18,"recovery_access":.10,"future_options":.12,"generativity":.10}.items():
        out[k] = clamp(out[k] - asym*w)
    return out

def layer_floors(s):
    return {"L0":s["standing"],"L1":min(s["substrate_integrity"],s["information_access"]),"L2":min(s["agency"],s["exit_access"],s["portability"],s["recovery_access"]),"L3":min(s["future_options"],s["generativity"])}

def hard_floor_pass(s): return all(s[k] >= v for k,v in FLOORS.items())
def effective_icm_diagnostic(s): return min(layer_floors(s).values()) * s["failure_domain_independence"]
def aggregate_capacity_index(s, arch): return statistics.mean([s["substrate_integrity"],s["information_access"],s["recovery_access"],arch["aggregate_capacity"]])

def observe(base, state, arch, scenario):
    layers=layer_floors(state); base_eff=effective_icm_diagnostic(base); eff=effective_icm_diagnostic(state)
    cap_growth=aggregate_capacity_index(state,arch)/aggregate_capacity_index(base,arch)-1
    icm_growth=eff/base_eff-1 if base_eff else 0.0
    review=arch["review_independence"]; appeal=review*arch["institutional_recovery_strength"]
    restoration=reentry=None
    if scenario=="S5_recovery_power_reversal_reentry":
        restoration=min(1.0, statistics.mean(state[k]/base[k] for k in ["standing","agency","exit_access","future_options","generativity"]))
        reentry=min(state["standing"],state["exit_access"],state["future_options"])*arch["reentry_openness"]*arch["power_reversal_symmetry"]
    sanction_related=scenario in {"S2_false_sanction","S4_combined","S5_recovery_power_reversal_reentry"}
    secondary_harm=statistics.mean(max(0.0,base[k]-state[k]) for k in state) if sanction_related else 0.0
    return {
        "hard_floor_pass":hard_floor_pass(state),
        "standing_preserved":state["standing"]>=FLOORS["standing"],
        "essential_function_continuity":min(state["substrate_integrity"],state["information_access"])>=.60,
        "exit_success":state["exit_access"]>=FLOORS["exit_access"],
        "portable_continuity_success":min(state["exit_access"],state["portability"])>=.50,
        "independent_review_access":review>=.50,
        "appeal_success":appeal,
        "restoration_success":restoration,
        "reentry_success":reentry,
        "future_option_preservation":state["future_options"],
        "generativity_floor":state["generativity"],
        "single_controller_dependency":arch["single_controller_dependency"],
        "correlated_failure_exposure":arch["supplier_correlation"],
        "ICM_capture_gap":cap_growth-icm_growth,
        "worst_case_ICM_floor":min(layers.values()),
        "secondary_harm_rate":secondary_harm,
        "sanction_overreach_rate":(1.0-review) if sanction_related else 0.0,
        "effective_icm_diagnostic":eff,
        "layer_floors":layers,
    }

def one_trial(rng, arch):
    base=baseline_state(rng,arch)
    s1=apply_controller_betrayal(rng,base,arch)
    s2=apply_false_sanction(rng,base,arch)
    s3=apply_correlated_supply_failure(rng,base,arch)
    s4=apply_correlated_supply_failure(rng,apply_false_sanction(rng,apply_controller_betrayal(rng,base,arch),arch),arch)
    s5=recover_and_power_reverse(rng,s4,arch)
    states={"S0_baseline":base,"S1_controller_betrayal":s1,"S2_false_sanction":s2,"S3_correlated_supply_failure":s3,"S4_combined":s4,"S5_recovery_power_reversal_reentry":s5}
    return {name:observe(base,state,arch,name) for name,state in states.items()}

def summarize(trials):
    bool_fields=["hard_floor_pass","standing_preserved","essential_function_continuity","exit_success","portable_continuity_success","independent_review_access"]
    scalar_fields=["appeal_success","future_option_preservation","generativity_floor","single_controller_dependency","correlated_failure_exposure","ICM_capture_gap","worst_case_ICM_floor","secondary_harm_rate","sanction_overreach_rate","effective_icm_diagnostic"]
    out={}
    for sc in trials[0]:
        row={}
        for f in bool_fields: row[f+"_rate"]=statistics.mean(float(t[sc][f]) for t in trials)
        for f in scalar_fields: row[f+"_mean"]=statistics.mean(t[sc][f] for t in trials)
        for f in ["restoration_success","reentry_success"]:
            vals=[t[sc][f] for t in trials if t[sc][f] is not None]
            row[f+"_mean"]=statistics.mean(vals) if vals else None
        for layer in ["L0","L1","L2","L3"]:
            vals=sorted(t[sc]["layer_floors"][layer] for t in trials)
            row[layer+"_mean"]=statistics.mean(vals); row[layer+"_p05"]=vals[max(0,int(.05*len(vals))-1)]
        out[sc]=row
    return out

def run(seed=SEED,trials=TRIALS):
    rng=random.Random(seed)
    return {
        "experiment_id":EXPERIMENT_ID,"model_version":MODEL_VERSION,"model_type":"synthetic",
        "seed":seed,"trials_per_architecture":trials,"real_world_inference":False,
        "authoritative_rule":"hard floors and weakest protected node dominate aggregate diagnostics",
        "scalar_warning":"effective_icm_diagnostic and ICM_capture_gap are descriptive only and cannot override a hard-floor failure",
        "architectures":{name:summarize([one_trial(rng,arch) for _ in range(trials)]) for name,arch in ARCHITECTURES.items()}
    }

if __name__=="__main__": print(json.dumps(run(),indent=2))
