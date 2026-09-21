# GitHub Conflict-Safe Transaction Protocol v0.1

Status: **ACTIVE METHOD / English Original 2**
Purpose: prevent stale SHA, moving-main, partial-write, connector-overload, and cross-file semantic conflicts when GitHub is used as the project store.
Scope: Project Intersection GitHub storage, organization, audit, and state synchronization.

## 0. Core rule

> **One logical state transition should be persisted as one verifiable Git transaction.**

A transaction boundary is defined by coupled meaning, not by file count.

## 1. Freeze a write snapshot

At the start of every write batch, read current main and record:
- `H0`: current main commit SHA
- `T0`: Git tree SHA referenced by H0
- current blob SHAs for files being replaced
- relevant semantic stage/count/pointer values

Do not mix these with values remembered from earlier turns.

Never:
- reuse an old blob SHA blindly,
- store a commit SHA where a tree SHA is required,
- assume main did not move,
- treat a UI completion message as a substitute for current-main verification.

## 2. Finish the mutation set before writing

Construct the complete intended state in memory first:
- Korean Original 1,
- English Original 2,
- index pointers,
- state counts/pointers,
- audit note where needed.

Validate internal invariants before the first write.

## 3. Choose the write path

### A. One independent file
A Contents API/update-file write is acceptable when the file is not coupled to other state.

Requirements:
- reread the current blob SHA immediately before replacement,
- do not depend on an assumption that no other writer exists,
- reread main after success.

### B. Two or more coupled files / state synchronization
Default sequence:
1. create blobs for all new contents,
2. create a new tree from base tree `T0`,
3. create one commit with parent `H0`,
4. reread current main immediately before ref movement,
5. only if current main still equals `H0`, call `update_ref(force=false)`,
6. otherwise do not move the ref; reapply against the new HEAD.

Blobs/trees/commits are preparation. The ref update is the commit point.

## 4. Detect main movement with optimistic concurrency

Before ref update:
- `H1 == H0`: fast-forward attempt is allowed.
- `H1 != H0`: abort/rebase the transaction.

Never use `force=true` to erase intervening work.

A conflict is an observation that the snapshot is stale, not a reason to bypass concurrency control.

## 5. Prevent connector orchestration overload

Do not chain many research stages into one response.

Preferred boundary:
- **one logical transaction → persist → verify → next transaction**

Reads and analysis may be broad; writes should remain checkpoint-sized.

On a tool error, classify the failure before retrying instead of repeating the same call indefinitely.

## 6. Prevent cross-file semantic conflict

Minimize replicated mutable facts.

Preference:
1. one authoritative source/state,
2. pointers or derived views elsewhere,
3. if scalar duplication is unavoidable, declare source-of-truth and derivation rules.

Jointly verify:
- stage,
- path count,
- node/edge count,
- active/provenance separation,
- next gate,
- graph version,
- commit-SHA vs tree-SHA type,
- Korean/English semantic equivalence.

Git success alone is insufficient.

## 7. Completion conditions

Claim completion only when:
1. main HEAD points to the created commit,
2. changed files can be reread from current main,
3. Korean Original 1 and English Original 2 exist as the intended pair,
4. schema/JSON and required structural invariants pass,
5. no stale count/pointer remains,
6. unexpected later writers are ruled out or the state is reverified,
7. next_gate matches the current stage.

A successful tool return by itself is not completion evidence.

## 8. Recovery algorithm

### `GIT_CONFLICT`
Read latest HEAD, discard stale snapshot, recompute semantic diff, create a new non-force transaction.

### `TOOL_ORCHESTRATION`
First determine what commit/ref changes actually landed. Do not guess partial success. Reduce the next write to a smaller logical transaction.

### `SEMANTIC_STATE_CONFLICT`
Identify the authoritative source and regenerate derived state; avoid isolated count/pointer patches without full invariant checks.

### `HARNESS_OR_VALIDATION`
Separate execution failure from research-claim failure and verify that the validator targets the intended invariant.

## 9. Idempotency

Every mutation should be safe to retry:
- identical content becomes NO-OP,
- no duplicate artifact creation,
- stage numbers do not advance because of retries,
- failed transactions are not recorded as research progress,
- every retry starts by rereading current state and recomputing the semantic diff.

## 10. Korean/English originals

Korean Original 1 is the operator-review and research-decision source.
English Original 2 is the parallel canonical translation derived from the confirmed Korean original.

Where possible, store both in the same commit so generations cannot drift. If translation reveals an error or new idea, feed it back into Korean Original 1 and resynchronize.

## 11. Minimal checklist

Before write:
- [ ] read current H0/T0
- [ ] identify authoritative source
- [ ] complete mutation set
- [ ] inspect KO/EN and state impact

Before commit point:
- [ ] reread current HEAD
- [ ] abort on non-fast-forward
- [ ] force=false

After commit:
- [ ] HEAD == new commit
- [ ] reread files
- [ ] validate structure/count/pointers
- [ ] verify next gate

## 12. Limits

This protocol does not itself solve:
- GitHub service outages,
- expired authorization,
- incorrect scientific judgment,
- genuine content disagreement between independent writers.

“No storage conflict” does not imply “research claim is true.”

## 13. Current adoption

Effective 2026-09-22, coupled Project Intersection GitHub writes use this protocol by default.

For S09:
1. reread current main,
2. verify the S08 completion state,
3. compute S09 in a small semantic batch,
4. store coupled KO/EN/state changes in one fast-forward transaction,
5. reread and verify before continuing.

Disposition: **KEEP — adopted as an operating protocol.**
