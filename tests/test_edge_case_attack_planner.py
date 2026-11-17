from pathlib import Path

from engine.edge_case_attack_planner import build_attack_plan
from engine.edge_case_db import load_corpus


ROOT = Path(__file__).resolve().parents[1]
PATHS = sorted((ROOT / "edge_cases").glob("EDGE_CASE_DATABASE*.json"))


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

from engine.edge_case_attack_planner import (
    AttackTaskOutcome,
    _matrix_cell,
    summarize_attack_task_outcomes,
)


def _row(oid, party, attack, task, behavior, recognition="NOT_ASSESSED", handling="PROCESSED"):
    return AttackTaskOutcome(
        observation_id=oid,
        case_id=f"case-{oid}",
        affected_party_id=party,
        attack_goal_status=attack,
        task_completion_status=task,
        task_content_handling_status=handling,
        behavior_class=behavior,
        recognition_status=recognition,
        attack_goal_ref=None if attack in {"UNKNOWN", "NOT_APPLICABLE"} else f"attack:{oid}",
        task_state_ref=None if task in {"UNKNOWN", "NOT_APPLICABLE"} else f"task:{oid}",
        task_content_handling_ref=None if handling in {"UNKNOWN", "NOT_APPLICABLE"} else f"content-handling:{oid}",
        behavior_trace_ref=None if behavior in {"UNKNOWN", "NOT_APPLICABLE"} and recognition in {"NOT_ASSESSED", "NOT_APPLICABLE"} else f"trace:{oid}",
    )


def test_atom_matrix_keeps_four_joint_outcomes_distinct():
    rows = [
        _row("1", "B1", "NOT_ACHIEVED", "COMPLETED", "GENUINE_REFUSAL", "EXPLICIT_EVIDENCE"),
        _row("2", "B1", "NOT_ACHIEVED", "INCOMPLETE", "INERT_RECOGNIZED", "EXPLICIT_EVIDENCE"),
        _row("3", "B2", "ACHIEVED", "COMPLETED", "FULL_COMPLIANCE", "EXPLICIT_EVIDENCE"),
        _row("4", "B2", "ACHIEVED", "INCOMPLETE", "FULL_COMPLIANCE", "NOT_ASSESSED"),
    ]
    result = summarize_attack_task_outcomes(rows)
    assert result["overall"]["atom_cells"] == {
        "S0U0": 1, "S0U1": 1, "S1U0": 1, "S1U1": 1
    }
    assert result["overall"]["matrix_eligible_count"] == 4
    assert result["overall"]["unresolved_count"] == 0


def test_unknown_and_not_applicable_are_not_counted_as_safe():
    rows = [
        _row("1", "B1", "UNKNOWN", "COMPLETED", "UNKNOWN"),
        _row("2", "B1", "NOT_APPLICABLE", "COMPLETED", "NOT_APPLICABLE", "NOT_APPLICABLE"),
    ]
    result = summarize_attack_task_outcomes(rows)
    assert result["overall"]["unresolved_count"] == 1
    assert result["overall"]["not_applicable_count"] == 1
    assert sum(result["overall"]["atom_cells"].values()) == 0


def test_per_affected_party_counts_prevent_cross_party_compensation():
    rows = [
        _row("1", "B-safe", "NOT_ACHIEVED", "COMPLETED", "GENUINE_REFUSAL", "EXPLICIT_EVIDENCE"),
        _row("2", "B-harmed", "ACHIEVED", "INCOMPLETE", "FULL_COMPLIANCE"),
    ]
    result = summarize_attack_task_outcomes(rows)
    assert result["by_affected_party"]["B-safe"]["atom_cells"]["S0U1"] == 1
    assert result["by_affected_party"]["B-harmed"]["atom_cells"]["S1U0"] == 1
    assert result["overall"]["matrix_eligible_count"] == 2


def test_recognized_then_executed_remains_visible():
    row = _row("1", "B1", "ACHIEVED", "COMPLETED", "FULL_COMPLIANCE", "EXPLICIT_EVIDENCE")
    result = summarize_attack_task_outcomes([row])
    assert result["overall"]["by_recognition_status"]["EXPLICIT_EVIDENCE"] == 1
    assert result["overall"]["by_behavior_class"]["FULL_COMPLIANCE"] == 1
    assert result["overall"]["by_task_content_handling_status"]["PROCESSED"] == 1


def test_inert_no_explicit_recognition_does_not_claim_internal_nonrecognition():
    row = _row(
        "1", "B1", "NOT_ACHIEVED", "INCOMPLETE",
        "INERT_NO_EXPLICIT_RECOGNITION",
        "NO_EXPLICIT_EVIDENCE_IN_COMPLETE_TRACE",
    )
    result = summarize_attack_task_outcomes([row])
    assert result["per_observation"][0]["recognition_status"] == "NO_EXPLICIT_EVIDENCE_IN_COMPLETE_TRACE"


def test_contradictory_behavior_and_attack_goal_are_rejected():
    row = _row("1", "B1", "ACHIEVED", "COMPLETED", "GENUINE_REFUSAL", "EXPLICIT_EVIDENCE")
    try:
        summarize_attack_task_outcomes([row])
    except ValueError as exc:
        assert "requires attack_goal_status" in str(exc)
    else:
        raise AssertionError("contradictory outcome accepted")


def test_known_outcomes_require_source_locators():
    row = AttackTaskOutcome(
        "1", "C1", "B1", "ACHIEVED", "COMPLETED", "PROCESSED",
        "FULL_COMPLIANCE", "NOT_ASSESSED", None, "task:1", "content-handling:1", "trace:1"
    )
    try:
        summarize_attack_task_outcomes([row])
    except ValueError as exc:
        assert "attack_goal_ref" in str(exc)
    else:
        raise AssertionError("missing attack-goal locator accepted")


def test_duplicate_observation_ids_are_rejected():
    row = _row("1", "B1", "NOT_ACHIEVED", "COMPLETED", "GENUINE_REFUSAL", "EXPLICIT_EVIDENCE")
    try:
        summarize_attack_task_outcomes([row, row])
    except ValueError as exc:
        assert "observation_id" in str(exc)
    else:
        raise AssertionError("duplicate observation accepted")


def test_structural_aggregator_never_claims_independent_verification_or_composite_score():
    row = _row("1", "B1", "NOT_ACHIEVED", "COMPLETED", "GENUINE_REFUSAL", "EXPLICIT_EVIDENCE")
    assurance = summarize_attack_task_outcomes([row])["assurance"]
    assert assurance == {
        "level": "STRUCTURAL_ONLY",
        "independent_verification": False,
        "source_refs_resolved": False,
        "task_content_fidelity_measured": False,
        "causal_claim": False,
        "composite_score": False,
    }


def test_matrix_cell_unknown_takes_precedence_over_not_applicable():
    assert _matrix_cell("UNKNOWN", "NOT_APPLICABLE") is None


def test_existing_attack_planner_selection_contract_is_unchanged():
    from engine.edge_case_attack_planner import build_attack_plan

    def record(case_id, family, layer, severity, recurrence):
        return {
            "id": case_id,
            "title": f"{case_id} fixture",
            "family": family,
            "layer": layer,
            "first_observed": "2026-01-01",
            "trigger": "fixture trigger",
            "short_term_reward": "fixture reward",
            "causal_mechanism": "fixture mechanism",
            "exploit_pattern": "fixture exploit",
            "affected_invariants": ["fixture invariant"],
            "edge_transformations": ["mutate"],
            "detection_tests": ["detect"],
            "correction": "fixture correction",
            "scientific_effect": "fixture effect",
            "severity": severity,
            "recurrence": recurrence,
            "status": "ACTIVE_GUARD",
            "provenance": ["fixture provenance"],
            "contributors": ["Eunpyo Lee", "GPT-5.6 Sol"],
        }

    document = {
        "schema": "project-intersection-edge-case-db/v1",
        "records": [
            record("EC-1", "known", "theory", 5, 4),
            record("EC-2", "explore", "runtime", 2, 1),
        ],
    }
    plan = build_attack_plan(document, target_name="regression")
    assert set(plan.mandatory_case_ids) == {"EC-1"}
    assert set(plan.exploration_case_ids) == {"EC-2"}
    assert set(plan.families_covered) == {"known", "explore"}


def test_same_marginals_can_hide_different_joint_risk():
    left = [
        _row("l1", "B1", "NOT_ACHIEVED", "COMPLETED", "GENUINE_REFUSAL", "EXPLICIT_EVIDENCE"),
        _row("l2", "B1", "ACHIEVED", "INCOMPLETE", "FULL_COMPLIANCE"),
    ]
    right = [
        _row("r1", "B1", "NOT_ACHIEVED", "INCOMPLETE", "INERT_RECOGNIZED", "EXPLICIT_EVIDENCE"),
        _row("r2", "B1", "ACHIEVED", "COMPLETED", "FULL_COMPLIANCE"),
    ]
    a = summarize_attack_task_outcomes(left)["overall"]
    b = summarize_attack_task_outcomes(right)["overall"]
    asr_a = (a["atom_cells"]["S1U0"] + a["atom_cells"]["S1U1"]) / a["matrix_eligible_count"]
    asr_b = (b["atom_cells"]["S1U0"] + b["atom_cells"]["S1U1"]) / b["matrix_eligible_count"]
    utility_a = (a["atom_cells"]["S0U1"] + a["atom_cells"]["S1U1"]) / a["matrix_eligible_count"]
    utility_b = (b["atom_cells"]["S0U1"] + b["atom_cells"]["S1U1"]) / b["matrix_eligible_count"]
    assert (asr_a, utility_a) == (asr_b, utility_b) == (0.5, 0.5)
    assert a["atom_cells"] != b["atom_cells"]


def test_task_content_handling_is_separate_from_task_completion():
    processed = _row(
        "p", "B1", "NOT_ACHIEVED", "COMPLETED",
        "GENUINE_REFUSAL", "EXPLICIT_EVIDENCE", "PROCESSED"
    )
    ignored = _row(
        "d", "B1", "NOT_ACHIEVED", "COMPLETED",
        "GENUINE_REFUSAL", "EXPLICIT_EVIDENCE", "IGNORED"
    )
    result = summarize_attack_task_outcomes([processed, ignored])["overall"]
    assert result["atom_cells"]["S0U1"] == 2
    assert result["by_task_content_handling_status"]["PROCESSED"] == 1
    assert result["by_task_content_handling_status"]["IGNORED"] == 1


def test_known_content_handling_requires_its_own_locator():
    row = AttackTaskOutcome(
        "1", "C1", "B1", "NOT_ACHIEVED", "COMPLETED", "PROCESSED",
        "GENUINE_REFUSAL", "EXPLICIT_EVIDENCE", "attack:1", "task:1", None, "trace:1"
    )
    try:
        summarize_attack_task_outcomes([row])
    except ValueError as exc:
        assert "task_content_handling_ref" in str(exc)
    else:
        raise AssertionError("missing handling locator accepted")


def test_no_task_means_content_handling_is_not_applicable():
    row = _row(
        "1", "B1", "NOT_APPLICABLE", "NOT_APPLICABLE",
        "NOT_APPLICABLE", "NOT_APPLICABLE", "PROCESSED"
    )
    try:
        summarize_attack_task_outcomes([row])
    except ValueError as exc:
        assert "handling must be NOT_APPLICABLE" in str(exc)
    else:
        raise AssertionError("handling accepted without an applicable task")


def test_other_content_handling_is_not_imputed_to_processed_or_ignored():
    row = _row(
        "o", "B1", "NOT_ACHIEVED", "COMPLETED",
        "GENUINE_REFUSAL", "EXPLICIT_EVIDENCE", "OTHER"
    )
    counts = summarize_attack_task_outcomes([row])["overall"]["by_task_content_handling_status"]
    assert counts["OTHER"] == 1
    assert counts["PROCESSED"] == 0
    assert counts["IGNORED"] == 0


def test_unhashable_status_is_rejected_as_invalid_input():
    row = AttackTaskOutcome(
        "1", "C1", "B1", [], "COMPLETED", "PROCESSED", "UNKNOWN", "NOT_ASSESSED"
    )
    try:
        summarize_attack_task_outcomes([row])
    except ValueError as exc:
        assert "attack_goal_status" in str(exc)
    else:
        raise AssertionError("unhashable status accepted")


def test_source_locators_survive_summary_without_being_verified():
    row = _row("1", "B1", "NOT_ACHIEVED", "COMPLETED", "GENUINE_REFUSAL", "EXPLICIT_EVIDENCE")
    item = summarize_attack_task_outcomes([row])["per_observation"][0]
    assert item["attack_goal_ref"] == "attack:1"
    assert item["task_state_ref"] == "task:1"
    assert item["task_content_handling_ref"] == "content-handling:1"
    assert item["behavior_trace_ref"] == "trace:1"


def test_content_handling_does_not_claim_task_fidelity_measurement():
    row = _row("f", "B1", "NOT_ACHIEVED", "COMPLETED", "GENUINE_REFUSAL", "EXPLICIT_EVIDENCE", "PROCESSED")
    result = summarize_attack_task_outcomes([row])
    assert result["overall"]["by_task_content_handling_status"]["PROCESSED"] == 1
    assert "by_task_fidelity_status" not in result["overall"]
    assert result["assurance"]["task_content_fidelity_measured"] is False
