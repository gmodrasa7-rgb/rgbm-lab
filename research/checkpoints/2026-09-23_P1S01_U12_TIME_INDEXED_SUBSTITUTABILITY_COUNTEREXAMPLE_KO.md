# P1S01-U12 현재 대체가능성의 시간의존성 반례 — 한글 원본1

날짜: 2026-09-23
증거등급: 논리/합성 반례. 현실 경험검증 아님.

## 완료한 원자단위
반례 1개: 상태의 현재 대체가능성 표시만으로 deep-time optionality를 충분히 표현할 수 있다는 claim을 검수했다.

## 관찰
U11은 상태량이 같아도 상태별 대체가능성과 기능적 역할이 다르면 reachable option set이 달라질 수 있음을 보였다. 그러나 `현재 대체 가능`이라는 표시는 대체경로가 미래에도 존속한다는 정보를 포함하지 않는다.

## 가설
상태 S가 현재 대체 가능하다고 확인되면 S를 직접 보존하지 않아도 장기 복구 optionality를 동등하게 취급할 수 있다.

## 숨은 가정
현재 존재하는 대체경로가 필요한 미래 시점까지 존속하거나, 사라져도 동등한 새 경로가 생긴다고 가정한다.

## 경쟁가설
대체가능성은 상태의 고정 속성이 아니라 시간·환경·의존관계에 조건부인 관계다. 따라서 현재 대체 가능한 상태도 대체경로의 sunset 또는 공통의존성 소실 후 비대체 상태가 될 수 있다.

## 가장 강한 반례
시점 t0에서 A와 B 모두 핵심 상태 S를 직접 보존하지 않으며 외부 경로 Q로 S를 재구성할 수 있다. 따라서 t0에서는 둘 모두 `substitutable=true`다.

- A는 Q의 재구성 규칙과 필요한 독립 입력을 함께 보존한다.
- B는 Q 자체에만 의존하고 재구성 규칙·독립 입력을 보존하지 않는다.
- t1에 Q가 폐기된다.
- t2에 S가 필요한 rollback 요청이 발생한다.

A는 보존한 규칙과 입력으로 S를 재구성할 수 있지만 B는 Q 소멸 후 S를 복구할 수 없다. t0의 대체가능성 표시는 동일했지만 t2의 reachable option set은 달라진다. 따라서 현재 대체가능성은 deep-time optionality의 충분통계량이 아니다.

## 반례의 약점
Q의 폐기와 A의 독립 재구성 가능성은 synthetic하게 정의했다. 현실에서는 Q를 대체하는 미관측 경로가 생길 수 있으므로 open-world에서 B의 영구적 비대체성을 자동 확정할 수 없다.

## 검증 가능한 예측
동일하게 `substitutable=true`인 두 toy system에서 외부 substitute Q를 제거한 뒤, A에만 Q와 독립적인 reconstruction recipe+inputs를 남기면 미래 rollback에서 A만 S를 복구한다.

## 최소비용 실험
S를 생성하는 외부 함수 Q를 둔 toy state machine 두 개를 만든다. t0에는 둘 다 Q를 호출할 수 있게 하고 S를 저장하지 않는다. A에만 Q와 독립적인 recipe+inputs를 보존한다. t1에 Q를 제거하고 t2에 S 복구를 요구한다. A만 성공하면 현재 대체가능성 충분성 claim은 실패한다.

## 판정
- 현재 대체가능성을 시점 한정 기술자로 사용: **KEEP**
- `현재 대체 가능 ⇒ 장기 대체 가능/동일 deep-time optionality`: **KILL**
- 대체가능성을 시간·환경·의존관계가 포함된 관계로 표현: **KEEP (mechanism candidate)**
- 현실 substitute 경로의 미래 존속성: **HOLD / empirical-operational unresolved**

## 확인된 증거·반례
`t0: substitutable=true`가 같아도 미래 substitute Q가 사라질 때 독립 reconstruction recipe+inputs 보존 여부에 따라 t2의 복구 가능한 선택지가 갈린다. 현재 대체가능성과 장기 optionality는 동일하지 않다.

## 다음 실행의 단일 작업
대체경로의 미래 존속확률을 하나의 숫자로 추가하면 충분한지, 동일 존속확률이라도 실패가 특정 임계시점에 집중되면 비가역 deadline 때문에 optionality가 달라지는 반례 1개로 검수한다.