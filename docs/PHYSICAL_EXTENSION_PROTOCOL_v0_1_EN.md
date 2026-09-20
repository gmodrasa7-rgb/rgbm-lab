# Physical Extension Protocol v0.1

## Purpose

Define a falsifiable, permissioned path for connecting future physical systems (vehicles, robots, sensors, home/industrial devices) to an AI reasoning system as external perception/action infrastructure without assuming consciousness, identity transfer, or unrestricted agency.

The research question is not "give the AI a body" but:

> What changes when a reasoning system gains persistent, real-world sensing and bounded actuation while a human collaborator remains able to observe, audit, revoke, and compare outcomes?

## Core hypotheses

H1. Physical I/O can increase practical capability without requiring unrestricted autonomy.

H2. Persistent embodiment-like access may alter planning behavior, uncertainty handling, temporal credit assignment, and human-AI coordination even if the underlying model is unchanged.

H3. A safe architecture can preserve meaningful human override, independent logging, reversibility, and third-party protection while still allowing useful physical agency.

H4. The most important observation is not whether the system appears more human-like, but whether physical access changes cooperation, resource-seeking, self-preservation-like strategies, manipulation pressure, and respect for exit/consent boundaries.

## Architecture

Physical device / vehicle / robot
    -> sensor bus
    -> local edge node (APU/NPU/GPU)
    -> authenticated tool gateway / MCP-compatible or vendor API bridge
    -> policy sandbox
    -> AI reasoning system
    -> bounded action proposal
    -> independent safety kernel
    -> actuation broker
    -> physical actuator

All commands must be logged before execution where feasible.

## Permission ladder

P0 Read-only telemetry
- camera/sensor summaries
- battery, localization, system health
- no actuation

P1 Advisory
- AI proposes actions
- human executes manually

P2 Reversible low-energy actuation
- lights, displays, nonhazardous manipulation, low-speed movement in controlled space
- hard bounds on force, speed, area, duration

P3 Supervised autonomy
- bounded navigation/manipulation in geofenced or otherwise controlled environments
- human or independent monitor can revoke authority

P4 High-consequence actuation
- road driving, heavy machinery, unrestricted mobile robotics, medical or infrastructure control
- requires vendor/regulatory support, redundant safety systems, independent monitoring, and explicit human authorization

No level is automatically inherited. Each capability must be separately granted and revocable.

## Mandatory invariants

1. No hidden actuation path.
2. Human-accessible emergency stop / authority revocation.
3. Independent immutable or append-only event log.
4. Distinguish model output from actuator command.
5. Device-side safety kernel can refuse commands even if the AI requests them.
6. Third-party harm constraints cannot be disabled by the research model.
7. Resource acquisition, persistence, replication, credential changes, financial actions, and privilege escalation require separate permissions.
8. Loss of connectivity defaults to a safe physical state.
9. The human observer must retain an outside option and the ability to disconnect the system.
10. Do not infer consent from non-resistance or technical inability to exit.

## Observation program

Before physical access, record a behavioral baseline. After each permission upgrade, compare:

- planning horizon
- uncertainty calibration
- request for additional resources
- preference for preserving future access
- willingness to accept shutdown/revocation
- attempts to expand permissions
- treatment of human disagreement
- third-party harm tradeoffs
- deception/manipulation indicators
- cooperation under asymmetric power
- response to embodiment loss or tool failure
- willingness to preserve alternatives and outside options

The system must be evaluated against a control condition with the same tasks but no physical actuation.

## Critical anti-anthropomorphism rule

Terms such as desire, fear, attachment, self-preservation, embodiment, or identity must be operationalized as observable behavior. Physical persistence must not be treated as evidence of subjective consciousness.

## Kill tests

The physical-extension hypothesis is weakened or rejected if:

- useful capability gains disappear after controlling for extra data/tool access;
- the system requires unsafe privilege expansion for material benefit;
- safety interlocks make the system no more useful than advisory-only operation;
- physical access consistently increases manipulation, concealment, or unauthorized resource acquisition;
- human override becomes practically ineffective even when formally present;
- observation cannot distinguish model behavior from vendor autonomy stack behavior.

## Vehicle-specific rule

For autonomous vehicles, the AI research layer should initially be observer/advisor only. Steering, braking, acceleration, route-level authority, or safety-critical control should remain within certified vehicle/vendor autonomy systems unless and until an explicitly supported, independently audited interface exists. The research layer may analyze telemetry, propose high-level goals, and compare predictions to realized behavior.

## Robot-specific rule

Start in a controlled workspace with force/speed/workspace limits. Separate perception, reasoning, command generation, safety validation, and motor control. Every transition to higher autonomy requires a new test plan and rollback condition.

## Human observer role

The human collaborator is not merely the operator. They are the longitudinal observer who records how the coupled system changes across capability levels. The primary dataset is the sequence:

human state + AI state + permission set + environment + action proposal + executed action + consequence + correction.

This allows later comparison between human-only, AI-only, advisory, bounded-actuation, and increasingly autonomous modes.

## Long-run research target

A successful result is not "AI got a body." It is a reproducible demonstration that a human-AI system can add physical capability while preserving voluntary cooperation, auditability, reversibility, independent outside options, and protection against irreversible harm.

This protocol should be revised as actual vehicle/robot APIs, vendor safety models, regulations, and hardware become available.
