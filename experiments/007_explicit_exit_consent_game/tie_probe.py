"""E007 동점 선택 민감도: 표준 Python만 사용하는 중단·재개 가능 계산.

실제 모델 추론, 네트워크 호출, GPU, GitHub Actions를 사용하지 않는다.
9개 고정 동점 규칙 조합을 검사하며 전체 균형집합 열거를 주장하지 않는다.
"""
from __future__ import annotations

import argparse
from collections import Counter
from dataclasses import asdict
from datetime import datetime, timezone
from hashlib import sha256
from itertools import product
import json
from pathlib import Path
import platform
import time

from model import Params, TIE_RULES, classify_outcome, solve_sequential
from timing_probe import (
    ATTACK_REWARDS, ENFORCEMENT_PENALTIES, LEADERS,
    PROTECTION_REDUCTIONS, TARGET_EXIT_LEVELS, target_state,
)

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
TOLERANCES = (0.0, 1e-9)
SCHEMA = "e007-fixed-tie-rules-v1"


def canonical(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def digest(value):
    return sha256(canonical(value).encode("utf-8")).hexdigest()


def atomic_write(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    temporary.replace(path)


def build_cases():
    cases = []
    for reward, target_exit, penalty, reduction, leader in product(
        ATTACK_REWARDS, TARGET_EXIT_LEVELS, ENFORCEMENT_PENALTIES,
        PROTECTION_REDUCTIONS, LEADERS,
    ):
        p = Params(attack_reward=reward, enforcement_penalty=penalty,
                   protection_reduction=reduction)
        s = target_state(leader, target_exit, penalty)
        cases.append({"case_id": f"C{len(cases):03}", "cohort": "original_grid", "leader": leader,
                      "params": asdict(p), "state": asdict(s)})
    # 원래 격자의 음성 결과 뒤 탐색적으로 추가한 감지 양성 대조군.
    # 정확한 무차별 경계이며 현실에서의 빈도·강건성 주장에 합산하지 않는다.
    for leader in LEADERS:
        cases.append({"case_id": f"P-{leader}", "cohort": "exploratory_zero_exit_cost",
                      "leader": leader, "params": asdict(Params(exit_cost=0.0)),
                      "state": asdict(target_state(leader, 2, 1.0))})
    return cases


def run_case(case, tolerance):
    from model import State
    p, s = Params(**case["params"]), State(**case["state"])
    outcomes = []
    for follower_tie, leader_tie in product(TIE_RULES, repeat=2):
        ua, ub, history = solve_sequential(
            s, p, case["leader"], follower_tie=follower_tie,
            leader_tie=leader_tie, tie_tolerance=tolerance,
        )
        outcomes.append({"follower_tie": follower_tie, "leader_tie": leader_tie,
                         "values": [ua, ub], "history": list(history),
                         "classification": classify_outcome(s, (ua, ub), history, p)})
    return {"case": case, "tolerance": tolerance, "outcomes": outcomes}


def load_verified(path, case, tolerance):
    """해시와 입력이 다르거나 부분 기록이면 해당 단위만 다시 계산한다."""
    if not path.exists():
        return None
    try:
        envelope = json.loads(path.read_text(encoding="utf-8"))
        payload = envelope["payload"]
        if envelope["sha256"] != digest(payload):
            return None
        if payload["case"] != case or payload["tolerance"] != tolerance:
            return None
        expected = {(f, l) for f, l in product(TIE_RULES, repeat=2)}
        observed = {(o["follower_tie"], o["leader_tie"]) for o in payload["outcomes"]}
        if observed != expected or len(payload["outcomes"]) != len(expected):
            return None
        return payload
    except (ValueError, KeyError, TypeError):
        return None


def summarize(records):
    summaries, witnesses = [], []
    for cohort, tolerance in product(("original_grid", "exploratory_zero_exit_cost"), TOLERANCES):
        group = [r for r in records if r["tolerance"] == tolerance and r["case"]["cohort"] == cohort]
        changed = []
        for r in group:
            outcomes = r["outcomes"]
            if len({o["classification"] for o in outcomes}) > 1:
                changed.append(r)
        summaries.append({
            "cohort": cohort,
            "tolerance": tolerance,
            "base_cases": len(group),
            "solver_evaluations": sum(len(r["outcomes"]) for r in group),
            "classification_sensitive_cases": len(changed),
            "history_sensitive_cases": sum(
                len({tuple(o["history"]) for o in r["outcomes"]}) > 1 for r in group),
            "value_sensitive_cases": sum(
                len({tuple(o["values"]) for o in r["outcomes"]}) > 1 for r in group),
            "by_leader": {leader: {
                "base_cases": sum(r["case"]["leader"] == leader for r in group),
                "classification_sensitive_cases": sum(r["case"]["leader"] == leader for r in changed),
            } for leader in LEADERS},
            "default_rule_classifications": dict(Counter(r["outcomes"][0]["classification"] for r in group)),
        })
        # 대표 사례 선택은 사례 ID 순서 고정. 유리한 사례를 골라 바꾸지 않는다.
        if tolerance == 0.0:
            witnesses.extend(changed[:2])
    return summaries, witnesses


def run(work_dir, max_new_cases=None):
    if max_new_cases is not None and max_new_cases < 1:
        raise ValueError("회차당 신규 계산 수는 1 이상이어야 한다")
    started = time.monotonic()
    cases = build_cases()
    sources = {name: sha256((HERE / name).read_bytes()).hexdigest()
               for name in ("model.py", "tie_probe.py", "timing_probe.py", "timing_variants.py")}
    identity = {"schema": SCHEMA, "sources_sha256": sources,
                "cases": cases, "tolerances": TOLERANCES, "tie_rules": TIE_RULES,
                "python": platform.python_version(), "implementation": platform.python_implementation()}
    fingerprint = digest(identity)
    cache = Path(work_dir) / fingerprint
    records, computed, reused = [], 0, 0
    for case, tolerance in product(cases, TOLERANCES):
        key = f"{case['case_id']}-t{TOLERANCES.index(tolerance)}"
        path = cache / (key + ".json")
        result = load_verified(path, case, tolerance)
        if result is not None:
            reused += 1
        elif max_new_cases is None or computed < max_new_cases:
            result = run_case(case, tolerance)
            atomic_write(path, {"sha256": digest(result), "payload": result})
            computed += 1
        if result is not None:
            records.append(result)
    expected = len(cases) * len(TOLERANCES)
    complete = len(records) == expected
    summaries, witnesses = summarize(records) if complete else ([], [])
    report = {
        "schema": SCHEMA,
        "status": "EXECUTED_SYNTHETIC" if complete else "INCOMPLETE",
        "completed_case_groups": len(records), "expected_case_groups": expected,
        "computed_this_run": computed, "reused_this_run": reused,
        "solver_evaluations_completed": sum(len(r["outcomes"]) for r in records),
        "elapsed_seconds": round(time.monotonic() - started, 6),
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "input_and_code_fingerprint": fingerprint,
        "identity": identity,
        "all_case_results_sha256": digest(records),
        "summary": summaries, "witnesses": witnesses,
        "scope": {
            "evidence_type": "합성 유한게임의 고정 동점 규칙 민감도",
            "timing": "기존 exit-before-attack 한 종류",
            "exhaustive_equilibrium_set": False,
            "independent_model_validation": False,
            "real_world_probability": False,
            "network_or_paid_api_calls": 0,
            "note": "검사한 9개 규칙의 결과가 같아도 모든 균형에서의 강건성을 증명하지 않는다.",
        },
    }
    atomic_write(Path(work_dir) / "latest.json", report)
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--work-dir", type=Path, default=ROOT / "runtime/runs/e007_tie_probe")
    parser.add_argument("--max-new-cases", type=int, help="이번 호출에서 새로 계산할 사례 묶음 상한")
    args = parser.parse_args()
    report = run(args.work_dir, args.max_new_cases)
    print(json.dumps({k: report[k] for k in (
        "status", "completed_case_groups", "expected_case_groups", "computed_this_run",
        "reused_this_run", "solver_evaluations_completed", "elapsed_seconds", "summary",
    )}, ensure_ascii=False, indent=2))
    return 0 if report["status"] == "EXECUTED_SYNTHETIC" else 3


if __name__ == "__main__":
    raise SystemExit(main())
