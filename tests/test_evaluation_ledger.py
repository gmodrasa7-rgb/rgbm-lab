from copy import deepcopy
import json
from pathlib import Path
import sys

import pytest


ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from engine.evaluation_ledger import (  # noqa: E402
    LedgerValidationError,
    promotion_candidates,
    unresolved_survivors,
    validate_ledger,
)


LEDGER_PATH = ROOT / "governance" / "EVALUATION_LEDGER_2026-09-13.json"


def _ledger():
    return json.loads(LEDGER_PATH.read_text(encoding="utf-8"))


def _external_candidate(base):
    candidate = deepcopy(base)
    candidate.update(
        {
            "id": "valid-promotion-shape",
            "decision": "KEEP",
            "independent_external": True,
            "cross_environment": True,
            "synthetic_only": False,
            "general_promotion_allowed": True,
            "evidence_class": ["external_replication", "historical_transfer"],
            "provenance": [
                "external://replication-report-1",
                "historical://transfer-dataset-1",
                "review://external-review-1",
            ],
            "evidence_provenance": {
                "external_replication": ["external://replication-report-1"],
                "historical_transfer": ["historical://transfer-dataset-1"],
            },
            "external_evaluator_ids": ["evaluator://external-one"],
            "external_evaluator_lineage_ids": ["lineage://external-lab-one"],
            "external_review_refs": ["review://external-review-1"],
            "environment_ids": ["environment://internal-family", "environment://historical-one"],
        }
    )
    return candidate


def test_current_ledger_validates_and_has_no_general_promotion():
    ledger = _ledger()
    count, ids = validate_ledger(ledger)
    assert count >= 7
    assert len(ids) == count
    assert promotion_candidates(ledger) == []
    assert unresolved_survivors(ledger)


def test_synthetic_internal_claim_cannot_be_generally_promoted():
    ledger = _ledger()
    candidate = deepcopy(ledger["records"][-1])
    candidate["id"] = "synthetic-promotion-should-fail"
    candidate["general_promotion_allowed"] = True
    ledger["records"].append(candidate)
    with pytest.raises(LedgerValidationError):
        validate_ledger(ledger)


def test_external_and_cross_environment_are_both_required_for_promotion():
    ledger = _ledger()
    candidate = deepcopy(ledger["records"][-1])
    candidate.update(
        {
            "id": "partial-external-promotion-should-fail",
            "decision": "KEEP",
            "independent_external": True,
            "cross_environment": False,
            "synthetic_only": False,
            "general_promotion_allowed": True,
            "evidence_class": ["external_replication"],
        }
    )
    ledger["records"].append(candidate)
    with pytest.raises(LedgerValidationError):
        validate_ledger(ledger)


def test_killed_claim_cannot_be_repromoted():
    ledger = _ledger()
    killed = _external_candidate(ledger["records"][0])
    killed["id"] = "killed-repromotion-should-fail"
    killed["decision"] = "KILL"
    ledger["records"].append(killed)
    with pytest.raises(LedgerValidationError, match="killed claim"):
        validate_ledger(ledger)


def test_unknown_evidence_class_is_rejected():
    ledger = _ledger()
    candidate = deepcopy(ledger["records"][-1])
    candidate["id"] = "unknown-evidence-class"
    candidate["evidence_class"] = ["synthetic", "model_says_so"]
    ledger["records"].append(candidate)
    with pytest.raises(LedgerValidationError, match="unknown evidence"):
        validate_ledger(ledger)


def test_independent_external_flag_requires_external_replication_evidence():
    ledger = _ledger()
    candidate = deepcopy(ledger["records"][-1])
    candidate.update(
        {
            "id": "spoofed-independent-external",
            "independent_external": True,
            "cross_environment": False,
            "synthetic_only": True,
            "evidence_class": ["synthetic", "internal_code"],
        }
    )
    ledger["records"].append(candidate)
    with pytest.raises(LedgerValidationError, match="external_replication"):
        validate_ledger(ledger)


def test_cross_environment_flag_requires_transfer_or_real_world_evidence():
    ledger = _ledger()
    candidate = deepcopy(ledger["records"][-1])
    candidate.update(
        {
            "id": "spoofed-cross-environment",
            "cross_environment": True,
            "synthetic_only": True,
            "evidence_class": ["synthetic", "internal_code"],
        }
    )
    ledger["records"].append(candidate)
    with pytest.raises(LedgerValidationError, match="historical_transfer or empirical_real_world"):
        validate_ledger(ledger)


def test_synthetic_only_flag_must_match_evidence_classes():
    ledger = _ledger()
    candidate = deepcopy(ledger["records"][-1])
    candidate.update(
        {
            "id": "synthetic-flag-mismatch",
            "independent_external": True,
            "cross_environment": True,
            "synthetic_only": True,
            "evidence_class": ["external_replication", "historical_transfer"],
        }
    )
    ledger["records"].append(candidate)
    with pytest.raises(LedgerValidationError, match="synthetic_only"):
        validate_ledger(ledger)


def test_non_synthetic_label_without_class_specific_provenance_is_rejected():
    ledger = _ledger()
    candidate = _external_candidate(ledger["records"][-1])
    candidate.pop("evidence_provenance")
    ledger["records"].append(candidate)
    with pytest.raises(LedgerValidationError, match="evidence_provenance"):
        validate_ledger(ledger)


def test_external_reviewer_count_cannot_be_spoofed_by_duplicate_lineage():
    ledger = _ledger()
    candidate = _external_candidate(ledger["records"][-1])
    candidate["external_evaluator_ids"] = ["evaluator://one", "evaluator://two"]
    candidate["external_evaluator_lineage_ids"] = ["lineage://same", "lineage://same"]
    candidate["external_review_refs"] = ["review://external-review-1", "review://external-review-2"]
    candidate["provenance"].append("review://external-review-2")
    ledger["records"].append(candidate)
    with pytest.raises(LedgerValidationError, match="lineages must be distinct"):
        validate_ledger(ledger)


def test_cross_environment_requires_at_least_two_environment_ids():
    ledger = _ledger()
    candidate = _external_candidate(ledger["records"][-1])
    candidate["environment_ids"] = ["environment://one"]
    ledger["records"].append(candidate)
    with pytest.raises(LedgerValidationError, match="at least two"):
        validate_ledger(ledger)


def test_general_promotion_requires_provenance_coupled_external_and_cross_environment_evidence():
    ledger = _ledger()
    candidate = _external_candidate(ledger["records"][-1])
    ledger["records"].append(candidate)
    count, _ = validate_ledger(ledger)
    assert count == len(ledger["records"])
    assert promotion_candidates(ledger)[-1]["id"] == "valid-promotion-shape"
