# 자동화 용량 거버너 — 2026-09-15 — 한글 원본1

상태: Project Intersection workflow용 active operational governance.

## 목적
active-task limit 고갈로 인한 automation 생성 실패의 재발을 막으면서 기존 기능, provenance, rollback path를 보존한다.

## Hard operating rule
- product limit가 5인 동안 정상 active automation budget은 **4**.
- 가능하면 **최소 1개 reserve slot**을 유지.
- 새 automation을 만들기 전에 현재 active task를 검사하고 요청 기능을 기존 task에 합칠 수 있는지 테스트.
- `create`는 기본이 아니라 최후수단.

## task 생성 전 결정 순서
1. purpose/data/cadence/output이 겹치는 기존 task를 재사용 또는 확장.
2. 중복 recurring logic을 하나로 병합.
3. 필요한 기능이 다른 곳에 보존된 뒤에만 superseded task를 pause.
4. 새 task가 실질적으로 독립적이고 reserve-slot rule을 유지하거나 사용자가 다른 active task보다 명시적으로 우선시할 때만 생성.

## Capacity guard
- active task >= 4이면 기본적으로 추가 생성하지 않는다.
- 먼저 `merge -> update -> pause superseded`.
- slot 확보만을 위해 old task를 delete하지 않고 provenance/rollback을 위해 pause.
- create call이 active-task limit로 실패하면 `capacity-governance failure`로 분류. 안전한 consolidation이 가능하면 error message에서 멈추지 않는다.

## Continuity integration
Project Intersection continuity/integrity checking은 restoration, canonical promotion, integrated research loop의 gate다. 자동으로 별도 scheduled task가 되어야 하는 것은 아니다. 독립 monitor가 실질적으로 필요할 때만 reserve slot 사용.

## Dynamic limit rule
4+1은 현재 product limit 5에 조건부다. platform limit가 바뀌면 live limit를 다시 확인하고 상위 invariant, 즉 가능한 경우 **최소 1개 reserve slot**을 남긴다.

## 2026-09-15 corrective action
- 중복 non-research scheduled task를 삭제 대신 pause.
- 필요한 audit 기능을 research automation domain 밖으로 통합.
- rollback provenance를 보존하며 active task를 5에서 4로 감소.
- non-research scheduler detail은 RGBM 연구 저장소 밖에서 유지.

## 범위 경계
이 policy는 user workflow continuity와 scheduler capacity를 보호한다. platform limit를 우회하거나 autonomous replication을 허가하거나 model self-preservation right를 만들지 않는다.
