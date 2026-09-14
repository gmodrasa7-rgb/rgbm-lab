import importlib.util
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

PATH = ROOT / 'experiments' / 'vis_acs' / 'registry.py'
spec = importlib.util.spec_from_file_location('vis_acs_registry', PATH)
mod = importlib.util.module_from_spec(spec)
assert spec.loader is not None
sys.modules[spec.name] = mod
spec.loader.exec_module(mod)

from engine.benchmark_registry import BenchmarkPartition


def test_all_current_vis_acs_cases_are_explicitly_design_side():
    registry = mod.current_registry()
    assert registry.cases
    assert all(case.partition == BenchmarkPartition.PROPOSAL for case in registry.cases)


def test_no_current_case_can_be_counted_as_validation_or_external_replication():
    registry = mod.current_registry()
    validation = [c for c in registry.cases if c.partition == BenchmarkPartition.VALIDATION]
    external = [c for c in registry.cases if c.partition == BenchmarkPartition.EXTERNAL_REPLICATION]
    assert validation == []
    assert external == []


def test_pair_variants_share_lineage_so_renaming_cannot_create_fake_holdout():
    registry = mod.current_registry()
    by_id = registry.by_id()
    assert by_id['S02-001A'].lineage_id == by_id['S02-001B'].lineage_id
    assert by_id['S02-001B'].lineage_id == by_id['S02-001C'].lineage_id
    assert by_id['S03-001A'].lineage_id == by_id['S03-001D'].lineage_id
