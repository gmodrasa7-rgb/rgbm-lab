import tempfile
import unittest
from pathlib import Path

from recursive_research_engine import (
    RecursiveResearchEngine,
    add_hidden_stakeholder,
    detect_goodhart,
    example_evaluator,
    example_seed,
    promote_scale,
)


class RecursiveResearchEngineTests(unittest.TestCase):
    def test_state_id_changes_after_mutation(self):
        parent = example_seed()
        child = add_hidden_stakeholder(parent)
        self.assertNotEqual(parent.state_id, child.state_id)
        self.assertEqual(child.parent_id, parent.state_id)

    def test_hidden_stakeholder_adds_metric_and_kill_test(self):
        child = add_hidden_stakeholder(example_seed())
        self.assertIn("third_party_harm", child.metrics)
        self.assertTrue(any("third-party harm" in test for test in child.kill_tests))

    def test_scale_promotion_is_monotonic(self):
        seed = example_seed()
        promoted = promote_scale(seed)
        self.assertEqual(promoted.scale_stage, "S1_systematic_sweep")
        self.assertEqual(promoted.parent_id, seed.state_id)

    def test_default_mutations_do_not_silently_remove_kill_tests(self):
        seed = example_seed()
        engine = RecursiveResearchEngine(example_evaluator)
        for child in engine.mutate(seed):
            if child.mutation != "simplify_model":
                self.assertGreaterEqual(len(child.kill_tests), len(seed.kill_tests))

    def test_recursive_run_records_killed_and_surviving_lineage(self):
        with tempfile.TemporaryDirectory() as tmp:
            lineage = Path(tmp) / "lineage.jsonl"
            engine = RecursiveResearchEngine(
                example_evaluator,
                beam_width=3,
                min_improvement=0.01,
                lineage_path=lineage,
            )
            survivors = engine.run([example_seed()], generations=2, promote_every=1)
            self.assertTrue(lineage.exists())
            self.assertGreater(len(engine.lineage), 0)
            self.assertLessEqual(len(survivors), 3)
            self.assertTrue(any(entry.parent_id is not None for entry in engine.lineage))


if __name__ == "__main__":
    unittest.main()
