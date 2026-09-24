# U29 — 반례: 동일한 override 권력도 사후 탐지·귀속·복구 가능성이 다르면 반복 상호작용의 optionality가 달라질 수 있다

## 원자단위
반례 1개. 주장 유형: 논리/synthetic + mechanism candidate. 현실 경험검증이 아니다.

## 관찰
U28은 veto/fallback과 명목상 권한이 같아도 override의 실제 집행가능성이 다르면 단일 사건의 복구 optionality가 달라질 수 있음을 보였다. 그러나 override 권력과 규칙 자체가 동일하더라도, 행사 사실이 이후 상태에 남고 독립적으로 귀속·교정될 수 있는지는 별도 변수다.

## 가설
veto 집행가능성, override 권한·조건·지연이 동일하면 반복 상호작용의 장기 optionality도 동일하다.

## 숨은 가정
override가 발생한 뒤 그 사실과 행위자를 충분히 탐지·귀속할 수 있고, 잘못된 override가 확인되면 다음 라운드 전에 권한·상태·복구경로를 교정할 수 있다고 가정한다.

## 경쟁가설
동일한 override 권력과 동일한 첫 실패를 가져도 사후 탐지·귀속·복구 경로가 다르면 오류가 반복되는 횟수와 미래 reachable state-space가 달라질 수 있다.

## 가장 강한 반례
A와 B는 U28과 동일한 verifier, veto, fallback, interlock, P의 override 권한·조건·지연, 자원과 라운드별 deadline을 가진다. 첫 라운드에서 P는 두 시스템 모두 같은 시점에 veto를 override하여 잘못된 비가역 R2를 commit한다. 즉 첫 사건의 피해와 즉시 optionality 손실은 동일하다.

차이는 사후 경로 하나뿐이다. A에서는 override 명령이 P가 수정할 수 없는 append-only 외부 로그와 독립 센서에 남고, R2 결과와 시간순서를 결합하면 P의 override가 필요조건이었음을 다음 라운드 전에 식별할 수 있다. 정해진 교정 절차가 P의 단독 override를 일시 정지하고 독립 fallback을 복원한다. 이후 동일 오류가 재발해도 R3 경로가 보존된다.

B에서는 P가 override 실행경로와 유일한 감사로그를 함께 통제한다. 첫 피해는 A와 동일하지만 override 이벤트를 삭제해 `veto가 없었다`와 `veto 후 override가 있었다`를 사후 관측으로 구별할 수 없다. 따라서 동일 교정 규칙이 있어도 발동 조건을 만족시킬 증거가 없고 P의 권한이 유지된다. 같은 오류가 반복되면 추가 복구경로가 제거된다.

따라서 `동일 veto 집행가능성 + 동일 override 규칙/권력`만으로 반복 상호작용의 optionality가 결정되지 않는다. 사건 후의 독립 탐지가능성, causal attribution 가능성, 교정 권한의 독립성도 상태변수다.

## 반례의 약점
감사 가능성이 높다고 자동으로 정확한 귀속이 보장되지는 않는다. append-only 로그도 공통 센서 오류나 잘못된 causal model 때문에 오귀속될 수 있고, 자동 제재는 공격자가 로그를 조작해 정상 행위자를 제거하는 경로가 될 수 있다. 따라서 accountability 자체를 절대 안전장치로 승격할 수 없다.

## 검증 가능한 예측
동일한 override 정책과 동일한 첫 실패를 replay하는 다중라운드 synthetic 상태기계에서 `독립 로그 존재`, `행위자-로그 failure-domain 분리`, `귀속 후 교정권 독립성`만 변화시키면 두 번째 이후 라운드의 반복 비가역 commit 수와 reachable recovery paths가 달라지는 영역이 존재한다.

## 최소비용 실험
U28 상태기계에 라운드 2개와 audit state 하나만 추가한다. 첫 라운드는 A/B 모두 동일한 override와 R2 실패를 강제한다. A는 override event를 독립 append-only state에 보존하고 확인 시 P override를 다음 라운드에서 정지한다. B는 동일 event를 관측불가능하게 만든다. 두 번째 라운드의 R3 도달가능성을 비교한다. 이후 별도 실험에서 false attribution을 주입해 accountability 메커니즘의 역효과를 검사한다.

## 판정
- 동일 veto 집행가능성 + 동일 override 규칙/권력 ⇒ 동일 반복 optionality: **KILL**
- override 권력·규칙: **KEEP (제한적 기술자)**
- 독립 사후 탐지·causal attribution·교정/복구 권한 분리: **KEEP (mechanism candidate)**
- 완전한 감사로그가 있으면 안전하다: **KILL**
- 현실 시스템에서 accountability 경로가 장기 optionality에 미치는 효과크기: **HOLD (empirical)**

## 체크포인트
다음 단일 작업: 사후 탐지·귀속·교정 가능성까지 동일하지만, 교정 조치 자체의 가역성 또는 오귀속 시 독립 항소/복구경로 차이만으로 weakest-node optionality가 갈리는 반례 1개를 구성한다.