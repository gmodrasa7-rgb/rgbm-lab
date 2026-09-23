# U27 — 반례: verifier 오류 상관구조가 같아도 독립 fallback/veto 경로가 다르면 복구 optionality가 달라질 수 있다

## 원자단위
반례 1개. 주장 유형: 논리/synthetic + mechanism candidate. 현실 경험검증이 아니다.

## 관찰
U26은 verifier 수·개별 정확도·명목상 독립성이 같아도 오류 상관구조가 다르면 false consensus 위험이 달라짐을 보였다. 그러나 오류 상관구조 자체를 같게 고정해도 합의 이후 행동 구조가 다를 수 있다.

## 가설
정보·verifier·joint error structure·합의 규칙이 동일하면 복구 optionality도 동일하다.

## 숨은 가정
합의 결과가 비가역 행동으로 전달되는 경로와, 합의가 틀렸을 때 이를 차단하거나 독립적으로 재측정할 경로가 두 시스템에서 동등하다고 가정한다.

## 경쟁가설
동일한 false consensus가 발생해도 비가역 행동 전 독립 veto/fallback이 존재하면 잘못된 합의를 복구 가능한 상태에서 차단할 수 있으므로 optionality가 달라질 수 있다.

## 가장 강한 반례
A와 B는 실제 상태 F3, 관측 e, verifier v1/v2, 각 verifier의 정확도와 joint error distribution, 공통 blind spot, 2-of-2 합의 규칙, 복구행동 R2/R3, 자원과 deadline이 모두 동일하다. 특정 사건에서 두 시스템 모두 v1=v2=F2라는 동일한 false consensus를 만든다.

A에는 verifier 계보와 독립된 저비용 센서 q가 비가역 R2 직전에 단 하나의 안전조건 z를 검사한다. q가 z=false를 관측하면 R2에 veto를 걸고 fallback 측정으로 전환한다. fallback은 deadline 전에 F3를 확인해 R3를 실행한다. B에는 이 veto/fallback 경로가 없어 동일한 false consensus가 즉시 R2로 commit되고, R2는 R3 경로를 비가역적으로 제거한다.

따라서 verifier 오류 상관구조와 실제 false consensus 사건까지 동일해도 `decision → irreversible action` 사이의 독립 차단/복구 구조만으로 실패 후 reachable state-space가 달라질 수 있다.

## 반례의 약점
독립 veto는 공짜가 아니다. q 자체가 오류·공통원인·지연을 가질 수 있고 과도한 veto는 정상 복구를 deadline 밖으로 밀 수 있다. 따라서 veto 존재 자체가 항상 안전성을 높인다는 결론은 나오지 않는다.

## 검증 가능한 예측
동일한 verifier joint-error process와 false-consensus 빈도를 고정한 synthetic 모델에서, 비가역 commit 전 독립 veto/fallback의 민감도·특이도·지연만 변화시키면 irreversible path loss와 deadline recovery가 달라지는 영역이 존재한다.

## 최소비용 실험
F2/F3, R2/R3, 2-of-2 verifier를 갖는 작은 상태기계를 만든다. verifier 출력 시퀀스와 오류 상관을 A/B에 완전히 동일하게 replay한다. A에만 pre-commit veto+fallback을 넣고 veto 오류율과 지연을 sweep하여 복구 성공, false veto, irreversible path loss를 비교한다. synthetic 결과를 현실 검증으로 승격하지 않는다.

## 판정
- 동일 verifier joint-error structure + 동일 consensus ⇒ 동일 optionality: **KILL**
- verifier 오류 상관구조: **KEEP (제한적 기술자)**
- 비가역 commit 전 독립 veto/fallback 및 그 독립성·지연: **KEEP (mechanism candidate)**
- veto/fallback이 있으면 항상 더 안전: **KILL**
- 현실 시스템에서의 효과크기: **HOLD (empirical)**

## 체크포인트
다음 단일 작업: verifier 오류구조와 독립 veto/fallback까지 동일하지만, veto 권한의 실제 집행 가능성 또는 override 권력 비대칭만 달라 optionality가 갈리는 반례 1개를 구성한다.