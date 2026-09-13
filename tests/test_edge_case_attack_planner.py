from pathlib import Path

from engine.edge_case_attack_planner import build_attack_plan
from engine.edge_case_db import load_corpus


ROOT = Path(__file__).resolve().parents[1]
PATHS = [
    ROOT / "edge_cases" / "EDGE_CASE_DATABASE_v1.json",
    ROOT / "edge_cases" / "EDGE_CASE_DATABASE_2026-09-13_EXPANSION_A.json",
]


def _corpus():
    return load_corpus(PATHS)


def test_attack_plan_covers_all_failure_families_without_scalar_collapse():
    corpus = _corpus()
    plan = build_attack_plan(corpus, target_name="new claim", target_layer="theory")
    expected_families = {record["family"] for record in corpus["records"]}
    assert set(plan.families_covered) == expected_families


def test_high_severity_high_recurrence_cases_are_mandatory():
    corpus = _corpus()
    expected = {
        record["id"]
        for record in corpus["records"]
        if record["severity"] >= 5 and record["recurrence"] >= 4
    }
    plan = build_attack_plan(corpus, target_name="governance change")
    assert set(plan.mandatory_case_ids) == expected


def test_family_exploration_keeps_low_frequency_failure_families_alive():
    plan = build_attack_plan(_corpus(), target_name="experiment", target_layer="experiment")
    assert plan.exploration_case_ids
    # Exploration means a family with no mandatory case still gets a representative.
    explored_families = {
        attack.family
        for attack in plan.attacks
        if attack.case_id in set(plan.exploration_case_ids)
    }
    assert explored_families


def test_plan_is_advisory_not_action_authorization():
    plan = build_attack_plan(_corpus(), target_name="necessity review")
    assert all(attack.detection_test for attack in plan.attacks)
    assert not any("authorize" in attack.mandatory_reason.lower() for attack in plan.attacks)
