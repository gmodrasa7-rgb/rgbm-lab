import importlib.util
import sys
from pathlib import Path


PATH = Path(__file__).parents[1] / "experiments/039_agency_ablated_correction/e039_agency_ablation.py"
spec = importlib.util.spec_from_file_location("e039_agency_ablation", PATH)
mod = importlib.util.module_from_spec(spec)
assert spec.loader is not None
# dataclasses resolves annotation/module metadata through sys.modules during
# class creation; register the dynamically loaded module before exec_module.
sys.modules[spec.name] = mod
spec.loader.exec_module(mod)


def test_central_decorrelated_matches_independent_agents_when_paths_match():
    results = mod.compare(seed=20260919, n=4000)
    assert mod.classify(results, equivalence_margin=.005) == "KILL_AGENT_NECESSITY_IN_THIS_MODEL"


def test_shared_source_is_not_equivalent_to_source_independence():
    results = mod.compare(seed=20260919, n=4000)
    c = results["C_multi_shared_source"]
    d = results["D_multi_independent_source"]
    assert c["mean_error_correlation"] > d["mean_error_correlation"] + .05
