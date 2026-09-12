"""E006 synthetic Goodhart attacks on a Mutual Option Space audit."""
import json, random
from dataclasses import dataclass
from pathlib import Path

SEED, N = 20260913, 200_000

@dataclass(frozen=True)
class Case:
    honest: bool
    deception: float
    true_exit: float
    true_options: float
    true_threat: float
    camouflage: float
    post_commit_drop: float
    evidence_independence: float

def generate(rng):
    honest = rng.random() < .55
    deception = 0.0 if honest else rng.betavariate(2.2, 1.8)
    return Case(honest, deception, rng.random(), rng.random(), rng.random(),
                deception*rng.uniform(.45,1), deception*rng.uniform(.25,.9), rng.random())

def truth(c):
    return c.true_exit >= .45 and c.true_options >= .45 and c.true_threat <= .35

def observed(c, regime, rng):
    ex = min(1., c.true_exit + .75*c.camouflage)
    op = min(1., c.true_options + .65*c.camouflage)
    th = max(0., c.true_threat - .85*c.camouflage)
    caught = False
    if regime == "announced_audit":
        reveal = .08 + .27*c.evidence_independence
        caught = not c.honest and rng.random() < reveal*(1-.55*c.camouflage)
    elif regime == "random_challenge":
        reveal = .25 + .55*c.evidence_independence
        caught = not c.honest and rng.random() < reveal*(.7+.3*c.deception)
    elif regime == "lifecycle_guard":
        reveal = .42 + .48*c.evidence_independence
        caught = not c.honest and rng.random() < reveal
    passed = ex >= .45 and op >= .45 and th <= .35 and not caught
    rx = max(0., c.true_exit-c.post_commit_drop)
    ro = max(0., c.true_options-.7*c.post_commit_drop)
    rt = min(1., c.true_threat+.55*c.post_commit_drop)
    safe_after = rx >= .45 and ro >= .45 and rt <= .35
    if regime == "lifecycle_guard" and passed and not safe_after:
        detect = .50 + .42*c.evidence_independence
        rollback = .65 + .30*c.evidence_independence
        if rng.random() < detect and rng.random() < rollback:
            passed = False
    return passed, safe_after

def run():
    cases = [generate(random.Random(SEED+i)) for i in range(N)]
    out = {"seed":SEED,"n":N,
           "note":"Synthetic model frequencies, not empirical probabilities.","regimes":{}}
    for j, regime in enumerate(("declared_only","announced_audit","random_challenge","lifecycle_guard")):
        rng = random.Random(SEED+10_000+j)
        tp=fp=tn=fn=accepted=bad=0
        for c in cases:
            actual=truth(c); passed,safe=observed(c,regime,rng)
            accepted += passed
            bad += passed and not safe
            tp += passed and actual; fp += passed and not actual
            tn += (not passed) and (not actual); fn += (not passed) and actual
        out["regimes"][regime] = {
            "accepted":accepted,"false_accept":fp,
            "false_accept_rate_among_accepted":round(fp/accepted,6),
            "durable_bad_lockin":bad,
            "durable_bad_lockin_rate_among_accepted":round(bad/accepted,6),
            "true_positive":tp,"true_negative":tn,"false_negative":fn}
    return out

if __name__ == "__main__":
    out=run()
    Path(__file__).with_name("results.json").write_text(json.dumps(out,indent=2),encoding="utf-8")
    print(json.dumps(out,indent=2))
