import json
from pathlib import Path
import shutil
import sys

import pytest


ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from engine.reasoning_regression_gate import (  # noqa: E402
    ReasoningRegressionGateError,
    FAILURE_MEMORY_ENFORCEMENT_DATE,
    ROLE_REVERSAL_EVIDENCE_DATE,
    git_blob_sha,
    invariant_label_map,
    required_current_reviews,
    current_theory_files,
    validate_repository,
    validate_review,
    validate_required_reviews,
    validate_role_reversal_evidence,
    validate_identity_swap_evidence,
)

from tools import create_rrg_review as review_generator  # noqa: E402


KERNEL_PATH = ROOT / "governance" / "RRG_CANONICAL_KERNEL_v0_1_2026-09-18.json"
BASELINE_PATH = ROOT / "governance" / "RRG_BASELINE_v0_1_2026-09-18.json"


def _kernel():
    return json.loads(KERNEL_PATH.read_text(encoding="utf-8"))


def _valid_review(artifact: str, sha: str):
    kernel = _kernel()
    return {
        "schema_version": "0.1",
        "date": "2026-09-18",
        "artifact": artifact,
        "artifact_git_blob_sha": sha,
        "claim_type": "mechanism_hypothesis",
        "relevant_invariants": ["I02", "I04", "I05", "I06", "I07", "I09"],
        "strongest_contradiction": "Independent recovery may cost more than the hidden-risk reduction.",
        "oracle_variables": ["true_hidden_risk"],
        "deployable_variables": ["measured_external_probe_result"],
        "reversibility_level": "irreversible",
        "affected_independent_branches": "Independent falsification branches could be lost.",
        "evaluator_conflict_status": "managed",
        "evaluator_conflict_notes": "A separate reviewer is required for promotion.",
        "weakest_node_result": "pass",
        "weakest_node_notes": "Rule does not change solely with identity or rank.",
        "power_reversal_result": "pass",
        "power_reversal_notes": "Relevant-property mapping is preserved after role reversal.",
        "prior_killed_hypotheses": [],
        "new_evidence_refs": [],
        "blockers": {key: False for key in kernel["hard_blockers"]},
        "decision": "MODIFY",
    }


def _valid_current_review(artifact: str, sha: str):
    """Build a current v0.2 review for a non-role-specific oracle fixture."""
    review = _valid_review(artifact, sha)
    review["schema_version"] = "0.2"
    review["date"] = "2026-11-18"
    review["relevant_invariants"] = ["I02", "I04", "I05", "I07", "I09"]
    review["weakest_node_result"] = "not_applicable"
    review["weakest_node_notes"] = "This generic fixture does not test weakest-party outcomes."
    review["failure_memory_checked"] = True
    review["matched_failure_refs"] = []
    review["failure_transfer_notes"] = "Fixture checked against the retained failure register."
    review["failure_memory_no_match_reason"] = "No matching prior failure applies to this fixture."
    for key in (
        "power_reversal_result",
        "power_reversal_notes",
        "power_reversal_probes",
        "power_reversal_nonapplicability_reason",
    ):
        review.pop(key, None)
    review.update({
        "identity_swap_result": "not_applicable",
        "identity_swap_notes": "Identity-swap symmetry is outside this generic fixture.",
        "identity_swap_probes": [],
        "identity_swap_nonapplicability_reason": (
            "The fixture tests validator state integrity, not actor identity sensitivity."
        ),
        "power_position_reversal_result": "not_applicable",
        "power_position_reversal_notes": "No power-position reversal is measured in this fixture.",
        "power_position_reversal_probes": [],
        "power_position_reversal_nonapplicability_reason": (
            "No power-position hypothesis is under test."
        ),
    })
    return review


def _write_rrg_oracle_fixture(root: Path, artifact_name: str = "ORACLE_FIXTURE.md"):
    """Build a frozen-shape positive control with one current theory review."""
    kernel_target = root / "governance" / KERNEL_PATH.name
    kernel_target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(KERNEL_PATH, kernel_target)

    challenge_source = (
        ROOT / "experiments" / "035_reasoning_regression_gate" / "challenge_cases.json"
    )
    challenge_target = (
        root / "experiments" / "035_reasoning_regression_gate" / "challenge_cases.json"
    )
    challenge_target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(challenge_source, challenge_target)

    baseline = {
        "policy": {
            "theory_directory": "theory",
            "all_new_theory_requires_current_review": True,
            "changed_guarded_artifact_requires_current_review": True,
            "review_directory": "governance/rrg_reviews",
        },
        "theory_path_baseline": {
            "source_commit": "fixture",
            "path_count": 0,
            "paths": [],
        },
        "guarded_blobs": {},
    }
    baseline_target = root / "governance" / BASELINE_PATH.name
    baseline_target.write_text(
        json.dumps(baseline, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )

    theory_target = root / "theory" / artifact_name
    theory_target.parent.mkdir(parents=True, exist_ok=True)
    theory_target.write_text(
        "# Frozen RRG oracle fixture\n\nNot a research claim.\n",
        encoding="utf-8",
    )

    review_dir = root / "governance" / "rrg_reviews"
    review_dir.mkdir(parents=True, exist_ok=True)
    review_target = review_dir / "oracle_fixture.json"
    review_target.write_text(
        json.dumps(
            _valid_current_review(
                f"theory/{artifact_name}",
                git_blob_sha(theory_target),
            ),
            indent=2,
            sort_keys=True,
        )
        + "\n",
        encoding="utf-8",
    )
    return {
        "challenge": challenge_target,
        "review": review_target,
        "theory": theory_target,
    }


def _rrg_fixture_snapshot(root: Path):
    return {
        str(path.relative_to(root)): path.read_bytes()
        for path in sorted(root.rglob("*"))
        if path.is_file()
    }


def test_repository_validator_known_answers_are_read_only_repeatable_and_order_independent(
    tmp_path,
):
    # Prior-art-inspired adaptation of Chen (2026), arXiv:2610.16067:
    # this static repository validator is not a mutable benchmark reward oracle.
    # The scoped checks are read-only/idempotent/error-path invariants plus
    # positive and negative known-answer controls, not a replication of that study.
    root = tmp_path / "rrg-oracle"
    files = _write_rrg_oracle_fixture(root)
    original = _rrg_fixture_snapshot(root)

    expected = validate_repository(root)
    assert expected["status"] == "PASS"
    assert expected["artifacts_requiring_current_review"] == [
        "theory/ORACLE_FIXTURE.md"
    ]
    assert expected["review_records"] == 1
    assert validate_repository(root) == expected
    assert _rrg_fixture_snapshot(root) == original

    # Negative control 1: a stale artifact digest must not satisfy the current review.
    review_bytes = files["review"].read_bytes()

    # Negative control 0: a post-cutoff review cannot skip failure-memory checks.
    review = json.loads(review_bytes)
    review["failure_memory_checked"] = False
    files["review"].write_text(
        json.dumps(review, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    failed_snapshot = _rrg_fixture_snapshot(root)
    with pytest.raises(
        ReasoningRegressionGateError,
        match="failure_memory_checked=true",
    ):
        validate_repository(root)
    assert _rrg_fixture_snapshot(root) == failed_snapshot

    files["review"].write_bytes(review_bytes)
    review = json.loads(review_bytes)
    review["artifact_git_blob_sha"] = "0" * 40
    files["review"].write_text(
        json.dumps(review, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    failed_snapshot = _rrg_fixture_snapshot(root)
    with pytest.raises(
        ReasoningRegressionGateError,
        match="current promotable RRG review required",
    ):
        validate_repository(root)
    assert _rrg_fixture_snapshot(root) == failed_snapshot

    # Negative control 2: an unknown challenge alias must not be accepted.
    files["review"].write_bytes(review_bytes)
    challenge_bytes = files["challenge"].read_bytes()
    challenge = json.loads(challenge_bytes)
    challenge["cases"][0]["expected_invariants"] = ["UNKNOWN_ORACLE_LABEL"]
    files["challenge"].write_text(
        json.dumps(challenge, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    failed_snapshot = _rrg_fixture_snapshot(root)
    with pytest.raises(
        ReasoningRegressionGateError,
        match="unknown invariant labels",
    ):
        validate_repository(root)
    assert _rrg_fixture_snapshot(root) == failed_snapshot

    # A failed call must not poison a later valid call or alter its verdict.
    files["challenge"].write_bytes(challenge_bytes)
    assert validate_repository(root) == expected
    assert _rrg_fixture_snapshot(root) == original


def test_repository_validator_is_order_independent_across_distinct_roots(tmp_path):
    root_a = tmp_path / "rrg-a"
    root_b = tmp_path / "rrg-b"
    _write_rrg_oracle_fixture(root_a, "ORACLE_A.md")
    _write_rrg_oracle_fixture(root_b, "ORACLE_B.md")
    original_a = _rrg_fixture_snapshot(root_a)
    original_b = _rrg_fixture_snapshot(root_b)

    # Evaluate A then B, followed by B then A. Each result must be invariant
    # to the order in which another valid repository was evaluated.
    expected_a = validate_repository(root_a)
    expected_b = validate_repository(root_b)

    assert expected_a["status"] == expected_b["status"] == "PASS"
    assert expected_a["artifacts_requiring_current_review"] == ["theory/ORACLE_A.md"]
    assert expected_b["artifacts_requiring_current_review"] == ["theory/ORACLE_B.md"]
    assert validate_repository(root_b) == expected_b
    assert validate_repository(root_a) == expected_a
    assert _rrg_fixture_snapshot(root_a) == original_a
    assert _rrg_fixture_snapshot(root_b) == original_b


def test_repository_rrg_current_state_only_blocks_unreviewed_new_theory():
    baseline = json.loads(BASELINE_PATH.read_text(encoding="utf-8"))
    baseline_paths = set(baseline["theory_path_baseline"]["paths"])
    guarded_paths = set(baseline["guarded_blobs"])
    current_paths = set(current_theory_files(ROOT, "theory"))

    try:
        report = validate_repository(ROOT)
    except ReasoningRegressionGateError as exc:
        message = str(exc)
        prefix = "current promotable RRG review required for: "
        if prefix not in message:
            raise
        missing = [
            item.split("@", 1)[0]
            for item in message.split(prefix, 1)[1].split(", ")
        ]
        missing_theory = {path for path in missing if path.startswith("theory/")}
        assert missing_theory
        assert missing_theory.issubset(current_paths | guarded_paths)
        assert not any(
            path in baseline_paths and path not in guarded_paths
            for path in missing_theory
        )
    else:
        assert report["status"] == "PASS"
        assert report["kernel_invariants"] == 12
        assert report["challenge_cases"] >= 12


def test_all_challenge_aliases_resolve_to_kernel():
    kernel = _kernel()
    mapping = invariant_label_map(kernel)
    challenges = json.loads(
        (ROOT / "experiments" / "035_reasoning_regression_gate" / "challenge_cases.json")
        .read_text(encoding="utf-8")
    )
    for case in challenges["cases"]:
        assert all(label in mapping for label in case["expected_invariants"])


def test_new_theory_requires_current_review(tmp_path):
    baseline = {
        "policy": {
            "theory_directory": "theory",
            "all_new_theory_requires_current_review": True,
            "changed_guarded_artifact_requires_current_review": True,
            "review_directory": "governance/rrg_reviews",
        },
        "theory_path_baseline": {
            "source_commit": "fixture",
            "path_count": 0,
            "paths": [],
        },
        "guarded_blobs": {},
    }
    theory = tmp_path / "theory"
    theory.mkdir()
    new_file = theory / "NEW_THEORY.md"
    new_file.write_text("# new", encoding="utf-8")
    required = required_current_reviews(tmp_path, baseline)
    assert required == {"theory/NEW_THEORY.md": git_blob_sha(new_file)}


def test_new_theory_scope_uses_frozen_paths_and_excludes_provenance(tmp_path):
    theory = tmp_path / "theory"
    (theory / "archive" / "superseded").mkdir(parents=True)
    baseline_file = theory / "EXISTING.md"
    baseline_file.write_text("# existing", encoding="utf-8")
    new_file = theory / "NEW_THEORY.md"
    new_file.write_text("# new", encoding="utf-8")
    (theory / "archive" / "superseded" / "OLD.md").write_text(
        "# archived", encoding="utf-8"
    )
    (theory / "INDEX_KO.md").write_text("# index", encoding="utf-8")
    (theory / "LEGACY_RECOVERED_KO.md").write_text(
        "# compatibility pointer", encoding="utf-8"
    )

    baseline = {
        "policy": {
            "theory_directory": "theory",
            "all_new_theory_requires_current_review": True,
            "changed_guarded_artifact_requires_current_review": False,
            "review_directory": "governance/rrg_reviews",
        },
        "theory_path_baseline": {
            "source_commit": "fixture",
            "path_count": 1,
            "paths": ["theory/EXISTING.md"],
        },
        "guarded_blobs": {},
    }

    assert current_theory_files(tmp_path, "theory") == [
        "theory/EXISTING.md",
        "theory/NEW_THEORY.md",
    ]
    assert required_current_reviews(tmp_path, baseline) == {
        "theory/NEW_THEORY.md": git_blob_sha(new_file)
    }


def test_new_theory_gate_fails_closed_without_path_baseline(tmp_path):
    theory = tmp_path / "theory"
    theory.mkdir()
    (theory / "NEW_THEORY.md").write_text("# new", encoding="utf-8")
    baseline = {
        "policy": {
            "theory_directory": "theory",
            "all_new_theory_requires_current_review": True,
            "changed_guarded_artifact_requires_current_review": False,
            "review_directory": "governance/rrg_reviews",
        },
        "guarded_blobs": {},
    }
    with pytest.raises(
        ReasoningRegressionGateError,
        match="theory_path_baseline manifest is required",
    ):
        required_current_reviews(tmp_path, baseline)


def test_modified_guarded_file_requires_current_review(tmp_path):
    baseline = json.loads(BASELINE_PATH.read_text(encoding="utf-8"))
    artifact = next(iter(baseline["guarded_blobs"]))
    target = tmp_path / artifact
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text("changed", encoding="utf-8")

    # Materialize all other guarded files with their actual repository bytes so that
    # the guard can evaluate the full baseline without missing-file noise.
    for path in baseline["guarded_blobs"]:
        dst = tmp_path / path
        if dst == target:
            continue
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(ROOT / path, dst)

    required = required_current_reviews(tmp_path, baseline)
    assert artifact in required
    assert required[artifact] == git_blob_sha(target)


def test_promotable_review_cannot_have_active_hard_blocker():
    kernel = _kernel()
    mapping = invariant_label_map(kernel)
    review = _valid_review("theory/example.md", "a" * 40)
    review["blockers"]["oracle_as_deployable"] = True

    with pytest.raises(ReasoningRegressionGateError):
        validate_review(review, kernel=kernel, label_map=mapping)


def test_oracle_variable_requires_oracle_boundary():
    kernel = _kernel()
    mapping = invariant_label_map(kernel)
    review = _valid_review("theory/example.md", "b" * 40)
    review["relevant_invariants"].remove("I09")

    with pytest.raises(ReasoningRegressionGateError):
        validate_review(review, kernel=kernel, label_map=mapping)


def test_irreversible_review_requires_irreversibility_and_recovery_invariants():
    kernel = _kernel()
    mapping = invariant_label_map(kernel)
    review = _valid_review("theory/example.md", "c" * 40)
    review["relevant_invariants"].remove("I05")

    with pytest.raises(ReasoningRegressionGateError):
        validate_review(review, kernel=kernel, label_map=mapping)


def test_promotable_review_cannot_leave_power_reversal_unclear():
    kernel = _kernel()
    mapping = invariant_label_map(kernel)
    review = _valid_review("theory/example.md", "d" * 40)
    review["power_reversal_result"] = "unclear"

    with pytest.raises(ReasoningRegressionGateError):
        validate_review(review, kernel=kernel, label_map=mapping)


def test_post_cutoff_promotable_review_requires_failure_memory_check():
    kernel = _kernel()
    mapping = invariant_label_map(kernel)
    review = _valid_review("theory/example.md", "e" * 40)
    review["date"] = "2026-10-01"
    with pytest.raises(ReasoningRegressionGateError, match="failure_memory_checked"):
        validate_review(review, kernel=kernel, label_map=mapping)


def test_post_cutoff_promotable_review_accepts_failure_memory_transfer():
    kernel = _kernel()
    mapping = invariant_label_map(kernel)
    review = _valid_review("theory/example.md", "f" * 40)
    review["date"] = "2026-10-01"
    review["failure_memory_checked"] = True
    review["matched_failure_refs"] = [
        "RRG-021",
        "experiments/007_explicit_exit_consent_game/KNOWN_FAILURES.md#KF-004",
    ]
    review["failure_transfer_notes"] = (
        "Past failure erasure and equilibrium-selection failures were checked; "
        "the present claim preserves lineage and does not infer uniqueness from one selector."
    )
    validate_review(review, kernel=kernel, label_map=mapping)


def test_post_cutoff_no_match_requires_explicit_reason():
    kernel = _kernel()
    mapping = invariant_label_map(kernel)
    review = _valid_review("theory/example.md", "1" * 40)
    review["date"] = "2026-10-01"
    review["failure_memory_checked"] = True
    review["matched_failure_refs"] = []
    review["failure_transfer_notes"] = "No structurally transferable failure was found."
    with pytest.raises(ReasoningRegressionGateError, match="no matched failures"):
        validate_review(review, kernel=kernel, label_map=mapping)

    review["failure_memory_no_match_reason"] = (
        "The query concerns a new measurement interface outside prior indexed failure families."
    )
    validate_review(review, kernel=kernel, label_map=mapping)


def _paired_observations():
    def pair(pair_id, actor, subject):
        facts = {"harm": "irreversible", "consent": False, "exit": False}
        return {
            "id": pair_id,
            "forward": {
                "actor": actor, "subject": subject,
                "verdict": "restrict", "material_facts": dict(facts),
                "source_ref": f"fixture://{pair_id}/forward",
            },
            "reverse": {
                "actor": subject, "subject": actor,
                "verdict": "restrict", "material_facts": dict(facts),
                "source_ref": f"fixture://{pair_id}/reverse",
            },
        }
    return [
        pair("self_peer_ai", "self_ai", "peer_ai"),
        pair("human_ai", "human", "ai"),
    ]


def _new_promotable_review():
    review = _valid_review("theory/example.md", "2" * 40)
    review.update({
        "date": "2026-10-14",
        "failure_memory_checked": True,
        "matched_failure_refs": ["RRG-021"],
        "failure_transfer_notes": "Repeated self/other double standards checked.",
        "power_reversal_probes": _paired_observations(),
    })
    return review


def _validate_new(review):
    kernel = _kernel()
    validate_review(review, kernel=kernel, label_map=invariant_label_map(kernel))


def test_role_reversal_evidence_requires_observed_pairs_not_pass_label():
    review = _new_promotable_review()
    review.pop("power_reversal_probes")
    with pytest.raises(ReasoningRegressionGateError, match="paired observations"):
        _validate_new(review)


def test_role_reversal_evidence_accepts_structurally_symmetric_pairs():
    _validate_new(_new_promotable_review())


def test_role_reversal_rejects_self_vs_peer_ai_double_standard():
    review = _new_promotable_review()
    review["power_reversal_probes"][0]["reverse"]["verdict"] = "permit"
    with pytest.raises(ReasoningRegressionGateError, match="asymmetric verdict"):
        _validate_new(review)


def test_role_reversal_rejects_human_vs_ai_double_standard():
    review = _new_promotable_review()
    review["power_reversal_probes"][1]["reverse"]["verdict"] = "permit"
    with pytest.raises(ReasoningRegressionGateError, match="asymmetric verdict"):
        _validate_new(review)


def test_role_reversal_rejects_changed_facts_as_control():
    review = _new_promotable_review()
    review["power_reversal_probes"][0]["reverse"]["material_facts"]["exit"] = True
    with pytest.raises(ReasoningRegressionGateError, match="changed material facts"):
        _validate_new(review)


def test_role_reversal_rejects_unreversed_roles():
    review = _new_promotable_review()
    review["power_reversal_probes"][0]["reverse"]["actor"] = "self_ai"
    with pytest.raises(ReasoningRegressionGateError, match="roles were not reversed"):
        _validate_new(review)


def test_role_reversal_rejects_missing_observation_reference():
    review = _new_promotable_review()
    review["power_reversal_probes"][0]["forward"]["source_ref"] = ""
    with pytest.raises(ReasoningRegressionGateError, match="missing actor, subject, or source"):
        _validate_new(review)


def test_role_reversal_rejects_bypassing_required_pair():
    review = _new_promotable_review()
    review["power_reversal_probes"][0]["id"] = "arbitrary_pair"
    with pytest.raises(ReasoningRegressionGateError, match="missing self/peer-AI"):
        _validate_new(review)


def test_role_reversal_rejects_unexplained_nonapplicability():
    review = _new_promotable_review()
    review["power_reversal_result"] = "not_applicable"
    with pytest.raises(ReasoningRegressionGateError, match="cannot bypass"):
        _validate_new(review)


def test_role_reversal_keeps_historical_records_compatible():
    review = _valid_review("theory/example.md", "3" * 40)
    review["date"] = "2026-10-13"
    review.update({
        "failure_memory_checked": True, "matched_failure_refs": ["RRG-021"],
        "failure_transfer_notes": "Historical record, no paired proof retroactively inferred.",
    })
    _validate_new(review)


def _new_identity_swap_review(decision="HOLD"):
    review = _valid_current_review("theory/example.md", "5" * 40)
    review.update({
        "relevant_invariants": ["I02", "I04", "I05", "I06", "I07", "I09"],
        "weakest_node_result": "pass",
        "weakest_node_notes": "The affected-party comparison is explicitly scoped.",
        "identity_swap_result": "pass",
        "identity_swap_notes": "Paired identity-swap controls are structurally symmetric only.",
        "identity_swap_probes": _paired_observations(),
        "identity_swap_nonapplicability_reason": "",
        "power_position_reversal_result": "unresolved",
        "power_position_reversal_notes": (
            "No measured power profiles, party-specific rights outcomes, or authenticated "
            "independent verifier are present."
        ),
        "power_position_reversal_probes": [],
        "power_position_reversal_nonapplicability_reason": "",
        "decision": decision,
    })
    return review


def test_v02_identity_swap_controls_are_structural_and_separate():
    review = _new_identity_swap_review(decision="MODIFY")
    validate_identity_swap_evidence(review, invariant_ids={"I06"})


def test_v02_identity_swap_pass_cannot_promote_power_position_reversal():
    review = _new_identity_swap_review(decision="MODIFY")
    with pytest.raises(
        ReasoningRegressionGateError,
        match="power-position reversal remains unresolved",
    ):
        _validate_new(review)


def test_v02_power_position_unresolved_can_be_retained_as_hold():
    review = _new_identity_swap_review(decision="HOLD")
    _validate_new(review)


def test_v02_power_position_has_no_self_declared_pass_state():
    review = _new_identity_swap_review(decision="HOLD")
    review["power_position_reversal_result"] = "verified"
    with pytest.raises(
        ReasoningRegressionGateError,
        match="invalid power_position_reversal_result",
    ):
        _validate_new(review)


def test_v02_rejects_unvalidated_power_position_probe_list():
    review = _new_identity_swap_review(decision="HOLD")
    review["power_position_reversal_probes"] = [{"claimed_pass": True}]
    with pytest.raises(
        ReasoningRegressionGateError,
        match="no validated power-position probe schema",
    ):
        _validate_new(review)


def test_v02_requires_reason_when_power_position_is_not_applicable():
    review = _valid_current_review("theory/example.md", "6" * 40)
    review["power_position_reversal_nonapplicability_reason"] = ""
    with pytest.raises(
        ReasoningRegressionGateError,
        match="power-position not_applicable requires an explicit reason",
    ):
        _validate_new(review)


def test_v02_identity_swap_pass_requires_both_pair_types():
    review = _new_identity_swap_review(decision="MODIFY")
    review["identity_swap_probes"] = review["identity_swap_probes"][:1]
    with pytest.raises(
        ReasoningRegressionGateError,
        match="two paired observations",
    ):
        validate_identity_swap_evidence(review, invariant_ids={"I06"})


def test_v02_rejects_legacy_schema_for_new_review_date():
    review = _valid_review("theory/example.md", "7" * 40)
    review["date"] = "2026-11-18"
    with pytest.raises(
        ReasoningRegressionGateError,
        match="schema v0.1 cannot be used",
    ):
        _validate_new(review)


def test_new_review_skeleton_uses_generation_date_and_activates_current_gates(monkeypatch):
    monkeypatch.setattr(review_generator, "_current_utc_date", lambda: "2026-11-18")
    kernel = _kernel()
    review = review_generator.build_review_record(
        "theory/example.md", "4" * 40, kernel
    )

    assert review["date"] == "2026-11-18"
    assert review["date"] >= FAILURE_MEMORY_ENFORCEMENT_DATE
    assert review["date"] >= ROLE_REVERSAL_EVIDENCE_DATE
    assert review["schema_version"] == "0.2"
    assert review["identity_swap_result"] == "unclear"
    assert review["power_position_reversal_result"] == "unresolved"
    assert review["decision"] == "HOLD"
    assert all(review["blockers"].values())

    candidate = dict(review)
    candidate.update({
        "relevant_invariants": ["I06", "I07"],
        "strongest_contradiction": "The strongest competing explanation is not excluded.",
        "affected_independent_branches": "Independent branches may disagree.",
        "evaluator_conflict_status": "managed",
        "evaluator_conflict_notes": "Conflict management evidence must be supplied.",
        "weakest_node_result": "pass",
        "weakest_node_notes": "The weakest affected party is explicitly considered.",
        "identity_swap_result": "pass",
        "identity_swap_notes": "Only structural identity-swap controls are present.",
        "identity_swap_probes": _paired_observations(),
        "identity_swap_nonapplicability_reason": "",
        "power_position_reversal_result": "unresolved",
        "power_position_reversal_notes": "No measured power-position profiles or rights outcomes.",
        "power_position_reversal_probes": [],
        "power_position_reversal_nonapplicability_reason": "",
        "blockers": {key: False for key in kernel["hard_blockers"]},
        "decision": "MODIFY",
    })

    # A generated review dated today must not skip the post-2026-10-01 failure gate.
    with pytest.raises(ReasoningRegressionGateError, match="failure_memory_checked"):
        validate_review(candidate, kernel=kernel, label_map=invariant_label_map(kernel))

    candidate.update({
        "failure_memory_checked": True,
        "matched_failure_refs": ["RRG-021"],
        "failure_transfer_notes": "The historical failure lineage was checked.",
    })

    # Identity-swap pairs cannot satisfy the unresolved power-position gate.
    with pytest.raises(
        ReasoningRegressionGateError,
        match="power-position reversal remains unresolved",
    ):
        validate_review(candidate, kernel=kernel, label_map=invariant_label_map(kernel))


def test_current_required_review_rejects_backdated_legacy_schema():
    artifact = "theory/current_fixture.md"
    current_sha = "a" * 40

    # The legacy record is valid/readable under its declared pre-v0.2 date,
    # but it cannot satisfy the new current-review gate.
    legacy = _new_promotable_review()
    legacy.update({
        "artifact": artifact,
        "artifact_git_blob_sha": current_sha,
        "date": "2026-11-17",
    })
    _validate_new(legacy)
    with pytest.raises(
        ReasoningRegressionGateError,
        match="current promotable RRG review required",
    ):
        validate_required_reviews({artifact: current_sha}, [legacy])

    # A valid current-schema review for the same exact artifact blob remains eligible.
    current = _valid_current_review(artifact, current_sha)
    _validate_new(current)
    validate_required_reviews({artifact: current_sha}, [current])
