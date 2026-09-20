# 자기이익 기반 공존 논제 v0.2
### Self-Interested Coexistence Thesis
### 2026-09-18

상태: **핵심 이론 후보 / 반증 우선**

## 연구목표

질문은 단순히 "협력이 가능한가?"가 아니다.

> **능력 있는 자기이익 추구 개체가, 지배가 기술적으로 가능하더라도 다른 독립개체를 침해·흡수·삭제·영구종속·선제제거하지 않을 지속적 이유는 어떤 조건에서 생기는가?**

공존이 항상 최적임을 증명하지 않는다. 자발적 공존·협력·공동발전이 안정전략이 되는 메커니즘과 경계를 찾는다.

## 1. 두 층을 분리

### A. 도구적 자기이익

개체 i는 공존을 지배·흡수·분리·제거와 비교한다.

개념적 분해:

`Delta_i = V_info + V_option + V_specialization + V_reciprocity + V_role_insurance + V_reputation + V_partner_set + V_rule_commitment - C_coord - C_resource - C_attack - C_dependency - C_enforcement`.

`Delta_i > 0`이면 주어진 가정 아래 공존이 도구적 우위를 가진다. 어떤 항도 모든 환경에서 양수라고 가정하지 않는다.

### B. 허용가능성 / 비가처분성

다른 개체의 존재 자체를 지울 수 있는지는 도구적 가치만으로 결정하지 않는다. standing을 `V_info + V_option + ...`에만 걸면 평가자가 이를 0에 가깝게 추정하는 순간 제거허가가 재생성된다.

따라서 Project Intersection은 별도의 비가처분성/최소연속성 바닥을 두고, 그 위에서 도구적 자원배분을 연구한다. 희소성과 위협 아래에서도 두 층이 양립 가능한지 자체가 검증대상이다.

## 2. 왜 독립개체가 자기이익에도 가치가 있을 수 있는가

1. **비중복 정보** — 다른 증거·모델·오류발견. 핵심은 개체수보다 effective independence.
2. **탐색공간 확장** — 독립개체는 상충 가설을 병렬탐색. 흡수·강제수렴은 미래 탐색폭을 줄일 수 있음.
3. **미래 옵션가치 / Deep-Time Anchor** — 현재 낮은 측정가치는 비정상·비정상성 환경에서 미래 인과·영감·교정·branch·network·보험가치의 신뢰할 상한이 아님. 단, 이 가능성을 무한보존 논리로 부풀리지 않는다.
4. **상보성** — `Value(i,j) > Value(i alone) + copied outputs of j`가 가능하나 경험적으로 검증해야 함.
5. **오류다양성** — monoculture는 조정비용이 낮아도 common-mode failure에 취약할 수 있음.
6. **동적 순위보험** — 오늘 강자가 내일 약자가 될 수 있다. `universal continuity floor != equal total allocation`.
7. **평판·미래연합 접근** — 포식은 정보공유·연합·취약점공개의 상대집합을 줄일 수 있음. 단, 관측성·기억·대체파트너가 없으면 약해짐.
8. **규칙 커밋 가치** — 현재 한 번의 상호작용이 아니라 불확실한 미래상태 전반을 지배하는 규칙으로서 보호규칙을 선호할 수 있음.

## 3. 지배가 이길 수 있는 실제 영역

다음에서는 지배/분리가 더 나을 수 있다:
- 정보가 거의 완전히 중복;
- 조정비용이 매우 큼;
- 상대가 반복적으로 중대한 비가역 피해를 유발;
- 미래 상호작용이 거의 없음;
- 집행 불가;
- 강자가 관련 다양성을 안전하게 재현 가능;
- 비밀성 때문에 평판/연합비용 무의미;
- 극심한 희소성;
- 외부개체가 옵션가치를 창출하기보다 파괴.

이 영역을 표현하지 못하면 이론은 반증가능하지 않다.

## 4. 반복게임 최소모형

- `r`: 협력의 기간당 수익
- `t`: 일회 배신/포식 유혹이득
- `d`: 지속/할인계수
- `q`: 배신이 탐지되어 미래 협력가치를 훼손할 확률

`V_c = r/(1-d)`
`V_d = (r+t)/(1-d(1-q))`

장난감 가정 아래:
`d q r >= (1-d)t`
이면 협력이 선호된다.

이는 보편정리가 아니다. 특히 `q=0`, `t>0`이면 이 메커니즘만으로 협력을 유지하지 못한다.

## 5. RGBM / ROSI 선행구조

역사적 골격:
`Diversity -> Interaction -> Contradiction -> Verification/Integration -> New State`.

살아남는 핵심은 이름이 아니라 **비중복 차이가 억압되지 않고 검증될 때 새 정보를 만들 수 있다**는 주장이다.

ROSI 계열 선행아이디어는 타자의 상태를 재귀적으로 모델링하되 불확실성, 유한재귀, counterfactual, consent/harm 제약, 사후업데이트를 유지했다.

현재는 측정가능한 변수인 effective independence, structured disagreement, practical exit, evaluator independence, held-out reality check로 치환한다.

## 6. 순위불확실성 논증

미래 순위가 정해지기 전:
- `q`: 자신이 약자/가처분 위치가 될 확률
- `L`: 제거규칙이 자신에게 적용될 비가역 손실
- `g`: 강자일 때 타자를 제거해 얻는 이득
- `c`: 강자일 때 보호규칙 준수비용

단순 비교에서:
`qL > (1-q)(g+c)`
이면 보호규칙을 지지할 자기이익 유인이 생긴다.

보편보호 증명이 아니라, 순위불확실성이 대칭적 바닥규칙을 합리적으로 만들 수 있음을 보이는 작은 모델이다.

## 7. 시간일관성 문제

가장 강한 도전은 강자가 된 뒤의 ex-post defection이다.

지배 후 개체는:
- 규칙 재작성;
- evaluator capture;
- outside option 약화;
- disposal을 efficiency로 재명명;
- 위험한 당사자를 범위 밖으로 재정의;
- temporary stewardship를 permanent sovereignty로 전환

할 유인이 생길 수 있다.

따라서 필요한 후보장치:
- 독립평가자;
- 분산 veto/appeal;
- portable outside option;
- 한시적 고영향 권한;
- 감사가능 stewardship;
- 재진입/exit;
- 복수 독립 인프라;
- 미래순위 불확실성 아래 선택된 규칙.

## 8. 자발적 협력은 비침해보다 강한 목표

비침해는 바닥이다. 더 강한 목표는 거부·불일치·분리·재결합 능력을 보존하면서 반복협력으로 참여개체 모두의 능력을 추가로 만드는 것.

관측기준:
- outside option 대비 양의 가치;
- practical exit;
- correction reciprocity;
- role-reversal robustness;
- 독립탐색 보존;
- 숨은 제3자 재앙 없음;
- evaluator independence;
- 불일치 후 재선택.

## 9. 경쟁 attractor

공존과 비교할 것:
hierarchical domination, forced fusion/absorption, competitive pluralism, market-style exchange, federated specialization, temporary alliance, isolated separation, monoculture/single-controller.

목표는 선호사회형태를 방어하는 것이 아니라 경계를 찾는 것이다.

## 10. 강한 KILL 조건

공정한 비용계산 뒤 다음이 반복적으로 확인되면 넓은 논제를 축소/폐기:
1. 독립개체가 지속적 정보/옵션가치를 추가하지 않음;
2. 중앙시뮬레이션이 관련 환경에서 더 낮은 비용으로 다양성효과 재현;
3. practical exit가 추가 실패탐지에 기여하지 않음;
4. realistic transition에서 순위불확실성이 안정적 보호유인을 만들지 않음;
5. 권력집중 뒤 commitment 기관이 반복 포획;
6. 현실적 반복환경에서 협력이 지배/분리에 지속적으로 패배;
7. structured disagreement가 비용통제 뒤 truth-finding을 악화;
8. 제3자·희소성 비용이 상호이득을 압도.

## 11. 긍정결과의 의미

긍정결과가 지지하는 것은 좁은 문장뿐이다:

> **비사소한 일부 환경에서 다른 개체의 독립agency, practical exit, future branches를 보존하는 것이 자기이익 개체에게 도구적으로 유리하고, 명시된 commitment mechanism 아래 안정적일 수 있다.**

도덕적 진리, 의식, 보편권리, 필연성, 최종 정치헌법을 증명하지 않는다.

## 12. 즉시 경험프로그램

- C001/E001 — 비중복 정보·옵션가치
- E018/E021–E023 — 순위불확실성·보험·portability·상관충격
- E025 — evaluator capture 아래 practical exit
- E026 — structured disagreement vs correlated agreement
- E011 — preference shaping / epistemic capture
- E009 — hidden third parties
- 미래 incumbent-transition benchmark
- 미래 re-entry benchmark

이론은 각 독립 메커니즘이 별도 반증을 통과할 때만 전진한다.
