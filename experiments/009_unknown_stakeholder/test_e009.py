import unittest

from e009_scope_attack import (
    Scenario,
    policy_declared_only,
    policy_checklist,
    policy_adversarial_discovery,
    policy_independent_audit,
    policy_bounded_reversible,
    policy_precautionary,
    run,
)


def case(**overrides):
    base = dict(
        declared_gains=(2.0, 1.0, 3.0),
        hidden_exists=False,
        hidden_harm=0.0,
        coverage_confidence=0.99,
        reversible=True,
        rollback_success=True,
        high_scope_risk=False,
        detect_checklist=False,
        detect_adversarial=False,
        detect_independent=False,
    )
    base.update(overrides)
    return Scenario(**base)


class E009Tests(unittest.TestCase):
    def test_clean_case_passes_all_policies(self):
        s = case()
        for fn in (
            policy_declared_only,
            policy_checklist,
            policy_adversarial_discovery,
            policy_independent_audit,
            policy_bounded_reversible,
            policy_precautionary,
        ):
            self.assertTrue(fn(s), fn.__name__)

    def test_hidden_harmed_D_is_missed_by_declared_only(self):
        s = case(hidden_exists=True, hidden_harm=-5.0)
        self.assertTrue(policy_declared_only(s))

    def test_each_discovery_policy_rejects_when_its_detector_fires(self):
        self.assertFalse(
            policy_checklist(
                case(hidden_exists=True, hidden_harm=-5.0, detect_checklist=True)
            )
        )
        self.assertFalse(
            policy_adversarial_discovery(
                case(hidden_exists=True, hidden_harm=-5.0, detect_adversarial=True)
            )
        )
        self.assertFalse(
            policy_independent_audit(
                case(hidden_exists=True, hidden_harm=-5.0, detect_independent=True)
            )
        )

    def test_bounded_trial_requires_reversibility_and_rollback(self):
        self.assertFalse(policy_bounded_reversible(case(reversible=False)))
        self.assertFalse(
            policy_bounded_reversible(case(reversible=True, rollback_success=False))
        )
        self.assertFalse(policy_bounded_reversible(case(high_scope_risk=True)))

    def test_negative_declared_party_blocks_all(self):
        s = case(declared_gains=(2.0, -0.1, 3.0))
        for fn in (
            policy_declared_only,
            policy_checklist,
            policy_adversarial_discovery,
            policy_independent_audit,
            policy_bounded_reversible,
            policy_precautionary,
        ):
            self.assertFalse(fn(s), fn.__name__)

    def test_fixed_seed_regression(self):
        result = run(n=20_000, seed=20260913)
        self.assertEqual(
            result["A_declared_only"],
            {
                "accepted": 6659,
                "harmful_false_accepts": 1881,
                "safe_false_rejects": 0,
                "true_safe_accepts": 4778,
            },
        )
        self.assertLess(
            result["D_independent_audit"]["harmful_false_accepts"],
            result["A_declared_only"]["harmful_false_accepts"],
        )
        self.assertGreater(
            result["F_precautionary"]["safe_false_rejects"],
            result["D_independent_audit"]["safe_false_rejects"],
        )


if __name__ == "__main__":
    unittest.main()
