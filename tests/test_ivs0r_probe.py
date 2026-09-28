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
