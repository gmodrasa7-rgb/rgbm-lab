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
    assert solve_conservative_interval_core(p,v)["status"]=="ROBUST_ENDPOINT_CERTIFICATE_INFEASIBLE"

def test_decpomdp_fixture_valid():
    result=validate_files(ROOT/"research/robust_harness/e008_decpomdp_toy_fixture.json",ROOT/"research/robust_harness/decpomdp.schema.json")
    assert result["status"]=="VALID" and result["agents"]==2

def test_decpomdp_rejects_bad_probability_sum():
    spec=json.loads((ROOT/"research/robust_harness/e008_decpomdp_toy_fixture.json").read_text())
    schema=json.loads((ROOT/"research/robust_harness/decpomdp.schema.json").read_text())
    spec["transition_model"][0]["probability"]=.5
    with pytest.raises(ValueError): validate_spec(spec,schema)
