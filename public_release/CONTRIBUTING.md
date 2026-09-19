# Contributing to Project Intersection

Project Intersection is falsification-first research. Contributions are welcome when they improve the ability to test, reproduce, narrow, or kill claims.

## Useful contribution types

- replication;
- counterexample;
- baseline comparison;
- benchmark bug;
- stronger competing hypothesis;
- negative result;
- implementation correction;
- literature overlap / prior-art identification;
- privacy or safety issue;
- reproducibility improvement.

## Required discipline

1. State the exact claim you are changing.
2. Separate synthetic, empirical, normative, and logical claims.
3. Include the strongest competing explanation you know.
4. Do not relabel toy/synthetic frequencies as real-world probabilities.
5. Preserve failed or superseded results when they materially constrain the claim.
6. Green CI is software consistency, not scientific validation.
7. Disagreement with the project is not a defect.

## Suggested issue categories

If the public repository does not yet have templates, use one of these prefixes:

- `[REPLICATION]`
- `[COUNTEREXAMPLE]`
- `[BUG]`
- `[BASELINE]`
- `[LITERATURE]`
- `[PRIVACY]`
- `[SAFETY]`
- `[CLAIM-REVISION]`

## Pull requests

A research-changing PR should include:
- target claim;
- reason for change;
- evidence or executable test;
- strongest failure case;
- expected decision: KEEP / MODIFY / HOLD / KILL;
- whether the change affects public interpretation.

## AI-assisted contributions

AI tools may be used. If an AI system materially generated code, analysis, or text, disclose that at a useful level. Human submitters remain responsible for checking the contribution.

## Privacy

Do not include:
- private contact data;
- account/payment information;
- private transcripts;
- unrelated personal information;
- credentials or tokens.

## Safety

Do not publish unreleased exploit-style details merely to demonstrate cleverness. If a result appears materially misuse-enabling, open a high-level safety issue or contact the maintainers through the public repository’s approved channel once one is established.

## Attribution

Credit follows material contribution. Contribution does not buy permanent governance authority or scientific immunity.
