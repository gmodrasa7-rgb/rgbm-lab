# Runtime Security Boundary

Date: 2026-09-18

## Never commit secrets

Do not store:
- API keys;
- access tokens;
- provider cookies;
- private credentials;
- raw private conversation exports

inside this repository.

Provider adapters must read credentials from the local environment or an authorized
secret manager.

## Runtime logs

Runtime run logs may contain:
- user queries;
- canonical research context;
- model outputs;
- critic outputs;
- evaluator notes.

Therefore `runtime/runs/` is local-only by default and must not be committed.

A result should enter canonical research only through the existing RRG
branch -> review -> PR -> CI -> merge promotion path.

## Authority boundary

External models are untrusted reasoning nodes.

No provider node may:
- directly write canonical theory;
- change the invariant kernel;
- merge a pull request;
- clear a hard blocker by side effect;
- gain authority merely from higher model capability.

The runtime hard gate owns admissibility checks.
GitHub RRG owns canonical promotion.
