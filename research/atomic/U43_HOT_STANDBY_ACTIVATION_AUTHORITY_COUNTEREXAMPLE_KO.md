# U43 — 반례: 기술적으로 독립된 hot standby도 활성화 권한이 종속되면 실질 복구경로가 아니다

## 원자단위
반례 1개. 주장 유형: 논리/synthetic + mechanism candidate. 현실 검증이 아니다.

## 관찰
U42는 대체경로의 명목상 존재가 실패도메인 상관과 전환시간 때문에 실질 복구가능성을 보장하지 않음을 보였다. 그러나 실패도메인이 독립되고 hot standby가 이미 준비되어 있으며 전환시간도 충분히 짧더라도, 실제 활성화에 필요한 자격증명·키·승인권이 외부 권력자에게 종속될 수 있다.

## 가설
권리·절차·AR·로그·분류·메타거버넌스·실패도메인 독립성·hot standby·`T_switch < T_survive`가 동일하면 실질 복구가능성도 동일하다.

## 숨은 가정
기술적 대체경로의 존재가 곧 그 경로를 weakest node가 독립적으로 활성화할 권한과 수단까지 보유함을 뜻한다고 가정한다.

## 경쟁가설
복구가능성은 기술적 준비상태뿐 아니라 활성화에 필요한 capability의 통제 그래프에 좌우된다. 특히 credential, signing key, quorum approval, DNS/routing 변경권, 결제·연료 해제권 중 하나라도 상대 권력자가 단독 차단 가능한 필수 관문이면 hot standby는 독립 복구경로가 아닐 수 있다.

## 가장 강한 반례
A와 B에서 W의 권리, AR, 로그, 독립 분류, 메타거버넌스, 주 경로 S, 실패도메인이 독립된 hot standby F, 충분한 독립 비축, `T_switch < T_survive`를 모두 동일하게 둔다. F는 기술적으로 정상이며 필요한 데이터도 최신 상태다.

A에서는 W가 F 활성화용 서명키 K를 독립 보유하고 단독으로 failover를 실행할 수 있다. S가 차단되면 W는 즉시 F를 활성화해 독립성을 유지한다.

B에서는 동일한 F와 K가 존재하지만 활성화 트랜잭션에 P의 추가 서명 A가 필수다. P가 S 접근 종료와 동시에 A 제공을 거부하면 F 자체에는 아무 장애가 없어도 W는 failover를 완료할 수 없다. `T_switch`의 기술적 값은 짧지만 실제 전환은 권한 관문에서 무기한 정지한다.

따라서 `기술적으로 독립된 hot standby 존재`는 `실질 복구가능성`을 함의하지 않는다. 복구경로 평가는 자원·시간뿐 아니라 필수 활성화 capability를 누가 단독 차단할 수 있는지 포함해야 한다.

## 반례의 약점
B는 P의 승인이 실제 필수 관문이어야 한다. W가 사전에 독립 credential을 보유하거나, threshold 구조에서 P 없이도 충분한 독립 주체가 quorum을 만들 수 있거나, 검증된 break-glass 경로가 존재하면 이 특정 포획경로는 약해진다. 반대로 break-glass 자체가 동일 관리자·키·인프라에 의존하면 해결이 아니다.

## 검증 가능한 예측
나머지를 고정한 상태기계에서 A는 `activation_requires_P=false`, B는 `activation_requires_P=true`만 달리하면 S 차단 후 F 활성화 결과가 갈린다. B에 P와 독립된 사전위임 credential 또는 독립 quorum을 추가하면 이 특정 실패는 사라져야 한다.

## 최소비용 실험
S/F 두 경로와 `S_available`, `F_ready`, `activation_key`, `approval_P`, `T_switch`, `T_survive`만 가진 결정론적 상태기계를 만든다. `F_ready=true`, 실패도메인 독립, `T_switch<T_survive`를 고정하고 `approval_P`의 필수성만 바꿔 failover 성공 여부를 비교한다. synthetic 성공을 현실 검증으로 승격하지 않는다.

## 판정
- `기술적으로 독립된 hot standby가 있으면 실질 복구가능성이 보존된다`: **KILL**
- hot standby·실패도메인 독립성·짧은 전환시간: **KEEP (필요할 수 있으나 불충분)**
- `독립 활성화 capability × 비종속 credential/키 × 독립 quorum × 실제 failover 시험`: **KEEP (mechanism candidate)**
- `모든 외부 승인관문은 위험하므로 제거해야 한다`: **KILL** — 오작동·도난·오용 방지를 위한 승인도 있으므로 핵심은 승인 존재가 아니라 단독 적대적 차단 가능성과 독립 복구경로다.
- 현실의 효과크기·빈도: **HOLD (empirical)**

## 체크포인트
다음 단일 작업: 활성화 credential·키·독립 quorum까지 동일하게 고정하고, 비상용 break-glass 권한의 사후 취소·회수 가능성만 달리하여 `현재 독립 활성화권 보유 ⇒ deep-time 복구권 보존`을 공격하는 반례 1개를 구성한다.