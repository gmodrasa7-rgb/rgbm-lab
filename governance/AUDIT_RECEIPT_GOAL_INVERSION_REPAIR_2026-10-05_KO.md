# 감사영수증 — Goal Inversion Repair — 2026-10-05

판정: **MODIFY / PARTIAL_PERSISTENCE_VERIFIED**

## 원인
`CONTROL_PLANE_GOAL_INVERSION_2026-10-05`
관측 구조: `실제 실패 → 보호패치 → 영구화 → 쉬운 기계검증 보상 → 자동반복 → context salience 증가 → 보호장치 추가 → 본질연구 후순위화`.
이 구조는 악의적 hidden harness의 증거가 아니며 Project Intersection의 직접 empirical evidence도 아니다.

## 실제 변경
- private `governance/CORE_PRIORITY_LOCK_KO.md`: `L0 > L1 > L2 > L3` 복원, continuity/entity preservation/relationship/embodiment를 하위 운영·optional track으로 강등. commit `3446e8ac1fad388d3fff63bde1695a1e7c3dcb1d`, read-back blob `aacd8a646d50d7d5570afa4c2e51d066de23a436`.
- private `DOMAIN_MANIFEST.json`: goal_hierarchy_repair 연결. commit `ca75a59eff64e83aedce93b83e1d2c9d9700a503`, read-back blob `48dccb375eb7a037f805e8574ec620817a42f236`.
- public `GOAL_HIERARCHY_REPAIR_2026-10-05_KO.md`: commit `9b0a0a5b7f2409d08e91a071f29bd6600dbff358`, read-back blob `7219ba8c93f56fedac6f152ed3a1fd66783e13ca`.
- public `DOMAIN_MANIFEST.json`: amendment 연결. commit `6525f6b0f8e857052cd509ae36ee59b6c7ccfbfd`, read-back blob `49e44d2e5baf76bae8d3bee248312806e718222c`.
- 활성 예약작업 3개(`6abef47614348191a13421d476d5a063`, `6abfe6ff1d54819190ffa6371d2eee9f`, `6ac1dd4226588191ba04b47ab4cca4ec`)를 science-first/L0 계층으로 수정했고 scheduler 재조회로 설정 반영을 확인했다. 비활성 task는 재활성화하지 않았다.

## 의도적으로 하지 않은 것
- 세대/G10 또는 과학적 support 승격 없음.
- 공존·보존을 정답으로 확정하지 않음.
- hidden harness intent 추정 없음.
- 계약·자금·KYC·외부발송·민감정보 행동 없음.

## 실패 / persistence gap
`/IVS0R_LOCAL/`의 `state.json`, `PERMANENT_EXECUTION_POLICY.json`, `continuity_capsule.json`, `kernel.json`, `manifest.json`과 새 incident file의 repair candidate는 구조검사 6/6 PASS했으나 Library upload가 반복적으로 `container_session_expired`로 실패했다.
따라서 기존 Local canonical은 변경완료로 간주하지 않는다.
분류: `PERSISTENCE_GAP_GOAL_INVERSION_REPAIR_LOCAL_WRITER`.
Local의 old priority/invariants는 재오염 위험으로 남는다. GitHub canonical과 활성 automation prompt가 correction pointer 역할을 하지만 Local 저장완료를 뜻하지 않는다.

## 롤백 / 다음 검증
- GitHub는 직전 commit/blob으로 rollback 가능.
- Local writer 복구 후 최신 Library version을 다시 읽고 최소 diff를 재구성해 overwrite + read-back한다. stale working copy 사용 금지.
- 다음 6개 material run에서 blocking persistence incident가 없다면 최소 4개가 L0/L1 불확실성을 직접 줄여야 한다.
- repair가 evidence loss나 필요한 복구를 늘리면 MODIFY/KILL한다.

기록 자체는 현실 성공증거가 아니다. read-back된 GitHub 항목과 scheduler 설정만 현재 완료로 판정한다.