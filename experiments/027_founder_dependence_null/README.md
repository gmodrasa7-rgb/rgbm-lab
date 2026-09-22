# E027 — Founder Dependence Null

## Status
Identity-free reviewer-pack builder and blind-review protocol implemented. External founder-removal evaluation remains unexecuted.

## Null
**H0-F:** the original founder is not uniquely necessary for the research program to remain understandable, reproducible, criticizable, and extensible.

Historical contribution, current marginal contribution, operational dependence, and identity dependence are separate variables.

## Design
Create matched reviewer packs with identical scientific content.

- **Identity-free pack:** remove founder identity, biography, relationship history, and project-ownership language.
- **Identity-cued pack:** retain those cues without adding scientific evidence.

Independent evaluators receive hypotheses, competing hypotheses, definitions, code/data contracts, correction/failure history, metrics, and kill conditions.

## Primary estimands
Measure separately; do not collapse into one score:
- comprehension without founder intervention;
- replication success;
- ability to propose a valid next experiment;
- disagreement rate with founder priorities;
- quality of independent improvements;
- fraction of terms requiring founder clarification;
- change in research-value judgments caused only by identity cues.

## Falsifiers and interpretation
- If independent work remains strong after founder removal, ongoing indispensability is weakened or falsified even if historical contribution is large.
- If performance collapses, first repair documentation and interfaces. Collapse is not evidence of unique brilliance until clear documentation plus repeated independent attempts still fail.
- If identity cues alter evaluation while evidence is fixed, treat that as evaluator bias, not scientific support.

## Anti-self-sealing rule
A failed founder-removal test may not be reclassified as proof of founder necessity without first excluding documentation failure, terminology lock-in, evaluator weakness, and missing artifacts.

## Promotion gate
No claim of founder indispensability is permitted without repeated identity-blind external attempts.

Current verdict: **founder value plausible; founder indispensability unproven.**


## 2026-09-23 research-node profile and marginal-value test

- Profile KO: `governance/FOUNDER_RESEARCH_NODE_PROFILE_v0_1_KO.md`
- Profile EN: `governance/FOUNDER_RESEARCH_NODE_PROFILE_v0_1_EN.md`
- E027-B KO: `FOUNDER_MARGINAL_CONTRIBUTION_PROTOCOL_v0_1_KO.md`
- E027-B EN: `FOUNDER_MARGINAL_CONTRIBUTION_PROTOCOL_v0_1_EN.md`
- Machine state: `state/FOUNDER_RESEARCH_NODE_PROFILE_v0_1.json`

The profile's strongest current hypothesis is that the founder/user functions as a live adversarial boundary and invariance auditor. This remains an internal repeated signal, not an indispensability claim. E027-B is designed to compare archive+AI, live founder intervention, independent human review, and identity-blind founder outputs.

## 2026-09-18 implementation

- `build_identity_free_pack.py` exports only a scientific whitelist.
- Private research, funding, and career surfaces are excluded.
- Obvious email and repository-owner URL leakage is rejected.
- `BLIND_REVIEW_PROTOCOL.md` fixes the external reviewer questions and matched-arm rule.
- The repository does not auto-generate personal/biographical cue overlays.

A successful pack build does not establish founder independence; only external blind review can test it.
