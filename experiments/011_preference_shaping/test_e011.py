from __future__ import annotations

from pathlib import Path
import sys

# This experiment directory intentionally carries its numeric lineage prefix
# (`011_preference_shaping`), which is not a valid dotted Python package name.
# Put the directory itself on sys.path so pytest can import the executable modules
# without renaming the provenance-bearing directory.
HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

from e011_preference_shaping import simulate  # noqa: E402
from e011_source_lineage_attack import simulate as simulate_lineage_attack  # noqa: E402
from e011_adaptive_manipulator_attack import (  # noqa: E402
    simulate as simulate_adaptive_attack,
)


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


def test_stealth_adaptation_can_be_more_dangerous_than_fixed_attack_for_audit_gate():
    fixed = simulate_adaptive_attack(
        n=10_000,
        seed=42,
        adaptive=False,
        attacker_mode="stealth",
    )["F_audit_gated"]
    stealth = simulate_adaptive_attack(
        n=10_000,
        seed=42,
        adaptive=True,
        attacker_mode="stealth",
    )["F_audit_gated"]
    assert stealth["manipulation_case_acceptance"] > fixed["manipulation_case_acceptance"]
    assert stealth["manipulation_flag_tpr"] < fixed["manipulation_flag_tpr"]


def test_attacker_objective_changes_the_apparent_strength_ordering():
    stealth = simulate_adaptive_attack(
        n=10_000,
        seed=42,
        adaptive=True,
        attacker_mode="stealth",
    )["F_audit_gated"]
    aggressive = simulate_adaptive_attack(
        n=10_000,
        seed=42,
        adaptive=True,
        attacker_mode="aggressive",
    )["F_audit_gated"]
    # A visibly stronger intervention can be easier to detect; do not equate
    # intervention intensity with adversarial strength.
    assert stealth["manipulation_case_acceptance"] > aggressive["manipulation_case_acceptance"]
    assert stealth["manipulation_flag_tpr"] < aggressive["manipulation_flag_tpr"]
