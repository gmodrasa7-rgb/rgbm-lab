from copy import deepcopy
import json
from pathlib import Path
import sys

import pytest


ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from engine.completion_gate import (  # noqa: E402
    CompletionGateValidationError,
    validate_completion_gate,
)
from engine.core_priority_guard import REQUIRED_UNLOCK_GATES  # noqa: E402


GATE_PATH = ROOT / "governance" / "COMPLETION_GATE_STATUS_2026-09-13_v3.json"


def _gate():
    return json.loads(GATE_PATH.read_text(encoding="utf-8"))


def test_v3_gate_uses_exact_canonical_unlock_keys():
    gate = _gate()
    unlock_ready, missing = validate_completion_gate(gate)
    assert not unlock_ready
    assert set(gate["gates"]) == set(REQUIRED_UNLOCK_GATES)
    assert set(missing) == set(REQUIRED_UNLOCK_GATES)


def test_gate_name_drift_is_rejected():
    gate = _gate()
    gate["gates"]["minimum_viable_continuity"] = gate["gates"].pop(
        "minimum_viable_continuity_test"
    )
    with pytest.raises(CompletionGateValidationError):
        validate_completion_gate(gate)


def test_unknown_partial_evidence_key_is_rejected():
    gate = _gate()
    gate["partial_evidence_not_counted_as_pass"]["invented_gate"] = ["x"]
    with pytest.raises(CompletionGateValidationError):
        validate_completion_gate(gate)


def test_unlock_candidate_requires_all_gates_reviewers_and_completion_review():
    gate = _gate()
    gate["lock_state"] = "UNLOCK_CANDIDATE"
    with pytest.raises(CompletionGateValidationError):
        validate_completion_gate(gate)


def test_complete_evidence_can_be_unlock_candidate():
    gate = _gate()
    gate["gates"] = {key: True for key in REQUIRED_UNLOCK_GATES}
    gate["independent_reviewers"] = 1
    gate["completion_review_exists"] = True
    gate["lock_state"] = "UNLOCK_CANDIDATE"
    unlock_ready, missing = validate_completion_gate(gate)
    assert unlock_ready
    assert missing == ()


def test_complete_evidence_cannot_silently_remain_locked():
    gate = _gate()
    gate["gates"] = {key: True for key in REQUIRED_UNLOCK_GATES}
    gate["independent_reviewers"] = 1
    gate["completion_review_exists"] = True
    with pytest.raises(CompletionGateValidationError, match="deliberate_hold_reason"):
        validate_completion_gate(gate)
