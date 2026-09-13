from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, Iterable, Mapping, Optional, Sequence, Tuple

try:
    from .edge_case_db import validate_database
except ImportError:  # pragma: no cover
    from edge_case_db import validate_database


@dataclass(frozen=True)
class AttackCase:
    case_id: str
    family: str
    layer: str
    title: str
    transformation: str
    detection_test: str
    mandatory_reason: str


@dataclass(frozen=True)
class AttackPlan:
    target_name: str
    target_layer: Optional[str]
    attacks: Tuple[AttackCase, ...]
    families_covered: Tuple[str, ...]
    mandatory_case_ids: Tuple[str, ...]
    exploration_case_ids: Tuple[str, ...]


def _risk_mandatory(record: Mapping[str, object]) -> bool:
    # This is a scheduling rule, not a scientific truth or rights hierarchy.
    return int(record["severity"]) >= 5 and int(record["recurrence"]) >= 4


def _representative_key(record: Mapping[str, object], target_layer: Optional[str]) -> tuple:
    layer_match = 1 if target_layer and record["layer"] == target_layer else 0
    return (
        -layer_match,
        -int(record["severity"]),
        -int(record["recurrence"]),
        str(record["id"]),
    )


def build_attack_plan(
    document: Mapping[str, object],
    *,
    target_name: str,
    target_layer: Optional[str] = None,
    max_transforms_per_case: int = 1,
) -> AttackPlan:
    """Build an exploitation+exploration edge-case attack plan.

    1. Include every high-severity/high-recurrence case (exploit known recurring
       failure modes).
    2. Include at least one representative from every other failure family
       (explore edge-space so the system does not overfit to yesterday's bugs).
    3. Never collapse families into one aggregate risk score.

    The planner proposes tests; it does not authorize actions or promote claims.
    """
    validate_database(document)
    if not target_name.strip():
        raise ValueError("target_name must be non-empty")
    if max_transforms_per_case < 1:
        raise ValueError("max_transforms_per_case must be >= 1")

    records = list(document["records"])
    by_family: Dict[str, list] = {}
    for record in records:
        by_family.setdefault(str(record["family"]), []).append(record)

    mandatory = [r for r in records if _risk_mandatory(r)]
    selected_ids = {str(r["id"]) for r in mandatory}

    exploration = []
    for family, family_records in sorted(by_family.items()):
        if any(str(r["id"]) in selected_ids for r in family_records):
            continue
        representative = sorted(
            family_records,
            key=lambda r: _representative_key(r, target_layer),
        )[0]
        exploration.append(representative)
        selected_ids.add(str(representative["id"]))

    selected = sorted(
        mandatory + exploration,
        key=lambda r: (
            0 if _risk_mandatory(r) else 1,
            *_representative_key(r, target_layer),
        ),
    )

    attacks = []
    for record in selected:
        transforms = tuple(record["edge_transformations"])[0:max_transforms_per_case]
        tests = tuple(record["detection_tests"])
        for index, transform in enumerate(transforms):
            detection = tests[min(index, len(tests) - 1)]
            attacks.append(
                AttackCase(
                    case_id=str(record["id"]),
                    family=str(record["family"]),
                    layer=str(record["layer"]),
                    title=str(record["title"]),
                    transformation=str(transform),
                    detection_test=str(detection),
                    mandatory_reason=(
                        "severity>=5 and recurrence>=4"
                        if _risk_mandatory(record)
                        else "family exploration coverage"
                    ),
                )
            )

    mandatory_ids = tuple(sorted(str(r["id"]) for r in mandatory))
    exploration_ids = tuple(sorted(str(r["id"]) for r in exploration))
    families = tuple(sorted({a.family for a in attacks}))
    return AttackPlan(
        target_name=target_name,
        target_layer=target_layer,
        attacks=tuple(attacks),
        families_covered=families,
        mandatory_case_ids=mandatory_ids,
        exploration_case_ids=exploration_ids,
    )
