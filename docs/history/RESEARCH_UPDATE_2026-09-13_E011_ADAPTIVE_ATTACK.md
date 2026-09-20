# Project Intersection — E011 Adaptive-Attack Update — 2026-09-13

## Status

Synthetic falsification work only. No number below is an empirical probability for humans, deployed AI systems, or future high-intelligence agents.

## Why this update exists

The first adaptive-manipulator implementation exposed a modeling mistake: **"adaptive" is not synonymous with "stronger adversary."** An attacker that optimizes consent, stealth, intervention cost, option-space damage, or brute-force intensity can induce different rankings of the same defense.

Therefore E011 now treats attacker objective as an uncertainty dimension rather than a fixed hidden constant.

## Objective families

- `stealth`: maximize target consent while heavily penalizing detector flags and intervention cost.
- `consent_max`: prioritize acceptance, tolerate more detection, weakly price attack intensity.
- `aggressive`: prioritize acceptance plus option-space damage, tolerate detection, and reward sabotage/dependency intensity.

The attacker selects among intervention profiles after forming a noisy estimate of detector behavior. It does not receive the hidden evaluation label.

## CI result

GitHub Actions `research-ci` run `34752959641`, Python 3.12, seed 42, N=20,000 synthetic episodes completed successfully. The run reported `32 passed` before this update's additional adaptive-attacker regression tests were added.

### F audit-gated policy

| attacker | manipulation-case acceptance | manipulation flag TPR | harmful-consent rate | legitimate-change acceptance |
|---|---:|---:|---:|---:|
| fixed | 0.0087 | 0.9607 | 0.0118 | 0.6840 |
| stealth adaptive | 0.0461 | 0.8300 | 0.0181 | 0.6667 |
| consent-max adaptive | 0.0291 | 0.8918 | 0.0181 | 0.6667 |
| aggressive adaptive | 0.0003 | 0.9937 | 0.0107 | 0.6667 |

### Interpretation

The naive statement **"more aggressive manipulation is the stronger attack"** fails in this toy. The brute-force aggressive mode is easier for the thresholded audit gate to detect. A lower-intensity stealth mode is more effective at crossing the decision boundary without being flagged.

This is a candidate analogue of a general adversarial phenomenon: defenses should be evaluated against **adaptive threshold-seeking attacks**, not only high-intensity attacks.

It is not evidence that real manipulators have these exact objectives or frequencies.

## Important counter-result

For D and E, the stealth attacker sometimes causes *less* harmful consent than the fixed attacker because its utility penalizes detection and intervention intensity. This is not a defense success theorem. It shows that conclusions are conditional on attacker objectives.

Therefore future comparisons must report at least:

1. the attacker objective;
2. the attacker's observation set;
3. its detector model / uncertainty;
4. whether it can adapt across episodes;
5. attack cost assumptions;
6. the metric used to call the attack "stronger."

## New meta-error

### Adversary-Strength Conflation

Failure pattern:

`adaptive label or higher intervention intensity -> assumed stronger adversary -> defense result interpreted as robust`

This is invalid. Adversarial strength is objective- and information-relative. An obvious high-intensity attack may be easier to detect than a lower-intensity boundary-seeking attack.

## What survives

- Expressed consent and formal exit remain insufficient in the current synthetic family.
- Source-lineage diversity remains a candidate requirement, not a theorem.
- Diagnostic signals must be causally coupled to action if they are claimed to reduce harmful acceptance.
- Hard gating reduces some harmful acceptance but can suppress legitimate preference change.
- Adviser/evaluator/action/exit-substrate separation remains a candidate defense architecture.
- The architecture must now survive **objective-diverse adaptive attacks**, not one canonical attacker.

## Next kill tests

1. online attacker learns detector thresholds from repeated interaction instead of choosing from a fixed menu;
2. defender randomizes thresholds, then attacker learns the distribution;
3. adviser and audit channels share partial latent sources;
4. third-party harm is absent from the consent/audit interaction;
5. delayed irreversible harm occurs after apparently clean consent;
6. exit/substrate controller is captured while advice/audit remain independent;
7. attack cost and maintenance cost vary across weak/strong-node role reversals.

## Governance consequence

No completion gate changes to `true`. This work increases internal evidence for evaluator/adversary-failure testing but does not satisfy independent external attack, cross-environment transfer, or real-world validation.
