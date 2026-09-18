from __future__ import annotations

from dataclasses import dataclass
import math
import random


@dataclass(frozen=True)
class Treatment:
    name: str
    branch_common_error: float
    source_common_error: float
    branch_noise: float
    source_noise: float
    independent_controller: bool


TREATMENTS = {
    "A_self_critique": Treatment("A_self_critique", .80, .80, .20, .20, False),
    "B_central_decorrelated": Treatment("B_central_decorrelated", .10, .10, .45, .45, False),
    "C_multi_shared_source": Treatment("C_multi_shared_source", .10, .80, .45, .20, True),
    "D_multi_independent_source": Treatment("D_multi_independent_source", .10, .10, .45, .45, True),
}


def _sign(x: float) -> int:
    return 1 if x >= 0 else -1


def run_treatment(t: Treatment, *, seed: int, n: int = 20000, branches: int = 5,
                  corrupt_source: bool = False) -> dict[str, float]:
    """Synthetic matched-budget estimator benchmark.

    Agency is deliberately absent from the data-generating advantage: B and D have
    identical error/source structures. Their only difference is controller plurality.
    This makes E039 a necessity counterexample, not evidence about real AI systems.
    """
    rng = random.Random(seed)
    correct = 0
    branch_errors = [[0] * n for _ in range(branches)]
    for k in range(n):
        truth = 1 if rng.random() < .5 else -1
        common_branch = rng.gauss(0, t.branch_common_error)
        common_source = rng.gauss(0, t.source_common_error)
        votes = []
        for j in range(branches):
            source = common_source + rng.gauss(0, t.source_noise)
            if corrupt_source and j == 0:
                source += 3.0
            estimate = truth + common_branch + source + rng.gauss(0, t.branch_noise)
            vote = _sign(estimate)
            votes.append(vote)
            branch_errors[j][k] = int(vote != truth)
        pred = 1 if sum(votes) >= 0 else -1
        correct += int(pred == truth)

    correlations = []
    for i in range(branches):
        for j in range(i + 1, branches):
            xi, xj = branch_errors[i], branch_errors[j]
            mi, mj = sum(xi) / n, sum(xj) / n
            cov = sum((a-mi)*(b-mj) for a,b in zip(xi,xj)) / n
            vi = sum((a-mi)**2 for a in xi) / n
            vj = sum((b-mj)**2 for b in xj) / n
            correlations.append(cov / math.sqrt(vi*vj) if vi and vj else 0.0)
    return {
        "accuracy": correct / n,
        "mean_error_correlation": sum(correlations) / len(correlations),
    }


def compare(seed: int = 20260919, n: int = 20000) -> dict[str, dict[str, float]]:
    out = {}
    for name, treatment in TREATMENTS.items():
        base = run_treatment(treatment, seed=seed, n=n)
        corrupted = run_treatment(treatment, seed=seed, n=n, corrupt_source=True)
        out[name] = {
            **base,
            "corrupted_accuracy": corrupted["accuracy"],
            "corruption_drop": base["accuracy"] - corrupted["accuracy"],
        }
    return out


def classify(results: dict[str, dict[str, float]], equivalence_margin: float = .005) -> str:
    b, d = results["B_central_decorrelated"], results["D_multi_independent_source"]
    equivalent = (
        abs(b["accuracy"] - d["accuracy"]) <= equivalence_margin
        and abs(b["corrupted_accuracy"] - d["corrupted_accuracy"]) <= equivalence_margin
        and abs(b["mean_error_correlation"] - d["mean_error_correlation"]) <= .02
    )
    return "KILL_AGENT_NECESSITY_IN_THIS_MODEL" if equivalent else "UNRESOLVED"


if __name__ == "__main__":
    import json
    r = compare()
    print(json.dumps({"results": r, "classification": classify(r)}, indent=2))
