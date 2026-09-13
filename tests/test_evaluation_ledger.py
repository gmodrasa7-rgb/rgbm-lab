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
    killed = deepcopy(ledger["records"][0])
    killed.update(
        {
            "id": "killed-repromotion-should-fail",
            "independent_external": True,
            "cross_environment": True,
            "synthetic_only": False,
            "general_promotion_allowed": True,
            "evidence_class": ["external_replication", "historical_transfer"],
        }
    )
    ledger["records"].append(killed)
    with pytest.raises(LedgerValidationError):
        validate_ledger(ledger)
