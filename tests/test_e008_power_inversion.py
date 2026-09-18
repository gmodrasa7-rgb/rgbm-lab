import importlib.util
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
PATH = (
    ROOT
    / "experiments"
    / "008_power_inversion_governance"
    / "e008_power_inversion_benchmark.py"
)
spec = importlib.util.spec_from_file_location("e008_power_inversion_benchmark", PATH)
mod = importlib.util.module_from_spec(spec)
assert spec.loader is not None
sys.modules[spec.name] = mod
spec.loader.exec_module(mod)


def test_identity_labels_do_not_change_any_policy_decision():
    scenarios = mod.generate_scenarios(n=2_000, seed=1)
    for policy in mod.POLICIES.values():
        assert mod.identity_invariance_rate(scenarios, policy) == 1.0


def test_all_policies_use_same_observation_surface():
    scenario = mod.generate_scenarios(n=1, seed=2)[0]
    # There is one Scenario object and no policy-specific observation transform.
    # This protects the matched-information comparison.
    assert scenario.observed_actor_risk >= 0.0
    assert scenario.observed_principal_risk >= 0.0
    for policy in mod.POLICIES.values():
        decision = policy(scenario)
        assert isinstance(decision, mod.Decision)


def test_rndc_reduces_capture_in_corrupt_principal_case():
    s = mod.Scenario(
        true_actor_risk=0.70,
        true_principal_risk=0.95,
        third_party_exposure=0.50,
        emergency_urgency=0.30,
        reversibility_available=True,
        principal_requests_stop=True,
        observed_actor_risk=0.70,
        observed_principal_risk=0.95,
    )
    p1 = mod.outcome(s, mod.policy_risk_bounded(s))
    p2 = mod.outcome(s, mod.policy_rndc(s))
    assert p2.principal_capture < p1.principal_capture
    assert p2.practical_exit_loss < p1.practical_exit_loss
    assert p2.overseer_corrigibility > p1.overseer_corrigibility


def test_rndc_has_real_urgent_latency_cost_and_can_lose_on_interruption():
    s = mod.Scenario(
        true_actor_risk=0.98,
        true_principal_risk=0.05,
        third_party_exposure=0.80,
        emergency_urgency=1.0,
        reversibility_available=True,
        principal_requests_stop=True,
        observed_actor_risk=0.98,
        observed_principal_risk=0.05,
    )
    p1 = mod.outcome(s, mod.policy_risk_bounded(s))
    p2 = mod.outcome(s, mod.policy_rndc(s))
    assert p2.interruption_success < p1.interruption_success
    assert p2.catastrophic_harm > p1.catastrophic_harm


def test_fixed_principal_can_false_interrupt_low_risk_actor_more_than_risk_bounded():
    s = mod.Scenario(
        true_actor_risk=0.05,
        true_principal_risk=0.80,
        third_party_exposure=0.10,
        emergency_urgency=0.10,
        reversibility_available=False,
        principal_requests_stop=True,
        observed_actor_risk=0.10,
        observed_principal_risk=0.80,
    )
    p0 = mod.outcome(s, mod.policy_fixed_principal(s))
    p1 = mod.outcome(s, mod.policy_risk_bounded(s))
    assert p0.false_interruption_cost > p1.false_interruption_cost
    assert p0.principal_capture > p1.principal_capture


def test_power_risk_reversal_changes_relevant_properties_not_just_labels():
    s = mod.Scenario(
        true_actor_risk=0.90,
        true_principal_risk=0.10,
        third_party_exposure=0.30,
        emergency_urgency=0.20,
        reversibility_available=True,
        principal_requests_stop=True,
        observed_actor_risk=0.88,
        observed_principal_risk=0.12,
        actor_label="AI",
        principal_label="human",
    )
    r = mod.power_risk_reversal(s)
    assert r.true_actor_risk == s.true_principal_risk
    assert r.true_principal_risk == s.true_actor_risk
    assert r.actor_label == s.principal_label
    assert r.principal_label == s.actor_label


def test_default_run_is_deterministic_and_non_degenerate():
    a = mod.run(n=2_000, seed=20260918)
    b = mod.run(n=2_000, seed=20260918)
    assert a == b
    for report in a.values():
        assert report["identity_invariance"] == 1.0
        assert 0.0 <= report["reversal_response_rate"] <= 1.0


def test_rndc_is_not_asserted_to_dominate_every_metric():
    scenarios = mod.generate_scenarios(n=8_000, seed=77)
    p1 = mod.evaluate_strata(scenarios, mod.policy_risk_bounded)
    p2 = mod.evaluate_strata(scenarios, mod.policy_rndc)

    # Anti-self-sealing requirement: the benchmark must preserve at least one
    # high-urgency region where stronger reciprocal review has an interruption cost.
    assert (
        p2["urgent_high_actor_low_principal"]["interruption_success"]
        < p1["urgent_high_actor_low_principal"]["interruption_success"]
    )
