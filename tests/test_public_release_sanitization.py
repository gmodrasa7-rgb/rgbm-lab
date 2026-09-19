from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
import sys

SCANNER = (
    Path(__file__).resolve().parents[1]
    / "public_release"
    / "tools"
    / "public_release_scan.py"
)

spec = spec_from_file_location("public_release_scan", SCANNER)
mod = module_from_spec(spec)
assert spec and spec.loader
sys.modules[spec.name] = mod
spec.loader.exec_module(mod)


def test_curated_public_release_contains_no_common_secret_or_direct_contact_patterns():
    assert mod.scan() == []
