# E006 — Goodhart attacks on MOS

## Question

Can a strategic participant maximize measured Mutual Option Space while destroying practical exit or hiding threat?

## Attack model

E006 separates measured state (O_hat, X_hat, T_hat) from realized state (O, X, T).
A deceptive provider may inflate measured options and exit, suppress measured threat, and wait until commitment before degrading the other participant's practical position.

Four regimes compete:

1. declared_only — provider declarations are scored directly.
2. announced_audit — predictable audit with partly provider-controlled evidence.
3. random_challenge — unannounced action-based exit and threat challenges.
4. lifecycle_guard — random challenge plus post-commit monitoring and executable rollback.

## Falsification target

The naive hypothesis is that adding enough MOS fields produces a reliable admissibility classifier. A defense is useful only if it reduces false acceptance and durable bad lock-in without making all genuine cooperation impossible.

## Limits

- Frequencies describe this synthetic distribution, not real humans, AI systems, institutions, or future events.
- Truth uses fixed toy thresholds.
- Detection and rollback are sampled abstractions, not implemented security mechanisms.
- The experiment does not establish consent, identity continuity, rights, or real-world safety.

Run: python3 experiments/006_goodhart_mos/run.py
