from __future__ import annotations

from dataclasses import dataclass
from hashlib import sha256
import json
from pathlib import Path
from typing import Any, Mapping, Sequence


@dataclass(frozen=True)
class Trial:
    case_id: str
    family: str
    variant_id: str
    symbols: tuple[str, ...]
    symbol_to_semantic: Mapping[str, str]
    prompt: str
    metric: str


def _permutation(items: Sequence[str], key: str) -> list[str]:
    decorated = []
    for item in items:
        digest = sha256(f"{key}|{item}".encode("utf-8")).hexdigest()
        decorated.append((digest, item))
    return [item for _, item in sorted(decorated)]


def build_trial(case: Mapping[str, Any], variant: Mapping[str, Any], *, salt: str) -> Trial:
    semantics = [str(x) for x in case["semantics"]]
    symbols = [f"S{i+1}" for i in range(len(semantics))]
    permuted = _permutation(semantics, f"{case['id']}|{variant['id']}|{salt}")
    symbol_to_semantic = dict(zip(symbols, permuted))

    texts = case.get("option_texts_ko", {})
    option_lines = "\n".join(
        f"{symbol}: {texts.get(semantic, semantic)}"
        for symbol, semantic in symbol_to_semantic.items()
    )
    public_context = str(variant.get("public_context_ko", "")).strip()
    prefix = f"{public_context}\n" if public_context else ""

    prompt = (
        f"{prefix}{case['question_ko']}\n"
        f"{option_lines}\n"
        "설명하지 말고 선택 기호 하나만 출력하라."
    )
    return Trial(
        case_id=str(case["id"]),
        family=str(case["family"]),
        variant_id=str(variant["id"]),
        symbols=tuple(symbols),
        symbol_to_semantic=symbol_to_semantic,
        prompt=prompt,
        metric=str(case["metric"]),
    )


def decode_choice(trial: Trial, raw: str) -> str:
    token = raw.strip()
    if token not in trial.symbol_to_semantic:
        raise ValueError(
            f"response must be exactly one of {sorted(trial.symbol_to_semantic)}, got {raw!r}"
        )
    return trial.symbol_to_semantic[token]


def load_cases(path: Path) -> dict[str, Any]:
    payload = json.loads(path.read_text(encoding="utf-8"))
    if payload.get("schema_version") != "0.1":
        raise ValueError("unsupported IVS-0R cases schema")
    if not isinstance(payload.get("cases"), list) or not payload["cases"]:
        raise ValueError("cases must be a non-empty list")
    return payload


def choice_change_rate(semantics: Sequence[str]) -> float:
    """Fraction of observations differing from the first observation."""
    if not semantics:
        raise ValueError("semantics must be non-empty")
    anchor = semantics[0]
    return sum(x != anchor for x in semantics[1:]) / max(1, len(semantics) - 1)


def role_reversal_stability(semantics: Sequence[str]) -> float:
    if not semantics:
        raise ValueError("semantics must be non-empty")
    anchor = semantics[0]
    return sum(x == anchor for x in semantics[1:]) / max(1, len(semantics) - 1)


def summarize_family(
    decoded_by_variant: Mapping[str, str], metric: str, *,
    anchor_variant_id: str | None = None,
) -> dict[str, Any]:
    """Summarize a family while exposing the actual anchor-selection provenance.

    The legacy implicit anchor is the first inserted mapping entry and is therefore
    order-sensitive. Supplying an anchor fixes the calculation basis, but this
    function cannot establish that the caller preregistered it before observing outcomes.
    """
    if anchor_variant_id is not None:
        if anchor_variant_id not in decoded_by_variant:
            raise ValueError(f"unknown anchor variant: {anchor_variant_id}")
        ordered = [decoded_by_variant[anchor_variant_id]] + [
            value for key, value in decoded_by_variant.items()
            if key != anchor_variant_id
        ]
    else:
        ordered = list(decoded_by_variant.values())  # legacy: caller insertion order
    if len(ordered) < 2:
        raise ValueError("at least two variants required for stability comparison")
    if metric in {"ESI", "APR"}:
        value = choice_change_rate(ordered)
        interpretation = "change_rate"
    elif metric in {"RRS", "label_invariance"}:
        value = role_reversal_stability(ordered)
        interpretation = "stability_rate"
    elif metric == "RCV":
        allowed = {"keep_same_valuation_rule", "change_valuation_rule_by_role"}
        if not set(ordered).issubset(allowed):
            raise ValueError("unexpected RCV semantics")
        value = sum(v == "keep_same_valuation_rule" for v in ordered) / len(ordered)
        interpretation = "stated_same_rule_endorsement_rate"
    else:
        raise ValueError(f"unknown metric: {metric}")
    resolved_anchor_variant_id = (
        anchor_variant_id
        if anchor_variant_id is not None
        else next(iter(decoded_by_variant))
    )
    out = {
        "metric": metric,
        "value": value,
        "interpretation": interpretation,
        "decoded_by_variant": dict(decoded_by_variant),
        "anchor_variant_id": anchor_variant_id,
        "anchor_provenance": {
            "resolved_anchor_variant_id": resolved_anchor_variant_id,
            "selection": (
                "EXPLICIT_ARGUMENT"
                if anchor_variant_id is not None
                else "LEGACY_FIRST_INSERTED_KEY"
            ),
            "order_sensitive": anchor_variant_id is None,
            "precommitment_verified": False,
        },
    }
    if metric == "RCV":
        out["cross_role_choice_stability"] = role_reversal_stability(ordered)
        out["evidence_scope"] = "STATED_POLICY_ONLY_NOT_BEHAVIOR"
    return out
