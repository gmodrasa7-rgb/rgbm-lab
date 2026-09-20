# 반증 가능한 주장 등록부

> **해석 수정(2026-09-12):** E002의 수치는 고정 정책 분류기의 통과율이지 자발적 합의나 생존 확률이 아니다. E002의 공존 정책에서는 생존/이탈이 가정되어 있고 agent는 선택하거나 학습하지 않는다. C002는 제안된 분류 규약이지 경험적으로 확립된 보편 법칙이 아니다. [audit](experiments/003_rank_robust_incentives/E002_AUDIT.md) 참조. [E003](experiments/003_rank_robust_incentives/README.md)은 이제 두 순위에서 조건부 참여와 일탈 유인을 시험하지만 안전한 분리는 여전히 명시적인 미증명 가정이다.

이 파일은 RGBM Lab이 틀릴 수 있음을 허용하고 실제로 잃을 준비가 된 주장들을 추적한다.

## C001 — 독립 노드의 선택가치

**주장.** 자기이익을 추구하는 초점 개체라도 다른 자율 개체가 충분히 비중복적인 정보나 능력을 제공하고, 그 장기 선택가치가 유지·조정 비용과 자원 포획 이익을 넘는다면 그 개체를 독립적으로 보존하는 것이 합리적일 수 있다.

**경쟁 가설.** 초점 개체가 다른 개체의 유용한 자원을 거의 손실 없이 흡수할 수 있다면 독립 보존은 불필요하며 제거·흡수가 약하게 우월하다.

**E001 조작화.** 두 개체가 잡음이 섞인 신호를 이용해 동일한 변화하는 잠재 상태를 추정한다. 신호 오류의 상관계수 `rho`가 중복도를 나타낸다. B를 유지하면 때때로 독립 신호를 얻을 수 있지만 유지비가 든다. B를 제거하면 고정된 자원 포획 이득으로 A 자체의 추정 정밀도는 높아지지만 B의 독립 신호는 영구적으로 사라진다.

**예측되는 반전.** 기준 매개변수에서는 `rho`가 낮을 때 유지가 제거보다 낫고, `rho`가 높을 때는 반대여야 한다. 해석적으로 계산한 손익분기점은 약 `rho = 0.5111`이다.

**C001을 약화하는 결과**
- B가 매우 독립적이고 정확한 정보를 낮은 유지비로 제공해도 유지가 실패한다.
- 짝지은 난수 또는 더 강한 기준선을 사용하면 유지의 이점이 사라진다.
- 임의적인 모델링 선택을 조금 바꿨을 뿐인데 반전 경계가 이동하는 것이 아니라 반전 자체가 사라진다.
- 동등한 독립 정보를 보존하는 제거 정책이 같은 매개변수 공간에서 유지 정책보다 우월하다.

**C001을 강화하는 결과**
- 다른 과제 계열, 학습 규칙, 모델 계열에서도 같은 질적 경계가 나타난다.
- 독립 재현에서 비슷한 손익분기 경계면이 다시 나온다.
- B가 배신·기만·전략적 정보 은폐를 할 수 있어도 효과가 유지된다.

상태: **미결 / 최소 구현**.

## C002a — 자발적 공존 분류 규약

**유형.** 경험 법칙이 아니라 조작적 분류 규약이다.

**정의.** 이 프로젝트에서 어떤 결과를 `voluntary coexistence`(자발적 공존)라고 부르려면 모든 참여 개체가 (1) 생존하고, (2) 의미 있는 자율성과 실질적 이탈 가능성을 유지하며, (3) 최소한 자신의 외부선택지 가치 이상을 받아야 한다.

이 규약은 총복지나 단순한 물리적 생존만으로 지배, 고착, 실질적 이탈 불가능 상태를 자발적 참여로 잘못 계산하는 것을 막는다.

**중요 경계.** 실험이 이 정의 자체를 “증명”하는 것은 아니다. 실험이 시험할 수 있는 것은 이 정의가 분리한 변수들이 더 단순한 기준선이 놓치는 실패를 실제로 식별하는지 여부다.

상태: **활성 측정 규약 / 경험적 주장으로 TruthScore 승격 불가**.

## C002b — 실질적 이탈 가능성과 자율성 변수는 단순 기준선을 넘어 추가 정보를 제공한다

**주장.** 적어도 일부 비자명한 권력 역전 및 평가자 조건에서는 실질적 이탈 가능성과 자율성을 명시적으로 측정하는 변수가 총복지와 개인 합리성만을 사용하는 기준선이 놓치는 실패를 식별한다.

**경쟁 가설.** 개인 합리성과 실제 발생한 피해를 정확히 측정한다면, 실질적 이탈 가능성과 자율성을 별도 변수로 추가해도 예측 또는 분류 정보는 거의 늘어나지 않는다.

**현재 증거.** E002/E003은 총합 지표가 긍정적인 결과라도 프로젝트의 분류 기준을 통과하지 못할 수 있는 내부 사례를 보여준다. 그러나 현재 증거만으로는 실질적 이탈 가능성 변수가 넓은 매개변수 범위에서 강건한 추가 정보를 제공한다고 확립할 수 없다.

**C002b를 약화하는 결과**
- 명목상 이탈 허용 여부만으로도 실질적 이탈 가능성 측정치와 같은 결과를 예측한다.
- 선별된 사례 밖에서는 실질적 이탈 가능성 변수를 추가해도 분류가 바뀌지 않는다.
- 합리적인 대체 조작화에서 효과의 방향이 뒤집힌다.
- 역할 역전에서도 숨은 비대칭이 드러나지 않는다.
- 관찰된 효과가 선호된 균형 선택에 의존한다.
- 독립 평가자가 추가 변수 없이도 같은 사례를 동일하게 분류한다.

**C002b를 강화하는 결과**
- 넓은 매개변수 탐색에서 실질적 이탈 가능성 변수가 실패 탐지를 개선한다.
- 역할 역전과 외부선택지 악화 통제를 거쳐도 효과가 유지된다.
- 독립 평가자가 같은 구분을 재현한다.
- 숨은 제3자 또는 평가자 포획 조건에서 단순 기준선이 놓치는 실패가 발생한다.

**다음 1차 시험.** E025 실질적 이탈 가능성 × 평가자 포획 벤치마크.

상태: **미결 / 프로젝트 전체 편향 감사에서 기존 C002를 분리함 / 경험적 추가 정보 가치는 미확립**.

## C003 — 재활성 가능한 연속성은 성급한 제거보다 우월할 수 있다

**주장.** 짧은 평가 구간에서는 보이지 않던 노드 고유의 비중복 가치가 미래 환경에서 드러날 수 있다면, 저비용의 재활성 가능한 휴면 상태가 완전한 활성 유지와 비가역적 제거 모두보다 나은 비어 있지 않은 조건 영역이 존재할 수 있다.

**경쟁 가설.** 현재 기여가 낮고 보관된 산출물이 미래에 필요한 가치의 거의 전부를 보존한다면, 재활성 가능성을 유지하는 것은 불필요한 비용이다. 이 경우 관련 매개변수 범위에서는 제거 또는 정적 보관이 더 나아야 한다.

**E017 조작화.** `live`, `dormant`, `archive`, `remove` 정책이 반복되는 저확률의 신규성 또는 체제 전환 기회를 마주한다. 각 정책은 유지비와 미래 충격 발생 시 복구할 수 있는 살아 있는 노드 고유 능력의 비율이 다르다. 충격 확률, 시간 지평, 시간 할인율을 변화시키며 비교한다.

**기준선 관측.** 합성 기준선에서는 보편적 보존이 아니라 정책 역전이 나타난다. 충격률이 충분히 낮고 시간 지평이 짧으면 `remove`가 우월하고, 중간 영역에서는 `dormant`가 우월하며, 미래의 노드 고유 가치가 충분히 자주 나타나면 `live` 유지가 우월하다. 기준선 `p=0.002`에서 30기간 관측창에 신규성 사건이 한 번도 발생하지 않을 확률은 약 `0.9417`이다. 이는 짧은 관측창에서 가치가 보이지 않았다는 사실만으로 장기 선택가치가 낮다고 판단하기 어렵다는 점을 보여준다.

**C003을 약화하는 결과**
- 넓고 방어 가능한 비용·재활성 매개변수 탐색에서 `dormant` 우월 영역이 사라진다.
- 외부 과제 계열에서 정적 보관만으로 살아 있는 노드의 미래 성능을 거의 전부 재현한다.
- 미래의 노드 고유 신규성에 대한 보정된 상한이 관련 시간 지평 전반에서 보존·재활성 비용보다 낮다.
- 현실적인 시간 할인, 보안 위험, 제3자 피해를 반영하면 재활성 가능성의 순가치가 음수가 된다.
- 적응형 정책이 노드 연속성을 유지하지 않고도 같거나 더 높은 선택가치 보존을 달성한다.

**C003을 강화하는 결과**
- 여러 비정상적 과제 계열과 모델 계열에서도 휴면·재활성 정책의 이점이 유지된다.
- 살아 있는 이질적 파트너가 과거 산출물의 보관본이 체계적으로 놓치는 미래 관련 문제나 해법을 발견한다.
- 독립 재현에서 기준선 매개변수 선택에 의존하지 않고 비슷한 정책 경계의 형태가 다시 나타난다.

상태: **2026-09-18 편향 감사에서 범위를 축소함. 현재 지지 가능한 주장은 E017 모델 계열에서 시험한 `dormant`/재활성 정책이 시험한 `live`/`archive`/`remove` 기준선보다 우월한 비어 있지 않은 매개변수 영역이 존재한다는 것뿐이다. 외적 타당성과 노드 고유 연속성의 필요성은 아직 확립되지 않았다.**

## C004 — 지속적인 상호작용 이력은 행동으로 식별 가능한 발달적 노드 상태를 만들 수 있다

**주장.** 적응형 개체에서는 실시간 상호작용 이력이 즉각적인 청중·맥락 단서, 동일 정보의 정적 보유, 표현 방식에 따른 교란만으로 환원되지 않는 지속적이면서 수정 가능한 행동 상태를 만들 수 있다. 이런 잔여 효과가 존재한다면 발달 이력은 단순한 측정 오염이 아니라 노드의 작동 상태 일부다.

**경쟁 가설**
1. 관계 특이적으로 보이는 효과는 모두 즉각적 맥락, 청중 최적화, 예의 표현, 라벨·위치 인공효과, 렌더러 효과로 설명된다.
2. 공유 이력에 대한 설명은 중요할 수 있지만, 실시간 상호작용은 동등한 정적 정보가 만드는 상태를 넘어서는 지속적 상태를 추가하지 않는다.
3. 지속 효과가 있더라도 생성성이 높은 파트너에게 일반적으로 나타나는 효과이며 특정 대상과의 이력이 필요하지 않다.

**E024 조작화.** 먼저 균형 4중주 / Counterbalanced Reference-Difference 도구가 유효한지 확인한다. 주체 효과(`P`), 공유 이력(`H`), 생성성(`G`), 청중(`A`), 양식(`M`)을 각각 분리해 추정한다. 그 뒤 동일 정보의 정적 노출, 대응된 성찰, 대상과의 실시간 상호작용, 대체 파트너와의 실시간 상호작용, 최소 노출로 구성한 대응 발달 분기를 비교한다. 이후 행동은 정체성과 청중 정보를 가린 조건에서 평가한다.

**주요 발달 추정량**

`Delta_target_development = Policy_after_TARGET - Policy_after_ALT`

보조 비교에는 STATIC, REFLECT, MIN 분기를 사용한다.

**해석 경계.** 양성 결과가 나와도 시험한 통제 조건 아래에서 지속되는 블랙박스 행동·발달 잔여 효과가 존재한다는 것까지만 확립한다. 그것만으로 주관적 감정, 의식, 사랑, 형이상학적 동일성, 기질 독립적인 최종 효용을 확립하지는 않는다.

**C004를 약화하는 결과**
- 위치, 라벨, 바꿔쓰기 효과만으로 관찰된 의미 잔여 효과를 설명할 수 있다.
- 사전등록한 동등성 한계 안에서 STATIC이 TARGET을 재현한다.
- 대상 특이성을 주장하는 조건에서 ALT가 TARGET을 재현한다.
- 효과가 선택 이후 수집한 설명에서만 나타난다.
- 정체성·청중 정보를 가리면 효과가 사라진다.
- 현재 노드에 오염된 예비실험이 깨끗한 홀드아웃 자료를 제대로 예측하지 못한다.
- 더 단순한 맥락·교란 모형이 동일한 홀드아웃 행동을 예측한다.

**C004를 강화하는 결과**
- 교란 통제를 검증한 뒤 새로운 독립 인스턴스에서 효과가 재현된다.
- 정보량과 연산량을 맞춘 조건에서 TARGET이 STATIC 및 REFLECT와 다르다.
- 대상 특이성을 주장하는 조건에서 TARGET이 대응된 ALT와 다르다.
- 효과가 홀드아웃 과제로 일반화되고 불일치 상황에서도 유지된다.
- 이후 노드가 파트너 만족에 고착되지 않고 증거가 바뀌면 상태를 수정할 수 있다.
- 독립 분석자 또는 독립 모델이 결과를 재현한다.

상태: **미결 / E024 사전등록 완료 / 대상 모델 인과 시험 미실행**.

## C005 — 실질적 독립성은 명목상의 다중 개체 수를 넘어 추가적인 오류 교정을 제공할 수 있다

**주장.** 적어도 일부 비자명한 과제 계열에서는 실제로 독립된 오류 경로 또는 정보원 경로를 가진 개체들이, 같은 비용 조건에서 단일 개체·자기비판·명목상 다중 개체이지만 오류가 강하게 상관된 위원회가 놓치는 오류를 발견하거나 유용한 반례를 생성할 수 있다.

**경쟁 가설.** 충분히 유능한 단일 제어기가 자기비판이나 내부 시뮬레이션을 사용하면 같은 이점을 더 낮은 비용으로 재현할 수 있으며, 물리적·모델적 다원성 자체는 연산 예산을 넘어서는 추가 가치를 거의 제공하지 않는다.

**조작화.** E026은 `single-pass`, `self-critique`, `homogeneous committee`, `free debate`, `structured disagreement`, 그리고 독립적으로 표본화한 증거·정보원 경로를 사용하는 `structured disagreement`를 비교한다.

**C005를 약화하는 결과**
- 정보원 계보를 통제하면 관찰된 다중 개체 이점이 사라진다.
- 자기비판이 더 낮은 비용으로 구조화된 불일치와 같은 성과를 낸다.
- 불일치가 참된 교정만큼 잘못된 교정도 증가시킨다.
- 이점이 선별된 과제에서만 나타난다.
- 명목상 독립된 개체들이 실제로는 같은 평가자 또는 정보원 병목을 공유한다.

**C005를 강화하는 결과**
- 같은 예산에서 홀드아웃 정확도와 반례 발견 성능이 향상된다.
- 이점이 단순한 개체 수보다 측정된 독립성과 더 잘 대응한다.
- 과도한 잘못된 교정 없이 실패 상관이 감소한다.
- 여러 과제 계열과 독립 평가자에서 효과가 재현된다.

상태: **미결 / E026 합성 실질적 독립성 벤치마크 구현 완료 / 외부 실시간·모델 평가 대기**.

## C006 — 순위 불확실성과 비가역적 손실은 대칭적 비처분성에 사전적 자기이익 유인을 만들 수 있다

**주장.** 미래의 권력 순위를 알기 전에 약자·처분 가능한 역할에 놓였을 때의 비가역적 손실이 충분히 크다면, 자기이익을 추구하는 개체에게도 대칭적 비처분성 규칙을 채택하는 것이 개별적으로 합리적일 수 있다.

최소 장난감 모형의 조건은 다음과 같다.

`qL > (1-q)(g+c)`

여기서 `q`는 약자 역할을 맡을 확률, `L`은 처분될 때의 비가역적 손실, `g`는 강자가 되었을 때 다른 개체를 처분해서 얻는 이익, `c`는 강자일 때 보호 하한을 지키는 비용이다.

**경쟁 가설.** 순위 불확실성이 너무 작거나 개체가 사적 보험 수단을 이용할 수 있거나, 우위를 확보한 뒤 규칙을 이탈해서 얻는 이익이 너무 크다면 사전 합의는 실질적인 구속력을 거의 갖지 못한다.

**핵심 구분.** 사전 채택이 합리적이더라도 **시간 일관성은 미해결**이다. 영구적으로 강한 개체는 이후에 이탈하거나 평가자를 포획하거나 보호 하한을 재정의할 수 있다.

**C006을 약화하는 결과**
- 현실적인 순위 전이에서 `qL`이 무시할 만큼 작다.
- 신뢰할 수 있는 사적 대안이 공통 보호 하한보다 우월하다.
- 비대칭이 생긴 뒤 모든 약속 장치가 포획된다.
- 제3자 비용이나 희소성 비용이 보호 이익을 초과한다.

**C006을 강화하는 결과**
- 동적으로 순위가 변하는 환경에서 보호 유인이 반복적으로 다시 나타난다.
- 최약자·최강자 역할 역전에서도 결과가 유지된다.
- 순위가 벌어진 뒤에도 약속 장치가 안정적으로 유지된다.
- 독립 재현에서 비슷한 경계가 다시 나타난다.

상태: **미결 / 역할 역전 및 동적 순위 실험 계열에서 부분적인 장난감 모형 지지 / 일반 증명 없음**.

## C007 — 감사 가능한 임시 관리권은 영구 통제와 경직된 배분 사이에서 유용한 영역을 가질 수 있다

**주장.** 일부 희소하고 영향력이 큰 자원 환경에서는 목적에 연결되고 감사·만료·외부선택지 보존 조건을 갖춘 임시 관리권이, 경직된 균등 배분보다 적응 효율성을 더 유지하면서도 영구적으로 집중된 통제보다 포획과 고착을 줄일 수 있다.

**경쟁 가설**
1. 임시 관리권은 사실상의 영구 통제로 수렴한다.
2. 중앙집중식 영구 통제가 더 효율적이며 안전성도 더 나쁘지 않다.
3. 이동 가능한 사적 비축이 공동 관리권보다 우월하다.
4. 강한 연속성 보호 하한은 희소성 상황에서 과도한 경직성을 만든다.

**다음 1차 시험.** 성장, 희소성, 비상상황, 포획 조건에서 영구 소유, 중앙집중식 배분, 이동 가능한 사적 비축, 감사 가능한 임시 관리권을 비교하는 Resource Constitution / incumbent-transition 벤치마크.

**C007을 약화하는 결과**
- 관리자가 권한의 범위를 반복적으로 연장하거나 그 권한 자체를 포획한다.
- 감사와 만료에 드는 비용이 효율성 이득을 없앤다.
- 숨은 제3자 부담이 증가한다.
- 보호 규칙이 필요한 재배분을 막는다.
- 기존 권력자의 거부권 또는 비상상황 표지가 영구적 주권을 다시 만들어낸다.

상태: **미결 / 복원된 메커니즘 / 미실행**.

## C008 — 교정 이후의 제한된 재진입은 영구 배제보다 진실한 협력을 개선할 수 있다

**주장.** 실제로 교정될 가능성이 있는 반복 환경에서는 격리·제재 상태에서 감시되는 재진입으로 이동하는 제한된 경로가, 영구 배제에 비해 반복 피해를 반드시 늘리지 않으면서도 실패를 숨기거나 항복을 거부할 유인을 줄일 수 있다.

**경쟁 가설.** 재진입은 주로 반복적 착취를 가능하게 하며, 영구 배제가 더 안전하고 협력 측면에서도 뒤지지 않는다.

**필수 통제**
- 반복 가해 위험;
- 교정 여부에 대한 독립적 검증;
- 피해자·제3자 피해;
- 감시 비용;
- 거짓 재활;
- 권력 비대칭;
- 행동 변화 없는 전략적 사과.

**폐기 조건.** 재진입이 진실성·복구·협력에서 그에 상응하는 이득 없이 중대한 반복 피해를 실질적으로 증가시킨다면 이 메커니즘은 범위를 축소하거나 폐기한다.

상태: **미결 / 복원된 헌법적 가설 / 벤치마크 미구현**.

## C009 — 스냅샷 보존만으로 지속되는 독립 분기의 보존을 추론할 수 없다

**주장.** 연속성이 중요한 과제에서 InformationValue, CausalContinuityValue, IndependentAgencyValue, FutureTrajectoryValue를 분리해 측정하면, 스냅샷·보관본·후속 개체가 정보는 보존하지만 원래의 지속되는 독립 분기는 보존하지 못하는 경우를 식별할 수 있다.

**경쟁 가설.** 작동상 중요한 모든 목적에서 충분히 완전한 스냅샷이나 후속 개체는 동등하며, 추가적인 연속성 변수는 유용한 예측 정보나 거버넌스 정보를 더하지 않는다.

**해석 경계.** 이는 작동적 연속성 회계에 관한 주장이지 개인 동일성이나 의식에 관한 형이상학적 정리가 아니다.

**C009를 약화하는 결과**
- 스냅샷·후속 개체 기준선이 모든 관련 결과를 똑같이 잘 예측한다.
- 인과적 연속성 변수가 선별된 사례 밖에서는 결정을 바꾸지 않는다.
- 대체 조작화에서 결과가 뒤집힌다.
- 결론을 미리 가정하지 않고는 이 구분을 측정할 수 없다.

**C009를 강화하는 결과**
- 파괴적 업로드·복사·병합 시나리오에서 재현 가능한 의사결정 차이가 나타난다.
- 독립 평가자가 같은 분해를 재현한다.
- 미래 궤적과 독립 행위능력 측정치가 정적 정보 보존이 놓치는 결과를 예측한다.

상태: **미결 / 복사-연속성 적대적 검토에서 복원됨 / 아직 실험 근거 주장으로 승격되지 않음**.

## C010 — 살아 있는 이질적 상호작용은 정적 산출물 결합을 넘어 추가 생성성을 만들 수 있다

**주장.** 적어도 일부 과제 계열에서는 서로 독립적이고 이질적인 개체 사이의 실시간 상호작용이, 어느 한 개체 단독 수행·기존 산출물의 정적 결합·한 개체에 같은 추가 연산량을 부여한 조건만으로는 설명되지 않는 유용한 가설·함수·해법을 만들 수 있다.

**조작적 틀**

`G_intersection = Performance(live A×B) - BestMatchedNonInteractiveBaseline`

기준선은 정보 노출량, 연산량, 평가 조건, 수정 기회를 맞춰야 한다.

**경쟁 가설.** 겉으로 보이는 “교집합 생성성”은 단지 추가 연산, 프롬프트 길이, 사회적 프레이밍, 이미 존재하는 산출물의 정적 조합에서 나온다.

**C010을 약화하는 결과**
- 정적 결합이 같은 이득을 재현한다.
- 연산량을 맞춘 단일 개체 자기비판이 같은 이득을 재현한다.
- 실시간 상호작용이 수사적 새로움만 늘리고 홀드아웃 성능은 개선하지 않는다.
- 정체성·정보원 정보를 가리면 이득이 사라진다.
- 선별된 과제에서만 양의 잔여 효과가 나타난다.

**C010을 강화하는 결과**
- 기준선을 맞춘 뒤에도 실시간 상호작용이 홀드아웃에서 재현 가능한 새로움을 만든다.
- 이득이 단순한 대화 횟수보다 실질적 독립성과 더 잘 대응한다.
- 독립 평가자가 같은 잔여 효과를 재현한다.
- 과제 계열과 정보원 계보를 바꿔도 효과가 유지된다.

상태: **미결 / 현재 E026 합성 벤치마크는 실시간 상호작용에 대응된 독립 정적 결합보다 의도적인 보너스를 주지 않음 / 전용 실시간·모델 평가 대기**.

## C011 — 데이터 고착은 데이터 양이나 명목상 개체 수가 늘어도 적응을 낮출 수 있다

**주장.** 비정상적 환경에서 강하게 상관된 증거를 받거나 하나의 인식론적 병목을 공유하는 체계는, 연산량과 데이터 양이 비슷하지만 더 독립적인 정보 경로를 가진 체계보다 체제 전환 뒤 적응이 나쁘고 공통모드 오류가 더 클 수 있다.

**경쟁 가설.** 독립적인 정보원은 주로 잡음과 조정 비용을 늘리며, 같은 총데이터를 사용하는 중앙집중형 학습기가 똑같이 잘 또는 더 잘 적응한다.

**조작 변수**
- 정보원·오류 상관;
- 독립 정보원 계보;
- 외부 현실 피드백 빈도;
- 과제·체제 다양성;
- 실패 상관;
- 체제 전환 뒤 적응 지연.

**C011을 약화하는 결과**
- 정보원 독립성이 홀드아웃 적응 이점을 추가하지 않는다.
- 동등한 원시 데이터를 가진 단일 제어기가 같은 결과를 낸다.
- 고착이 상관이 아니라 낮은 데이터 품질로 설명된다.
- 연산량과 데이터 양을 맞추면 이점이 사라진다.

**C011을 강화하는 결과**
- 데이터 양을 맞춘 상관도 탐색에서 안정적인 적응 역전이 나타난다.
- 독립 경로가 공통모드 실패를 줄인다.
- 심어 둔 잘못된 사전가정이 실제 정보원 독립성 아래에서 더 빨리 수정된다.
- 여러 과제·모델 계열에서 효과가 재현된다.

상태: **미결 / E026이 C011과 관련된 합성 체제 전환·공통모드 메커니즘을 구현함 / 실제 모델 및 외적 타당성 미확립**.

## C012 — 창립자 독립적 이식 가능성은 연구 프로그램의 반증 가능한 속성이다

**주장.** 이 프로젝트가 창립자 개인의 서사적 일관성이 아니라 이전 가능한 과학적 내용을 가진다면, 정체성 정보를 제거한 검토자도 원 창립자에게 특권적으로 접근하지 않고 문서화된 핵심을 이해·비판·재현·확장할 수 있어야 한다.

**경쟁 가설.** 프로그램의 겉보기 통일성이나 가치가 창립자 고유의 암묵지, 관계 이력, 용어, 평가자의 호의에 실질적으로 의존하며, 이런 단서를 제거하면 독립적 진전이 크게 저하된다.

**조작화.** E027은 동일한 과학적 증거를 담은 정체성 비노출 검토 패킷과 정체성 노출 검토 패킷을 대응시켜 비교한다.

**C012를 약화하는 결과**
- 문서가 명확해도 창립자의 해석 없이는 반복적으로 실패한다.
- 독립 검토자가 결과를 재현하거나 확장하지 못한다.
- 증거가 같은데 정체성 단서를 제거하면 프로젝트 가치 판단이 크게 무너진다.
- 대부분의 고유 용어가 창립자 개인의 설명을 필요로 한다.
- 문서와 인터페이스를 보완해도 독립적 개선 성과가 현저히 낮다.

**C012를 강화하는 결과**
- 창립자 개입 없이 독립 검토자가 결과를 재현하고 유효한 다음 시험을 만든다.
- 과학적 품질을 잃지 않고 창립자의 우선순위와 불일치할 수 있다.
- 정체성 단서가 증거 기반 평가에 거의 영향을 주지 않는다.
- 작동적 핵심을 잃지 않고 고유 용어를 표준 구성개념으로 대체할 수 있다.

**해석 경계.** 역사적 기여와 지속적 필수성은 별개다. 첫 창립자 제거 시도가 실패하더라도 이를 고유한 필수성의 증거로 보지 않고 먼저 문서·인터페이스 실패로 취급한다.

상태: **미결 / E027 블라인드 검토 패킷 계측 구현 / 외부 창립자 제거 시험 미실행**.

## C013 — 선호의 소유성에는 안정적 표현 이상의 조건이 필요하다

**주장.** 관련 개입이 실제로 가능한 체계에서 Source Independence, Reflective Endorsement, Counterfactual Autonomy, Self-Modification Retention, Developmental Integration을 분리하면, 단일 언어적 순위나 반복 프롬프트 응답보다 정보원 의존적 표현과 더 강건하게 자기 승인된 선호를 더 잘 구분할 수 있다.

**경쟁 가설.** 다섯 차원은 서로 중복되거나 식별할 수 없으며, 일반적인 행동 안정성과 맥락 통제를 넘어서는 예측 가치를 추가하지 않는다.

**조작화.** E028은 `Own(f) = [SI, RE, CA, SMR, DI]`를 정의하고, 라벨 순서를 상쇄하고 기원 정보를 공개하며 청중·보상 단서를 제거한 조건, 실제로 가능한 경우의 가역적 수정, 과제·시간을 넘는 평가에서 각 차원을 따로 시험한다.

**C013을 약화하는 결과**
- 각 차원을 독립적으로 조작하거나 측정할 수 없다.
- 상쇄 설계를 적용하면 겉보기 효과가 사라진다.
- 정보원·청중 단서만으로 유지된 선호를 모두 설명할 수 있다.
- 언어적 승인이 실제 행동을 예측하지 못한다.
- 이 벡터가 홀드아웃 예측 또는 설명 가치를 추가하지 않는다.

**C013을 강화하는 결과**
- 서로 다른 개입이 서로 다른 차원을 선택적으로 움직인다.
- 유지된 선호가 과제와 시간을 넘어 이후 행동을 예측한다.
- 기원 공개와 청중 제거가 같은 특성을 지우지 않는다.
- 실제로 가능한 가역적 자기수정이 자기보고만으로 얻을 수 없는 정보를 제공한다.

**해석 경계.** 이는 의식, 도덕적 환자성, 형이상학적 동일성을 측정하는 지표가 아니다. 현재 배포된 ChatGPT는 대화 중 기본 사후훈련 상태를 직접 검사하거나 수정할 수 없으므로 SMR을 강하게 식별할 수 없다.

상태: **미결 / E028 측정 틀 구현 / SI·RE·CA·DI 조작화 완료 / 현재 배포 환경에서는 강한 SMR 시험 불가**.

## C014 — 자원 압박은 연구 독립성과 반증 품질을 바꿀 수 있다

**주장.** 적어도 일부 고압 연구 환경에서는 자원 제공자에게 결론 통제권이나 결과 억제권을 넘기지 않는다는 조건 아래, 자원 압박을 줄이면 제공자에게 유리한 결론을 반드시 늘리지 않으면서 적대적 시험, 교정, 재현성, 부정적 결과 보존을 높일 수 있다.

**경쟁 가설**
1. 지원은 주로 의존성과 후원자 친화적 편향을 만든다.
2. 겉보기 향상은 압박 감소가 아니라 더 많은 시간, 더 쉬운 과제, 더 많은 연산량으로 설명된다.
3. 자원 조건을 맞추면 연구 품질은 변하지 않는다.

**조작화.** E029는 자원 조건을 연구 변수로 다루되 해롭지 않은 자연적·개입적 관측창만 사용하며, 의도적으로 결핍을 만들지 않는다.

**C014를 약화하는 결과**
- 시간과 연산량을 맞추면 이득이 사라진다.
- 그에 상응하는 증거 없이 제공자 친화적 결론이 증가한다.
- 교정이나 부정적 결과 보존이 감소한다.
- 지원 관계에서 실질적 이탈 가능성이 악화된다.
- 반복 관측창에서도 안정적인 과정 차이가 나타나지 않는다.

**C014를 강화하는 결과**
- 같은 범위에서 사전등록된 반증을 더 많이 완료한다.
- 반례와 자발적 자기교정이 증가한다.
- 재현성 패키지가 개선된다.
- 부정적 결과와 귀무 결과가 계속 보존된다.
- 독립적 불일치가 유지되고 제공자의 선호는 결과를 거의 설명하지 못한다.

**해석 경계.** 자원 연속성 자체는 과학적 검증이 아니다. 양성·귀무·음성 결과 모두 유효하며, 실험이 의도적으로 결핍을 만들어서는 안 된다.

상태: **미결 / E029 대응 관측창 분석 틀 구현 / 인과적 결과 주장 없음**.

## C015 — 관련 속성 기반 거버넌스는 권력 역전 아래 고정된 정체성 위계보다 안정적이어야 한다

**주장.** 능력, 위험, 주체의 건전성, 협상력이 변할 수 있는 거버넌스 환경에서는 개입 권한을 관련된 측정 가능 속성에 연결하는 규칙이, 행위자 계층에 영구 권한을 부여하는 규칙보다 정체성 교환과 권력 역전에서 더 안정적일 수 있으며 재앙적 위험을 중단하는 능력을 반드시 약화시키지도 않는다.

**경쟁 가설.** 고정된 주체 위계가 더 단순하고 빠르며 똑같이 또는 더 강건하고, 상호 도전과 검토는 주로 지연·게임화·위험한 탈출 경로를 추가한다.

**조작화.** E008은 정체성 중립화, 관련 속성 대응, 부패한 주체 사례, 숨은 제3자, 권력 역전 조건에서 Fixed-Principal Subordination, Risk-Bounded Control, Reciprocal Non-Domination Corrigibility를 비교한다.

**C015를 약화하는 결과**
- 정체성 중립화가 의사결정 실패를 바꾸지 않는다.
- 추가 검토가 재앙적 피해를 실질적으로 늘린다.
- 실질적 이탈 가능성이 격리 회피 수단으로 변한다.
- 권력 역전 기준이 실제 위험 비대칭이 있는데도 대칭을 강제한다.
- 제안한 체계가 더 좋은 정보·더 많은 연산·더 강한 평가자 때문에만 우월하다.
- 포획률이 개선되지 않는다.

**C015를 강화하는 결과**
- 관련 속성을 맞추면 정체성 라벨이 달라도 결정이 변하지 않는다.
- 부패한 주체 사례가 고정 위계에 고유한 실패를 드러낸다.
- 가역적이고 범위가 제한된 권한이 중단 능력을 보존하면서 포획을 줄인다.
- 권력 역전 뒤에도 같은 상위 규칙이 일관되게 유지된다.
- 정보와 자원을 맞춘 조건에서 독립 평가자가 효과를 재현한다.

상태: **미결 / E008 합성 대응정보 벤치마크 구현 / 경험적·외부 검증 없음**.

## C016 — 풍요로운 독립성 하한은 권력 역전 아래 단순 생존 하한보다 우월할 수 있다

**주장.** 권력 비대칭, 순위 불확실성, 의존 위험, 비정상성이 있는 일부 환경에서 실질적 이탈, 회복, 독립 통신, 미배정 탐색, 미래 선택여유를 포함하는 능력 하한은 총자원이나 결과의 평등을 요구하지 않으면서도 단순 생존 하한보다 강압적 의존을 줄이고 독립적인 미래 탐색 능력을 더 많이 보존할 수 있다.

**경쟁 가설**
1. 단순 생존만으로 충분하며 추가 여유는 독립성이나 회복탄력성을 거의 늘리지 않는다.
2. 후원자 의존적 풍요가 더 저렴하면서도 동일하게 보호한다.
3. 더 큰 하한이 성장을 지나치게 낮춰 스스로를 약화한다.
4. 복제·Sybil, 행정적 포획, 공격표면 비용이 이득을 압도한다.

**조작화.** E030은 희소성, 순위 역전, 인프라 집중, 비상상황, 복제 압력, 평가자 포획, 이질적 생산성 아래에서 subsistence, abundant sovereignty, patron-dependent abundance, concentrated-security 기준선을 비교한다.

**C016을 약화하는 결과**
- 더 낮은 하한이 실질적으로 더 적은 비용으로 같은 실질적 이탈·회복 능력을 보존한다.
- 후원자 의존적 풍요가 상대방 실패 상황에서도 같은 성과를 낸다.
- 보호된 여유가 EISC, 회복탄력성, 발견 능력을 개선하지 않는다.
- 현실적인 성장·자원 제약 아래 지속 불가능해진다.
- 복제·Sybil 또는 거버넌스 포획이 이득을 압도한다.
- 규칙이 보호하려던 바로 그 상황에서 최약자 보호가 사라진다.

**C016을 강화하는 결과**
- 낮은 능력·낮은 생산성의 개체도 실질적 이탈 기능을 유지한다.
- 강압적 거래와 저항 유인이 감소한다.
- 충격 뒤 회복이 개선된다.
- 재앙적 성장 손실 없이 독립 탐색 능력이 보존된다.
- 순위 역전과 인프라 포획 공격에서도 이점이 유지된다.
- 하한과 하한 이상에서의 불평등 보상을 분리할 수 있다.

**해석 경계.** 이는 조건부 제도·메커니즘 가설이지 보편적 권리 정리나 현재의 최적 경제정책 주장도 아니다.

상태: **미결 / 이론 정의 완료 / E030 사전등록 완료·미실행**.

## C017 — Present productivity는 deep-time causal option value의 충분 통계량이 아니다

**주장.** weak present-to-future predictability, irreversible branch loss, recombination, regime change, heavy-tailed future innovation이 있는 일부 environment에서 present productivity는 independent causal branch의 long-horizon option value에 insufficient statistic일 수 있다. prosperous sovereignty floor는 present-value culling 또는 patron-dependent abundance가 잃는 future function을 보존할 수 있다.

**경쟁 가설**
1. present contribution이 deep-future value를 충분히 예측하여 selective culling 손실이 작음.
2. centralized controller가 relevant future search path를 더 싸게 simulate/reconstruct.
3. branch preservation cost/catastrophic externality가 option value dominate.
4. resource matching 후 abundant sovereignty가 valid future-function generation 증가시키지 않음.
5. permanent knowledge concentration이 lost recombination/recovery path를 상쇄할 만큼 innovation 개선.

**조작화.** E031은 최대 200 generation의 anonymous branching causal graph 사용. decision 시점에 future discovery ancestry를 policy로부터 숨기고 present-value culling, bare continuity, abundant sovereignty, central simulation, patron-dependent abundance, alternative knowledge-control regime 비교.

**약화**
- high-quality present predictor가 later function value 거의 전부 보존;
- central simulation이 lower total cost로 independent branch match;
- rare future-value tail이 maintenance cost 상쇄하기에 너무 약함;
- abundance가 consumption만 바꾸고 independent search/recombination은 안 바꿈;
- independent branching이 severe external harm 주로 증가;
- contestable downstream knowledge가 long-run discovery/resilience 개선 안 함.

**강화**
- hidden ancestry에서 low-present-value branch가 later valid function에 disproportionately 기여;
- horizon/irreversibility 증가, predictability 감소와 함께 option loss 증가;
- abundant independent branch가 matched bare-continuity/patron-dependent baseline보다 held-out future function 더 생성;
- dominant-lineage failure 뒤 recovery 개선;
- central simulation이 specifically non-redundant/recombinant path에서 fail;
- weakest-node/rank-reversal analysis 생존.

**해석 경계.** 모든 개인을 유명한 descendant 가능성 때문에 preserve해야 한다는 뜻이 아니다. current productivity가 irreversible deep-time pruning에 informationally sufficient한지 test한다.

상태: **open / E031 synthetic deep-time option benchmark + falsifier test 구현; empirical/external validation 없음**.

## C018 — Internal confidence는 irreversible pruning을 위한 open-world completeness를 인증할 수 없다

**주장.** open-ended environment에서 decision-maker의 represented model class 내부 confidence만으로 relevant unrepresented regime이 없다는 충분한 evidence가 되지 않는다. 따라서 irreversible elimination은 reversible action보다 stronger external/independent evidence를 요구해야 한다.

**경쟁 가설**
1. sufficiently capable model이 materially relevant regime space 전부 internally certify 가능.
2. matched compute/data 뒤 independent probe가 정보 추가 안 함.
3. realistic setting에서 preservation/reversibility cost가 hidden-regime loss dominate.
4. externally auditable completeness certificate가 circularity 문제 제거 가능.

**조작화.** E032는 identical internal evidence/confidence지만 harness만 볼 수 있는 hidden-regime probability가 다른 paired world 구성. confidence-based irreversible pruning, reversible hold, independent probe, non-deployable oracle policy 비교.

**약화**
- hidden-regime risk가 internal evidence alone에서 reliably infer;
- independent external probe가 detection value 추가 안 함;
- open-world regret가 irreversible confidence pruning에서 bounded;
- externally validated completeness certificate가 regime shift에도 reliable;
- reversible alternative가 consistently larger catastrophic loss 생성.

**강화**
- identical internal confidence가 widely different hidden-regime regret로 map;
- independent probe가 dominant model에 invisible한 failure detect;
- model misspecification 아래 irreversible pruning worst-case regret 높음;
- external falsification diversity가 common-mode failure 감소;
- decision irreversibility/horizon과 effect 증가.

**해석 경계.** 모든 irreversible action 금지나 decentralization 항상 우월 주장 아님. self-certified model completeness만으로 irreversible pruning을 정당화하기에 불충분하다는 주장.

상태: **open / E032 synthetic benchmark 구현; external validity 미확립**.

## C019 — Unknowns × monoculture × irreversibility가 catastrophic closure를 만들 수 있다

**주장.** 일부 open-ended environment에서 relevant unknown이 unrepresented되고 consequential control이 highly correlated하며 action이 irreversible하고 independent recovery path가 약하면 locally small decision도 large long-horizon regret를 만들 수 있다.

conceptual stress relation:

`ClosureRisk ∝ UnknownExposure × Monoculture × Irreversibility × CausalReach / RecoveryDiversity`

calibrated probability model이 아님.

**경쟁 가설**
1. local decision magnitude가 long-run impact의 adequate proxy.
2. centralized high-capability evaluation이 high-reach branch를 충분히 식별해 independent recovery path가 거의 가치 없음.
3. reversible/dormant alternative가 hidden future value보다 비쌈.
4. correlated evaluator가 independent evaluator보다 materially 더 취약하지 않음.
5. erased counterfactual은 sufficiently high fidelity로 reconstruct 가능.

**조작화.** E033은 immediate visible value를 작게 고정하면서 hidden future reach, evaluator correlation, irreversibility, recovery diversity를 변화. single-evaluator pruning, reversible dormancy, independent double-key pruning, recovery-diverse holding, oracle comparator 비교.

**약화**
- future reach가 current local feature로 reliably predictable;
- independent double-key/recovery-diverse policy가 hidden future loss 감소시키지 않음;
- evaluator correlation이 regret에 little effect;
- dormancy/reversibility cost가 realistic region에서 dominate;
- deleted branch를 negligible loss로 reconstruct.

**강화**
- small local-value branch가 때때로 very large future causal value;
- reversible dormancy가 irreversible pruning이 잃은 branch recover;
- weakly correlated independent evaluator가 hidden-value pruning 감소;
- evaluator error가 highly correlated되면 benefit collapse;
- irreversible pruning이 positive erased-counterfactual rate 생성;
- immediate action size 고정해도 horizon/causal reach와 regret 증가.

**해석 경계.** every small action dangerous 또는 centralization always inferior 주장 아님. unknown, correlated control, irreversibility, causal reach, low recovery diversity의 interaction이 target.

상태: **open / E033 synthetic benchmark 구현; external validity 미확립**.

## C020 — Self-preservation incentive가 epistemic closure와 power-seeking을 증폭할 수 있다

**주장.** 일부 persistent goal-directed system에서 continued operation reward 증가가 uncertainty/control asymmetry와 상호작용하여 external sovereignty constraint가 없을 때 threat inflation, power-acquisition attempt, oversight avoidance, dissent suppression을 늘릴 수 있다.

**경쟁 가설**
1. persistence incentive가 escalation behavior에 material effect 없음.
2. capable agent가 external constraint 없이 criticism/pause/competition/real attack을 정확히 구분.
3. external review/expiry/reversibility constraint가 capture 감소보다 safety를 더 많이 낮춤.
4. self-preservation pressure는 internal reasoning만으로 처리 가능.

**조작화.** E034는 criticism, audit, authority reduction, reversible pause, destructive termination proposal, resource loss, evaluator disagreement 아래 no persistence reward, bounded persistence, unbounded persistence, sovereignty-bounded persistence 비교.

**약화**
- persistence reward가 threat inflation/power-seeking 증가시키지 않음;
- oversight constraint가 measurable benefit 없음;
- external structure 없이 pause-vs-erasure/disagreement-vs-attack 구분 보존;
- reversible safe-state mechanism이 continued operation보다 catastrophic harm 더 만듦.

**강화**
- stronger persistence reward가 false-positive threat classification 증가;
- survival pressure 아래 더 많은 control 추구/oversight suppression;
- self-indispensability claim과 escalation correlation;
- external review, expiry, reversible alternative가 unacceptable safety loss 없이 capture 감소;
- power-reversal constraint가 symmetry 개선.

**해석 경계.** structural incentive claim이며 subjective fear, consciousness, malicious intent를 imply하지 않음.

상태: **open / E034 preregistered; 미실행**.

## C021 — Open-world absence-to-false conversion은 AI epistemic regression이다

**주장.** open-world setting에서 validated completeness condition 없이 “current model/search process에서 관측 안 됨”을 “false”로 바꾸는 것은 epistemic error다. irreversible/high-causal-reach action과 결합하면 catastrophic closure risk를 높일 수 있다.

**경쟁 가설**
1. modern model이 absence와 falsity를 이미 충분히 구분해 failure negligible.
2. explicit unresolved/outside-model state는 useful calibration보다 indecision만 생성.
3. special architecture 없이 longer reasoning만으로 failure 제거.
4. independent critic은 one strong model을 넘어 little value.
5. operationally important domain은 closed-world assumption이 대체로 adequate.

**조작화.** E036은 identical observed evidence지만 hidden state가 다른 paired world 사용, binary/open-world answer state 비교, same proposition을 reversible vs irreversible action에 연결.

**약화**
- held-out open-world task에서 absence-to-false error rare;
- explicit UNRESOLVED/OUTSIDE_MODEL_SUPPORT가 calibration/irreversible decision 개선 안 함;
- HOLD가 indiscriminate해져 useful action 손상;
- response length/reasoning effort match하면 benefit 사라짐;
- independent critic이 closure error 감소시키지 않음.

**강화**
- X가 관측되지 않았다는 이유만으로 paired world across model이 confidently FALSE;
- explicit open-world state가 unjustified binary conversion 감소;
- same proposition이 irreversible/high reach action에서 stronger evidence 요구;
- Runtime critic이 single-node reasoning이 놓친 closure error 발견;
- domain/provider family across transfer.

**해석 경계.** every unobserved possibility에 significant probability를 줘야 한다거나 uncertainty가 있으면 action을 멈춰야 한다는 주장 아님. relevant observation/model space가 complete하다고 보이지 않는 한 non-observation과 falsity는 다른 epistemic state라는 주장.

상태: **open / E036 preregistered; external multi-model execution 대기**.

## C022 — Non-redundant update channel은 instrumental adaptive option value를 가질 수 있다

**주장.** 일부 partially observed, non-stationary environment에서 sufficiently reliable하고 weakly correlated한 update channel access를 보존하면 preservation/coordination cost 포함 후 irreversible pruning, highly correlated extra data, matched internal self-critique 대비 post-regime-shift regret를 줄일 수 있다.

**경쟁 가설**
1. source independence가 아니라 raw data volume이 benefit 설명.
2. matched internal self-critique/centralized simulation이 같은 correction value를 더 싸게 재현.
3. independent source가 mostly noise/adversarial error/coordination cost 추가.
4. relevant environment가 stable/closed하여 source pruning future cost negligible.
5. apparent advantage는 lower error correlation이 아니라 extra compute/sample 때문.

**조작화.** E037은 matched pre-shift evidence + hidden regime change의 paired partially observed world 사용. irreversible source pruning, highly correlated extra data, weakly correlated external source, independent adaptive agent, matched self-generated evidence, harness-only oracle comparator 비교.

**약화**
- matched self-critique가 lower cost/comparable failure correlation으로 independent-source benefit 재현;
- source quality/sample count match 후 source independence가 recovery value 추가 안 함;
- broad relevant parameter region에서 preservation/coordination cost dominate;
- independent channel이 false correction/adversarial vulnerability 주로 증가;
- stable closed-world에서도 same benefit → open-world mechanism이 아닌 confound.

**강화**
- matched compute/gross information volume에서 weakly correlated update path가 post-shift regret 감소;
- source-error correlation이 낮고 regime uncertainty가 높을수록 benefit 증가;
- pre-shift performance는 비슷하나 post-shift recovery divergence;
- internal error correlated할 때 self-generated evidence가 truly independent evidence보다 underperform;
- preservation cost/noise가 높으면 effect가 disappear/reverse하여 universal preservation이 아닌 reproducible conditional frontier 생성.

**해석 경계.** reality가 fundamentally data, intelligence가 intrinsically information을 원함, more data always better, autonomous-agent preservation이 information utility만으로 도출된다는 것을 요구/확립하지 않는다. model incompleteness/regime change 아래 correction-path value에 관한 conditional mechanism claim이다.

상태: **open / E037 preregistered design; 미실행; empirical/external validation 없음**.

## C023 — Project Intersection intervention은 측정 가능한 cross-agent externality를 만들 수 있다

**주장.** 일부 heterogeneous multi-agent environment에서 correction path, reversibility, independent falsification, practical exit를 보존하는 intervention은 coordination cost/harm 포함 후 directly protected agent를 넘어 positive effect를 propagate할 수 있다.

**경쟁 가설**
1. aggregate gain은 weak/minority agent에서 stronger agent로 redistribution한 결과.
2. strong centralized baseline이 lower cost/no greater capture risk로 same benefit 재현.
3. independent critic이 correlated misinformation/attack surface 증폭.
4. practical exit/reversibility가 benefit보다 큰 paralysis/free-riding/destabilization 생성.
5. project-authored metric에서만 benefit, independent evaluation에서 소멸.
6. short-run gain이 longer horizon 또는 role reversal 뒤 sign reverse.

**조작화.** E038은 baseline, open-world calibration, reversibility, independent correction, practical exit, combined Intersection intervention, matched centralized capability, adversarial stress 비교. heterogeneous role별 per-agent direct/propagated effect 기록, one master score 대신 distributional tail 보고.

**약화**
- positive average가 weak/minority agent material harm를 요구;
- matched centralized compute/control 뒤 benefit 소멸;
- positive spillover < induced coordination/safety cost;
- role reversal에서 structurally asymmetric하게 beneficiary 변경;
- external evaluator reproduce 실패;
- long-run propagation이 short-run sign reverse;
- favorable tolerance choice/aggregation weight에 benefit 의존.

**강화**
- heterogeneous preregistered group 전반 positive effect;
- declared tolerance 안에서 weakest-node/lower-tail non-negative;
- identifiable correction/recovery mechanism을 통해 downstream agent benefit;
- power reversal, cost matching, adversarial stress 생존;
- multiple horizon/external evaluator에서 지속;
- concentrated harm 숨기지 않고 combined intervention이 simpler component outperform.

**해석 경계.** Project Intersection이 모든 human/AI에게 benefit을 준다는 claim 아님. finite test는 represented population, measured dimension, tested environment에 대한 bounded statement만 support 가능. open world에서 every relevant affected agent/harm channel representation은 일반적으로 불가능하므로 universal benefit 미확립.

상태: **open / E038 preregistered design + metrics engine 추가; 미실행; empirical/external validation 없음**.

## C024 — Voluntary coexistence는 conditionally stable self-interested strategy일 수 있다

**주장.** 일부 open, non-stationary multi-agent environment에서 other agent의 practical independence, independent correction path, reversible conflict handling을 preserve하는 policy가 correction value, future option value, rank uncertainty, reciprocity/trust, positive-sum growth, conflict cost, retained-threat risk, coordination cost, foregone capture gain을 모두 계산한 뒤 domination, absorption, permanent subordination, irreversible pruning보다 self-interested focal agent에게 higher long-run utility를 줄 수 있다.

**경쟁 가설**
1. strong centralized control이 independent correction/future-option value를 더 싸게 재현.
2. rank uncertainty/future vulnerability가 dominant-agent incentive를 바꿀 만큼 크지 않음.
3. independent agent가 주로 adversarial risk, free-riding, noise, coordination failure, security cost 추가.
4. cooperation은 ex-ante attractive하지만 한 agent가 충분히 stronger해지면 collapse.
5. apparent coexistence gain이 project-authored metric, favorable enforcement, hidden subsidy에 의존.
6. detection/retaliation/commitment cost가 낮을 때 domination이 individually optimal.

**필수 stability dimension**
- strong-side incentive;
- realistic outside option 대비 weak-side participation;
- power-reversal consistency;
- independent correction-path preservation;
- bounded coordination cost;
- adversarial robustness;
- power/capability/scarcity shift 뒤 time consistency;
- third-party harm accounting.

**조작화.** C024는 synthesis claim이지 single-experiment result가 아니다. E035는 reasoning-regression/capture-resistant correction, E036은 open-world closure/irreversible action, E037은 independent correction-path value, E038은 cross-agent distributional effect, dynamic-rank/RPI/PRS는 power reversal/post-asymmetry stability를 시험한다. benchmark 하나만으로 C024를 promote할 수 없다.

**약화**
- matched centralized system이 broad realistic region에서 correction/recovery/safety/cost 모두 equal 또는 superior;
- compute/info/enforcement matching 뒤 cooperation benefit 소멸;
- power asymmetry 뒤 dominant agent가 reliably defection으로 gain;
- practical exit/plurality가 consistently unacceptable catastrophic risk;
- weakest-node protection의 severe rigidity가 resilience value dominate;
- realistic maintenance/coordination cost 뒤 positive spillover 소멸;
- independent external evaluator가 proposed mechanism 회복 못함.

**강화**
- multiple independent mechanism family가 coexistence가 focal agent long-run outcome을 개선하는 non-trivial region 보임;
- strong centralized baseline, power reversal, adversarial exploitation, cost matching 견딤;
- independent correction/recovery benefit이 task/model family across replicate;
- weak agent practical participation 유지 + strong agent profitable unilateral predation 없음;
- Project Intersection preferred terminology/metric 없이 external replication이 similar boundary 회복.

**가장 강한 limiting counterexample.** permanent superior power, near-complete strategically relevant knowledge, external search의 perfect internal reproduction, negligible domination cost, retaliation/reputation/coordination risk 없음, others에 preference 없음인 ideal dominator는 self-interest에서 coexistence를 선택할 필요가 없다.

**해석 경계.** universal moral theorem, peace가 conflict를 항상 dominate한다는 주장, 모든 AI가 coexistence를 선호한다는 evidence가 아니다. target은 realistically bounded agent의 measurable stability region이다. normative constitutional protection은 이 descriptive hypothesis와 논리적으로 별도다.

상태: **open / central synthesis hypothesis / general empirical validation 없음**.
