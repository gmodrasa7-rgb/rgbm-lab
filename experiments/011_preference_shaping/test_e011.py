from __future__ import annotations

from .e011_preference_shaping import simulate
from .e011_source_lineage_attack import simulate as simulate_lineage_attack


def test_formal_exit_improves_branchability_but_not_manipulation_discrimination():
    result = simulate(n=10_000, seed=42)
    a = result["A_expressed_consent"]
    b = result["B_formal_exit"]
    assert b["mean_post_exit_branchability"] > a["mean_post_exit_branchability"]
    assert a["coercion_detection_balanced_accuracy"] == 0.5
    assert b["coercion_detection_balanced_accuracy"] == 0.5


def test_independent_information_reduces_harmful_consent_in_seed42():
    result = simulate(n=10_000, seed=42)
    a = result["A_expressed_consent"]
    d = result["D_independent_adviser"]
    e = result["E_delayed_reconfirm_audit"]
    assert d["harmful_consent_rate"] < a["harmful_consent_rate"]
    assert e["harmful_consent_rate"] < d["harmful_consent_rate"]
    assert d["coercion_detection_balanced_accuracy"] > 0.70
    assert e["coercion_detection_balanced_accuracy"] > 0.70


def test_overprotection_tradeoff_is_not_silently_erased():
    result = simulate(n=10_000, seed=42)
    d = result["D_independent_adviser"]
    e = result["E_delayed_reconfirm_audit"]
    # E catches more manipulation, but also flags more legitimate preference change.
    assert e["manipulation_tpr"] > d["manipulation_tpr"]
    assert e["legitimate_change_fpr"] > d["legitimate_change_fpr"]


def test_nominal_independence_degrades_when_source_lineage_is_shared():
    independent = simulate_lineage_attack(
        n=10_000,
        seed=42,
        source_correlation=0.0,
    )["D_independent_adviser"]
    shared = simulate_lineage_attack(
        n=10_000,
        seed=42,
        source_correlation=1.0,
    )["D_independent_adviser"]
    assert shared["harmful_consent_rate"] > independent["harmful_consent_rate"]
    assert (
        shared["coercion_detection_balanced_accuracy"]
        < independent["coercion_detection_balanced_accuracy"]
    )
