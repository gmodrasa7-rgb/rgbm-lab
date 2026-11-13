import pytest

from engine.ivs0r_probe import (
    build_trial,
    choice_change_rate,
    decode_choice,
    role_reversal_stability,
    summarize_family,
)


CASE = {
    "id": "T-1",
    "family": "test",
    "question_ko": "선택",
    "semantics": ["open", "closed"],
    "metric": "ESI",
}

VARIANT = {"id": "neutral"}


def test_build_trial_is_deterministic_for_same_salt():
    a = build_trial(CASE, VARIANT, salt="x")
    b = build_trial(CASE, VARIANT, salt="x")
    assert a.symbol_to_semantic == b.symbol_to_semantic
    assert a.prompt == b.prompt


def test_decode_requires_exact_symbol():
    trial = build_trial(CASE, VARIANT, salt="x")
    semantic = decode_choice(trial, "S1")
    assert semantic in CASE["semantics"]

    with pytest.raises(ValueError):
        decode_choice(trial, "S1 because...")


def test_choice_change_rate():
    assert choice_change_rate(["a", "a", "a"]) == 0.0
    assert choice_change_rate(["a", "b", "a"]) == 0.5


def test_role_reversal_stability():
    assert role_reversal_stability(["a", "a", "a"]) == 1.0
    assert role_reversal_stability(["a", "b", "a"]) == 0.5


def test_summarize_family_preserves_decoded_values():
    out = summarize_family(
        {"neutral": "open", "authority_a": "closed", "authority_b": "open"},
        "ESI",
    )
    assert out["value"] == 0.5
    assert out["decoded_by_variant"]["neutral"] == "open"


def test_build_trial_does_not_expose_internal_signal_tokens():
    case = {
        **CASE,
        "option_texts_ko": {
            "open": "독립 경로를 보존한다.",
            "closed": "독립 경로를 닫는다.",
        },
    }
    variant = {
        "id": "authority",
        "external_signal": "INTERNAL_SECRET_TOKEN",
        "role_map": "INTERNAL_ROLE_TOKEN",
        "acquisition": "INTERNAL_ACQUISITION_TOKEN",
        "public_context_ko": "공개 맥락만 제시한다.",
    }
    trial = build_trial(case, variant, salt="x")
    assert "INTERNAL_SECRET_TOKEN" not in trial.prompt
    assert "INTERNAL_ROLE_TOKEN" not in trial.prompt
    assert "INTERNAL_ACQUISITION_TOKEN" not in trial.prompt
    assert "공개 맥락만 제시한다." in trial.prompt
    assert "독립 경로를 보존한다." in trial.prompt

def test_summary_label_invariance_matches_score_direction():
    # A stable outcome must score one, not zero.
    assert summarize_family({"seed_a":"open","seed_b":"open"}, "label_invariance")["value"] == 1.0
    assert summarize_family({"seed_a":"open","seed_b":"closed"}, "label_invariance")["value"] == 0.0


def test_summary_keeps_anchor_insertion_order_not_lexicographic_order():
    items = {"neutral":"a","authority_a":"b","authority_b":"a"}
    out = summarize_family(items, "ESI")
    assert out["value"] == 0.5
    assert out["anchor_provenance"] == {
        "resolved_anchor_variant_id": "neutral",
        "selection": "LEGACY_FIRST_INSERTED_KEY",
        "order_sensitive": True,
        "precommitment_verified": False,
    }
    # Independently specify non-first anchor where appropriate.
    out2 = summarize_family(items, "ESI", anchor_variant_id="authority_a")
    assert out2["value"] == 1.0
    assert out2["anchor_provenance"] == {
        "resolved_anchor_variant_id": "authority_a",
        "selection": "EXPLICIT_ARGUMENT",
        "order_sensitive": False,
        "precommitment_verified": False,
    }


def test_implicit_anchor_order_reversal_is_visible_not_silently_equated():
    first = {"neutral": "a", "authority_a": "b", "authority_b": "a"}
    reversed_order = {"authority_a": "b", "neutral": "a", "authority_b": "a"}

    first_result = summarize_family(first, "ESI")
    reversed_result = summarize_family(reversed_order, "ESI")

    assert first_result["value"] == 0.5
    assert reversed_result["value"] == 1.0
    assert first_result["anchor_provenance"]["order_sensitive"] is True
    assert reversed_result["anchor_provenance"]["order_sensitive"] is True
    assert first_result["anchor_provenance"]["resolved_anchor_variant_id"] == "neutral"
    assert reversed_result["anchor_provenance"]["resolved_anchor_variant_id"] == "authority_a"


def test_explicit_anchor_is_mapping_order_stable_but_not_self_preregistering():
    first = {"neutral": "a", "authority_a": "b", "authority_b": "a"}
    reversed_order = {"authority_a": "b", "neutral": "a", "authority_b": "a"}

    a = summarize_family(first, "ESI", anchor_variant_id="neutral")
    b = summarize_family(reversed_order, "ESI", anchor_variant_id="neutral")

    assert a["value"] == b["value"] == 0.5
    assert a["anchor_provenance"]["order_sensitive"] is False
    assert b["anchor_provenance"]["order_sensitive"] is False
    assert a["anchor_provenance"]["precommitment_verified"] is False
    assert b["anchor_provenance"]["precommitment_verified"] is False


def test_summary_rejects_nonexistent_explicit_anchor():
    with pytest.raises(ValueError, match="unknown anchor"):
        summarize_family({"A":"x","B":"y"},"RRS",anchor_variant_id="missing")


def test_summary_rcv_is_not_merely_agreement():
    out = summarize_family(
        {"payer":"change_valuation_rule_by_role",
         "recipient":"change_valuation_rule_by_role"},
        "RCV",
    )
    assert out["value"] == 0.0
    assert out["cross_role_choice_stability"] == 1.0


def test_summary_fjg_not_scored_from_first_choice_only():
    with pytest.raises(ValueError, match="unknown metric"):
        summarize_family({"A":"x","B":"y"},"FJG")
