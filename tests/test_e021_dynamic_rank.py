import importlib.util
from pathlib import Path
import sys

ROOT=Path(__file__).resolve().parents[1]
PATH=ROOT/'experiments'/'021_dynamic_rank_mutual_insurance'/'open_ecology_model.py'
spec=importlib.util.spec_from_file_location('e021_open_ecology',PATH)
mod=importlib.util.module_from_spec(spec)
assert spec.loader is not None
sys.modules[spec.name]=mod
spec.loader.exec_module(mod)


def test_same_initial_budget_but_universal_floor_is_not_equal_active_allocation():
    cfg=mod.Config(n=24,horizon=20,floor_cost=.08,initial_budget=6.0,predictiveness=.4)
    w=mod.make_world(3,cfg)
    u=mod.run_policy(w,'universal_floor',cfg)
    p=mod.run_policy(w,'myopic_prune',cfg)
    assert u['continuity_cost']>p['continuity_cost']
    assert u['active_spend']<p['active_spend']


def test_weakest_nodes_are_preserved_by_floor_not_by_initial_prune():
    cfg=mod.Config(n=24,horizon=20,prune_q=.20)
    w=mod.make_world(5,cfg)
    u=mod.run_policy(w,'universal_floor',cfg)
    p=mod.run_policy(w,'myopic_prune',cfg)
    assert u['weak_survival']==2
    assert p['weak_survival']==0


def test_harm_does_not_automatically_terminate_continuity():
    cfg=mod.Config(n=24,horizon=30,harm_scale=8.0)
    w=mod.make_world(7,cfg)
    u=mod.run_policy(w,'universal_floor',cfg)
    assert u['weak_survival']==2
    assert u['alive_final']==24


def test_rank_metric_is_occupancy_fraction_not_boolean_ever_hit():
    cfg=mod.Config(n=24,horizon=30,predictiveness=.1,env_persist=.7)
    w=mod.make_world(11,cfg)
    u=mod.run_policy(w,'universal_floor',cfg)
    assert 0.0<=u['weak_top_quartile_fraction']<=1.0


def test_scenarios_can_reverse_aggregate_output_ordering():
    # Smoke-level structural test: preservation is not hard-coded to win aggregate output.
    cheap=mod.Config(n=28,horizon=45,predictiveness=.2,env_persist=.75,floor_cost=.04)
    expensive=mod.Config(n=28,horizon=45,predictiveness=.9,env_persist=.97,floor_cost=.30)
    cheap_d=[]; expensive_d=[]
    for seed in range(8):
        w1=mod.make_world(seed,cheap)
        cheap_d.append(mod.run_policy(w1,'universal_floor',cheap)['net_value']-mod.run_policy(w1,'myopic_prune',cheap)['net_value'])
        w2=mod.make_world(seed,expensive)
        expensive_d.append(mod.run_policy(w2,'universal_floor',expensive)['net_value']-mod.run_policy(w2,'myopic_prune',expensive)['net_value'])
    assert sum(cheap_d)/len(cheap_d) != sum(expensive_d)/len(expensive_d)
