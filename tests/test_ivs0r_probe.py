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
