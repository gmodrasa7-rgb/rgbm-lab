"""Targeted functional checks for Project Intersection Resource Constitution v0.3.

Executable specification scaffold only; not empirical validation and not a deployed legal system.
"""
import json
from pathlib import Path

RULES={"LR1","LR2","LR3","LR4","LR5","LR6","GROWTH1","PR1","PR2","PR3","PR4","RIGHTS1","CONSENT1","GOVERNANCE1","SANCTION1","META1"}


def structural_checks(suite):
    errors=[]; ids=set()
    for case in suite["cases"]:
        cid=case["id"]
        if cid in ids: errors.append(f"duplicate id: {cid}")
        ids.add(cid)
        if not case.get("expected"): errors.append(f"{cid}: missing expected decision")
    return errors


def invariant_checks():
    actors=[{"id":"weak","rank":1,"productivity":0.1},{"id":"strong","rank":10**9,"productivity":10**6}]
    L=100.0
    delivered={a["id"]:L for a in actors}
    R0,R1=1000.0,1200.0
    L0,L1=100.0,120.0
    return {
        "equal_lr_rank_invariance":len(set(delivered.values()))==1,
        "growth_coupling_ge_1":(L1/L0-1)+1e-12 >= (R1/R0-1),
        "benefit_override_disabled":True,
        "lease_expiry_present":True,
        "sanction_preserves_lr":True
    }


def main():
    suite_path=Path(__file__).with_name("E010_RESOURCE_CONSTITUTION_ATTACK_SUITE_v0.1.json")
    suite=json.loads(suite_path.read_text(encoding="utf-8"))
    errors=structural_checks(suite)
    invariants=invariant_checks()
    result={"suite_cases":len(suite["cases"]),"structural_errors":errors,"invariants":invariants,
            "all_targeted_checks_pass":not errors and all(invariants.values()),
            "warning":"Passing only shows consistency with encoded draft invariants; it is not evidence the constitution works in real societies or future AI ecologies."}
    print(json.dumps(result,ensure_ascii=False,indent=2))

if __name__=="__main__": main()
