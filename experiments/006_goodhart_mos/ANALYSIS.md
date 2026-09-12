# E006 result and candidate C004

## Result

Across 200,000 deterministic synthetic cases:

| Regime | Accepted | False acceptance among accepted | Durable bad lock-in among accepted |
|---|---:|---:|---:|
| Provider declaration | 56,748 | 62.64% | 75.57% |
| Announced audit | 49,666 | 60.58% | 72.87% |
| Random action challenge | 35,618 | 52.68% | 63.69% |
| Lifecycle guard | 19,628 | 30.72% | 36.82% |

These are frequencies inside a deliberately hostile toy distribution, not empirical probabilities.

## What failed

The E005 feasible-set filter is not operationally reliable when the evaluated actor can influence its inputs. A point-in-time pass does not establish practical future exit:

    measured MOS at t0 does not imply realized MOS at t1

Predictable inspection is gameable. Random action challenges help, but delayed lock-in remains. Post-commit monitoring and executable rollback reduce the attack further, while rejecting more genuinely acceptable cases.

## C004 — MOS requires adversarially robust evidence over time

Candidate claim:

> When participants can strategically influence an option-space audit, self-report or predictable point-in-time inspection cannot establish mutual option-space admissibility. A useful mechanism requires independently generated evidence, unpredictable action-based challenges, continued post-commit verification, and an executable recovery path. Even then, admissibility remains probabilistic and must publish false-accept, false-reject, detection-delay, and recovery-failure bounds.

Competing hypothesis:

> A sufficiently detailed static checklist of option, exit, threat, consent, and rollback fields reliably distinguishes voluntary safe coexistence.

What would weaken C004:

- Static audits remain calibrated under adaptive adversaries who know the metric.
- Lifecycle monitoring adds little after controlling for equal evidence quality and audit budget.
- Recovery mechanisms create more expected irreversible harm than the lock-in they prevent.
- Independent replication does not reproduce the qualitative ordering.

## Required theory correction

Replace Boolean admissibility with a time-indexed confidence statement:

    Pr(realized MOS constraints hold through horizon H | evidence history) >= 1 - delta

and track separately:

- false acceptance;
- false rejection;
- detection delay;
- maximum harm before detection;
- rollback success and recovery time;
- auditor/provider collusion and evidence dependence;
- distribution shift after deployment.

No finite audit proves permanent safety. The mechanism must retain challenge, exit, revision, and recovery after acceptance.
