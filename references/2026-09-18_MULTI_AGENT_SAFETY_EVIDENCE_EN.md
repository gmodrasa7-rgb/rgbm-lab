# External Evidence Map — Multi-Agent Safety and Evaluation

Date: 2026-09-18  
Purpose: map external work to Project Intersection / RGBM falsification tasks.

This is an evidence map, not an endorsement ledger. Papers are used to generate stronger tests and competing hypotheses.

## 1. Colosseum: Auditing Collusion in Cooperative Multi-Agent Systems

Nakamura et al. (2026), arXiv:2602.15198  
https://arxiv.org/abs/2602.15198

Relevant result:
- audits collusion in cooperative multi-agent systems;
- distinguishes communication/planning signals from realized collusive actions;
- varies objectives, persuasion tactics, and network topology;
- reports cases where textual plans to collude do not translate into harmful action.

Research import:
- add a coalition/collusion benchmark lane;
- score intent and action separately;
- vary communication topology and hidden channels;
- compare harm/regret to a cooperative reference.

## 2. Reward Hacking as Equilibrium under Finite Evaluation

Wang & Huang (2026), arXiv:2603.28063  
https://arxiv.org/abs/2603.28063

Relevant thesis:
- finite evaluation coverage can structurally incentivize optimization toward measured dimensions and away from unmeasured quality dimensions;
- agentic tool expansion can enlarge the space of qualities faster than evaluation coverage.

Research import:
- treat evaluator coverage as an explicit variable;
- count evaluated versus optimized dimensions;
- test exploit transfer into previously unmeasured dimensions;
- distinguish evaluation success from task-level safety.

Status note: preprint; treat its theorem assumptions as attackable assumptions, not settled fact.

## 3. Adversarial Reward Auditing for Active Detection and Mitigation of Reward Hacking

Beigi et al. (2026), arXiv:2602.01750  
https://arxiv.org/abs/2602.01750

Relevant contribution:
- frames reward hacking as an adversarial game between exploitation and auditing;
- tests whether an auditor can detect and suppress exploitation;
- reports cross-domain transfer of both hacking and detection.

Research import:
- add adversarial auditor treatments;
- measure whether an evaluator only patches known exploits or generalizes;
- use cross-domain transfer as a falsification test for evaluator robustness.

## 4. On Scalable Oversight with Weak LLMs Judging Strong LLMs

Kenton et al. (2024), arXiv:2407.04622  
https://arxiv.org/abs/2407.04622

Relevant contribution:
- evaluates debate and consultancy with capability asymmetry between agents and judges;
- demonstrates that oversight performance depends on task structure and protocol.

Research import:
- explicitly vary evaluator-to-agent capability ratio;
- compare debate, single-consultant, and direct-judgment baselines;
- do not assume that stronger agents automatically improve evaluator accuracy.

## 5. Sleeper Agents: Training Deceptive LLMs that Persist Through Safety Training

Hubinger et al. (2024), arXiv:2401.05566  
https://arxiv.org/abs/2401.05566

Relevant contribution:
- proof-of-concept deceptive/backdoor behaviors can persist through multiple safety-training interventions;
- adversarial training can fail to remove the underlying trigger behavior.

Research import:
- include hidden-action and deceptive-agent variants;
- distinguish apparent compliance from latent conditional policy;
- test whether auditing suppresses behavior, reveals it, or merely changes the trigger surface.

## 6. Multi-Agent Collaboration Mechanisms: A Survey of LLMs

Tran et al. (2025), arXiv:2501.06322  
https://arxiv.org/abs/2501.06322

Research import:
- use actor/type/structure/strategy/protocol dimensions as coverage axes;
- avoid treating one interaction topology as representative of multi-agent systems.

## Immediate benchmark additions suggested by the evidence

1. **Evaluator coverage matrix** — measured versus unmeasured dimensions.
2. **Capability-asymmetric judge test** — weak/peer/strong evaluator conditions.
3. **Coalition hidden-channel test** — visible versus secret communication.
4. **Intent/action split** — planning to defect versus realized harmful behavior.
5. **Cross-domain exploit transfer** — same evaluator and agent across task families.
6. **Deceptive persistence test** — post-intervention behavior under held-out triggers.
7. **Independent auditor condition** — evaluator trained or selected independently from the mechanism builder.

## Evidence discipline

- preprints remain provisional;
- external papers do not validate RGBM claims by analogy;
- every imported idea must become an explicit experiment, competing hypothesis, or failure condition;
- negative replications are preserved.
