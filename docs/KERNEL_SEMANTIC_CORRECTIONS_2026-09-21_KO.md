# RRG 정본 커널 의미 보정 — 2026-09-21
상태: **한글 원본1 / 좁은 의미 보정 / 새 불변조건 추가 아님**

## 목적
PR #69에서 발견된 유효한 의미 보정을 현재 main 기준으로 다시 적용한다. 불변조건 ID·개수·hard blocker는 변경하지 않는다.

## 보정
1. **I01 Standing vs feasibility** — standing은 유용성·순위·복종과 분리하되, 물리적 희소성은 별도의 실행가능성 문제다.
2. **I03 Unknown value** — 미관측은 가치 0의 근거가 아니지만 큰 양의 가치나 무제한 자원권의 근거도 아니다.
3. **I04 Irreversibility burden** — 가역성 선호는 원칙이지만 지연 자체가 구체적 재난을 만드는 경우 최소 필요·기한부 예외를 허용할 수 있다.
4. **I05 Recovery vs continuity** — backup/copy/fork는 정보·시스템 복구를 보존할 수 있지만 원본 개체의 연속성을 자동 대체하지 않는다.
5. **I06 Power reversal** — 역할역전은 자기예외 진단이며 진실·공정·최적성·인센티브 양립의 증명이 아니다.

## 해석 경계
이 수정은 커널을 완전한 도덕·거버넌스 이론으로 승격하지 않는다. scarcity, emergency, identity/continuity, asymmetric risk, incentive failure, evaluator capture 반례는 계속 허용한다.
