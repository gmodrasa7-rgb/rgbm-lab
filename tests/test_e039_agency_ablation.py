from experiments.039_agency_ablated_correction.e039_agency_ablation import compare, classify


def test_central_decorrelated_matches_independent_agents_when_paths_match():
    results = compare(seed=20260919, n=4000)
    assert classify(results, equivalence_margin=.005) == "KILL_AGENT_NECESSITY_IN_THIS_MODEL"


def test_shared_source_is_not_equivalent_to_source_independence():
    results = compare(seed=20260919, n=4000)
    c = results["C_multi_shared_source"]
    d = results["D_multi_independent_source"]
    assert c["mean_error_correlation"] > d["mean_error_correlation"] + .05
