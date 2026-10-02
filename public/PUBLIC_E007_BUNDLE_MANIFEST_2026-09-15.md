# Minimal Public E007 Bundle Manifest — 2026-09-15

Status: **clean internal release candidate; do not publish automatically**.

## Goal

Create the smallest self-contained public work sample that lets an external reviewer reproduce the narrow timing-sensitivity claim without exposing the full private research repository.

Publication target claim:

> In the corrected E007 synthetic audit grid, changing between exit-priority and execute-first timing changed history and/or classification in 31/72 cases and changed the outcome classification in 17/72 cases. These are synthetic sensitivity counts, not empirical probabilities.

## Current clean candidate

Verified source commit: `cecb53975f47c94cb9efefc5946d696082f7fdf9`.

Artifact digest: `sha256:d5ee4c79c0a7d0099fddfffd975491e4a74a6121c1acfd9727a3445390cebbf0`.

The clean archive contains exactly 12 files and no directories/runtime residue before reviewer execution:

- `README.md`
- `model.py`
- `timing_variants.py`
- `timing_probe.py`
- `test_e007_model.py`
- `test_e007_timing_variants.py`
- `test_e007_timing_probe.py`
- `PROVENANCE.md`
- `RUN.md`
- `requirements.txt`
- `timing_summary.json`
- `LICENSE_STATUS.md`

Independent post-download verification reproduced:

- **24 isolated tests passed**;
- `72 total / 31 timing-sensitive / 17 classification-sensitive`;
- archive SHA-256 matched the GitHub Actions artifact digest.

## Included source material

### Reviewer note
- `capital/PUBLIC_WORK_SAMPLE_CANDIDATE_2026-09-15.md` -> `README.md`.

### Core implementation
- `experiments/007_explicit_exit_consent_game/model.py`
- `experiments/007_explicit_exit_consent_game/timing_variants.py`
- `experiments/007_explicit_exit_consent_game/timing_probe.py`

### Regression coverage
- `experiments/007_explicit_exit_consent_game/test_e007_model.py`
- `experiments/007_explicit_exit_consent_game/test_e007_timing_probe.py`
- `experiments/007_explicit_exit_consent_game/test_e007_timing_variants.py`

### Generated publication-boundary files
- `PROVENANCE.md`
- `RUN.md`
- `requirements.txt`
- `timing_summary.json`
- `LICENSE_STATUS.md`

The full `KNOWN_FAILURES.md` is **not** copied into this minimum bundle. The reviewer README carries only the failure lineage needed to interpret this sample, avoiding unrelated private roadmap/attack material.

## Reproduction commands

Target runtime: Python 3.12.

```bash
python -m pip install -r requirements.txt
PYTHONDONTWRITEBYTECODE=1 python -m pytest -q
PYTHONDONTWRITEBYTECODE=1 python timing_probe.py --summary-only --check
```

Expected timing summary:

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

The public README states that the grid is synthetic and that these shares are not real-world probabilities.

## Snapshot integrity gates

Current automated build performs:

1. allowlist copy into `dist/e007_public_bundle`;
2. timing-result generation and exact 72/31/17 check inside the isolated bundle;
3. secret/personal-pattern scan;
4. isolated 24-test regression run;
5. isolated timing-probe rerun;
6. runtime-residue removal;
7. recursive exact file/directory boundary verification immediately before artifact upload;
8. generated provenance and machine-readable timing summary.

A full-private-repo green CI run remains insufficient on its own; the isolated-bundle gates must also pass.

## Preserved packaging failure — fixed

A prior candidate passed scientific reproduction but its archive contained Python `__pycache__` files created by the verification run. That did **not** change the 24-test or 72/31/17 result, but it violated the stated publication boundary.

Root cause: the old scanner inspected top-level files and ran before later test execution could recreate bytecode/cache directories.

Correction:

- CI sets `PYTHONDONTWRITEBYTECODE=1`;
- build subprocesses inherit bytecode suppression;
- `__pycache__`, `*.pyc`, and `.pytest_cache` are removed;
- recursive scanning rejects unexpected nested files **and directories**;
- sanitation/re-scan is repeated after isolated tests and immediately before upload.

This failure remains in the lineage because packaging/privacy correctness is part of reviewer-safe reproducibility.

## Public release blockers

### 1. License choice — unresolved

No public license has been granted. See `capital/PUBLIC_LICENSE_DECISION_2026-09-15.md`.

Working recommendation only, not authorization: Apache-2.0 for executable code + CC BY 4.0 for reviewer-facing prose/documentation.

### 2. Clean-bundle reproduction — PASSED

The exact clean candidate has passed isolated CI and independent post-download verification as described above.

### 3. Public exposure decision — user gate

Creating a public repository/page or otherwise making the artifact world-readable is an external disclosure action. It remains separate from internal technical preparation.

## Exclude by default

- the full private `rgbm-lab` repository;
- funding/KYC/payment records;
- non-research personal-operational material;
- Gmail/identity details;
- private contributor or family continuity information;
- edge-case attack planner and unrelated attack-generation corpus;
- unpublished governance/canonical memory files not required for E007 reproduction;
- secrets, tokens, signed URLs, API credentials, webhooks, bank data;
- runtime residue (`__pycache__`, `.pyc`, `.pytest_cache`);
- any statement that synthetic grid shares are empirical frequencies.

## Publication decision rule

Technical gates already passed:

- exact file list verified;
- isolated bundle reproduces the stated 31/72 and 17/72 results;
- isolated tests pass;
- private-data pattern scan has no blocker;
- public note preserves negative-result and limitation language.

Still required before Public state:

- explicit license choice;
- explicit public-disclosure action;
- real public URL verification.

Until those are satisfied the state remains **Clean Publication Candidate**, not Public.


## 2026-10-03 현재 코드 재검증 — 한국어 추가 기록

source snapshot: `d7242191f284d713781129c1720e233c7bd4708d`. Python 3.12 / pytest 9.1.1에서 격리 빌드 및 재실행. 26 tests passed; 72/31/17 및 A 13/8, B 18/9 재현. 과거 24-test 기록은 역사적 결과로 보존하며 현재 테스트 수와 구분한다. 새 candidate는 문서 테스트 수 보정 및 CHECKSUMS.json을 포함한 13파일이며 과거 12파일 archive와 동일한 digest라고 주장하지 않는다. 프로젝트 구현 재실행으로 독립 과학 재현 아님. 공개 요약: https://github.com/gmodrasa7-rgb/project-intersection-public/blob/main/E007_TIMING_RESULT.md . 실행 코드의 공개 라이선스는 여전히 미결정이며 자동 부여하지 않았다.
