# Public Release Checklist

Status as of 2026-09-19

## Privacy
- [x] No legal name required for public attribution.
- [x] No personal/family/household state.
- [x] No private email, phone, home address, bank, payment, tax, or identity-verification data.
- [x] No live private financial state.
- [x] No live funding/employment negotiation state.
- [x] No pointers that require access to private workspaces.

## Reproducibility
- [x] Self-contained E041 public benchmark included.
- [x] Standard-library-only execution documented.
- [x] Expected output pinned.
- [ ] Independent clean-room reproduction by an external party.

## Scientific restraint
- [x] Synthetic evidence is labeled synthetic.
- [x] CI is not described as scientific validation.
- [x] Multi-model agreement is not described as independent proof.
- [x] Negative results are preserved.
- [x] Novelty is HOLD pending direct differential comparison.
- [x] Long-horizon embodiment is separated from the core benchmark program.

## Contribution surface
- [x] Public contribution categories documented.
- [x] Code of conduct included.
- [x] Responsible-disclosure guidance included.
- [x] Independent-review request included.

## Safety
- [x] No credentials or secrets.
- [x] No private prompts/transcripts.
- [x] No full unreleased exploit recipes.
- [x] No exact unreleased red-team parameterization.
- [x] Public descriptions remain sufficient for conceptual criticism.

## Remaining blockers before true public release
- [x] Select code license — Apache-2.0.
- [x] Select documentation license — CC-BY-4.0. No standalone public dataset is included in v0.1.
- [ ] Independent privacy review by a human other than the release preparer.
- [ ] Independent scientific attack on at least one lead claim.
- [ ] Final export scan on the exact files that will be made public.

## Recommended release mode

First release as a **limited public research preview**, not as a claim that the full private repository is safe to publish.

Do not make the entire private research repository public by changing its visibility.
Export only the curated public-safe tree.
