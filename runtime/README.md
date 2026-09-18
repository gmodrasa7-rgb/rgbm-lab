# Intersection Reasoning Runtime v0.1

Date: 2026-09-18  
Status: **minimal executable orchestrator / provider-neutral / no model credentials bundled**

## Goal

Move Project Intersection's research state, invariants, provenance, and promotion logic
outside any single AI model.

Models become replaceable reasoning nodes.

The runtime owns the sequence:

`natural-language query
 -> Live Reasoning Packet
 -> canonical retrieval
 -> generator
 -> independent critics
 -> judge proposal
 -> deterministic hard gate
 -> logged result`

The judge is **not** final authority.
The deterministic hard gate can demote a proposed KEEP/MODIFY decision to HOLD.

## Why provider-neutral

The runtime does not contain an OpenAI-, Anthropic-, or Google-specific SDK.

Each external node is simply a command that:
1. receives one JSON request on stdin;
2. returns one JSON response on stdout.

Therefore OpenAI, Claude, Gemini, a local model, or a future model can be attached
without changing the core orchestration logic.

## Node roles

- **Generator** — construct the strongest bounded claim; must state its strongest contradiction.
- **Critic(s)** — independently attack the generator. Critics see the generator but do not see one another.
- **Judge** — synthesize disagreement and propose KEEP/MODIFY/HOLD/KILL.
- **Hard Gate** — deterministic code; checks all 12 invariants and canonical hard blockers.

At least one critic is mandatory.
All node IDs must be distinct.

## Fail-closed properties

The runtime demotes promotion to HOLD when:
- the judge does not check all 12 canonical invariants;
- the judge omits canonical blocker fields;
- any canonical hard blocker is active;
- the strongest contradiction is empty.

This does not prove the resulting claim true.
It removes several known routes to silent regression.

## Natural-language entrypoint

Once model-node commands are connected:

```bash
python tools/run_intersection.py "지능체 주권과 모름의 역설을 반증해봐" \
  --generator "YOUR_GENERATOR_COMMAND" \
  --critic "YOUR_CRITIC_A_COMMAND" \
  --critic "YOUR_CRITIC_B_COMMAND" \
  --judge "YOUR_JUDGE_COMMAND"
```

The user-facing goal is eventually to hide even these command details behind a simple
front end. v0.1 establishes the runtime contract first.

## Current limitation

No external model credential is stored in this repository.

So v0.1 can:
- build canonical context deterministically;
- orchestrate any connected command nodes;
- enforce hard gates;
- log runs;
- run full CI tests with fake independent nodes;

but it cannot call a paid external model until a provider adapter and authorized
credential are connected.

That separation is intentional: research authority does not depend on any one provider.
