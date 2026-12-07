import json,sys
from pathlib import Path
import numpy as np
import pytest
ROOT=Path(__file__).resolve().parents[1]; sys.path.insert(0,str(ROOT))
from research.robust_harness.spibb import project_q_to_pib,spibb_policy_iteration
from research.robust_harness.icm_core import solve_conservative_interval_core
from research.robust_harness.validate_decpomdp import validate_files,validate_spec

def test_spibb_preserves_unknown_baseline_mass():
    out=project_q_to_pib(np.array([[1.,9.,3.]]),np.array([[.2,.5,.3]]),np.array([[100,0,100]]),10)
    assert out[0,1]==pytest.approx(.5) and out[0,2]==pytest.approx(.5) and out.sum()==pytest.approx(1.)

def test_spibb_all_unknown_falls_back():
    base=np.array([[.2,.8]])
    assert np.allclose(project_q_to_pib(np.array([[9.,1.]]),base,np.array([[0,0]]),1),base)

def test_spibb_policy_iteration_converges():
    p=np.array([[[1.,0.],[0.,1.]],[[0.,1.],[0.,1.]]]); r=np.array([[1.,0.],[0.,1.]])
    base=np.array([[.5,.5],[.5,.5]])
    policy,diag=spibb_policy_iteration(p,r,base,np.full((2,2),100,dtype=int),1,gamma=.8)
    assert np.allclose(policy.sum(axis=1),1.) and diag["status"]=="CONVERGED"

def test_interval_core_feasible():
    p=("a","b","c"); v={("a",):(0,0),("b",):(0,0),("c",):(0,0),("a","b"):(1,1),("a","c"):(1,1),("b","c"):(1,1),("a","b","c"):(3,3)}
    assert solve_conservative_interval_core(p,v)["status"]=="ROBUST_ENDPOINT_CERTIFICATE_FEASIBLE"

def test_interval_core_infeasible():
    p=("a","b","c"); v={("a",):(0,0),("b",):(0,0),("c",):(0,0),("a","b"):(1,1),("a","c"):(1,1),("b","c"):(1,1),("a","b","c"):(1,1)}
    assert solve_conservative_interval_core(p,v)["status"]=="ROBUST_ENDPOINT_CERTIFICATE_NOT_FOUND"

def test_decpomdp_fixture_valid():
    result=validate_files(ROOT/"research/robust_harness/e008_decpomdp_toy_fixture.json",ROOT/"research/robust_harness/decpomdp.schema.json")
    assert result["status"]=="VALID" and result["agents"]==2

def test_decpomdp_rejects_bad_probability_sum():
    spec=json.loads((ROOT/"research/robust_harness/e008_decpomdp_toy_fixture.json").read_text())
    schema=json.loads((ROOT/"research/robust_harness/decpomdp.schema.json").read_text())
    spec["transition_model"][0]["probability"]=.5
    with pytest.raises(ValueError): validate_spec(spec,schema)


def test_hong_2026_power_weighted_interval_core_example():
    from research.robust_harness.icm_core import solve_power_weighted_interval_core
    players=(1,2,3)
    values={(1,):(0,0),(2,):(0,0),(3,):(0,0),
            (1,2):(22,30),(1,3):(24,28),(2,3):(20,32),
            (1,2,3):(40,44)}
    result=solve_power_weighted_interval_core(
        players,values,{1:3,2:2,3:1},quota=4,tolerance=1e-5)
    assert result["status"]=="FEASIBLE_POWER_WEIGHTED_INTERVAL_CORE"
    assert result["player_power"]=={1:0.6,2:0.2,3:0.2}
    assert abs(result["beta_estimate"]-0.2)<1e-5
    assert result["beta_lower_feasible"]<=0.2<=result["beta_upper_bound"]

def test_hong_2026_singleton_interval_constraints_expose_example_conflict():
    from research.robust_harness.icm_core import solve_power_weighted_interval_core
    players=(1,2,3)
    values={(1,):(0,0),(2,):(0,0),(3,):(0,0),
            (1,2):(22,30),(1,3):(24,28),(2,3):(20,32),
            (1,2,3):(40,44)}
    result=solve_power_weighted_interval_core(
        players,values,{1:3,2:2,3:1},quota=4,
        include_singleton_interval_constraints=True)
    assert result["status"]=="NO_FEASIBLE_SOLUTION_AT_BETA_ZERO"
