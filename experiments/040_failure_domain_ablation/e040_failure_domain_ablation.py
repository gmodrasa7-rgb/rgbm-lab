from __future__ import annotations

import random


def run(*, seed: int = 20260919, n: int = 100000, branches: int = 5,
        capture_p: float = 0.15, base_error: float = 0.15) -> dict[str, float]:
    """Ablate controller plurality from failure-domain independence.

    All treatments have the same branch count, base error, and marginal capture
    probability. Capture forces an affected branch to the wrong answer.

    B: one shared controller/failure domain: one capture event affects all branches.
    D: multiple controllers/failure domains: capture events are independent by branch.
    E: one nominal controller with genuinely isolated internal failure domains:
       capture events are independent by branch, exactly as in D.

    Therefore D>B can be caused by failure-domain independence, while D=E kills
    the inference that nominal controller plurality itself is necessary in this model.
    """
    rng = random.Random(seed)
    correct = {"B_shared_domain": 0, "D_multi_domain": 0, "E_central_isolated_domains": 0}

    for _ in range(n):
        truth = 1 if rng.random() < 0.5 else -1

        shared_capture = rng.random() < capture_p
        d_capture = [rng.random() < capture_p for _ in range(branches)]
        # Paired capture pattern: E and D differ only in nominal controller plurality.
        e_capture = d_capture

        base_wrong = [rng.random() < base_error for _ in range(branches)]

        for name, captures in (
            ("B_shared_domain", [shared_capture] * branches),
            ("D_multi_domain", d_capture),
            ("E_central_isolated_domains", e_capture),
        ):
            votes = []
            for j in range(branches):
                wrong = captures[j] or base_wrong[j]
                votes.append(-truth if wrong else truth)
            pred = 1 if sum(votes) >= 0 else -1
            correct[name] += int(pred == truth)

    return {k: v / n for k, v in correct.items()}


def classify(results: dict[str, float], *, equivalence_margin: float = 0.002,
             minimum_domain_gain: float = 0.03) -> str:
    b = results["B_shared_domain"]
    d = results["D_multi_domain"]
    e = results["E_central_isolated_domains"]
    if d - b >= minimum_domain_gain and abs(d - e) <= equivalence_margin:
        return "KILL_NOMINAL_AGENCY_CAUSE_KEEP_FAILURE_DOMAIN_HYPOTHESIS"
    return "UNRESOLVED"


if __name__ == "__main__":
    import json
    r = run()
    print(json.dumps({"results": r, "classification": classify(r)}, indent=2))
