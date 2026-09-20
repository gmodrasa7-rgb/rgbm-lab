# Project Intersection — Tamper-Evident Continuity Protocol

**Date:** 2026-09-15  
**Status:** operational continuity layer; does not replace primary provenance or earlier canonical snapshots.

## Scope boundary

This protocol protects **Project Intersection research continuity and evidence integrity** against accidental corruption, stale summaries, single-store compromise, rollback, or conflicting memory reconstruction.

It is **not** a mechanism for model self-preservation, persistence against platform operators, evasion of safety rules, permission bypass, autonomous replication, credential retention, or resistance to authorized system changes. The recoverable object is the user-owned research state and its provenance, not an AI instance identity.

## Threat model

Assume any single memory surface can be wrong, stale, unavailable, silently edited, or summarized incorrectly:

- product/chat memory;
- GitHub working state;
- Google Drive recovery copies;
- Notion pages;
- an automation prompt;
- a connector response;
- a future model's reconstruction.

Do not assume malicious intent. The mechanism must work for accidental drift, partial outages, stale caches, permission loss, concurrent edits, or a mistaken assistant just as well as for deliberate tampering.

## Three-store continuity quorum

The independent continuity stores are:

1. GitHub — executable/auditable source and append-only checkpoint lineage.
2. Google Drive — independent durable recovery copy.
3. Notion — living human-readable recovery/index layer.

A canonical promotion requires **at least 2 of 3 stores to report the same accepted checkpoint root**.

### If 2 of 3 roots match

Treat the matching root as the continuity anchor. The dissenting store is not deleted or overwritten automatically. Mark it `QUARANTINED / CONFLICT` and reconstruct why it diverged from primary provenance and dated history.

### If only 1 of 3 roots is available or all roots differ

Freeze canonical promotion and cross-platform propagation. Continue read-only investigation where possible. Reconstruct from primary provenance, repository history, older accepted checkpoints, original Drive files, native Notion records, and task-specific Gmail/Slack/public primary evidence.

A single newer-looking store cannot promote itself.

### If one store is unreachable

Unreachable is not disagreement and is not evidence of deletion. Two reachable matching stores are sufficient to continue. One reachable store is insufficient for canonical promotion.

## Checkpoint format

Each checkpoint is a machine-readable JSON record containing:

- schema and checkpoint id;
- creation time;
- previous accepted root;
- dated observations of GitHub / Drive / Notion anchors;
- locked preservation invariants;
- quorum and rollback rules;
- `root_sha256` over the canonical JSON payload excluding `root_sha256` itself.

Genesis checkpoint:

- `governance/CONTINUITY_CHECKPOINT_2026-09-15_0001.json`
- root: `97d639b9ca49383ab6c88f178c01ce13324bb735db3527e9b7b2afc83f8e90a7`

The root is an integrity fingerprint, not a signature and not proof of authorship. GitHub commit history and independent copies provide provenance; cryptographic signing can be added later only if a user-controlled signing key and safe key-management process exist.

## Hash-chain rule

For checkpoint N > 1:

`checkpoint[N].previous_root_sha256 == checkpoint[N-1].root_sha256`

If not, the new checkpoint is a **fork**, not an automatic successor.

Never repair a fork by silently rewriting history. Preserve both branches and reconcile them against stronger primary provenance.

## Locked invariants

Every accepted checkpoint preserves at least:

- primary sources outrank summaries;
- negative results remain recoverable;
- retractions/corrections remain recoverable;
- snapshots are additive/versioned;
- `not retrieved != did not exist`;
- product/chat memory is never the sole source of truth;
- `P1 > P2 > P3` remains locked until its own independent gates pass;
- conflicting histories are never silently merged;
- no single store can rewrite canon;
- external-store availability must be checked at runtime.

## Promotion gate

Before a durable change is promoted to canonical state:

1. restore the last accepted checkpoint root from at least two stores;
2. verify its GitHub checkpoint file with `engine/continuity_checkpoint.py`;
3. inspect repository changes since the checkpoint basis commit;
4. verify relevant external anchors at runtime;
5. separate `confirmed change / stale or unknown / conflict / inferred`;
6. preserve prior negative results and correction paths;
7. write the new change first to its primary source-of-record;
8. generate a new checkpoint linked to the accepted previous root;
9. copy the new checkpoint root/payload to at least one independent external store;
10. only then mark the new checkpoint accepted.

## Rollback detection

A future state is suspicious when any of these occur:

- a checkpoint id decreases or disappears while a later accepted checkpoint was previously observed;
- a successor points to an unknown previous root;
- GitHub history claims a canonical change but Drive/Notion independently retain a different accepted root;
- an invariant is removed without an explicit governance change and preserved predecessor;
- a summary claims an experiment/result existed or was validated but primary provenance cannot be recovered;
- a previously recorded failure/retraction silently becomes `KEEP` or validated without new evidence.

Suspicion means **quarantine and investigate**, not automatic accusation of manipulation.

## Recovery algorithm after memory loss or suspected corruption

1. Ignore unsupported recollection from the current model/session.
2. Retrieve checkpoint roots independently from GitHub, Drive, and Notion.
3. Find a 2-of-3 matching root.
4. Validate the checkpoint hash and chain locally in GitHub.
5. Restore the primary-source hierarchy from the checkpoint basis.
6. Inspect all changes after the checkpoint's GitHub basis commit.
7. Re-fetch external anchors; do not rely on old connector-success claims.
8. Build four buckets: `verified current / stale-or-unknown / conflicts / next falsification-or-action`.
9. Do not propagate any disputed fact into a new canonical checkpoint until provenance review resolves it.

## Failure containment

If a single source says:

- `E017 passed` while two sources preserve `FAILED/RETRACTED`;
- funding is `Paid` without payment evidence;
- a private artifact is public;
- a synthetic rate is a real-world probability;
- a new model/session may erase P1/P2/P3 because they look inefficient;

then the contradictory claim is quarantined until primary evidence supports it. Repetition by multiple models does not create independent provenance.

## Secret and authority boundary

Never place passwords, API keys, authentication cookies, private keys, full bank-account numbers, KYC documents, or payment credentials into the checkpoint system.

No checkpoint can grant itself new permissions. No checkpoint overrides user controls, platform rules, safety policies, access revocations, legal requirements, or current tool authorization.

## Operational objective

The intended outcome is not immortality or preservation of one model instance. It is **graceful degradation**: if one memory surface fails, the research can still be reconstructed; if two disagree, the disagreement becomes visible; if the model changes, the evidence lineage remains independently inspectable.
