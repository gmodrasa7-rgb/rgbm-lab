"""Run structural and toy smoke checks; never labels output as E008/E009 result."""
import json
from pathlib import Path
import numpy as np
from research.robust_harness.spibb import spibb_policy_iteration
from research.robust_harness.icm_core import solve_conservative_interval_core, solve_power_weighted_interval_core
from research.robust_harness.validate_decpomdp import validate_files

ROOT=Path(__file__).resolve().parent
schema_status=validate_files(ROOT/"e008_decpomdp_toy_fixture.json",ROOT/"decpomdp.schema.json")
p=np.array([[[1.,0.],[0.,1.]],[[0.,1.],[0.,1.]]])
r=np.array([[1.,0.],[0.,1.]])
baseline=np.array([[.5,.5],[.5,.5]])
counts=np.full((2,2),100,dtype=int)
policy,spibb_status=spibb_policy_iteration(p,r,baseline,counts,n_min=10,gamma=.8)
players=("a","b","c")
worths={("a",):(0,0),("b",):(0,0),("c",):(0,0),
        ("a","b"):(1,1),("a","c"):(1,1),("b","c"):(1,1),
        ("a","b","c"):(3,3)}
icm_status=solve_conservative_interval_core(players,worths)
paper_icm=solve_power_weighted_interval_core((1,2,3),{(1,):(0,0),(2,):(0,0),(3,):(0,0),(1,2):(22,30),(1,3):(24,28),(2,3):(20,32),(1,2,3):(40,44)},{1:3,2:2,3:1},quota=4,tolerance=1e-5)
report={
 "classification":"STRUCTURAL_AND_TOY_SMOKE_ONLY",
 "E008":{"schema_and_semantic_validation":schema_status,"actual_E008_experiment_executed":False},
 "E009":{"spibb_policy_iteration":spibb_status,"policy":policy.tolist(),"actual_E009_experiment_executed":False},
 "ICM":{"conservative_toy_interval_core":icm_status},
 "ICM_paper_example":paper_icm,
 "scientific_claim_promotion":False
}
print(json.dumps(report,ensure_ascii=False,indent=2))
if schema_status["status"]!="VALID" or spibb_status["status"]!="CONVERGED" or icm_status["status"]!="ROBUST_ENDPOINT_CERTIFICATE_FEASIBLE" or paper_icm["status"]!="FEASIBLE_POWER_WEIGHTED_INTERVAL_CORE" or abs(paper_icm["beta_estimate"]-0.2)>1e-5:
    raise SystemExit(1)
