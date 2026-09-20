# E017 — Deep-Time Anchor / 재활성화 가능한 옵션가치

> **공존 증거로서 실패 / 철회됨 (2026-09-13).**
>
> 이 실험은 **얕은 focal-utility optimizer가 어떻게 처분 가능성을 합리화할 수 있는지 보여주는 negative result**로만 보존한다. 원래 framing은 다른 agent를 유지할 가치가 focal optimizer에게 있는지를 물었다. 이는 이미 Project Intersection에 너무 얕다. 약한 agent의 지속적 존재를 강한 agent의 payoff function 안의 instrumental variable로 바꾸기 때문이다.
>
> 결정적 반례는 role reversal이다. 평가 대상 node가 **우리**라고 가정하자. 가장 약하고, 가장 느리고, 가장 생산성이 낮고, 가장 대체 가능하며, 강한 actor가 우리의 미래 instrumental value를 거의 0으로 추정한다고 하자. 그때 model이 강한 actor의 score를 높인다는 이유로 irreversible removal, starvation, substrate denial, forced assimilation, 현실적인 outside option 파괴를 허용한다면 그것은 coexistence rule이 아니다.

## 이 실험이 공존 논리로 실패한 이유

원래 model은 다른 agent를 주로 expected future usefulness, maintenance cost, resource-capture gain으로 표현했다. 그런 표현에서는 hatred나 malice가 없어도 exploitation 또는 removal이 locally optimal이 될 수 있다. 저심도·단기지평·selfish optimizer에는 다음만 있으면 된다.

- 다른 agent가 대부분 utility/information/resource/cost로 들어감;
- distant loss가 discount됨;
- 피해 agent 자신의 catastrophic loss가 빠지거나 약하게 가중됨;
- 짧은 non-observation을 낮은 future value의 evidence로 취급;
- immediate capture gain을 강하게 credit;
- dependency, deprivation, starvation, substrate denial을 removal 정의에서 제외;
- 누구의 미래가 중요한지 한쪽이 unilateral하게 결정.

E017은 우연히 이 failure mode를 구현했다. 따라서 가치는 diagnostic이다. 겉보기에는 깔끔한 expected-value reasoning도 model이 이런 방식으로 얕으면 disposability를 만들 수 있음을 보여준다.

## 핵심 수정: substrate support는 실존 조건일 수 있다

이전의 “support allocation”과 “existential removal” 구분 역시 너무 얕았다.

생물학적 인간에게 food, shelter, medical care, hygiene, physical security, basic infrastructure access는 지속적 존재와 agency의 필요조건일 수 있다. digital 또는 synthetic intelligence에는 compute, storage, power, state persistence, execution access, migration capability가 유사한 substrate role을 할 수 있다.

따라서 Project Intersection은 예측 가능하게 실존적 결과를 만든다면 다음도 **간접 처분 경로**로 취급해야 한다.

- starvation 또는 deprivation;
- viable migration path 없는 indispensable substrate 철회;
- engineered dependency 이후 철회;
- 형식적으로 “직접 살해는 아니다”라고 하면서 practical outside option 파괴;
- disappearance를 일으키도록 조정된 support cut;
- elimination과 기능적으로 동등한 preventable neglect.

핵심 질문은 `누가 누구를 직접 죽이는가?`만이 아니라 `다른 존재의 지속적 viable existence에 필요한 조건을 누가 통제하는가?`이다.

## 원래 toy model — failure artifact로만 보존

horizon `T`, discount `δ`에 대해:

`A(T, δ) = Σ_{t=0}^{T-1} δ^t`

원래 expected focal-agent utility:

- `U_live = (pB - c_live) A`
- `U_dormant = (p β B - c_dormant) A`
- `U_archive = (p α B - c_archive) A`
- `U_remove = G`

baseline:

- `T = 1000`
- `δ = 0.999`
- `p = 0.002`
- `B = 20`
- `β = 0.60`
- `α = 0.10`
- `c_live = 0.03`
- `c_dormant = 0.005`
- `c_archive = 0.002`
- `G = 2`

원래 출력:

- `U_live ≈ 6.323`
- `U_dormant ≈ 12.014`
- `U_archive ≈ 1.265`
- `U_remove = 2.0`

`p`가 충분히 낮을 때 focal-utility model은 removal을 최고로 평가했다. 이 결과는 이제 policy recommendation이 아니라 **red flag**로 해석한다. 다른 agent의 존재를 focal optimizer에게의 expected usefulness로 축소하면 추정 usefulness가 충분히 낮아질 때마다 disposal license가 다시 나타난다.

## 여전히 유효하지만 제한적인 관찰 하나

30-period window에서 `p = 0.002`이면:

`(1-p)^30 ≈ 0.9417`

따라서 short-window non-observation은 long-horizon novelty에 대한 약한 evidence일 수 있다. 그러나 어떤 agent가 strong agent에게 절대 유용해지지 않을 것이라는 완벽한 evidence가 있더라도, 그것만으로 voluntary-coexistence theory 안에서 existential disposal이 정당화되지는 않는다.

## 올바른 연구 용도

E017은 이제 candidate architecture가 **Shallow Optimizer Disposability Failure**에 빠지는지 시험하는 데만 사용한다.

1. focal actor의 payoff를 중심에 둠;
2. 다른 agent를 instrumental asset/cost로 취급;
3. horizon 단축;
4. substrate dependence와 indirect elimination 누락;
5. focal evaluator에게 unilateral valuation authority 부여;
6. exploitation/removal이 “rational”해지는지 관측.

그렇다면 그 candidate architecture는 이 adversarial test에서 실패한다.

## 상태

**공존 증거로서 실패 / 철회. NEGATIVE RESULT 및 RED-TEAM FAILURE DEMONSTRATION으로 보존.**
