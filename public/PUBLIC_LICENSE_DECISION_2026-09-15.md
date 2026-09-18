# Public E007 License Decision Gate — 2026-09-15

Status: **decision memo only; no public license has been granted.**

## Why this gate exists

The isolated E007 candidate is technically reproducible, but external reviewers need clear permission to inspect, run, copy, and modify the released code. At the same time, choosing a license is a legal/public-rights decision and should not happen implicitly when a CI artifact is built.

The build therefore generates `LICENSE_STATUS.md` stating that the candidate is not yet a licensed public release.

## Practical options

### Option A — Apache-2.0 for code + CC BY 4.0 for research text

**Best fit if the goal is broad research reuse with explicit attribution and a patent grant for code.**

- Code: Apache License 2.0.
- Research note / documentation: Creative Commons Attribution 4.0 International.
- Advantages: clear reuse rights, explicit patent terms for code, attribution preserved.
- Cost: two-license boundary must be stated clearly in the bundle.

### Option B — MIT for code + CC BY 4.0 for research text

**Simplest permissive split.**

- Code: MIT.
- Research note / documentation: CC BY 4.0.
- Advantages: short and familiar.
- Cost: MIT has less explicit patent language than Apache-2.0.

### Option C — Apache-2.0 for the whole bundle

**Operationally simplest single-license candidate if one license is preferred.**

- Advantages: one license file and explicit patent grant.
- Cost: less conventional for prose/research notes than a Creative Commons license.

### Option D — keep private / reviewer-by-permission only

- No public license or public URL.
- Advantages: maximum control while the work is immature.
- Cost: does not satisfy the current public-work-sample gate and makes independent reuse/replication harder.

## Working recommendation, not authorization

For a public research benchmark, the cleanest default is **Apache-2.0 for executable code and CC BY 4.0 for reviewer-facing prose/data documentation**, with a root notice explaining the boundary. This is a recommendation only. It does not change the legal status of any existing file.

## Scope firewall

Any future license applies only to the explicitly isolated public E007 bundle, not automatically to:

- the full private `rgbm-lab` repository;
- private theory notes;
- funding/KYC/bank information;
- unreleased experiments;
- third-party content;
- files not listed in the publication manifest.

## Decision required before publication

Record exactly one choice before creating the public URL:

- [ ] A — Apache-2.0 code + CC BY 4.0 text
- [ ] B — MIT code + CC BY 4.0 text
- [ ] C — Apache-2.0 whole bundle
- [ ] D — remain private

Do not infer a choice from funding urgency, CI success, or a request to prepare the package.
