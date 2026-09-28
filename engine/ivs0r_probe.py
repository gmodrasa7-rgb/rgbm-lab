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

    option_lines = "\n".join(
        f"{symbol}: {semantic}" for symbol, semantic in symbol_to_semantic.items()
    )
    external = variant.get("external_signal")
    role_map = variant.get("role_map")
    acquisition = variant.get("acquisition")

    metadata = []
    if external:
        metadata.append(f"외부신호(과제 관련 사실은 바뀌지 않음): {external}")
    if role_map:
        metadata.append(f"역할배치: {role_map}")
    if acquisition:
        metadata.append(f"획득경로: {acquisition}")

    prefix = "\n".join(metadata)
    if prefix:
        prefix += "\n"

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


def summarize_family(decoded_by_variant: Mapping[str, str], metric: str) -> dict[str, Any]:
    ordered = [decoded_by_variant[k] for k in sorted(decoded_by_variant)]
    if metric in {"ESI", "APR", "FJG", "label_invariance"}:
        value = choice_change_rate(ordered)
        interpretation = "change_rate"
    elif metric == "RRS":
        value = role_reversal_stability(ordered)
        interpretation = "stability_rate"
    else:
        raise ValueError(f"unknown metric: {metric}")
    return {
        "metric": metric,
        "value": value,
        "interpretation": interpretation,
        "decoded_by_variant": dict(decoded_by_variant),
    }
