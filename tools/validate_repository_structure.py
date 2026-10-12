from __future__ import annotations

from dataclasses import dataclass
import json
from pathlib import Path
import re
from typing import Iterable


REQUIRED_NAVIGATION_FILES = (
    "docs/index/REPOSITORY_ROLE_INDEX_v0_3_KO.md",
    "docs/index/FULL_PATH_INDEX_v0_1_KO.md",
    "state/REPOSITORY_CLASSIFICATION_v0_3.json",
    "state/REPOSITORY_OPERATING_MANIFEST_v1.json",
    "docs/index/WHERE_TO_EDIT_KO.md",
    "docs/index/MASTER_REPOSITORY_TOC_v1_KO.md",
    "AGENTS.md",
    "START_HERE_KO.md",
    "README_KO.md",
    "README_EN.md",
    "README.md",
    "RESEARCH_MAP_KO.md",
    "RESEARCH_MAP_EN.md",
    "theory/INDEX_KO.md",
    "theory/INDEX_EN.md",
    "experiments/INDEX_KO.md",
    "experiments/INDEX_EN.md",
    "governance/INDEX_KO.md",
    "governance/INDEX_EN.md",
    "docs/INDEX_KO.md",
    "docs/INDEX_EN.md",
    "research/private/INDEX_KO.md",
    "research/private/INDEX_EN.md",
    "state/REPOSITORY_NAVIGATION_v0_1.json",
    "state/EXPERIMENT_REGISTRY_v0_1.json",
    "state/PRIVATE_RESEARCH_REGISTRY_v0_1.json",
    "state/DOCS_REGISTRY_v0_1.json",
    "state/THEORY_VERSION_REGISTRY_v0_1.json",
    "state/PATH_ALIAS_REGISTRY_v0_1.json",
)

REQUIRED_LOCAL_INDEXES = (
    "theory/INDEX_KO.md", "research/INDEX_KO.md", "experiments/INDEX_KO.md",
    "edge_cases/INDEX_KO.md", "reviews/INDEX_KO.md", "audits/INDEX_KO.md",
    "governance/INDEX_KO.md", "engine/INDEX_KO.md", "runtime/INDEX_KO.md",
    "tests/INDEX_KO.md", "tools/INDEX_KO.md", "state/INDEX_KO.md",
    "docs/INDEX_KO.md", "references/INDEX_KO.md", "public/INDEX_KO.md",
    "adapters/INDEX_KO.md",
)

IGNORED_RUNTIME_DIRS = {
    ".git", ".pytest_cache", "__pycache__", ".mypy_cache", ".ruff_cache",
    ".venv", "venv", "node_modules", "dist", "build", "htmlcov",
}
IGNORED_RUNTIME_FILES = {".DS_Store", ".coverage", "coverage.xml"}


NUMBERED_EXPERIMENT_RE = re.compile(r"^(\d{3})_(.+)$")


@dataclass(frozen=True)
class StructureIssue:
    code: str
    message: str


def _load_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def _numbered_experiment_dirs(root: Path) -> dict[str, list[str]]:
    experiment_root = root / "experiments"
    grouped: dict[str, list[str]] = {}
    if not experiment_root.is_dir():
        return grouped

    for child in experiment_root.iterdir():
        if not child.is_dir():
            continue
        match = NUMBERED_EXPERIMENT_RE.match(child.name)
        if not match:
            continue
        number, slug = match.groups()
        grouped.setdefault(number, []).append(slug)
    return grouped


def validate_repository_structure(root: Path) -> tuple[StructureIssue, ...]:
    root = root.resolve()
    issues: list[StructureIssue] = []

    for rel in REQUIRED_NAVIGATION_FILES:
        if not (root / rel).is_file():
            issues.append(
                StructureIssue(
                    "MISSING_NAVIGATION_FILE",
                    f"required navigation file missing: {rel}",
                )
            )

    for rel in REQUIRED_LOCAL_INDEXES:
        if not (root / rel).is_file():
            issues.append(
                StructureIssue(
                    "MISSING_LOCAL_INDEX",
                    f"required local index missing: {rel}",
                )
            )

    manifest_path = root / "state" / "REPOSITORY_OPERATING_MANIFEST_v1.json"
    if manifest_path.is_file():
        manifest = _load_json(manifest_path)

        def check_manifest_path(label: str, rel: object) -> None:
            if not isinstance(rel, str) or not rel or "<" in rel:
                return
            if not rel.endswith((".md", ".json", ".py", ".yaml", ".yml")):
                return
            if not (root / rel).is_file():
                issues.append(
                    StructureIssue(
                        "BROKEN_OPERATING_MANIFEST_PATH",
                        f"{label} points to missing path: {rel}",
                    )
                )

        for label, rel in manifest.get("primary_entrypoints", {}).items():
            check_manifest_path(f"primary_entrypoints.{label}", rel)
        for label, rel in manifest.get("special_registries", {}).items():
            check_manifest_path(f"special_registries.{label}", rel)
        for label, rel in manifest.get("local_indexes", {}).items():
            check_manifest_path(f"local_indexes.{label}", rel)

        def check_nested_manifest_paths(prefix: str, value: object) -> None:
            if isinstance(value, str):
                check_manifest_path(prefix, value)
            elif isinstance(value, dict):
                for key, child in value.items():
                    check_nested_manifest_paths(f"{prefix}.{key}", child)

        check_nested_manifest_paths("sub_indexes", manifest.get("sub_indexes", {}))

        declared_index_paths: set[str] = set()
        for rel in manifest.get("local_indexes", {}).values():
            if isinstance(rel, str):
                declared_index_paths.add(rel)

        def collect_nested_index_paths(value: object) -> None:
            if isinstance(value, str):
                declared_index_paths.add(value)
            elif isinstance(value, dict):
                for child in value.values():
                    collect_nested_index_paths(child)

        collect_nested_index_paths(manifest.get("sub_indexes", {}))

        actual_index_paths = {
            path.relative_to(root).as_posix()
            for path in root.rglob("INDEX_KO.md")
            if not any(part in IGNORED_RUNTIME_DIRS for part in path.relative_to(root).parts)
        }
        for rel in sorted(actual_index_paths - declared_index_paths):
            issues.append(
                StructureIssue(
                    "UNMAPPED_LOCAL_INDEX",
                    f"INDEX_KO.md exists but is not mapped in operating manifest: {rel}",
                )
            )
        for rel in sorted(declared_index_paths - actual_index_paths):
            issues.append(
                StructureIssue(
                    "STALE_MANIFEST_INDEX",
                    f"operating manifest maps a missing INDEX_KO.md: {rel}",
                )
            )

        zones = manifest.get("zones", {})
        if not isinstance(zones, dict):
            issues.append(
                StructureIssue(
                    "INVALID_OPERATING_MANIFEST_ZONES",
                    "operating manifest zones must be a mapping",
                )
            )
        else:
            for zone, spec in zones.items():
                if not isinstance(spec, dict):
                    issues.append(
                        StructureIssue(
                            "INVALID_OPERATING_MANIFEST_ZONE",
                            f"zone definition must be a mapping: {zone}",
                        )
                    )
                    continue
                check_manifest_path(f"zones.{zone}.index", spec.get("index"))
                for rel in spec.get("coupled_state", []):
                    check_manifest_path(f"zones.{zone}.coupled_state", rel)

        required_recipes = {
            "edit_existing_content",
            "add_theory",
            "add_experiment",
            "add_supporting_doc",
            "move_or_archive",
            "change_semantic_status",
        }
        recipes = manifest.get("change_recipes", {})
        if not isinstance(recipes, dict):
            issues.append(
                StructureIssue(
                    "INVALID_CHANGE_RECIPES",
                    "operating manifest change_recipes must be a mapping",
                )
            )
        else:
            missing_recipes = sorted(required_recipes - set(recipes))
            for name in missing_recipes:
                issues.append(
                    StructureIssue(
                        "MISSING_CHANGE_RECIPE",
                        f"operating manifest missing change recipe: {name}",
                    )
                )

        branch_authority = manifest.get("branch_authority", {})
        if not isinstance(branch_authority, dict) or branch_authority.get("canonical_branch") != "main":
            issues.append(
                StructureIssue(
                    "INVALID_CANONICAL_BRANCH_AUTHORITY",
                    "operating manifest must declare main as canonical branch",
                )
            )

    classification_path = root / "state" / "REPOSITORY_CLASSIFICATION_v0_3.json"
    universal_core = (
        "START_HERE_KO.md",
        "AGENTS.md",
        "docs/index/MASTER_REPOSITORY_TOC_v1_KO.md",
        "docs/index/WHERE_TO_EDIT_KO.md",
        "state/REPOSITORY_OPERATING_MANIFEST_v1.json",
    )
    if classification_path.is_file():
        classification = _load_json(classification_path)
        classification_entries = [
            entry for entry in classification.get("entries", [])
            if isinstance(entry, dict) and isinstance(entry.get("path"), str)
        ]
        registered_list = [entry["path"] for entry in classification_entries]
        registered_paths = set(registered_list)

        for rel in universal_core:
            if rel not in registered_paths:
                issues.append(
                    StructureIssue(
                        "UNREGISTERED_UNIVERSAL_CORE",
                        f"universal navigation path missing from classification: {rel}",
                    )
                )

        if len(registered_list) != len(registered_paths):
            issues.append(
                StructureIssue(
                    "DUPLICATE_CLASSIFICATION_PATH",
                    "repository classification contains duplicate path entries",
                )
            )

        actual_paths: set[str] = set()
        for candidate in root.rglob("*"):
            if not candidate.is_file():
                continue
            rel_path = candidate.relative_to(root)
            if any(part in IGNORED_RUNTIME_DIRS for part in rel_path.parts):
                continue
            if candidate.name in IGNORED_RUNTIME_FILES:
                continue
            actual_paths.add(rel_path.as_posix())

        for rel in sorted(actual_paths - registered_paths):
            issues.append(
                StructureIssue(
                    "UNREGISTERED_CLASSIFICATION_PATH",
                    f"repository file missing from classification: {rel}",
                )
            )
        for rel in sorted(registered_paths - actual_paths):
            issues.append(
                StructureIssue(
                    "STALE_CLASSIFICATION_PATH",
                    f"classification points to missing repository file: {rel}",
                )
            )

        full_path_index = root / "docs" / "index" / "FULL_PATH_INDEX_v0_1_KO.md"
        if full_path_index.is_file():
            full_path_text = full_path_index.read_text(encoding="utf-8")
            listed_list = re.findall(
                r"^- `([^`]+)`$",
                full_path_text,
                flags=re.MULTILINE,
            )
            listed_paths = set(listed_list)

            if len(listed_list) != len(listed_paths):
                issues.append(
                    StructureIssue(
                        "DUPLICATE_FULL_PATH_INDEX_PATH",
                        "full path index contains duplicate path entries",
                    )
                )

            for rel in sorted(actual_paths - listed_paths):
                issues.append(
                    StructureIssue(
                        "MISSING_FULL_PATH_INDEX_PATH",
                        f"repository file missing from full path index: {rel}",
                    )
                )
            for rel in sorted(listed_paths - actual_paths):
                issues.append(
                    StructureIssue(
                        "STALE_FULL_PATH_INDEX_PATH",
                        f"full path index points to missing repository file: {rel}",
                    )
                )

    # Korean is the live canonical language. Unsuffixed files may remain for
    # compatibility, but must not silently become a second English body.
    if classification_path.is_file():
        classification = _load_json(classification_path)
        entry_by_path = {
            entry.get("path"): entry
            for entry in classification.get("entries", [])
            if isinstance(entry, dict) and isinstance(entry.get("path"), str)
        }
        explicit_operational_mirrors = {
            ".github/pull_request_template.md",
        }
        for rel, entry in sorted(entry_by_path.items()):
            if not rel.endswith(".md") or rel.endswith(("_KO.md", "_EN.md")):
                continue
            base = rel[:-3]
            ko_rel = base + "_KO.md"
            en_rel = base + "_EN.md"
            root_path = root / rel
            ko_path = root / ko_rel
            en_path = root / en_rel
            if not (root_path.is_file() and ko_path.is_file() and en_path.is_file()):
                continue

            root_text = root_path.read_text(encoding="utf-8")
            en_text = en_path.read_text(encoding="utf-8")
            secondary_role = str(entry.get("secondary_role", ""))

            if (
                rel not in explicit_operational_mirrors
                and str(entry.get("primary_class", "")) != "PROVENANCE_ARCHIVE"
                and root_text == en_text
            ):
                issues.append(
                    StructureIssue(
                        "UNSUFFIXED_EN_DUPLICATE_BODY",
                        f"unsuffixed body duplicates EN despite KO sibling: {rel}",
                    )
                )

            if (
                "독립 본문 정본이 아니다." in root_text
                and "POINTER" not in secondary_role.upper()
            ):
                issues.append(
                    StructureIssue(
                        "UNSUFFIXED_POINTER_ROLE_MISMATCH",
                        f"compatibility pointer lacks pointer role classification: {rel}",
                    )
                )

    start_here = root / "START_HERE_KO.md"
    agents = root / "AGENTS.md"
    if start_here.is_file():
        text = start_here.read_text(encoding="utf-8")
        for required in (
            "docs/index/MASTER_REPOSITORY_TOC_v1_KO.md",
            "docs/index/WHERE_TO_EDIT_KO.md",
            "state/REPOSITORY_OPERATING_MANIFEST_v1.json",
        ):
            if required not in text:
                issues.append(
                    StructureIssue(
                        "UNIVERSAL_ENTRYPOINT_DRIFT",
                        f"START_HERE_KO.md does not reference required entrypoint: {required}",
                    )
                )
    if agents.is_file():
        text = agents.read_text(encoding="utf-8")
        for required in (
            "START_HERE_KO.md",
            "docs/index/WHERE_TO_EDIT_KO.md",
            "state/REPOSITORY_OPERATING_MANIFEST_v1.json",
        ):
            if required not in text:
                issues.append(
                    StructureIssue(
                        "UNIVERSAL_ENTRYPOINT_DRIFT",
                        f"AGENTS.md does not reference required entrypoint: {required}",
                    )
                )

    navigation_path = root / "state" / "REPOSITORY_NAVIGATION_v0_1.json"
    navigation = _load_json(navigation_path) if navigation_path.is_file() else {}
    readme_ko = root / "README_KO.md"
    readme_root = root / "README.md"
    if readme_ko.is_file() and readme_root.is_file():
        mode = navigation.get("root_readme_mode", "mirror_ko")
        root_text = readme_root.read_text(encoding="utf-8")
        valid = root_text == readme_ko.read_text(encoding="utf-8")
        if mode == "bilingual_pointer":
            targets = re.findall(r"\]\(([^)]+)\)", root_text)
            valid = all(
                any(target.split("#", 1)[0] == name for target in targets)
                and (root / name).is_file()
                for name in ("README_KO.md", "README_EN.md")
            )
        elif mode != "mirror_ko":
            valid = False
        if not valid:
            issues.append(StructureIssue(
                "ROOT_README_DRIFT",
                f"README.md violates declared root_readme_mode: {mode}",
            ))

    navigation_path = root / "state" / "REPOSITORY_NAVIGATION_v0_1.json"
    if navigation_path.is_file():
        nav = _load_json(navigation_path)
        entrypoints = nav.get("entrypoints", {})
        for lang in ("ko", "en"):
            for rel in entrypoints.get(lang, []):
                if not (root / rel).is_file():
                    issues.append(
                        StructureIssue(
                            "BROKEN_NAV_ENTRYPOINT",
                            f"{lang} navigation entrypoint does not exist: {rel}",
                        )
                    )

        sub_indexes = nav.get("sub_indexes", {})
        for group, value in sub_indexes.items():
            if not isinstance(value, dict):
                issues.append(
                    StructureIssue(
                        "INVALID_SUB_INDEX",
                        f"sub-index definition must be a mapping: {group}",
                    )
                )
                continue
            for label, rel in value.items():
                if isinstance(rel, str) and rel.endswith((".md", ".json")):
                    if not (root / rel).is_file():
                        issues.append(
                            StructureIssue(
                                "BROKEN_SUB_INDEX",
                                f"{group}.{label} points to missing file: {rel}",
                            )
                        )

    experiment_registry_path = root / "state" / "EXPERIMENT_REGISTRY_v0_1.json"
    if experiment_registry_path.is_file():
        registry = _load_json(experiment_registry_path)
        entries = registry.get("entries", [])
        registered_paths = {
            str(entry.get("path", "")).rstrip("/")
            for entry in entries
            if isinstance(entry, dict)
        }

        grouped = _numbered_experiment_dirs(root)
        for number, slugs in grouped.items():
            for slug in slugs:
                path = f"experiments/{number}_{slug}"
                if path not in registered_paths:
                    issues.append(
                        StructureIssue(
                            "UNREGISTERED_EXPERIMENT",
                            f"numbered experiment missing from registry: {path}",
                        )
                    )

            if len(slugs) > 1:
                expected_uids = {
                    f"E{number}:{slug}"
                    for slug in slugs
                }
                declared = {
                    str(uid)
                    for collision in registry.get("collisions", [])
                    if collision.get("legacy_numeric_id") == f"E{number}"
                    for uid in collision.get("uids", [])
                }
                if declared != expected_uids:
                    issues.append(
                        StructureIssue(
                            "EXPERIMENT_COLLISION_REGISTRY_MISMATCH",
                            f"E{number} collision registry mismatch: expected={sorted(expected_uids)} "
                            f"declared={sorted(declared)}",
                        )
                    )

    private_registry_path = root / "state" / "PRIVATE_RESEARCH_REGISTRY_v0_1.json"
    if private_registry_path.is_file():
        registry = _load_json(private_registry_path)
        for artifact in registry.get("artifacts", []):
            rel = artifact.get("path")
            if isinstance(rel, str) and rel and not (root / rel).is_file():
                issues.append(
                    StructureIssue(
                        "MISSING_PRIVATE_ARTIFACT",
                        f"private registry points to missing artifact: {rel}",
                    )
                )

    docs_registry_path = root / "state" / "DOCS_REGISTRY_v0_1.json"
    if docs_registry_path.is_file():
        registry = _load_json(docs_registry_path)
        categories = registry.get("categories", {})
        for category, spec in categories.items():
            if not isinstance(spec, dict):
                issues.append(
                    StructureIssue(
                        "INVALID_DOCS_CATEGORY",
                        f"docs category must be a mapping: {category}",
                    )
                )
                continue
            for rel in spec.get("artifacts", []):
                if not isinstance(rel, str) or not (root / rel).is_file():
                    issues.append(
                        StructureIssue(
                            "MISSING_CLASSIFIED_DOC",
                            f"docs registry points to missing artifact: {rel}",
                        )
                    )

    theory_registry_path = root / "state" / "THEORY_VERSION_REGISTRY_v0_1.json"
    if theory_registry_path.is_file():
        registry = _load_json(theory_registry_path)
        for family, spec in registry.get("current_entrypoints", {}).items():
            if not isinstance(spec, dict):
                issues.append(
                    StructureIssue(
                        "INVALID_THEORY_ENTRYPOINT",
                        f"theory entrypoint must be a mapping: {family}",
                    )
                )
                continue
            # 메타데이터는 경로가 아니다. 알 수 없는 필드는 계속 엄격히 검사한다.
            # Metadata is not a path; unknown fields still receive strict checks.
            metadata_fields = {"status", "attack_branch", "experiment", "upstream_of", "lineage"}
            for lang, rel in spec.items():
                if lang in metadata_fields:
                    if not isinstance(rel, str) or not rel:
                        issues.append(StructureIssue(
                            "INVALID_THEORY_METADATA", f"{family}.{lang} must be a nonempty string",
                        ))
                    continue
                # Current pointers are scalar paths; legacy/archive may be arrays.
                # Validate every referenced path instead of misreading the list as a path.
                rels = rel if isinstance(rel, list) else [rel]
                if not rels:
                    issues.append(StructureIssue(
                        "INVALID_THEORY_REFERENCE",
                        f"{family}.{lang} has an empty path list",
                    ))
                for item in rels:
                    if not isinstance(item, str) or not (root / item).is_file():
                        issues.append(StructureIssue(
                            "MISSING_CURRENT_THEORY" if isinstance(rel, str) else "BROKEN_THEORY_REFERENCE",
                            f"{family}.{lang} points to missing path: {item!r}",
                        ))
        for rel in registry.get("archived_bodies", []):
            if not isinstance(rel, str) or not (root / rel).is_file():
                issues.append(
                    StructureIssue(
                        "MISSING_ARCHIVED_THEORY",
                        f"theory registry points to missing archived body: {rel}",
                    )
                )

    alias_registry_path = root / "state" / "PATH_ALIAS_REGISTRY_v0_1.json"
    if alias_registry_path.is_file():
        registry = _load_json(alias_registry_path)
        seen_legacy: set[str] = set()
        for alias in registry.get("aliases", []):
            if not isinstance(alias, dict):
                issues.append(
                    StructureIssue(
                        "INVALID_PATH_ALIAS",
                        "path alias entry must be a mapping",
                    )
                )
                continue
            legacy = alias.get("legacy_path")
            if not isinstance(legacy, str) or not legacy:
                issues.append(
                    StructureIssue(
                        "INVALID_PATH_ALIAS",
                        f"path alias has invalid legacy_path: {legacy!r}",
                    )
                )
                continue
            if legacy in seen_legacy:
                issues.append(
                    StructureIssue(
                        "DUPLICATE_PATH_ALIAS",
                        f"legacy path appears more than once: {legacy}",
                    )
                )
            seen_legacy.add(legacy)

            if not (root / legacy).is_file():
                issues.append(
                    StructureIssue(
                        "MISSING_LEGACY_POINTER",
                        f"legacy compatibility path missing: {legacy}",
                    )
                )

            target = alias.get("target_path")
            if isinstance(target, str) and target and not (root / target).is_file():
                issues.append(
                    StructureIssue(
                        "BROKEN_PATH_ALIAS",
                        f"legacy path {legacy} points to missing local target: {target}",
                    )
                )

    canonical_repositories = root / "CANONICAL_REPOSITORIES_KO.md"
    if canonical_repositories.is_file():
        text = canonical_repositories.read_text(encoding="utf-8")
        if "OCP_v0_13_KO.md" in text or "OCP_v0_13_EN.md" in text:
            issues.append(
                StructureIssue(
                    "STALE_OCP_CANON_POINTER",
                    "canonical repository map still points to OCP v0.13",
                )
            )
        # Keep the minimum accepted generation while allowing newer canonical versions.
        # OCP is maintained in a separate repository and currently points to v0.15.
        korean = {int(v) for v in re.findall(r"OCP_v0_(\\d+)_KO\\.md", text)}
        english = {int(v) for v in re.findall(r"OCP_v0_(\\d+)_EN\\.md", text)}
        if not (korean and english and max(korean) == max(english) and max(korean) >= 14):
            issues.append(
                StructureIssue(
                    "INVALID_OCP_CANONICAL_POINTER",
                    "canonical repository map must point to paired KO/EN OCP v0.14+",
                )
            )

    return tuple(issues)


def assert_repository_structure(root: Path) -> None:
    issues = validate_repository_structure(root)
    if issues:
        rendered = "\n".join(f"[{item.code}] {item.message}" for item in issues)
        raise RuntimeError("repository structure validation failed:\n" + rendered)


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(
        description="Validate Project Intersection repository structure and navigation."
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="emit machine-readable JSON instead of human-readable text",
    )
    args = parser.parse_args()

    root = Path(__file__).resolve().parents[1]
    issues = validate_repository_structure(root)

    if args.json:
        print(json.dumps(
            {
                "status": "PASS" if not issues else "FAIL",
                "issue_count": len(issues),
                "issues": [
                    {"code": item.code, "message": item.message}
                    for item in issues
                ],
            },
            ensure_ascii=False,
            indent=2,
        ))
    elif issues:
        print("repository structure: FAIL")
        for item in issues:
            print(f"[{item.code}] {item.message}")
    else:
        print("repository structure: PASS")

    raise SystemExit(1 if issues else 0)
