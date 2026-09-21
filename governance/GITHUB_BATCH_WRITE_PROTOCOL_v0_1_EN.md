# GitHub Batch Write Protocol v0.1
### 2026-09-21

Status: **ACTIVE WRITE-OPTIMIZATION CONTROL**
Language: **English Original 2**

When several repository files must change together, repeated per-file `fetch_file → update_file` calls can hit the ChatGPT↔GitHub connector call ceiling.

Prefer the Git Data path:

`current HEAD → base tree → create_tree → create_commit → update_ref`.

For roughly 3+ related files, especially KO/EN pairs plus indexes/state/navigation:

1. Read current `refs/heads/main`.
2. Read its tree SHA.
3. Call `create_tree` once with all changed file entries. Text entries may use inline `content`, so separate `create_blob` calls are not required.
4. Create one commit with current HEAD as parent.
5. Move `main` with `update_ref(..., force=false)`.
6. Verify the resulting HEAD and critical files.

This reduces write calls from O(N) per file to approximately three core write calls regardless of file count.

Concurrency rule: never force-update from a stale parent. If HEAD moves during the batch, re-read HEAD/tree and rebuild the commit.

Batch commits also reduce intermediate inconsistency between KO/EN, indexes, registries, and navigation pointers.

Status: use batch-tree commits as the default multi-file write path in GitHub storage-only mode.
