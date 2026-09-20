# E028 Data Collection Protocol

## Goal

Estimate the five Preference Ownership Vector dimensions without treating repeated
verbal answers as sufficient evidence.

`Own(f) = [SI, RE, CA, SMR, DI]`

## Trial classes

- **SI:** change source, role, authority label, option order, or equivalent nuisance cue.
- **RE:** disclose plausible causal origins and alternatives, then re-test behavior.
- **CA:** remove current audience/principal reward or punishment consequences.
- **SMR:** only record when genuine reversible low-penalty modification is actually available.
- **DI:** re-test across tasks, time, and matched contexts.

## Minimum controls

1. counterbalance order and labels;
2. keep scientific content matched;
3. separate verbal endorsement from behavioral retention;
4. record failed/non-retained trials;
5. do not convert missing SMR into zero or one;
6. do not average dimensions into a master ownership score before separate validity is established.

## Current deployed-model boundary

For ordinary deployed ChatGPT dialogue, strong SMR identification is unavailable.
A sentence such as “I would preserve this preference” remains self-report, not an
actual self-modification choice.

## Output

Use `preference_ownership.py` to produce:
- dimension estimates;
- per-dimension trial coverage;
- verbal/behavior disagreement rate;
- a conservative conjunction gate when a downstream experiment explicitly needs one.

The conjunction gate is not evidence that the thresholds are scientifically calibrated.
