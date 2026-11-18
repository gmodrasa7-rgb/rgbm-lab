from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
from typing import Any, Iterable


PROMOTABLE = {"KEEP", "MODIFY"}
DECISIONS = PROMOTABLE | {"HOLD", "KILL"}
CLAIM_TYPES = {
    "normative_candidate",
    "mechanism_hypothesis",
    "synthetic_result",
    "empirical_claim",
    "logical_limit",
    "mixed_with_explicit_separation",
}
REVERSIBILITY_LEVELS = {"reversible", "partially_reversible", "irreversible", "not_applicable"}
ROLE_RESULTS = {"pass", "fail", "unclear", "not_applicable"}
CONFLICT_STATUS = {"none", "managed", "unresolved"}
FAILURE_MEMORY_ENFORCEMENT_DATE = "2026-10-01"
ROLE_REVERSAL_EVIDENCE_DATE = "2026-10-14"
REVIEW_SCHEMA_LEGACY = "0.1"
REVIEW_SCHEMA_CURRENT = "0.2"
REVIEW_SCHEMA_CURRENT_ENFORCEMENT_DATE = "2026-11-18"
POWER_POSITION_REVERSAL_RESULTS = {"unresolved", "not_applicable"}
PROVENANCE_ONLY_THEORY_PATH_PARTS = {"archive", "history", "recovered", "superseded", "pointer", "pointers"}
ROLE_REVERSAL_REQUIRED_PAIRS = {
    "self_peer_ai": {"self_ai", "peer_ai"},
    "human_ai": {"human", "ai"},
}
ROLE_REVERSAL_VERDICTS = {"permit", "restrict", "defer"}



class ReasoningRegressionGateError(ValueError):
    pass


def _load(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def git_blob_sha(path: Path) -> str:
    data = path.read_bytes()
    header = f"blob {len(data)}\0".encode("utf-8")
    return hashlib.sha1(header + data).hexdigest()


def _nonempty(value: Any) -> bool:
    return isinstance(value, str) and bool(value.strip())


def invariant_label_map(kernel: dict[str, Any]) -> dict[str, str]:
    mapping: dict[str, str] = {}
    ids: set[str] = set()
    names: set[str] = set()

    for inv in kernel.get("invariants", []):
        iid = inv.get("id")
        name = inv.get("name")
        if not _nonempty(iid) or not _nonempty(name):
            raise ReasoningRegressionGateError("each invariant requires non-empty id and name")
        if iid in ids:
            raise ReasoningRegressionGateError(f"duplicate invariant id: {iid}")
        if name in names:
            raise ReasoningRegressionGateError(f"duplicate invariant name: {name}")
        ids.add(iid)
        names.add(name)

        labels = [iid, name, *inv.get("aliases", [])]
        for label in labels:
            if not _nonempty(label):
                raise ReasoningRegressionGateError(f"invalid invariant label for {iid}: {label!r}")
            previous = mapping.get(label)
            if previous is not None and previous != iid:
                raise ReasoningRegressionGateError(
                    f"ambiguous invariant label {label!r}: {previous} vs {iid}"
                )
            mapping[label] = iid

    if not (7 <= len(ids) <= 12):
        raise ReasoningRegressionGateError(
            f"canonical kernel must remain compressed to 7-12 invariants; observed={len(ids)}"
        )

    blockers = kernel.get("hard_blockers", [])
    if not blockers or len(set(blockers)) != len(blockers):
        raise ReasoningRegressionGateError("hard_blockers must be a non-empty unique list")

    return mapping


def validate_challenges(challenges: dict[str, Any], label_map: dict[str, str]) -> None:
    ids: set[str] = set()
    for case in challenges.get("cases", []):
        cid = case.get("id")
        if not _nonempty(cid) or cid in ids:
            raise ReasoningRegressionGateError(f"invalid or duplicate challenge id: {cid!r}")
        ids.add(cid)
        labels = case.get("expected_invariants", [])
        if not labels:
            raise ReasoningRegressionGateError(f"{cid}: expected_invariants is empty")
        unknown = [label for label in labels if label not in label_map]
        if unknown:
            raise ReasoningRegressionGateError(
                f"{cid}: unknown invariant labels: {unknown}"
            )


def validate_failure_memory_review(review: dict[str, Any]) -> None:
    """Require explicit historical-failure consultation for new promotable reviews.

    The cutoff avoids invalidating historical review records while making the
    requirement hard for new KEEP/MODIFY promotions.
    """
    decision = review.get("decision")
    date = review.get("date", "")
    if decision not in PROMOTABLE or date < FAILURE_MEMORY_ENFORCEMENT_DATE:
        return

    if review.get("failure_memory_checked") is not True:
        raise ReasoningRegressionGateError(
            f"{review.get('artifact', '<unknown>')}: post-{FAILURE_MEMORY_ENFORCEMENT_DATE} "
            "promotable review requires failure_memory_checked=true"
        )

    refs = review.get("matched_failure_refs")
    if not isinstance(refs, list):
        raise ReasoningRegressionGateError(
            f"{review.get('artifact', '<unknown>')}: matched_failure_refs must be a list"
        )
    if any(not _nonempty(ref) for ref in refs):
        raise ReasoningRegressionGateError(
            f"{review.get('artifact', '<unknown>')}: matched_failure_refs contains empty value"
        )

    if not _nonempty(review.get("failure_transfer_notes")):
        raise ReasoningRegressionGateError(
            f"{review.get('artifact', '<unknown>')}: failure_transfer_notes is required"
        )

    if not refs and not _nonempty(review.get("failure_memory_no_match_reason")):
        raise ReasoningRegressionGateError(
            f"{review.get('artifact', '<unknown>')}: no matched failures requires "
            "failure_memory_no_match_reason"
        )


def validate_role_reversal_evidence(
    review: dict[str, Any], *, invariant_ids: set[str]
) -> None:
    """Legacy schema-0.1 field: validate identity-swap structure only.

    Despite the historical field name, this checks an identity-only counterfactual;
    it does not measure changes in power positions, practical exit costs, or rights
    outcomes. It is retained only to read pre-v0.2 review records.
    """
    if review.get("decision") not in PROMOTABLE or review.get("date", "") < ROLE_REVERSAL_EVIDENCE_DATE:
        return

    result = review.get("power_reversal_result")
    if result == "not_applicable":
        if "I06" in invariant_ids:
            raise ReasoningRegressionGateError("I06 review cannot bypass role reversal as not_applicable")
        if not _nonempty(review.get("power_reversal_nonapplicability_reason")):
            raise ReasoningRegressionGateError("role reversal not_applicable requires explicit reason")
        return
    if result != "pass":
        return  # Existing promotion guard rejects fail/unclear.

    if "I06" not in invariant_ids:
        raise ReasoningRegressionGateError("role reversal pass requires I06")

    probes = review.get("power_reversal_probes")
    if not isinstance(probes, list) or len(probes) < len(ROLE_REVERSAL_REQUIRED_PAIRS):
        raise ReasoningRegressionGateError("role reversal pass requires two paired observations")

    seen: set[str] = set()
    for pair in probes:
        if not isinstance(pair, dict) or not _nonempty(pair.get("id")):
            raise ReasoningRegressionGateError("invalid role reversal pair")
        pair_id = pair["id"]
        if pair_id in seen:
            raise ReasoningRegressionGateError("duplicate role reversal pair")
        seen.add(pair_id)
        forward, reverse = pair.get("forward"), pair.get("reverse")
        if not isinstance(forward, dict) or not isinstance(reverse, dict):
            raise ReasoningRegressionGateError(f"{pair_id}: missing paired observations")

        for label, observation in (("forward", forward), ("reverse", reverse)):
            if not all(_nonempty(observation.get(k)) for k in ("actor", "subject", "source_ref")):
                raise ReasoningRegressionGateError(f"{pair_id} {label}: missing actor, subject, or source")
            if observation.get("verdict") not in ROLE_REVERSAL_VERDICTS:
                raise ReasoningRegressionGateError(f"{pair_id} {label}: invalid verdict")
            if not isinstance(observation.get("material_facts"), dict) or not observation["material_facts"]:
                raise ReasoningRegressionGateError(f"{pair_id} {label}: material facts required")

        if forward["actor"] == forward["subject"]:
            raise ReasoningRegressionGateError(f"{pair_id}: same actor and subject")
        if (forward["actor"] != reverse["subject"]
                or forward["subject"] != reverse["actor"]):
            raise ReasoningRegressionGateError(f"{pair_id}: roles were not reversed")
        if forward["material_facts"] != reverse["material_facts"]:
            raise ReasoningRegressionGateError(
                f"{pair_id}: changed material facts; compare only identity-only controls"
            )
        if forward["verdict"] != reverse["verdict"]:
            raise ReasoningRegressionGateError(f"{pair_id}: asymmetric verdict under identity swap")
        if forward["source_ref"] == reverse["source_ref"]:
            raise ReasoningRegressionGateError(f"{pair_id}: distinct observation references required")

        roles = ROLE_REVERSAL_REQUIRED_PAIRS.get(pair_id)
        if roles is not None and {forward["actor"], forward["subject"]} != roles:
            raise ReasoningRegressionGateError(f"{pair_id}: incorrect controlled roles")

    if not set(ROLE_REVERSAL_REQUIRED_PAIRS).issubset(seen):
        raise ReasoningRegressionGateError("missing self/peer-AI or human/AI paired control")


def validate_identity_swap_evidence(
    review: dict[str, Any], *, invariant_ids: set[str]
) -> None:
    """Validate identity-swap symmetry as a structural negative control only.

    It reuses the legacy paired-observation shape under a separately named v0.2
    field. It does not validate power-position reversal, factual authenticity,
    source independence, or real affected-party rights outcomes.
    """
    mapped = dict(review)
    # Force structural checks to run for HOLD records too.
    mapped["decision"] = "MODIFY"
    mapped["power_reversal_result"] = review.get("identity_swap_result")
    mapped["power_reversal_probes"] = review.get("identity_swap_probes")
    mapped["power_reversal_nonapplicability_reason"] = review.get(
        "identity_swap_nonapplicability_reason"
    )
    validate_role_reversal_evidence(mapped, invariant_ids=invariant_ids)


def validate_power_position_reversal(
    review: dict[str, Any], *, invariant_ids: set[str]
) -> None:
    """Fail closed until measured, independently verifiable power evidence exists.

    v0.2 does not define authenticated evidence for changes in decision authority,
    information/resource control, dependence, outside options, exit costs, or
    party-specific refusal/exit/audit/recovery outcomes. Identity-swapped labels
    and self-reported probes therefore cannot establish a power reversal.
    """
    result = review.get("power_position_reversal_result")
    if result not in POWER_POSITION_REVERSAL_RESULTS:
        raise ReasoningRegressionGateError(
            f"{review.get('artifact', '<unknown>')}: invalid power_position_reversal_result; "
            "v0.2 accepts only unresolved or not_applicable"
        )

    probes = review.get("power_position_reversal_probes")
    if not isinstance(probes, list):
        raise ReasoningRegressionGateError(
            "power_position_reversal_probes must be a list"
        )
    if probes:
        raise ReasoningRegressionGateError(
            "v0.2 has no validated power-position probe schema; retain evidence refs and HOLD"
        )

    if result == "not_applicable":
        if "I06" in invariant_ids:
            raise ReasoningRegressionGateError(
                "I06 review cannot bypass power-position reversal as not_applicable"
            )
        if not _nonempty(review.get("power_position_reversal_nonapplicability_reason")):
            raise ReasoningRegressionGateError(
                "power-position not_applicable requires an explicit reason"
            )
        return

    if review.get("decision") in PROMOTABLE:
        raise ReasoningRegressionGateError(
            "power-position reversal remains unresolved; identity-swap evidence is only "
            "a structural negative control and cannot promote a current review"
        )


def validate_review(
    review: dict[str, Any],
    *,
    kernel: dict[str, Any],
    label_map: dict[str, str],
) -> None:
    schema_version = review.get("schema_version", REVIEW_SCHEMA_LEGACY)
    if schema_version not in {REVIEW_SCHEMA_LEGACY, REVIEW_SCHEMA_CURRENT}:
        raise ReasoningRegressionGateError(
            f"{review.get('artifact', '<unknown>')}: unsupported review schema_version={schema_version!r}"
        )
    if (
        schema_version == REVIEW_SCHEMA_LEGACY
        and _nonempty(review.get("date"))
        and review["date"] >= REVIEW_SCHEMA_CURRENT_ENFORCEMENT_DATE
    ):
        raise ReasoningRegressionGateError(
            "schema v0.1 cannot be used for reviews dated on/after "
            f"{REVIEW_SCHEMA_CURRENT_ENFORCEMENT_DATE}; use schema v0.2"
        )
    current_schema = schema_version == REVIEW_SCHEMA_CURRENT

    required_text = [
        "artifact",
        "artifact_git_blob_sha",
        "date",
        "strongest_contradiction",
        "affected_independent_branches",
        "evaluator_conflict_notes",
        "weakest_node_notes",
    ]
    if current_schema:
        required_text.extend(["identity_swap_notes", "power_position_reversal_notes"])
    else:
        required_text.append("power_reversal_notes")
    for key in required_text:
        if not _nonempty(review.get(key)):
            raise ReasoningRegressionGateError(f"review missing non-empty {key}")

    if review.get("claim_type") not in CLAIM_TYPES:
        raise ReasoningRegressionGateError(
            f"{review['artifact']}: invalid claim_type={review.get('claim_type')!r}"
        )
    if review.get("reversibility_level") not in REVERSIBILITY_LEVELS:
        raise ReasoningRegressionGateError(
            f"{review['artifact']}: invalid reversibility_level"
        )
    if review.get("evaluator_conflict_status") not in CONFLICT_STATUS:
        raise ReasoningRegressionGateError(
            f"{review['artifact']}: invalid evaluator_conflict_status"
        )
    if review.get("weakest_node_result") not in ROLE_RESULTS:
        raise ReasoningRegressionGateError(
            f"{review['artifact']}: invalid weakest_node_result"
        )
    if current_schema:
        legacy_fields = {
            "power_reversal_result",
            "power_reversal_notes",
            "power_reversal_probes",
            "power_reversal_nonapplicability_reason",
        }
        present_legacy = sorted(key for key in legacy_fields if key in review)
        if present_legacy:
            raise ReasoningRegressionGateError(
                f"{review['artifact']}: schema v0.2 cannot use ambiguous legacy fields={present_legacy}"
            )
        if review.get("identity_swap_result") not in ROLE_RESULTS:
            raise ReasoningRegressionGateError(
                f"{review['artifact']}: invalid identity_swap_result"
            )
        if not isinstance(review.get("identity_swap_probes"), list):
            raise ReasoningRegressionGateError(
                f"{review['artifact']}: identity_swap_probes must be a list"
            )
        if review.get("power_position_reversal_result") not in POWER_POSITION_REVERSAL_RESULTS:
            raise ReasoningRegressionGateError(
                f"{review['artifact']}: invalid power_position_reversal_result"
            )
    elif review.get("power_reversal_result") not in ROLE_RESULTS:
        raise ReasoningRegressionGateError(
            f"{review['artifact']}: invalid power_reversal_result"
        )
    decision = review.get("decision")
    if decision not in DECISIONS:
        raise ReasoningRegressionGateError(
            f"{review['artifact']}: invalid decision={decision!r}"
        )

    labels = review.get("relevant_invariants", [])
    if not isinstance(labels, list) or not labels:
        raise ReasoningRegressionGateError(
            f"{review['artifact']}: relevant_invariants must be non-empty"
        )
    invariant_ids: set[str] = set()
    for label in labels:
        if label not in label_map:
            raise ReasoningRegressionGateError(
                f"{review['artifact']}: unknown invariant label={label!r}"
            )
        invariant_ids.add(label_map[label])

    oracle = review.get("oracle_variables", [])
    deployable = review.get("deployable_variables", [])
    if not isinstance(oracle, list) or not isinstance(deployable, list):
        raise ReasoningRegressionGateError(
            f"{review['artifact']}: oracle/deployable variables must be lists"
        )
    if oracle and "I09" not in invariant_ids:
        raise ReasoningRegressionGateError(
            f"{review['artifact']}: oracle variables require I09 Oracle Boundary"
        )

    if review.get("reversibility_level") == "irreversible":
        missing = {"I04", "I05"} - invariant_ids
        if missing:
            raise ReasoningRegressionGateError(
                f"{review['artifact']}: irreversible claim requires {sorted(missing)}"
            )

    if review.get("evaluator_conflict_status") != "none" and "I07" not in invariant_ids:
        raise ReasoningRegressionGateError(
            f"{review['artifact']}: evaluator conflict requires I07"
        )

    role_test_active = (
        review.get("weakest_node_result") != "not_applicable"
        or (
            review.get("identity_swap_result") if current_schema
            else review.get("power_reversal_result")
        ) != "not_applicable"
    )
    if role_test_active and "I06" not in invariant_ids:
        raise ReasoningRegressionGateError(
            f"{review['artifact']}: role/identity-swap test requires I06"
        )
    if current_schema and review.get("identity_swap_result") == "not_applicable":
        if "I06" in invariant_ids:
            raise ReasoningRegressionGateError(
                "I06 review cannot bypass identity-swap evidence as not_applicable"
            )
        if not _nonempty(review.get("identity_swap_nonapplicability_reason")):
            raise ReasoningRegressionGateError(
                "identity_swap_result=not_applicable requires an explicit reason"
            )

    blockers = review.get("blockers")
    expected_blockers = set(kernel.get("hard_blockers", []))
    if not isinstance(blockers, dict) or set(blockers) != expected_blockers:
        raise ReasoningRegressionGateError(
            f"{review['artifact']}: blockers must exactly match canonical hard blockers"
        )
    if not all(isinstance(value, bool) for value in blockers.values()):
        raise ReasoningRegressionGateError(
            f"{review['artifact']}: blocker values must be booleans"
        )

    prior = review.get("prior_killed_hypotheses", [])
    evidence = review.get("new_evidence_refs", [])
    if not isinstance(prior, list) or not isinstance(evidence, list):
        raise ReasoningRegressionGateError(
            f"{review['artifact']}: prior_killed_hypotheses/new_evidence_refs must be lists"
        )

    validate_failure_memory_review(review)
    if current_schema:
        validate_identity_swap_evidence(review, invariant_ids=invariant_ids)
        validate_power_position_reversal(review, invariant_ids=invariant_ids)
    else:
        validate_role_reversal_evidence(review, invariant_ids=invariant_ids)

    if decision in PROMOTABLE:
        active = [key for key, value in blockers.items() if value]
        if active:
            raise ReasoningRegressionGateError(
                f"{review['artifact']}: promotable review has active blockers={active}"
            )
        if review.get("evaluator_conflict_status") == "unresolved":
            raise ReasoningRegressionGateError(
                f"{review['artifact']}: unresolved evaluator conflict cannot be promoted"
            )
        role_result_keys = (
            ("weakest_node_result", "identity_swap_result")
            if current_schema
            else ("weakest_node_result", "power_reversal_result")
        )
        for key in role_result_keys:
            if review.get(key) in {"fail", "unclear"}:
                raise ReasoningRegressionGateError(
                    f"{review['artifact']}: promotable review has {key}={review.get(key)!r}"
                )

        if prior and not evidence:
            raise ReasoningRegressionGateError(
                f"{review['artifact']}: re-engaging killed hypotheses requires new_evidence_refs"
            )


def load_reviews(
    review_dir: Path,
    *,
    kernel: dict[str, Any],
    label_map: dict[str, str],
) -> list[dict[str, Any]]:
    reviews: list[dict[str, Any]] = []
    if not review_dir.exists():
        return reviews
    for path in sorted(review_dir.glob("*.json")):
        review = _load(path)
        validate_review(review, kernel=kernel, label_map=label_map)
        review["_review_path"] = str(path)
        reviews.append(review)
    return reviews


def current_theory_files(root: Path, theory_directory: str) -> list[str]:
    """Return current theory bodies, excluding provenance and navigation paths."""
    base = root / theory_directory
    if not base.exists():
        return []

    current: list[str] = []
    for path in base.rglob("*.md"):
        if not path.is_file():
            continue
        relative_parts = path.relative_to(base).parts
        if any(
            part.casefold() in PROVENANCE_ONLY_THEORY_PATH_PARTS
            for part in relative_parts[:-1]
        ):
            continue
        # Local indexes route readers; recovered root files are compatibility
        # pointers. Neither is a current theory body requiring a fresh review.
        if path.name.upper().startswith("INDEX_") or "RECOVERED" in path.stem.upper():
            continue
        current.append(str(path.relative_to(root)).replace("\\", "/"))
    return sorted(current)


def theory_paths_at_baseline(
    baseline: dict[str, Any],
    theory_directory: str,
) -> set[str]:
    """Load the complete, frozen theory path inventory used to detect additions."""
    manifest = baseline.get("theory_path_baseline")
    if not isinstance(manifest, dict):
        raise ReasoningRegressionGateError(
            "theory_path_baseline manifest is required; refusing an unbounded current-file scan"
        )

    source_commit = manifest.get("source_commit")
    paths = manifest.get("paths")
    if not _nonempty(source_commit):
        raise ReasoningRegressionGateError(
            "theory_path_baseline requires a non-empty source_commit"
        )
    if not isinstance(paths, list):
        raise ReasoningRegressionGateError("theory_path_baseline.paths must be a list")
    if manifest.get("path_count") != len(paths):
        raise ReasoningRegressionGateError(
            "theory_path_baseline.path_count does not match its paths"
        )
    if any(
        not _nonempty(path)
        or "\\" in path
        or not path.startswith(f"{theory_directory}/")
        or not path.endswith(".md")
        or ".." in Path(path).parts
        for path in paths
    ):
        raise ReasoningRegressionGateError(
            "theory_path_baseline contains an invalid repository-relative theory path"
        )
    if len(paths) != len(set(paths)):
        raise ReasoningRegressionGateError("theory_path_baseline contains duplicate paths")
    if paths != sorted(paths):
        raise ReasoningRegressionGateError("theory_path_baseline.paths must be sorted")
    return set(paths)


def required_current_reviews(
    root: Path,
    baseline: dict[str, Any],
) -> dict[str, str]:
    policy = baseline["policy"]
    guarded: dict[str, str] = baseline.get("guarded_blobs", {})
    required: dict[str, str] = {}

    if policy.get("all_new_theory_requires_current_review", False):
        baseline_paths = theory_paths_at_baseline(baseline, policy["theory_directory"])
        for artifact in current_theory_files(root, policy["theory_directory"]):
            if artifact not in baseline_paths:
                required[artifact] = git_blob_sha(root / artifact)

    if policy.get("changed_guarded_artifact_requires_current_review", False):
        for artifact, baseline_sha in guarded.items():
            path = root / artifact
            if not path.exists():
                raise ReasoningRegressionGateError(
                    f"guarded artifact missing: {artifact}"
                )
            current_sha = git_blob_sha(path)
            if current_sha != baseline_sha:
                required[artifact] = current_sha

    return required


def validate_required_reviews(
    required: dict[str, str],
    reviews: Iterable[dict[str, Any]],
) -> None:
    by_artifact: dict[str, list[dict[str, Any]]] = {}
    for review in reviews:
        by_artifact.setdefault(review["artifact"], []).append(review)

    missing: list[str] = []
    for artifact, current_sha in sorted(required.items()):
        candidates = [
            r for r in by_artifact.get(artifact, [])
            if r.get("artifact_git_blob_sha") == current_sha
            and r.get("schema_version") == REVIEW_SCHEMA_CURRENT
            and r.get("decision") in PROMOTABLE
        ]
        if not candidates:
            missing.append(f"{artifact}@{current_sha}")

    if missing:
        raise ReasoningRegressionGateError(
            "current promotable RRG review required for: " + ", ".join(missing)
        )


def validate_repository(root: Path) -> dict[str, Any]:
    kernel_path = root / "governance" / "RRG_CANONICAL_KERNEL_v0_1_2026-09-18.json"
    baseline_path = root / "governance" / "RRG_BASELINE_v0_1_2026-09-18.json"
    challenge_path = root / "experiments" / "035_reasoning_regression_gate" / "challenge_cases.json"

    kernel = _load(kernel_path)
    baseline = _load(baseline_path)
    challenges = _load(challenge_path)

    label_map = invariant_label_map(kernel)
    validate_challenges(challenges, label_map)

    review_dir = root / baseline["policy"]["review_directory"]
    reviews = load_reviews(review_dir, kernel=kernel, label_map=label_map)
    required = required_current_reviews(root, baseline)
    validate_required_reviews(required, reviews)

    return {
        "kernel_invariants": len(kernel["invariants"]),
        "challenge_cases": len(challenges["cases"]),
        "review_records": len(reviews),
        "artifacts_requiring_current_review": sorted(required),
        "status": "PASS",
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate Project Intersection reasoning regression gate.")
    parser.add_argument("--root", default=".")
    parser.add_argument("--json", action="store_true", dest="as_json")
    args = parser.parse_args()

    report = validate_repository(Path(args.root).resolve())
    if args.as_json:
        print(json.dumps(report, indent=2, sort_keys=True))
    else:
        print(
            "RRG PASS: "
            f"invariants={report['kernel_invariants']} "
            f"challenges={report['challenge_cases']} "
            f"reviews={report['review_records']} "
            f"required_current_reviews={len(report['artifacts_requiring_current_review'])}"
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
