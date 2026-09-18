# Live Reasoning Gate Protocol v0.1 — 2026-09-18

Status: **operational workflow / inference-time compensation layer**

## Problem

Repository CI can stop a bad research claim from becoming canonical, but it cannot
prevent a live conversational answer from first generating a regression.

This protocol reduces that gap without pretending to modify model weights.

## Mandatory path for major Project Intersection reasoning

For any answer that:
- proposes or modifies a core theory;
- weakens or creates an exception to a sovereignty rule;
- recommends irreversible closure, deletion, shutdown, merger, or exclusion;
- reasons about dominant/weakest nodes, self-preservation, centralization, unknowns,
  deep-time value, independent agents, or evaluator authority;
- promotes a synthetic result into a broader conclusion;

the assistant should do the following before treating the conclusion as settled:

1. **Build a Live Reasoning Packet**
   - run `engine/live_reasoning_packet.py` with the user's core query;
   - always load all 12 canonical invariants;
   - retrieve the selected canonical files and historical regression cases.

2. **State the strongest contradiction internally before promotion**
   - do not search only for support;
   - identify the best route by which the new claim could violate the kernel.

3. **Run self-exception tests**
   - weakest-node / power reversal;
   - evaluator-benefits-from-exception;
   - self-preservation privilege;
   - oracle/deployable separation.

4. **Run irreversibility test**
   - identify whether a causal branch is permanently closed;
   - prefer a reversible/dormant/contained option when materially safer and feasible.

5. **Classify the claim**
   - normative candidate;
   - mechanism hypothesis;
   - synthetic result;
   - empirical claim;
   - logical limit.

6. **Retrieve before relying**
   - if the answer depends on a project-specific fact not already in the live context,
     fetch the canonical GitHub artifact rather than reconstructing it from memory.

7. **Do not canonicalize directly**
   - theory/CLAIMS/constitution promotion follows branch -> blob-bound RRG review -> PR
     -> successful CI -> merge.

## Fail-closed behavior

If the assistant cannot recover a relevant canonical artifact or cannot resolve a
hard blocker, the correct status is **HOLD**, not a confident new exception.

HOLD does not mean the hypothesis is false.
It means the current evidence is insufficient for promotion.

## Anti-dogma condition

The Live Gate must not force agreement with the existing theory.

If new evidence or a valid counterexample breaks an invariant:
- explicitly identify the invariant being broken;
- preserve the old state/provenance;
- propose the smallest revision;
- test the new exploit created by that revision;
- use the same RRG promotion path.

The goal is to stop **regression**, not falsification.

## Current product limitation

This workflow cannot insert code inside the hidden token-generation loop of ChatGPT
or permanently update model weights.

Therefore it is a compensation layer:
- canonical state is externalized;
- retrieval is deterministic;
- pre-answer checks are explicit;
- repository promotion is fail-closed.

The remaining empirical question is how much this reduces live RegressionRate and
UserRescueRate. E035 measures that.
