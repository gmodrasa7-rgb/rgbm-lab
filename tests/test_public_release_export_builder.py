from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
import sys


MODULE_PATH = (
    Path(__file__).resolve().parents[1]
    / "public_release"
    / "tools"
    / "build_export.py"
)

spec = spec_from_file_location("build_public_export", MODULE_PATH)
mod = module_from_spec(spec)
assert spec and spec.loader
sys.modules[spec.name] = mod
spec.loader.exec_module(mod)


def test_export_manifest_is_nonempty_unique_and_all_files_exist():
    names = mod.manifest_files()
    assert names
    assert len(names) == len(set(names))
    for name in names:
        assert (mod.HERE / name).is_file()


def test_clean_export_contains_only_allowlisted_files(tmp_path):
    out = tmp_path / "public"
    copied = mod.build(out)
    actual = sorted(str(p.relative_to(out)) for p in out.rglob("*") if p.is_file())
    assert actual == sorted(copied)
    assert not (out / "tools").exists()
