# U28 — 반례: 명목상 동일한 veto/fallback도 실제 집행가능성과 override 권력 비대칭이 다르면 복구 optionality가 달라질 수 있다

## 원자단위
반례 1개. 주장 유형: 논리/synthetic + mechanism candidate. 현실 경험검증이 아니다.

## 관찰
U27은 동일한 verifier 오류구조와 동일한 false consensus에서도 비가역 행동 전 독립 veto/fallback 유무가 optionality를 바꿀 수 있음을 보였다. 그러나 veto/fallback이 문서상 존재하는 것과 실제로 비가역 commit을 차단할 수 있는 것은 동일하지 않다.

## 가설
정보·verifier 오류구조·false consensus·veto/fallback 규칙과 명목상 veto 권한이 동일하면 복구 optionality도 동일하다.

## 숨은 가정
veto 신호가 발생하면 그 효력이 비가역 행동을 실제로 정지시키며, 다른 행위자가 동일 deadline 안에서 이를 일방적으로 무효화할 수 없다고 가정한다.

## 경쟁가설
명목상 동일한 veto/fallback을 가져도 veto의 실제 집행가능성 또는 타 행위자의 override 권력이 다르면 동일한 오류 사건에서 실패 후 reachable state-space가 달라질 수 있다.

## 가장 강한 반례
A와 B는 실제 상태 F3, 관측 e, verifier v1/v2와 joint error process, v1=v2=F2라는 동일한 false consensus, 독립 센서 q, 안전조건 z, q의 정확도와 지연, veto 규칙, fallback 측정, R2/R3, 자원과 deadline이 모두 동일하다. 두 시스템 모두 q가 z=false를 관측하여 동일한 시점에 R2 veto를 발행한다.

A에서는 veto가 하드 pre-commit interlock에 직접 연결되어 fallback이 끝날 때까지 R2 commit 경로를 차단한다. 동일 시간창 안에서 이를 단독 해제할 외부 주체가 없다. fallback은 F3를 확인하고 deadline 전에 R3를 실행한다.

B에서도 동일한 veto 신호와 fallback이 시작되지만, 행위자 P가 별도 override 채널을 독점하며 q 또는 fallback의 동의 없이 즉시 interlock을 해제할 수 있다. 특정 사건에서 P가 veto 직후 override를 실행하여 R2가 commit되고, R2는 R3 경로를 비가역적으로 제거한다.

따라서 동일한 veto 규칙·센서·fallback·veto 발생 사건과 명목상 권한만으로는 동일한 optionality가 보장되지 않는다. `권한의 존재`와 `권한이 반대 권력에 의해 deadline 내 무효화되지 않고 집행되는가`는 별도 변수다.

## 반례의 약점
override 자체가 항상 나쁜 것은 아니다. veto 센서가 오작동하거나 악의적으로 정지를 유발할 때 제한적 override는 복구에 필요할 수 있다. 반대로 절대적 veto는 deadlock이나 denial-of-service를 만들 수 있다. 이 반례는 non-overridable veto가 항상 우월하다는 주장을 지지하지 않는다.

## 검증 가능한 예측
동일한 verifier·veto·fallback 오류과정을 replay하는 synthetic 상태기계에서 override 가능 주체 수, override 조건, veto 최소 유지시간만 변화시키면 잘못된 비가역 commit과 deadline recovery가 달라지는 영역이 존재한다.

## 최소비용 실험
U27 상태기계에 veto interlock과 override transition 하나만 추가한다. A/B에 동일한 q 출력과 fallback 결과를 replay하고 A는 fallback 완료 전 override 불가, B는 P가 즉시 override 가능하도록 한다. 동일 사건에서 reachable state와 irreversible path loss를 비교한다. 이후 별도 실험에서 false-veto 조건을 넣어 절대 veto의 역효과도 반증한다. synthetic 결과를 현실 검증으로 승격하지 않는다.

## 판정
- 동일 veto/fallback 규칙 + 동일 명목상 veto 권한 ⇒ 동일 optionality: **KILL**
- 명목상 veto 권한: **KEEP (제한적 기술자)**
- veto 실제 집행가능성·override 조건·권력 집중도·최소 유지시간: **KEEP (mechanism candidate)**
- non-overridable veto가 항상 더 안전: **KILL**
- 현실 시스템에서 override 권력 비대칭의 효과크기: **HOLD (empirical)**

## 체크포인트
다음 단일 작업: veto 집행가능성과 override 규칙까지 동일하지만, override 행사에 대한 사후 탐지·귀속·복구 가능성 차이만으로 반복 상호작용의 optionality가 갈리는 반례 1개를 구성한다.