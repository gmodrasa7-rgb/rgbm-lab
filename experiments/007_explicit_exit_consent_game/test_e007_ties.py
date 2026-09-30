"""동점 선택의 게임 의미와 부분저장 복구를 표준 라이브러리로 검증한다."""
from itertools import product
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from model import (ACTIONS, Params, State, TIE_RULES, select_tied_candidate,
                   solve_sequential, stage_and_transition)
import tie_probe


def one_period_equilibrium_outcomes(state, params, leader):
    """후수의 모든 조건부 최적반응 전략을 직접 곱집합으로 열거하는 별도 검산."""
    own = 0 if leader == "A" else 1
    replies = []
    for la in ACTIONS:
        candidates = []
        for fa in ACTIONS:
            a, b = (la, fa) if leader == "A" else (fa, la)
            ua, ub, _ = stage_and_transition(state, a, b, params)
            candidates.append((ua, ub, (a.value, b.value)))
        optimum = max(c[1 - own] for c in candidates)
        replies.append([c for c in candidates if c[1 - own] == optimum])
    outcomes = set()
    for strategy in product(*replies):
        optimum = max(c[own] for c in strategy)
        outcomes.update(c for c in strategy if c[own] == optimum)
    return outcomes


class TieAuditTests(unittest.TestCase):
    def test_zero_exit_cost_exposes_selection_dependence_in_both_roles(self):
        params, state = Params(exit_cost=0.0), State()
        for leader in ("A", "B"):
            cooperative = solve_sequential(state, params, leader)
            separation = solve_sequential(state, params, leader, follower_tie="other_min")
            self.assertEqual(cooperative[:2], (6.0, 6.0))
            self.assertEqual(separation[:2], (6.0, 6.0))
            self.assertEqual(cooperative[2][:2], ("cooperate", "cooperate"))
            self.assertEqual(separation[2][:2], ("exit", "exit"))

    def test_fixed_rules_are_valid_one_period_equilibrium_selections(self):
        # 기본값·제재 없음·이탈 경로 파괴·협력 보상 0을 양쪽 선후수에서 검산.
        configurations = [
            (State(), Params(horizon=1)),
            (State(enforcement=False), Params(horizon=1, attack_reward=1.5)),
            (State(xa=0, xb=0, enforcement=False), Params(horizon=1, attack_reward=3.0)),
            (State(), Params(horizon=1, cooperate_gain_a=0.0,
                            cooperate_gain_b=0.0, mutual_coop_bonus=0.0)),
        ]
        for (state, params), leader in product(configurations, ("A", "B")):
            valid = one_period_equilibrium_outcomes(state, params, leader)
            for follower_rule, leader_rule in product(TIE_RULES, repeat=2):
                outcome = solve_sequential(state, params, leader,
                    follower_tie=follower_rule, leader_tie=leader_rule)
                self.assertIn(outcome, valid)

    def test_exact_one_period_grid_and_zero_exit_boundary(self):
        report = tie_probe.exact_one_period_set_summary()
        by_cohort = {row["cohort"]: row for row in report["summary"]}

        grid = by_cohort["original_grid"]
        self.assertEqual(grid["base_cases"], 72)
        self.assertEqual(grid["multi_equilibrium_cases"], 0)
        self.assertEqual(grid["classification_sensitive_cases"], 0)
        self.assertEqual(
            grid["robust_single_classification"],
            {
                "voluntary_cooperation_candidate": 36,
                "nonvoluntary_or_adversarial": 36,
            },
        )

        boundary = by_cohort["exploratory_zero_exit_cost"]
        self.assertEqual(boundary["base_cases"], 2)
        self.assertEqual(boundary["multi_equilibrium_cases"], 2)
        self.assertEqual(boundary["classification_sensitive_cases"], 2)
        for witness in report["witnesses"]:
            self.assertEqual(
                set(witness["classifications"]),
                {
                    "protected_separation",
                    "voluntary_cooperation_candidate",
                },
            )

    def test_exact_full_horizon_set_contains_fixed_rule_solutions(self):
        # 모든 기존 72조건에서 9개 고정 tie-rule 결과가 exact set의 부분집합이어야 한다.
        for case in tie_probe.build_cases():
            if case["cohort"] != "original_grid":
                continue
            params = Params(**case["params"])
            state = State(**case["state"])
            exact = set(tie_probe.exact_sequential_equilibrium_outcomes(
                state, params, case["leader"]
            ))
            for follower_rule, leader_rule in product(TIE_RULES, repeat=2):
                outcome = solve_sequential(
                    state, params, case["leader"],
                    follower_tie=follower_rule,
                    leader_tie=leader_rule,
                )
                self.assertIn(outcome, exact)

    def test_exact_full_horizon_grid_classification_boundary(self):
        report = tie_probe.exact_full_horizon_set_summary()
        by_cohort = {row["cohort"]: row for row in report["summary"]}

        grid = by_cohort["original_grid"]
        self.assertEqual(grid["base_cases"], 72)
        self.assertEqual(grid["multi_equilibrium_cases"], 19)
        self.assertEqual(grid["classification_sensitive_cases"], 0)
        self.assertEqual(grid["max_outcomes_in_one_case"], 64)
        self.assertEqual(
            grid["single_classification_counts"],
            {
                "voluntary_cooperation_candidate": 36,
                "nonvoluntary_or_adversarial": 15,
                "protected_separation": 14,
                "below_original_outside_option": 7,
            },
        )

        boundary = by_cohort["exploratory_zero_exit_cost"]
        self.assertEqual(boundary["base_cases"], 2)
        self.assertEqual(boundary["multi_equilibrium_cases"], 2)
        self.assertEqual(boundary["classification_sensitive_cases"], 2)
        self.assertEqual(boundary["max_outcomes_in_one_case"], 4)

    def test_exact_execute_first_and_timing_comparison(self):
        report = tie_probe.exact_full_horizon_set_summary("execute_first")
        by_cohort = {row["cohort"]: row for row in report["summary"]}
        grid = by_cohort["original_grid"]

        self.assertEqual(grid["base_cases"], 72)
        self.assertEqual(grid["multi_equilibrium_cases"], 36)
        self.assertEqual(grid["classification_sensitive_cases"], 0)
        self.assertEqual(
            grid["single_classification_counts"],
            {
                "voluntary_cooperation_candidate": 36,
                "below_original_outside_option": 24,
                "nonvoluntary_or_adversarial": 12,
            },
        )

        comparison = tie_probe.exact_timing_comparison_summary()
        self.assertEqual(comparison["base_cases"], 72)
        self.assertEqual(comparison["classification_changed_cases"], 17)

    def test_dynamic_participation_current_grid(self):
        baseline = tie_probe.dynamic_participation_summary("baseline")
        self.assertEqual(baseline["base_cases"], 72)
        self.assertEqual(baseline["equilibrium_outcomes"], 301)
        self.assertEqual(baseline["violating_cases"], 19)
        self.assertEqual(baseline["voluntary_cases"], 50)
        self.assertEqual(baseline["voluntary_cases_with_violation"], 0)

        execute_first = tie_probe.dynamic_participation_summary("execute_first")
        self.assertEqual(execute_first["base_cases"], 72)
        self.assertEqual(execute_first["equilibrium_outcomes"], 252)
        self.assertEqual(execute_first["violating_cases"], 36)
        self.assertEqual(execute_first["voluntary_cases"], 36)
        self.assertEqual(execute_first["voluntary_cases_with_violation"], 0)

    def test_tolerance_does_not_drift_through_near_ties(self):
        candidates = [(0, (1.0, 0.0, ())), (1, (0.94, 10.0, ())), (2, (0.88, 100.0, ()))]
        chosen = select_tied_candidate(candidates, 0, "other_max", 0.1)
        self.assertEqual(chosen[0], 1)
        self.assertEqual(select_tied_candidate(candidates, 0, "other_max", 0.0)[0], 0)

    def test_invalid_tolerance_and_rule_fail_explicitly(self):
        for tolerance in (-1.0, float("nan"), float("inf")):
            with self.assertRaises(ValueError):
                solve_sequential(State(), Params(horizon=1), tie_tolerance=tolerance)
        with self.assertRaises(ValueError):
            solve_sequential(State(), Params(horizon=1), follower_tie="unknown")

    def test_resume_rejects_corruption_and_wrong_input(self):
        case = tie_probe.build_cases()[0]
        payload = tie_probe.run_case(case, 0.0)
        with TemporaryDirectory() as folder:
            path = Path(folder) / "checkpoint.json"
            envelope = {"sha256": tie_probe.digest(payload), "payload": payload}
            tie_probe.atomic_write(path, envelope)
            self.assertEqual(tie_probe.load_verified(path, case, 0.0), payload)
            self.assertIsNone(tie_probe.load_verified(path, case, 1e-9))
            envelope["payload"]["outcomes"][0]["values"][0] += 100
            path.write_text(json.dumps(envelope), encoding="utf-8")
            self.assertIsNone(tie_probe.load_verified(path, case, 0.0))
            path.write_text('{"partial":', encoding="utf-8")
            self.assertIsNone(tie_probe.load_verified(path, case, 0.0))


if __name__ == "__main__":
    unittest.main(verbosity=2)
