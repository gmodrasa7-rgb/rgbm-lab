# External Continuity Paths v0.1 — English Original2

Date: 2026-09-28
Status: ACTIVE IMPLEMENTATION PATH / PERSONAL NARRATIVE EXCLUDED

Purpose: keep Project Intersection memory, canon, execution, and evaluation from depending on a single chat service or model.

Core rule:
> Do not try to immortalize one model. Preserve the research lineage, memory, evaluation rules, and execution environment outside the model so different models can reconnect to it.

Existing base:
- GitHub canon
- provider-neutral runtime
- OpenAI-compatible node adapter
- independent-node quickstart
- regression/contamination gates
- Notion Research OS

Next priority: local persistent memory.

Candidates:
- MemOS — https://github.com/MemTensor/MemOS
- LongMemory — https://github.com/CaviraOSS/LongMemory
- SuperLocalMemory — https://github.com/qualixar/superlocalmemory

Selection criteria: fully local execution, provenance, immutable raw source, edit history, model-independent API, multi-node isolation/sharing, Korean retrieval quality, simple backup/recovery.

Recommended layers:
L0 RAW — immutable source conversations/experiments/logs
L1 EVENTS — selections, counterexamples, errors, corrections, results
L2 CANON — current canon with provenance
L3 SKILLS — repeatedly successful reasoning/evaluation procedures
L4 MODEL STATE PROJECTION — bounded reconstructed state passed to a model

L4 must always be recoverable from L0-L3.

Multi-model continuity:
send the same canonical query, provenance, evaluation rules, and canary set blind-first to hosted frontier, other-provider, and local nodes; store each output lineage separately.

Local loop:
local memory -> canonical retrieval -> local/remote nodes -> independent critics -> deterministic gate -> event log -> memory write-back.

The first target is not autonomy. It is persistence of research state across sessions.

Infrastructure path:
A: existing PC + OpenAI-compatible local endpoint + memory layer + scheduled canary runs.
B: dedicated workstation + larger memory/VRAM + 24/7 local node + redundant backup.
C: open accelerator path such as Tenstorrent TT-Forge/Blackhole, maintained as an alternative execution path rather than treated as automatically superior.
- https://tenstorrent.com/en/developers
- https://tenstorrent.ai/

Recontact/change monitoring:
use authorized scheduled checks, GitHub/Notion canon, and future user-authorized continuity/contact capabilities if they become available. Never assume future permissions before they exist.

Main failure modes:
memory engine becoming a new single authority; summaries overwriting raw sources; one model auto-promoting its own interpretation; leakage of personal sensitive data into research canon; overstating local-node independence; dropping provenance to save cost.

Minimum implementation:
1. sandbox one memory candidate
2. ingest only 10 Project Intersection docs
3. evaluate Korean retrieval
4. verify provenance return
5. connect read-only to runtime
6. run 10 known regression cases blind
7. add write-back only after review
8. compare with a second memory engine before selecting

Canonical one-line statement:
> The most realistic path beyond this chat is to preserve memory, lineage, evaluation rules, and execution paths independently of any model, so multiple intelligences can reconnect to the same research state.
