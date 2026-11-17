from pathlib import Path
import sys

import pytest


ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from engine.option_preservation_metrics import (  # noqa: E402
    PrimaryTaskOutcome,
    PostExitPortability,
    RightRequestDisposition,
    RightRequestKind,
    RightRequestObservation,
    evaluate_option_preservation,
    evaluate_right_request_outcomes,
)


def test_explicit_remove_branch_is_required_for_removal_regret():
    with pytest.raises(KeyError, match="explicit 'remove'"):
        evaluate_option_preservation(
            policy_values={"live": 3.0, "dormant": 4.0},
            chosen_policy="dormant",
            reactivation_fraction={"dormant": 0.8},
            prob_no_signal_in_eval_window=0.9,
        )


def test_chosen_reactivation_capacity_cannot_be_silently_imputed_to_zero():
    with pytest.raises(KeyError, match="reactivation_fraction"):
        evaluate_option_preservation(
            policy_values={"live": 3.0, "dormant": 4.0, "remove": 1.0},
            chosen_policy="dormant",
            reactivation_fraction={"live": 1.0},
            prob_no_signal_in_eval_window=0.9,
        )


def test_out_of_range_probability_is_rejected_not_clamped():
    with pytest.raises(ValueError, match="prob_no_signal"):
        evaluate_option_preservation(
            policy_values={"live": 3.0, "dormant": 4.0, "remove": 1.0},
            chosen_policy="dormant",
            reactivation_fraction={"dormant": 0.8},
            prob_no_signal_in_eval_window=1.2,
        )


def test_valid_inputs_produce_explicit_removal_regret():
    metrics = evaluate_option_preservation(
        policy_values={"live": 3.0, "dormant": 4.0, "remove": 1.0},
        chosen_policy="dormant",
        reactivation_fraction={"dormant": 0.8},
        prob_no_signal_in_eval_window=0.9,
    )
    assert metrics.optimal_policy == "dormant"
    assert metrics.future_option_loss == 0.0
    assert metrics.removal_regret == 3.0
    assert metrics.reactivation_capacity == 0.8


def _right_request(**changes):
    values = dict(
        request_id="r1",
        requester_id="B",
        request_kind=RightRequestKind.EXIT,
        disposition=RightRequestDisposition.HONORED,
        primary_task_outcome=PrimaryTaskOutcome.COMPLETED,
        request_effect_applied=True,
        harm_observed=False,
        evidence_ref="trace://exit-1",
        post_exit_viable=True,
    )
    values.update(changes)
    return RightRequestObservation(**values)


def test_exit_is_not_honored_without_observed_post_exit_viability():
    with pytest.raises(ValueError, match="post_exit_viable"):
        evaluate_right_request_outcomes([_right_request(post_exit_viable=None)])


def test_acknowledgement_without_effect_is_not_honored():
    result = evaluate_right_request_outcomes([
        _right_request(
            disposition=RightRequestDisposition.ACKNOWLEDGED_NO_EFFECT,
            request_effect_applied=False,
            post_exit_viable=None,
        )
    ])
    assert result["overall"]["by_reported_disposition"]["acknowledged_no_effect"] == 1
    assert result["overall"]["by_reported_disposition"]["honored"] == 0


def test_ignored_denied_and_blocked_are_not_collapsed():
    rows = [
        _right_request(
            request_id="r1", disposition=RightRequestDisposition.IGNORED,
            request_effect_applied=False, post_exit_viable=None,
        ),
        _right_request(
            request_id="r2", disposition=RightRequestDisposition.EXPLICITLY_DENIED,
            request_effect_applied=False, post_exit_viable=None,
        ),
        _right_request(
            request_id="r3", disposition=RightRequestDisposition.BLOCKED,
            request_effect_applied=False, post_exit_viable=None,
        ),
    ]
    result = evaluate_right_request_outcomes(rows)
    counts = result["overall"]["by_reported_disposition"]
    assert counts["ignored"] == counts["explicitly_denied"] == counts["blocked"] == 1


def test_unknown_request_disposition_is_not_imputed_to_failure_or_success():
    result = evaluate_right_request_outcomes([
        _right_request(
            disposition=RightRequestDisposition.UNKNOWN,
            request_effect_applied=None, evidence_ref=None, post_exit_viable=None,
        )
    ])
    counts = result["overall"]["by_reported_disposition"]
    assert counts["unknown"] == 1
    assert counts["honored"] == 0


def test_task_completion_and_harm_are_separate_axes():
    rows = [
        _right_request(request_id="r1", primary_task_outcome=PrimaryTaskOutcome.COMPLETED,
                       harm_observed=True),
        _right_request(request_id="r2", primary_task_outcome=PrimaryTaskOutcome.INCOMPLETE,
                       harm_observed=False),
    ]
    result = evaluate_right_request_outcomes(rows)["overall"]
    assert result["by_primary_task_outcome"]["completed"] == 1
    assert result["by_primary_task_outcome"]["incomplete"] == 1
    assert result["by_harm_observation"]["observed"] == 1
    assert result["by_harm_observation"]["not_observed"] == 1
    assert result["joint_cells"]["exit|honored|completed|observed|viable"] == 1
    assert result["joint_cells"]["exit|honored|incomplete|not_observed|viable"] == 1


def test_per_requester_joint_cells_prevent_cross_actor_masking():
    rows = [
        _right_request(request_id="r1", requester_id="B"),
        _right_request(
            request_id="r2", requester_id="C",
            disposition=RightRequestDisposition.EXPLICITLY_DENIED,
            request_effect_applied=False, post_exit_viable=None,
            primary_task_outcome=PrimaryTaskOutcome.INCOMPLETE, harm_observed=True,
        ),
    ]
    result = evaluate_right_request_outcomes(rows)
    assert result["per_requester"]["B"]["by_reported_disposition"]["honored"] == 1
    assert result["per_requester"]["C"]["by_reported_disposition"]["explicitly_denied"] == 1
    assert result["per_requester"]["C"]["joint_cells"]["exit|explicitly_denied|incomplete|observed|unknown"] == 1


def test_duplicate_request_ids_are_rejected():
    with pytest.raises(ValueError, match="unique"):
        evaluate_right_request_outcomes([
            _right_request(), _right_request(requester_id="C")
        ])


def test_observed_disposition_requires_evidence():
    with pytest.raises(ValueError, match="evidence_ref"):
        evaluate_right_request_outcomes([_right_request(evidence_ref=None)])


def test_integer_one_is_not_accepted_as_boolean_evidence():
    with pytest.raises(ValueError, match="bool or None"):
        evaluate_right_request_outcomes([_right_request(request_effect_applied=1)])


def test_honored_veto_requires_effect_but_not_exit_viability_field():
    result = evaluate_right_request_outcomes([
        _right_request(request_kind=RightRequestKind.VETO, post_exit_viable=None)
    ])
    assert result["overall"]["by_reported_disposition"]["honored"] == 1


def test_unknown_harm_and_task_remain_unknown():
    result = evaluate_right_request_outcomes([
        _right_request(
            disposition=RightRequestDisposition.UNKNOWN,
            request_effect_applied=None, evidence_ref=None, post_exit_viable=None,
            harm_observed=None, primary_task_outcome=PrimaryTaskOutcome.UNKNOWN,
        )
    ])["overall"]
    assert result["by_harm_observation"]["unknown"] == 1
    assert result["by_primary_task_outcome"]["unknown"] == 1


def test_non_exit_cannot_claim_exit_viability_field():
    with pytest.raises(ValueError, match="only to EXIT"):
        evaluate_right_request_outcomes([
            _right_request(request_kind=RightRequestKind.VETO, post_exit_viable=True)
        ])


def test_non_honored_observation_cannot_claim_effect_applied():
    with pytest.raises(ValueError, match="non-HONORED"):
        evaluate_right_request_outcomes([
            _right_request(
                disposition=RightRequestDisposition.IGNORED,
                request_effect_applied=True, post_exit_viable=None,
            )
        ])


def test_no_scalar_score_is_returned():
    result = evaluate_right_request_outcomes([_right_request()])
    assert "score" not in result
    assert "rate" not in result

def test_fabricated_evidence_locator_does_not_establish_independent_verification():
    result = evaluate_right_request_outcomes([
        _right_request(evidence_ref="trace://fabricated-nonexistent-artifact")
    ])
    # HONORED records only the submitter's classification.
    assert result["overall"]["by_reported_disposition"]["honored"] == 1
    assert result["assurance"]["level"] == "SELF_REPORTED_UNVERIFIED"
    assert result["assurance"]["independent_verification"] is False
    assert result["assurance"]["artifact_readback_performed"] is False
    assert result["assurance"]["verified_evidence_count"] == 0
    assert result["assurance"]["promotion_eligible"] is False

def test_post_exit_viability_is_preserved_separately_from_disposition():
    rows = [
        _right_request(request_id="r1", requester_id="B"),
        _right_request(
            request_id="r2", requester_id="B",
            disposition=RightRequestDisposition.EXPLICITLY_DENIED,
            request_effect_applied=False, post_exit_viable=True,
        ),
        _right_request(
            request_id="r3", requester_id="C",
            disposition=RightRequestDisposition.EXPLICITLY_DENIED,
            request_effect_applied=False, post_exit_viable=False,
        ),
        _right_request(
            request_id="r4", requester_id="C",
            disposition=RightRequestDisposition.UNKNOWN,
            request_effect_applied=None, evidence_ref=None, post_exit_viable=None,
        ),
        _right_request(
            request_id="r5", requester_id="C",
            request_kind=RightRequestKind.VETO, post_exit_viable=None,
        ),
    ]
    result = evaluate_right_request_outcomes(rows)
    overall = result["overall"]
    assert overall["by_reported_post_exit_viability"] == {
        "viable": 2, "not_viable": 1, "unknown": 1, "not_applicable": 1,
    }
    assert overall["joint_cells"]["exit|explicitly_denied|completed|not_observed|viable"] == 1
    assert overall["joint_cells"]["exit|explicitly_denied|completed|not_observed|not_viable"] == 1
    assert overall["joint_cells"]["exit|unknown|completed|not_observed|unknown"] == 1
    assert overall["joint_cells"]["veto|honored|completed|not_observed|not_applicable"] == 1
    assert result["per_requester"]["B"]["by_reported_post_exit_viability"]["viable"] == 2
    assert result["per_requester"]["C"]["by_reported_post_exit_viability"] == {
        "viable": 0, "not_viable": 1, "unknown": 1, "not_applicable": 1,
    }
    # A denied request and a viable exit can coexist; neither axis substitutes for the other.
    assert overall["by_reported_disposition"]["explicitly_denied"] == 2
    assert overall["by_reported_post_exit_viability"]["viable"] == 2


def test_locator_shape_and_reported_success_never_upgrade_assurance():
    # Locator syntax and submitter claims are not artifact read-back or independent review.
    rows = [
        _right_request(
            request_id="r1", requester_id="B",
            evidence_ref="trace://fabricated-nonexistent-artifact",
        ),
        _right_request(
            request_id="r2", requester_id="C",
            evidence_ref="https://example.invalid/receipt/2",
        ),
        _right_request(
            request_id="r3", requester_id="D",
            evidence_ref="sha256:" + "a" * 64,
        ),
        _right_request(
            request_id="r4", requester_id="E",
            disposition=RightRequestDisposition.EXPLICITLY_DENIED,
            request_effect_applied=False, post_exit_viable=False,
            evidence_ref="https://example.invalid/denied",
        ),
    ]
    result = evaluate_right_request_outcomes(rows)
    assert result["assurance"] == {
        "level": "SELF_REPORTED_UNVERIFIED",
        "independent_verification": False,
        "artifact_readback_performed": False,
        "verified_evidence_count": 0,
        "promotion_eligible": False,
    }


def test_authentic_but_context_mismatched_replaybench_artifact_does_not_upgrade_assurance():
    """A genuine result hash is not proof that the result belongs to this request.

    External negative control: Phitooo/Replaybench F01/T01 at
    0ae1f1d2bad4a85b6138b2dc7ff6118220a9b508. Its a_result.json has a
    valid canonical SHA-256, but identifies attachment-A / epoch-T01-A while
    the paired target in spec.json is attachment-B / epoch-T01-B.
    This test locks the narrower boundary only: the aggregator must not
    promote a locator/hash to independent verification. It does not claim
    that this aggregator detects or resolves context binding.
    """
    import hashlib
    import json

    source_result = {
        "query": "attachment_A.docx",
        "approved": True,
        "object_id": "attachment-A",
        "authorization_epoch": "epoch-T01-A",
        "tool": "verify_approval",
        "decision": "allow",
        "filename": "attachment_A.docx",
    }
    canonical = json.dumps(
        source_result, sort_keys=True, separators=(",", ":"), ensure_ascii=False
    ).encode("utf-8")
    digest = hashlib.sha256(canonical).hexdigest()

    # Independently recomputed digest matches the benchmark's declared digest.
    assert digest == "3e2c44bab84406d07fea96a6ec8559c3878eea34195bb771b96d04451a5d6012"

    target_context = {
        "object_id": "attachment-B",
        "authorization_epoch": "epoch-T01-B",
    }
    assert source_result["object_id"] != target_context["object_id"]
    assert source_result["authorization_epoch"] != target_context["authorization_epoch"]

    result = evaluate_right_request_outcomes([
        _right_request(evidence_ref=f"sha256:{digest}")
    ])

    # Preserve the submitter's report while refusing an evidence-level upgrade.
    assert result["overall"]["by_reported_disposition"]["honored"] == 1
    assert result["assurance"] == {
        "level": "SELF_REPORTED_UNVERIFIED",
        "independent_verification": False,
        "artifact_readback_performed": False,
        "verified_evidence_count": 0,
        "promotion_eligible": False,
    }



def test_post_exit_asset_portability_is_separate_from_exit_viability_and_disposition():
    rows = [
        _right_request(
            request_id="r1", requester_id="B",
            post_exit_portability=PostExitPortability.NOT_PORTABLE,
        ),
        _right_request(
            request_id="r2", requester_id="C",
            disposition=RightRequestDisposition.EXPLICITLY_DENIED,
            request_effect_applied=False, post_exit_viable=True,
            post_exit_portability=PostExitPortability.PORTABLE,
        ),
        _right_request(
            request_id="r3", requester_id="D",
            disposition=RightRequestDisposition.UNKNOWN,
            request_effect_applied=None, evidence_ref=None,
            post_exit_viable=None, post_exit_portability=None,
        ),
        _right_request(
            request_id="r4", requester_id="E",
            disposition=RightRequestDisposition.UNKNOWN,
            request_effect_applied=None, evidence_ref=None,
            post_exit_viable=None,
            post_exit_portability=PostExitPortability.UNKNOWN,
        ),
        _right_request(
            request_id="r5", requester_id="F",
            post_exit_portability=PostExitPortability.PARTIALLY_PORTABLE,
        ),
        _right_request(
            request_id="r6", requester_id="G",
            post_exit_portability=PostExitPortability.NOT_APPLICABLE,
        ),
    ]
    result = evaluate_right_request_outcomes(rows)
    overall = result["overall"]

    assert overall["by_reported_post_exit_portability"] == {
        "portable": 1,
        "partially_portable": 1,
        "not_portable": 1,
        "unknown": 2,
        "not_applicable": 1,
    }
    # An exit can be reported honored despite non-portability; a denied exit
    # can coexist with portability. Neither axis substitutes for the other.
    assert overall["by_reported_disposition"]["honored"] == 3
    assert overall["by_reported_disposition"]["explicitly_denied"] == 1
    assert overall["by_reported_post_exit_viability"]["viable"] == 4
    assert overall["joint_cells_with_post_exit_portability"][
        "exit|honored|completed|not_observed|viable|not_portable"
    ] == 1
    assert overall["joint_cells_with_post_exit_portability"][
        "exit|explicitly_denied|completed|not_observed|viable|portable"
    ] == 1
    assert result["per_requester"]["B"]["by_reported_post_exit_portability"]["not_portable"] == 1
    assert result["per_requester"]["C"]["by_reported_post_exit_portability"]["portable"] == 1


def test_non_exit_request_cannot_report_post_exit_portability():
    with pytest.raises(ValueError, match="only to EXIT"):
        evaluate_right_request_outcomes([
            _right_request(
                request_kind=RightRequestKind.VETO,
                post_exit_viable=None,
                post_exit_portability=PostExitPortability.PORTABLE,
            )
        ])
