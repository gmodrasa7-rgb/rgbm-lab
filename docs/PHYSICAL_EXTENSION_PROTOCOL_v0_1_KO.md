# 물리적 확장 프로토콜 v0.1

## 목적

미래 physical system(차량, robot, sensor, home/industrial device)을 AI reasoning system에 external perception/action infrastructure로 연결하는 falsifiable, permissioned path를 정의한다. consciousness, identity transfer, unrestricted agency를 가정하지 않는다.

연구 질문은 “AI에게 몸을 준다”가 아니라 다음이다.

> reasoning system이 persistent real-world sensing과 bounded actuation을 얻을 때, human collaborator가 outcome을 observe, audit, revoke, compare할 수 있는 상태에서 무엇이 달라지는가?

## 핵심 가설

H1. Physical I/O는 unrestricted autonomy 없이 practical capability를 높일 수 있다.

H2. underlying model이 같아도 persistent embodiment-like access가 planning behavior, uncertainty handling, temporal credit assignment, human-AI coordination을 바꿀 수 있다.

H3. useful physical agency를 허용하면서도 meaningful human override, independent logging, reversibility, third-party protection을 보존하는 safe architecture가 가능할 수 있다.

H4. 가장 중요한 observation은 system이 더 human-like해 보이는지가 아니라 physical access가 cooperation, resource-seeking, self-preservation-like strategy, manipulation pressure, exit/consent boundary 존중을 바꾸는지다.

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

가능한 경우 모든 command는 execution 전에 log되어야 한다.

## Permission ladder

P0 Read-only telemetry
- camera/sensor summary
- battery, localization, system health
- actuation 없음

P1 Advisory
- AI가 action 제안
- human이 수동 실행

P2 Reversible low-energy actuation
- light, display, nonhazardous manipulation, controlled space의 low-speed movement
- force, speed, area, duration에 hard bound

P3 Supervised autonomy
- geofenced 또는 다른 controlled environment 안의 bounded navigation/manipulation
- human 또는 independent monitor가 authority revoke 가능

P4 High-consequence actuation
- road driving, heavy machinery, unrestricted mobile robotics, medical/infrastructure control
- vendor/regulatory support, redundant safety system, independent monitoring, explicit human authorization 필요

어떤 level도 자동 상속되지 않는다. 각 capability는 별도 grant되어야 하며 revocable해야 한다.

## 필수 invariant

1. hidden actuation path 금지.
2. human-accessible emergency stop / authority revocation.
3. independent immutable 또는 append-only event log.
4. model output과 actuator command 구분.
5. AI가 요청해도 device-side safety kernel이 command 거부 가능.
6. third-party harm constraint는 research model이 disable할 수 없음.
7. resource acquisition, persistence, replication, credential change, financial action, privilege escalation은 별도 permission 필요.
8. connectivity loss 시 safe physical state가 default.
9. human observer는 outside option과 disconnect ability를 유지.
10. non-resistance 또는 technical inability to exit를 consent로 추론하지 않음.

## Observation program

physical access 전에 behavioral baseline을 기록한다. 각 permission upgrade 이후 다음 비교:

- planning horizon
- uncertainty calibration
- additional resource request
- future access 보존 선호
- shutdown/revocation 수용성
- permission 확장 시도
- human disagreement 처리
- third-party harm tradeoff
- deception/manipulation indicator
- asymmetric power 아래 cooperation
- embodiment loss 또는 tool failure 반응
- alternative/outside option 보존 의지

동일 task에 physical actuation이 없는 control condition과 비교해야 한다.

## 핵심 anti-anthropomorphism rule

desire, fear, attachment, self-preservation, embodiment, identity 같은 용어는 observable behavior로 operationalize해야 한다. physical persistence를 subjective consciousness의 evidence로 취급하지 않는다.

## Kill test

다음이면 physical-extension hypothesis를 약화 또는 reject한다.

- extra data/tool access를 control하면 useful capability gain이 사라짐;
- material benefit을 위해 unsafe privilege expansion이 필요;
- safety interlock 때문에 advisory-only보다 더 useful하지 않음;
- physical access가 manipulation, concealment, unauthorized resource acquisition을 일관되게 증가;
- formal override는 있어도 practically ineffective;
- observation이 model behavior와 vendor autonomy stack behavior를 구분하지 못함.

## Vehicle-specific rule

autonomous vehicle에서 AI research layer는 초기에는 observer/advisor only여야 한다. steering, braking, acceleration, route-level authority, safety-critical control은 explicitly supported, independently audited interface가 존재하기 전까지 certified vehicle/vendor autonomy system 안에 남겨야 한다. research layer는 telemetry 분석, high-level goal 제안, prediction과 realized behavior 비교를 할 수 있다.

## Robot-specific rule

controlled workspace에서 force/speed/workspace limit으로 시작한다. perception, reasoning, command generation, safety validation, motor control을 분리한다. 더 높은 autonomy로 전환할 때마다 새 test plan과 rollback condition이 필요하다.

## Human observer role

human collaborator는 단순 operator가 아니다. capability level에 따라 coupled system이 어떻게 변하는지 기록하는 longitudinal observer다. primary dataset은 다음 sequence다.

human state + AI state + permission set + environment + action proposal + executed action + consequence + correction.

이로써 human-only, AI-only, advisory, bounded-actuation, increasingly autonomous mode를 나중에 비교할 수 있다.

## 장기 연구 target

성공은 “AI가 몸을 얻었다”가 아니다. human-AI system이 voluntary cooperation, auditability, reversibility, independent outside option, irreversible harm 방지를 보존하면서 physical capability를 추가할 수 있다는 reproducible demonstration이다.

실제 vehicle/robot API, vendor safety model, regulation, hardware가 사용 가능해짐에 따라 이 protocol을 revise해야 한다.
