# U44 — 반례: 현재 독립 활성화권이 있어도 사후 회수 가능하면 deep-time 복구권은 보존되지 않는다

## 원자단위
반례 1개. 주장 유형: 논리/synthetic + mechanism candidate. 현실 검증이 아니다.

## 관찰
U43은 기술적으로 독립된 hot standby라도 활성화 capability가 상대 권력자에게 종속되면 실질 복구경로가 아님을 보였다. 그러나 현재 시점에 weakest node가 독립 credential·키·quorum을 모두 보유하더라도, 그 권한을 미래에 다른 주체가 일방적으로 취소·회수할 수 있다면 현재의 독립성은 deep-time 독립성을 보장하지 않는다.

## 가설
현재 weakest node가 독립 activation credential·key·quorum을 보유하고 실제 failover가 가능하면, 그 복구권은 미래에도 보존된다.

## 숨은 가정
현재 유효한 capability의 지속성 또는 회수 불가능성이 암묵적으로 보장된다고 가정한다. 즉 capability를 '현재 행사 가능성'으로만 평가하고 그 capability 자체의 수명·갱신·취소 권한 그래프를 평가하지 않는다.

## 경쟁가설
Deep-time 복구권은 현재 capability 보유 여부뿐 아니라 capability의 미래 지속성을 누가 통제하는지에 좌우된다. 특히 credential expiry, certificate revocation, key rotation, account disable, quorum-membership 변경, firmware trust-root 변경 중 하나가 외부 권력자의 단독 통제 아래 있고 독립 재발급·재구성 경로가 없다면 현재의 독립 활성화권은 시간에 따라 소멸할 수 있다.

## 가장 강한 반례
A와 B에서 W의 권리·절차·hot standby F·실패도메인 독립성·독립 비축·`T_switch < T_survive`·현재 activation credential K·현재 독립 quorum Q·현재 성공하는 break-glass 시험을 모두 동일하게 둔다. 시점 t0에서는 A와 B 모두 P의 협조 없이 F를 활성화할 수 있다.

차이는 하나뿐이다. A에서는 K/Q의 유효성을 W와 독립된 다중 주체 없이는 취소할 수 없고, W에게 독립 재발급·재구성 경로가 있다. B에서는 P가 t1에 trust-root/credential registry에서 K를 일방적으로 revoke하거나 Q의 membership을 변경할 수 있으며, W에게 P와 독립된 재발급 경로가 없다.

P는 t0의 break-glass를 방해하지 않는다. 대신 정상기간에 K를 회수한 뒤 t2에 주 경로 S를 차단한다. 그 결과 t0에서는 동일하게 '독립 활성화권 보유'로 관측되던 A와 B가 t2에서 갈린다. A는 F로 전환하지만 B는 이미 capability가 소멸하여 전환하지 못한다.

따라서 `현재 독립 활성화권 보유`는 `deep-time 복구권 보존`을 함의하지 않는다. 평가 단위에는 capability의 생성·갱신·회수·재발급·trust-root 변경 권한까지 포함되어야 한다.

## 반례의 약점
B의 회수는 실제 활성화 경로가 의존하는 trust-root 또는 authorization layer에 효력을 가져야 한다. W가 완전히 독립된 trust-root를 소유하고 장기적으로 자체 갱신할 수 있거나, 회수 이후에도 P와 독립된 재구성 경로가 있으면 이 반례는 약해진다. 반대로 '취소 불가능'을 절대화하면 탈취된 키·오작동 주체를 격리하지 못하는 새로운 위험이 생긴다.

## 검증 가능한 예측
동일 상태기계에서 t0의 failover 성공을 고정하고 `revocation_authority=P`와 `independent_reissuance=false`만 결합한 경우, t1 revoke 후 t2 장애에서만 B의 failover가 실패해야 한다. 독립 재발급 또는 P 단독으로 변경할 수 없는 threshold trust-root를 추가하면 이 특정 실패가 사라져야 한다.

## 최소비용 실험
`credential_valid`, `revocation_authority`, `independent_reissuance`, `quorum_valid`, `S_available`, `F_ready`만 가진 3시점(t0/t1/t2) 결정론적 상태기계를 만든다. t0에서 A/B 모두 failover 성공을 확인한 뒤 t1의 revoke 가능성만 달리하고 t2에서 재시험한다. synthetic 결과를 현실 검증으로 승격하지 않는다.

## 판정
- `현재 독립 활성화권 보유 ⇒ deep-time 복구권 보존`: **KILL**
- 현재 독립 credential·key·quorum·break-glass 시험: **KEEP (현재 시점 기술자, 불충분)**
- `capability lifecycle 독립성 × 회수권 분산 × 독립 재발급/재구성 × 주기적 미래시점 failover 시험`: **KEEP (mechanism candidate)**
- `복구권은 절대 취소 불가능해야 한다`: **KILL** — 탈취·오작동·권한이전 상황의 안전한 회수도 필요하므로 핵심은 회수 금지가 아니라 일방적 적대 회수 방지와 독립 복구 가능성이다.
- 현실 효과크기·빈도: **HOLD (empirical)**

## 체크포인트
다음 단일 작업: capability lifecycle·회수권 분산·독립 재발급까지 동일하게 고정하고, trust-root 또는 재발급 절차를 미래 세대가 이해·재구성할 수 있는 지식/도구의 보존 여부만 달리하여 `제도적 복구권 보존 ⇒ deep-time 실행가능성 보존`을 공격하는 반례 1개를 구성한다.