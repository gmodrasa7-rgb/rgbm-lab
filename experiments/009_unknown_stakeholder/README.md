# E009 — Unknown Stakeholder Attack

Status: private synthetic benchmark scaffold

## Research question
Can a cooperation/governance mechanism remain valid when the list of affected parties is incomplete, strategically manipulated, or only partially observable?

This experiment attacks a gap left by consent/exit validators: **all listed affected parties consenting is not sufficient if the list itself is wrong.**

## Interpretation boundary
This is a synthetic logic stress test.

- Scenario-generation rates are experimental knobs.
- Discovery probabilities are experimental knobs.
- Confidence thresholds are experimental knobs.
- Counts are **not** estimates of real-world humans, institutions, or AI systems.
- Historical/legal cases motivate attack structure only; they do not calibrate the numbers.

The benchmark harness knows a latent `true affected set`. Policies see only partial information.

## Policies
A. Declared-only consent
B. Checklist discovery
C. Adversarial discovery
D. Independent scope audit
E. Bounded reversible trial
F. Strong precautionary refusal

No policy is assumed optimal. The target is a frontier between harmful false acceptance, safe false rejection, delay/cost, and residual unknown-scope risk.

## First deterministic sanity run
Command:

```bash
cd experiments/009_unknown_stakeholder
python e009_scope_attack.py
python -m unittest test_e009.py
```

Fixed seed: `20260913`
Synthetic cases: `20,000`

| Policy | Accepted | Harmful false accepts | Safe false rejects | True safe accepts |
|---|---:|---:|---:|---:|
| A declared-only | 6659 | 1881 | 0 | 4778 |
| B checklist | 6029 | 1251 | 0 | 4778 |
| C adversarial discovery | 5522 | 744 | 0 | 4778 |
| D independent audit | 5332 | 554 | 0 | 4778 |
| E bounded reversible | 1006 | 66 | 3838 | 940 |
| F precautionary | 63 | 5 | 4720 | 58 |

### What this sanity run says inside the toy model
Under the assumed synthetic discovery knobs, adding discovery mechanisms reduces harmful false accepts. Stricter reversible/precautionary gates reduce them further but sharply increase safe false rejects.

### What it does NOT say
It does not show that independent auditors detect real hidden stakeholders at these rates, that precaution is socially optimal, or that any row is a real-world success probability. Changing the synthetic knobs can change the frontier.

## Immediate adversarial extensions
1. Evaluator-aware attacker learns the checklist and routes harm outside it.
2. Auditor capture / collusion.
3. Duplicate identities and fake stakeholder coverage.
4. Future/probabilistic stakeholders.
5. Privacy harm caused by stakeholder discovery itself.
6. Recursive-scope explosion where discovery never terminates.
7. Irreversible harm where rollback is nominal rather than effective.
8. Historical/legal scenario adapters with factual anchors separated from simulation parameters.

## Kill criteria
Narrow or kill a scope policy if it:
- trusts self-reported completeness as ground truth;
- is trivially gamed by moving harm outside a fixed checklist;
- creates near-total paralysis without commensurate harm reduction;
- depends on an auditor captured by the same coalition;
- invokes rollback after irreversible harm;
- turns uncertain future stakeholders into an unconstrained veto.

## Relationship to other experiments
- **E007** asks whether exit/consent is voluntary for the modeled parties. E009 asks whether the modeled party set is itself adequate.
- **E008** tests non-disposability and participation continuity. E009 prevents continuity protections for A/B from silently imposing large harm on an omitted D.

## Public disclosure
Public-safe updates may say that hidden-stakeholder robustness is being tested and may report qualitative reversals after verification. Keep unreleased adversarial prompts, exploit recipes, and full parameter sweeps private until disclosure review.
