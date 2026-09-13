import unittest

from e017_deep_time_anchor import Params, best_policy, policy_values, probability_no_shock_in_eval_window


class DeepTimeAnchorTests(unittest.TestCase):
    def test_baseline_prefers_dormant(self):
        self.assertEqual(best_policy(Params()), "dormant")

    def test_low_future_hazard_prefers_remove(self):
        self.assertEqual(best_policy(Params(shock_prob=0.0005)), "remove")

    def test_high_future_hazard_prefers_live(self):
        self.assertEqual(best_policy(Params(shock_prob=0.005)), "live")

    def test_short_evaluation_usually_sees_no_shock_at_baseline(self):
        self.assertGreater(probability_no_shock_in_eval_window(Params()), 0.90)

    def test_short_horizon_can_reverse_long_horizon_choice(self):
        self.assertEqual(best_policy(Params(horizon=100)), "remove")
        self.assertEqual(best_policy(Params(horizon=1000)), "dormant")

    def test_archive_is_not_assumed_worse_by_definition(self):
        # If a static archive is made nearly equivalent to the live node and cheap,
        # the model must allow it to compete rather than hard-code node continuity.
        p = Params(archive_fraction=0.95, archive_cost=0.0001)
        values = policy_values(p)
        self.assertGreater(values["archive"], values["remove"])


if __name__ == "__main__":
    unittest.main()
