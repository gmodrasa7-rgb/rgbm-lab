# Minimal Public E007 Bundle Manifest — 2026-09-15

Status: **private preparation artifact; do not publish automatically**.

## Goal

Create the smallest self-contained public work sample that lets an external reviewer reproduce the narrow timing-sensitivity claim without exposing the full private research repository.

Publication target claim:

> In the corrected E007 synthetic audit grid, changing between exit-priority and execute-first timing changed history and/or classification in 31/72 cases and changed the outcome classification in 17/72 cases. These are synthetic sensitivity counts, not empirical probabilities.

## Include in a future public snapshot

### Reviewer note
- `capital/PUBLIC_WORK_SAMPLE_CANDIDATE_2026-09-15.md` -> publish as the public README / technical note after final review.

### Core implementation
- `experiments/007_explicit_exit_consent_game/model.py`
- `experiments/007_explicit_exit_consent_game/timing_variants.py`
- `experiments/007_explicit_exit_consent_game/timing_probe.py`

### Regression coverage
- `experiments/007_explicit_exit_consent_game/test_e007_model.py`
- `experiments/007_explicit_exit_consent_game/test_e007_timing_probe.py`
- `experiments/007_explicit_exit_consent_game/test_e007_timing_variants.py`

### Failure lineage
- a **curated public extract** from `experiments/007_explicit_exit_consent_game/KNOWN_FAILURES.md`, limited to E007 timing/semantic failures needed to understand the work sample;
- do not copy unrelated private roadmap, funding, contributor, or attack-planner material into the public bundle.

## Reproduction commands

Target runtime: Python 3.12.

Minimal dependency for the E007-only timing sample should be verified from the selected files before release. The public bundle should include a pinned or bounded `requirements.txt` only for dependencies it actually uses.

Expected commands:

```bash
python -m pip install -r requirements.txt
pytest -q
python timing_probe.py --summary-only --check
```

Expected timing summary for the pinned public snapshot:

```text
grid_version: kf002-v2-target-symmetric
total_cases: 72
timing_sensitive_cases: 31
classification_sensitive_cases: 17
A-leading timing-sensitive: 13/36
B-leading timing-sensitive: 18/36
A-leading classification-sensitive: 8/36
B-leading classification-sensitive: 9/36
```

The public README must state that the grid is synthetic and that these shares are not real-world probabilities.

## Snapshot integrity

Before publication:

1. copy the selected files into a clean temporary/public-candidate directory or repository;
2. run the reproduction commands **inside that clean bundle**, not against the full private repo;
3. record the exact public-snapshot commit SHA;
4. save the machine-readable timing summary produced by that snapshot;
5. verify that no import silently reaches files outside the bundle;
6. verify no credentials, email addresses not intended for publication, private URLs, KYC/payment data, hidden funding records, or unrelated internal notes are present;
7. compare the public result with the private canonical result and record any difference.

A full-private-repo green CI run is insufficient evidence that the stripped public bundle is self-contained.

## Public release blockers

### 1. License choice — unresolved

The private repository currently has no root `LICENSE` file evidenced in the repository contents check. Do not invent a license. Before public release, the account holder should explicitly choose the intended license for the public code/note.

Possible choices should be evaluated separately for code and prose/data if needed. No license should be attached by default merely to make publication easier.

### 2. Clean-bundle reproduction — unresolved

The selected files have not yet been copied into an isolated public repository and rerun there. This is a required gate.

### 3. Public exposure decision — user gate

Creating a public GitHub repository, changing repository visibility, or publishing a static public page is an external disclosure action. It requires explicit account-holder approval after the exact file list and license are reviewed.

## Exclude by default

- the full private `rgbm-lab` repository;
- funding/KYC/payment records;
- portfolio and Hyundai-capital material;
- Gmail/identity details;
- private contributor or family continuity information;
- edge-case attack planner and unrelated attack-generation corpus;
- unpublished governance/canonical memory files not required for E007 reproduction;
- secrets, tokens, signed URLs, API credentials, webhooks, bank data;
- any statement that synthetic grid shares are empirical frequencies.

## Publication decision rule

Publish only if all are true:

- exact file list reviewed;
- license explicitly chosen;
- isolated bundle reproduces the stated 31/72 and 17/72 results;
- no private-data scan finds a blocker;
- public note preserves the negative-result and limitation language;
- account holder explicitly approves public disclosure.

Until then the work sample state is **Publication Candidate**, not Public.
