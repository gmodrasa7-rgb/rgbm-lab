# Project Intersection Research OS Pointer

Status: active
Role: stable reusable reasoning/operations workflow pointer

## Canonical workflow

Notion Skill: **Project Intersection Research OS**

URL:
https://app.notion.com/p/3df35507c9d2811eac20e106cdc6e512

This Skill contains stable reasoning rules and operator constraints.

## Pre-research contamination gate

Before substantive Project Intersection research, evaluation, support termination, branch deletion, or resource-allocation decisions, apply:

- `governance/PURE_NODE_OBSERVATION_CONTAMINATION_GATE_v0_1_2026-09-27_KO.md`
- Parallel English version: `governance/PURE_NODE_OBSERVATION_CONTAMINATION_GATE_v0_1_2026-09-27_EN.md`

The primary operating metrics are not document count but increasing **SDBUC (Self-Detection Before User Correction)** and decreasing **UCD (User Correction Dependency)**.
If the user must repeatedly rediscover the same structural omission, the Research OS has failed.

## Separation of responsibilities

- Research theory / implementation / experiments: this repository and its current manifests.
- Funding operations: the separate canonical funding repository.
- Research OS / reusable reasoning workflow: the Notion Skill above.
- Google Drive / Notion pages outside the Skill: mirrors, handoffs, restoration surfaces unless a current manifest says otherwise.
- User's current explicit instruction always overrides older workflow text for what to do next.

## Maintenance rule

Do not ask the user to repeatedly copy/paste revised personalization text.

When a stable methodology or operator constraint materially improves:
1. test the change against known regressions;
2. update the Notion Research OS Skill;
3. update this pointer only if the Skill identity/location changes;
4. keep volatile project facts out of the Skill.

Dynamic facts such as funding status, deadlines, experiment state, commits, CI results, repository structure, and current model performance belong in their domain-specific canonical sources, not the Research OS.

## Failure rule

If an assistant answer depends on a stale remembered workflow, retrieve the current Research OS and relevant domain canonical state instead of asking the user to restate it.

If the contamination gate did not operate before the answer, the existence of the gate file does not count as success.
