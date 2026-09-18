import importlib.util
from pathlib import Path
import sys

import pytest

ROOT = Path(__file__).resolve().parents[1]
PATH = ROOT / "experiments" / "027_founder_dependence_null" / "build_identity_free_pack.py"
spec = importlib.util.spec_from_file_location("e027_blind_pack", PATH)
mod = importlib.util.module_from_spec(spec)
assert spec.loader is not None
sys.modules[spec.name] = mod
spec.loader.exec_module(mod)


def test_source_manifest_excludes_private_funding_and_career_surfaces():
    for path in mod.SOURCE_PATHS:
        mod.validate_source_path(path)
        assert not path.startswith("research/private/")
        assert not path.startswith("funding/")
        assert not path.startswith("career/")


def test_builder_rejects_email_and_repository_identity_leaks(tmp_path):
    f = tmp_path / "safe.md"
    f.write_text("contact: person@example.com\n", encoding="utf-8")
    with pytest.raises(ValueError, match="identity-leak"):
        mod.build_pack(tmp_path, ("safe.md",))

    f.write_text("https://github.com/example/private-repo", encoding="utf-8")
    with pytest.raises(ValueError, match="identity-leak"):
        mod.build_pack(tmp_path, ("safe.md",))


def test_builder_rejects_private_source_path(tmp_path):
    with pytest.raises(ValueError, match="forbidden"):
        mod.validate_source_path("research/private/secret.md")


def test_current_repository_builds_identity_free_pack():
    pack = mod.build_pack(ROOT)
    assert "Identity-Free Scientific Reviewer Pack" in pack
    assert "Reviewer instructions" in pack
    assert not mod.scan_identity_leaks(pack)
    for path in mod.SOURCE_PATHS:
        assert Path(path).name in pack


def test_pack_contains_kill_and_counterexample_surfaces():
    pack = mod.build_pack(ROOT).lower()
    assert "kill" in pack
    assert "counterexample" in pack
    assert "external" in pack
    assert "reproduc" in pack
