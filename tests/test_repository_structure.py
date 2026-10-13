from __future__ import annotations

import json
from pathlib import Path
import shutil
import sys

import pytest

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from tools.validate_repository_structure import (  # noqa: E402
    validate_repository_structure,
)


def codes(issues):
    return {issue.code for issue in issues}


def test_current_repository_navigation_structure_is_internally_consistent():
    issues = validate_repository_structure(ROOT)
    assert issues == ()

    # Regression: internal Korean working canon != English/Korean public publication order.
    # Keep the founder's Korean source priority even when English is printed first.
    agent_rule = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
    manifest = json.loads(
        (ROOT / "state/REPOSITORY_OPERATING_MANIFEST_v1.json").read_text(encoding="utf-8")
    )
    language = manifest["canonical_language"]
    assert language["research_working_language"] == "ko"
    assert language["publication_original_order"] == ["en", "ko"]
    assert language["original_contribution_language"] == "ko"
    assert language["translation_must_not_change_provenance"] is True
    assert language["publication_policy"] == "governance/CANONICAL_LANGUAGE_POLICY_v0_3_KO.md"
    assert "영어 원본1 + 한국어 원본2의 동등한 전문" in agent_rule
    assert "HOLD_LANGUAGE_GATE" in agent_rule
    assert "한국어 최신 current가 정본이다." not in agent_rule


def test_current_edit_guide_preserves_public_bilingual_canon_and_historical_snapshot():
    """A stale human navigation snapshot and an internal KO rule must not silently supersede current publication rules."""
    guide = (ROOT / "docs/index/WHERE_TO_EDIT_KO.md").read_text(encoding="utf-8")
    toc = (ROOT / "docs/index/MASTER_REPOSITORY_TOC_v1_KO.md").read_text(encoding="utf-8")
    assert "영어 원본1 + 한국어 원본2의 동등한 전문" in guide
    assert "HOLD_LANGUAGE_GATE" in guide
    assert "영어는 실제 외부 필요가 있을 때만" not in guide
    assert "한국어 current artifact만 수정한다." not in guide
    assert "역사적 구조검사 스냅샷 — 2026-10-02" in toc
    assert "2026-10-13 현재 파일 수 또는 현재 경로 무결성의 증거가 아니다." in toc
    assert "## 현재 검증 체크포인트 — 2026-10-02" not in toc


def test_validator_detects_root_readme_drift(tmp_path):
    shutil.copytree(ROOT, tmp_path / "repo", dirs_exist_ok=True)
    repo = tmp_path / "repo"
    (repo / "README.md").write_text("drift", encoding="utf-8")

    assert "ROOT_README_DRIFT" in codes(validate_repository_structure(repo))


def test_validator_detects_unregistered_numbered_experiment(tmp_path):
    shutil.copytree(ROOT, tmp_path / "repo", dirs_exist_ok=True)
    repo = tmp_path / "repo"
    (repo / "experiments" / "777_unregistered_case").mkdir(parents=True)

    assert "UNREGISTERED_EXPERIMENT" in codes(validate_repository_structure(repo))


def test_validator_detects_collision_registry_mismatch(tmp_path):
    shutil.copytree(ROOT, tmp_path / "repo", dirs_exist_ok=True)
    repo = tmp_path / "repo"

    path = repo / "state" / "EXPERIMENT_REGISTRY_v0_1.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    for collision in data["collisions"]:
        if collision["legacy_numeric_id"] == "E022":
            collision["uids"] = ["E022:wrong"]
    path.write_text(json.dumps(data, indent=2), encoding="utf-8")

    assert "EXPERIMENT_COLLISION_REGISTRY_MISMATCH" in codes(
        validate_repository_structure(repo)
    )


def test_validator_detects_missing_private_artifact(tmp_path):
    shutil.copytree(ROOT, tmp_path / "repo", dirs_exist_ok=True)
    repo = tmp_path / "repo"

    path = repo / "state" / "PRIVATE_RESEARCH_REGISTRY_v0_1.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    data["artifacts"][0]["path"] = "research/private/missing.md"
    path.write_text(json.dumps(data, indent=2), encoding="utf-8")

    assert "MISSING_PRIVATE_ARTIFACT" in codes(validate_repository_structure(repo))


def test_validator_detects_stale_ocp_pointer(tmp_path):
    shutil.copytree(ROOT, tmp_path / "repo", dirs_exist_ok=True)
    repo = tmp_path / "repo"

    path = repo / "CANONICAL_REPOSITORIES_KO.md"
    text = path.read_text(encoding="utf-8").replace(
        "OCP_v0_15_KO.md",
        "OCP_v0_13_KO.md",
    ).replace(
        "OCP_v0_15_EN.md",
        "OCP_v0_13_EN.md",
    )
    path.write_text(text, encoding="utf-8")

    assert "STALE_OCP_CANON_POINTER" in codes(validate_repository_structure(repo))


def test_validator_detects_missing_classified_doc(tmp_path):
    shutil.copytree(ROOT, tmp_path / "repo", dirs_exist_ok=True)
    repo = tmp_path / "repo"

    path = repo / "state" / "DOCS_REGISTRY_v0_1.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    data["categories"]["literature"]["artifacts"][0] = "docs/literature/missing.md"
    path.write_text(json.dumps(data, indent=2), encoding="utf-8")

    assert "MISSING_CLASSIFIED_DOC" in codes(validate_repository_structure(repo))


def test_validator_detects_missing_current_theory_entrypoint(tmp_path):
    shutil.copytree(ROOT, tmp_path / "repo", dirs_exist_ok=True)
    repo = tmp_path / "repo"

    path = repo / "state" / "THEORY_VERSION_REGISTRY_v0_1.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    data["current_entrypoints"]["final_purpose"]["ko"] = "theory/missing.md"
    path.write_text(json.dumps(data, indent=2), encoding="utf-8")

    assert "MISSING_CURRENT_THEORY" in codes(validate_repository_structure(repo))


def test_theory_legacy_path_list_is_checked_without_false_missing(tmp_path):
    repo = tmp_path / "repo"
    shutil.copytree(ROOT, repo)
    registry = repo / "state/THEORY_VERSION_REGISTRY_v0_1.json"
    data = json.loads(registry.read_text(encoding="utf-8"))
    assert isinstance(data["current_entrypoints"]["final_purpose"]["legacy_ko"], list)
    assert "MISSING_CURRENT_THEORY" not in codes(validate_repository_structure(repo))
    data["current_entrypoints"]["final_purpose"]["legacy_ko"].append(
        "theory/DOES_NOT_EXIST_KO.md"
    )
    registry.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
    assert "BROKEN_THEORY_REFERENCE" in codes(validate_repository_structure(repo))


def test_validator_detects_missing_archived_theory_body(tmp_path):
    shutil.copytree(ROOT, tmp_path / "repo", dirs_exist_ok=True)
    repo = tmp_path / "repo"

    path = repo / "state" / "THEORY_VERSION_REGISTRY_v0_1.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    data["archived_bodies"][0] = "theory/archive/superseded/missing.md"
    path.write_text(json.dumps(data, indent=2), encoding="utf-8")

    assert "MISSING_ARCHIVED_THEORY" in codes(validate_repository_structure(repo))


def test_validator_detects_broken_local_path_alias(tmp_path):
    shutil.copytree(ROOT, tmp_path / "repo", dirs_exist_ok=True)
    repo = tmp_path / "repo"

    path = repo / "state" / "PATH_ALIAS_REGISTRY_v0_1.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    local_alias = next(item for item in data["aliases"] if "target_path" in item)
    local_alias["target_path"] = "docs/missing-target.md"
    path.write_text(json.dumps(data, indent=2), encoding="utf-8")

    assert "BROKEN_PATH_ALIAS" in codes(validate_repository_structure(repo))


def test_validator_detects_missing_legacy_pointer(tmp_path):
    shutil.copytree(ROOT, tmp_path / "repo", dirs_exist_ok=True)
    repo = tmp_path / "repo"

    path = repo / "state" / "PATH_ALIAS_REGISTRY_v0_1.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    local_alias = next(item for item in data["aliases"] if "target_path" in item)
    legacy = repo / local_alias["legacy_path"]
    legacy.unlink()

    assert "MISSING_LEGACY_POINTER" in codes(validate_repository_structure(repo))


def test_metadata_is_not_treated_as_a_file(tmp_path):
    repo = tmp_path / "repo"
    shutil.copytree(ROOT, repo)
    path = repo / "state/THEORY_VERSION_REGISTRY_v0_1.json"
    data = json.loads(path.read_text())
    data["current_entrypoints"]["final_purpose"].update({
        "status": "HOLD", "experiment": "E043:example",
        "attack_branch": "BR-017", "upstream_of": "another_theory", "lineage": "RECOVERED",
    })
    path.write_text(json.dumps(data))
    assert validate_repository_structure(repo) == ()


def test_missing_nonlanguage_reference_still_fails(tmp_path):
    repo = tmp_path / "repo"
    shutil.copytree(ROOT, repo)
    path = repo / "state/THEORY_VERSION_REGISTRY_v0_1.json"
    data = json.loads(path.read_text())
    data["current_entrypoints"]["final_purpose"]["claim_registry"] = "state/missing.json"
    path.write_text(json.dumps(data))
    assert "MISSING_CURRENT_THEORY" in codes(validate_repository_structure(repo))


@pytest.mark.parametrize("target", ["README_KO.md", "README_EN.md"])
def test_pointer_requires_both_language_links(tmp_path, target):
    repo = tmp_path / "repo"
    shutil.copytree(ROOT, repo)
    path = repo / "README.md"
    path.write_text(path.read_text().replace("](" + target, "](missing.md"))
    assert "ROOT_README_DRIFT" in codes(validate_repository_structure(repo))


def test_mirror_mode_remains_strict(tmp_path):
    repo = tmp_path / "repo"
    shutil.copytree(ROOT, repo)
    path = repo / "state/REPOSITORY_NAVIGATION_v0_1.json"
    data = json.loads(path.read_text())
    data["root_readme_mode"] = "mirror_ko"
    path.write_text(json.dumps(data))
    assert "ROOT_README_DRIFT" in codes(validate_repository_structure(repo))
    (repo / "README.md").write_text((repo / "README_KO.md").read_text())
    assert validate_repository_structure(repo) == ()


def test_validator_detects_missing_universal_entrypoint(tmp_path):
    repo = tmp_path / "repo"
    shutil.copytree(ROOT, repo)
    (repo / "START_HERE_KO.md").unlink()
    assert "MISSING_NAVIGATION_FILE" in codes(validate_repository_structure(repo))


def test_validator_detects_broken_operating_manifest_path(tmp_path):
    repo = tmp_path / "repo"
    shutil.copytree(ROOT, repo)
    path = repo / "state/REPOSITORY_OPERATING_MANIFEST_v1.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    data["primary_entrypoints"]["semantic_map"] = "docs/index/missing.md"
    path.write_text(json.dumps(data, indent=2), encoding="utf-8")
    assert "BROKEN_OPERATING_MANIFEST_PATH" in codes(
        validate_repository_structure(repo)
    )


def test_validator_detects_unregistered_universal_core(tmp_path):
    repo = tmp_path / "repo"
    shutil.copytree(ROOT, repo)
    path = repo / "state/REPOSITORY_CLASSIFICATION_v0_3.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    data["entries"] = [
        item for item in data["entries"]
        if item.get("path") != "START_HERE_KO.md"
    ]
    path.write_text(json.dumps(data, indent=2), encoding="utf-8")
    assert "UNREGISTERED_UNIVERSAL_CORE" in codes(
        validate_repository_structure(repo)
    )


def test_validator_detects_missing_local_index(tmp_path):
    repo = tmp_path / "repo"
    shutil.copytree(ROOT, repo)
    (repo / "engine/INDEX_KO.md").unlink()
    assert "MISSING_LOCAL_INDEX" in codes(validate_repository_structure(repo))


def test_validator_detects_unregistered_classification_path(tmp_path):
    repo = tmp_path / "repo"
    shutil.copytree(ROOT, repo)
    (repo / "research/UNREGISTERED_TMP_KO.md").write_text(
        "# temporary\n", encoding="utf-8"
    )
    assert "UNREGISTERED_CLASSIFICATION_PATH" in codes(
        validate_repository_structure(repo)
    )


def test_validator_detects_stale_classification_path(tmp_path):
    repo = tmp_path / "repo"
    shutil.copytree(ROOT, repo)
    path = repo / "state/REPOSITORY_CLASSIFICATION_v0_3.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    data["entries"].append({
        "path": "research/MISSING_STALE_ENTRY_KO.md",
        "primary_class": "RESEARCH_DESIGN",
        "secondary_role": "TEST_ONLY",
    })
    path.write_text(json.dumps(data, indent=2), encoding="utf-8")
    assert "STALE_CLASSIFICATION_PATH" in codes(
        validate_repository_structure(repo)
    )


def test_validator_detects_unsuffixed_english_body_duplicate(tmp_path):
    repo = tmp_path / "repo"
    shutil.copytree(ROOT, repo)
    target = repo / "experiments/001_independent_node_option_value/README.md"
    english = repo / "experiments/001_independent_node_option_value/README_EN.md"
    target.write_text(english.read_text(encoding="utf-8"), encoding="utf-8")
    assert "UNSUFFIXED_EN_DUPLICATE_BODY" in codes(
        validate_repository_structure(repo)
    )


def test_validator_detects_unsuffixed_pointer_role_drift(tmp_path):
    repo = tmp_path / "repo"
    shutil.copytree(ROOT, repo)
    path = repo / "state/REPOSITORY_CLASSIFICATION_v0_3.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    target = next(
        item for item in data["entries"]
        if item.get("path") == "experiments/001_independent_node_option_value/README.md"
    )
    target["secondary_role"] = "EXPERIMENT_ARTIFACT"
    path.write_text(json.dumps(data, indent=2), encoding="utf-8")
    assert "UNSUFFIXED_POINTER_ROLE_MISMATCH" in codes(
        validate_repository_structure(repo)
    )

def test_validator_detects_broken_zone_index(tmp_path):
    repo = tmp_path / "repo"
    shutil.copytree(ROOT, repo)
    path = repo / "state/REPOSITORY_OPERATING_MANIFEST_v1.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    data["zones"]["theory"]["index"] = "theory/MISSING_INDEX_KO.md"
    path.write_text(json.dumps(data, indent=2), encoding="utf-8")
    assert "BROKEN_OPERATING_MANIFEST_PATH" in codes(
        validate_repository_structure(repo)
    )


def test_validator_detects_missing_change_recipe(tmp_path):
    repo = tmp_path / "repo"
    shutil.copytree(ROOT, repo)
    path = repo / "state/REPOSITORY_OPERATING_MANIFEST_v1.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    data["change_recipes"].pop("add_experiment")
    path.write_text(json.dumps(data, indent=2), encoding="utf-8")
    assert "MISSING_CHANGE_RECIPE" in codes(
        validate_repository_structure(repo)
    )


def test_validator_detects_non_main_canonical_branch(tmp_path):
    repo = tmp_path / "repo"
    shutil.copytree(ROOT, repo)
    path = repo / "state/REPOSITORY_OPERATING_MANIFEST_v1.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    data["branch_authority"]["canonical_branch"] = "feature/example"
    path.write_text(json.dumps(data, indent=2), encoding="utf-8")
    assert "INVALID_CANONICAL_BRANCH_AUTHORITY" in codes(
        validate_repository_structure(repo)
    )

def test_validator_detects_unmapped_local_index(tmp_path):
    repo = tmp_path / "repo"
    shutil.copytree(ROOT, repo)
    new_dir = repo / "research" / "new_subarea"
    new_dir.mkdir(parents=True)
    (new_dir / "INDEX_KO.md").write_text("# new index\n", encoding="utf-8")
    classification = repo / "state/REPOSITORY_CLASSIFICATION_v0_3.json"
    data = json.loads(classification.read_text(encoding="utf-8"))
    data["entries"].append({
        "path": "research/new_subarea/INDEX_KO.md",
        "primary_class": "NAVIGATION_CORE",
        "secondary_role": "SUBINDEX",
    })
    classification.write_text(json.dumps(data, indent=2), encoding="utf-8")
    assert "UNMAPPED_LOCAL_INDEX" in codes(
        validate_repository_structure(repo)
    )


def test_validator_detects_missing_full_path_index_path(tmp_path):
    repo = tmp_path / "repo"
    shutil.copytree(ROOT, repo)
    path = repo / "docs/index/FULL_PATH_INDEX_v0_1_KO.md"
    text = path.read_text(encoding="utf-8")
    text = text.replace("- `START_HERE_KO.md`\n", "", 1)
    path.write_text(text, encoding="utf-8")
    assert "MISSING_FULL_PATH_INDEX_PATH" in codes(
        validate_repository_structure(repo)
    )


def test_validator_detects_stale_full_path_index_path(tmp_path):
    repo = tmp_path / "repo"
    shutil.copytree(ROOT, repo)
    path = repo / "docs/index/FULL_PATH_INDEX_v0_1_KO.md"
    with path.open("a", encoding="utf-8") as handle:
        handle.write("\n- `research/DOES_NOT_EXIST_KO.md`\n")
    assert "STALE_FULL_PATH_INDEX_PATH" in codes(
        validate_repository_structure(repo)
    )
