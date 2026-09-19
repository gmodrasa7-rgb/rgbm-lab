import importlib.util
import json
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "public_release" / "benchmark" / "e041_history_compression" / "run.py"
EXPECTED = ROOT / "public_release" / "benchmark" / "e041_history_compression" / "EXPECTED_OUTPUT.json"

spec = importlib.util.spec_from_file_location("public_e041", SCRIPT)
mod = importlib.util.module_from_spec(spec)
assert spec and spec.loader
sys.modules[spec.name] = mod
spec.loader.exec_module(mod)


def test_public_e041_matches_pinned_expected_output():
    expected = json.loads(EXPECTED.read_text(encoding="utf-8"))
    assert mod.run() == expected
