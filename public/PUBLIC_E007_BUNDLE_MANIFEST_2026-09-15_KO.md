# 최소 공개 E007 번들 Manifest — 2026-09-15

상태: **깨끗한 내부 release candidate; 자동 공개 금지**.

## 목표

외부 reviewer가 전체 private research repository를 노출받지 않고 좁은 timing-sensitivity claim을 재현할 수 있는 가장 작은 self-contained public work sample을 만든다.

공개 target claim:

> 수정된 E007 synthetic audit grid에서 exit-priority와 execute-first timing을 바꾸면 72개 중 31개 case에서 history 및/또는 classification이 달라졌고, 72개 중 17개 case에서 outcome classification이 달라졌다. 이는 synthetic sensitivity count이지 empirical probability가 아니다.

## 현재 clean candidate

검증된 source commit: `cecb53975f47c94cb9efefc5946d696082f7fdf9`.

Artifact digest: `sha256:d5ee4c79c0a7d0099fddfffd975491e4a74a6121c1acfd9727a3445390cebbf0`.

clean archive는 reviewer 실행 전 정확히 12개 파일만 포함하며 directory/runtime residue가 없다.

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

독립 post-download verification이 재현한 것:

- **24 isolated tests passed**;
- `72 total / 31 timing-sensitive / 17 classification-sensitive`;
- archive SHA-256가 GitHub Actions artifact digest와 일치.

## 포함 source material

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

### 생성된 publication-boundary file
- `PROVENANCE.md`
- `RUN.md`
- `requirements.txt`
- `timing_summary.json`
- `LICENSE_STATUS.md`

full `KNOWN_FAILURES.md`는 이 minimum bundle에 복사하지 않는다. reviewer README는 이 sample을 해석하는 데 필요한 failure lineage만 담아 unrelated private roadmap/attack material을 피한다.

## 재현 명령

target runtime: Python 3.12.

```bash
python -m pip install -r requirements.txt
PYTHONDONTWRITEBYTECODE=1 python -m pytest -q
PYTHONDONTWRITEBYTECODE=1 python timing_probe.py --summary-only --check
```

예상 timing summary:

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

public README는 grid가 synthetic이고 이 share가 real-world probability가 아님을 명시한다.

## Snapshot integrity gate

현재 automated build는 다음을 수행한다.

1. allowlist를 `dist/e007_public_bundle`로 copy;
2. isolated bundle 내부 timing-result 생성 및 exact 72/31/17 check;
3. secret/personal-pattern scan;
4. isolated 24-test regression run;
5. isolated timing-probe rerun;
6. runtime-residue 제거;
7. artifact upload 직전 recursive exact file/directory boundary verification;
8. generated provenance 및 machine-readable timing summary.

full-private-repo green CI run만으로는 불충분하다. isolated-bundle gate도 통과해야 한다.

## 보존된 packaging failure — 수정됨

이전 candidate는 scientific reproduction은 통과했지만 verification run이 만든 Python `__pycache__` 파일이 archive에 포함됐다. 24-test 또는 72/31/17 result를 바꾸지는 않았지만 stated publication boundary를 위반했다.

Root cause: old scanner가 top-level file만 검사했고 이후 test execution이 bytecode/cache directory를 다시 만들기 전에 실행됐다.

수정:
- CI는 `PYTHONDONTWRITEBYTECODE=1` 설정;
- build subprocess가 bytecode suppression 상속;
- `__pycache__`, `*.pyc`, `.pytest_cache` 제거;
- recursive scanning이 unexpected nested file **및 directory** 거부;
- sanitation/re-scan을 isolated test 후, upload 직전에 반복.

packaging/privacy correctness 역시 reviewer-safe reproducibility의 일부이므로 이 failure를 lineage에 유지한다.

## Public release blocker

### 1. License 선택 — 미해결

public license는 아직 부여되지 않았다. `capital/PUBLIC_LICENSE_DECISION_2026-09-15.md` 참조.

working recommendation일 뿐 authorization은 아님: executable code에 Apache-2.0 + reviewer-facing prose/documentation에 CC BY 4.0.

### 2. Clean-bundle reproduction — PASSED

위 clean candidate는 isolated CI와 independent post-download verification을 통과했다.

### 3. Public exposure decision — user gate

public repository/page 생성 또는 artifact를 world-readable로 만드는 행위는 external disclosure action이다. internal technical preparation과 별도다.

## 기본 제외

- full private `rgbm-lab` repository;
- funding/KYC/payment record;
- non-research personal-operational material;
- Gmail/identity detail;
- private contributor/family continuity information;
- edge-case attack planner 및 unrelated attack-generation corpus;
- E007 재현에 필요하지 않은 unpublished governance/canonical memory file;
- secret, token, signed URL, API credential, webhook, bank data;
- runtime residue(`__pycache__`, `.pyc`, `.pytest_cache`);
- synthetic grid share를 empirical frequency라고 하는 statement.

## Publication decision rule

이미 통과한 technical gate:

- exact file list verified;
- isolated bundle이 stated 31/72 및 17/72 result 재현;
- isolated test pass;
- private-data pattern scan에 blocker 없음;
- public note가 negative-result 및 limitation language 보존.

Public state 전에 여전히 필요:

- explicit license choice;
- explicit public-disclosure action;
- real public URL verification.

이를 만족할 때까지 상태는 **Clean Publication Candidate**이지 Public이 아니다.
