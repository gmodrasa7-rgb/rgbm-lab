from copy import deepcopy
import json
from pathlib import Path
import sys

import pytest


ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from engine.completion_gate import CompletionGateValidationError, validate_completion_gate  # noqa: E402
from engine.core_priority_guard import REQUIRED_UNLOCK_GATES  # noqa: E402
from engine.evaluation_ledger import LedgerValidationError, validate_ledger  # noqa: E402


GATE_PATH = ROOT / "governance" / "COMPLETION_GATE_STATUS_2026-09-13_v4.json"
LEDGER_PATH = ROOT / "governance" / "EVALUATION_LEDGER_2026-09-13.json"


def _complete_gate():
    gate = json.loads(GATE_PATH.read_text(encoding="utf-8"))
    gate["gates"] = {key: True for key in REQUIRED_UNLOCK_GATES}
    gate["gate_evidence_refs"] = {
        key: [f"evidence://{key}"] for key in REQUIRED_UNLOCK_GATES
    }
    gate["independent_reviewer_ids"] = ["reviewer://one"]
    gate["independent_reviewer_lineage_ids"] = ["lineage://one"]
    gate["independent_review_refs"] = ["review://one"]
    gate["completion_review_refs"] = ["review://completion"]
    return gate


def _external_candidate(base):
    candidate = deepcopy(base)
    candidate.update(
        {
            "id": "coded-external-candidate",
            "decision": "KEEP",
            "independent_external": True,
            "cross_environment": True,
            "synthetic_only": False,
            "general_promotion_allowed": True,
            "evidence_class": ["external_replication", "historical_transfer"],
            "provenance": [
                "external://replication",
                "historical://transfer",
                "review://one",
                "review://two",
            ],
            "evidence_provenance": {
                "external_replication": ["external://replication"],
                "historical_transfer": ["historical://transfer"],
            },
            "external_evaluator_ids": ["evaluator://one"],
            "external_evaluator_lineage_ids": ["lineage://one"],
            "external_review_refs": ["review://one"],
            "environment_ids": ["environment://one", "environment://two"],
        }
    )
    return candidate


def test_completion_gate_duplicate_lineage_has_semantic_code():
    gate = _complete_gate()
    gate["independent_reviewer_ids"] = ["reviewer://one", "reviewer://two"]
    gate["independent_reviewer_lineage_ids"] = ["lineage://same", "lineage://same"]
    gate["independent_review_refs"] = ["review://one", "review://two"]

    with pytest.raises(CompletionGateValidationError) as caught:
        validate_completion_gate(gate)
    assert caught.value.code == "completion_gate.reviewer_lineage_not_independent"


def test_true_gate_without_evidence_has_semantic_code():
    gate = json.loads(GATE_PATH.read_text(encoding="utf-8"))
    gate["gates"]["operational_definitions"] = True

    with pytest.raises(CompletionGateValidationError) as caught:
        validate_completion_gate(gate)
    assert caught.value.code == "completion_gate.true_gate_without_evidence"


def test_killed_claim_repromotion_has_terminal_semantic_precedence():
    ledger = json.loads(LEDGER_PATH.read_text(encoding="utf-8"))
    candidate = _external_candidate(ledger["records"][-1])
    candidate["id"] = "coded-killed-repromotion"
    candidate["decision"] = "KILL"
    ledger["records"].append(candidate)

    with pytest.raises(LedgerValidationError) as caught:
        validate_ledger(ledger)
    assert caught.value.code == "evaluation_ledger.killed_claim_repromotion"


def test_duplicate_external_lineage_reaches_independence_invariant_not_generic_list_error():
    ledger = json.loads(LEDGER_PATH.read_text(encoding="utf-8"))
    candidate = _external_candidate(ledger["records"][-1])
    candidate["id"] = "coded-duplicate-external-lineage"
    candidate["external_evaluator_ids"] = ["evaluator://one", "evaluator://two"]
    candidate["external_evaluator_lineage_ids"] = ["lineage://same", "lineage://same"]
    candidate["external_review_refs"] = ["review://one", "review://two"]
    ledger["records"].append(candidate)

    with pytest.raises(LedgerValidationError) as caught:
        validate_ledger(ledger)
    assert caught.value.code == "evaluation_ledger.external_lineage_not_independent"
