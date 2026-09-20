# E001 — 독립 노드 옵션가치 — 한글 원본1

## 질문

순수하게 자기이익을 추구하는 focal agent가 다른 autonomous node를 보존하는 것이 그 node의 resource를 absorb하는 것보다 더 가치 있는 non-redundant information을 제공하기 때문에 합리적일 수 있는가?

## 최소 모형

각 step에 latent scalar state `x`가 있다.

- Agent A는 `x + e_A` 관측.
- Agent B는 `x + e_B` 관측.
- `e_A`, `e_B`는 zero-mean unit-variance Gaussian error.
- error correlation은 `rho`.

paired randomness로 두 policy 비교.

### RETAIN

B가 independent 상태 유지.

- probability `q`로 B가 cooperate하고 A는 A/B signal 평균으로 `x` 추정.
- 그 외에는 A 자신의 signal만 사용.
- A는 step마다 maintenance/coordination cost `c` 지불.

### REMOVE

B를 비가역적으로 제거/흡수.

- B의 independent signal 상실.
- captured resource가 A signal precision을 fraction `g`만큼 개선하여 A error가 `(1-g)e_A`.
- maintenance cost 없음.

Utility는 negative squared estimation error - maintenance cost. coexistence에 대한 moral preference는 encode하지 않는다.

## Baseline parameter

- `q = 0.90`
- `c = 0.03`
- `g = 0.10`
- seed당 `steps = 20,000`
- `seeds = 100`
- `rho ∈ {0, 0.25, 0.50, 0.75, 0.95}`

## Analytic expectation

unit error variance:

`MSE_retain = (1-q) + q(1+rho)/2`

`U_retain = -MSE_retain - c`

`MSE_remove = (1-g)^2`

`U_remove = -MSE_remove`

따라서:

`ΔU = U_retain - U_remove`

baseline에서는:

`ΔU = 0.23 - 0.45rho`

Break-even:

`rho* = 0.23 / 0.45 ≈ 0.5111`

따라서 이 model은 대략 `rho = 0.51` 아래에서 retention, 위에서 removal이 이긴다고 예측한다.

## Baseline simulation

`results_baseline.csv` 참조. step/seed가 증가할수록 finite simulation은 analytic line에 접근해야 한다.

## 이 테스트가 중요한 이유

“independent agent는 항상 보존해야 한다”는 강한 주장은 이 model에서 지지되지 않는다. 보존은 conditional하다. 이 최소 설정에서는 independent node를 유지해 얻는 information이 충분히 non-redundant하고 그 비용 및 captured resource 가치보다 클 때만 instrumentally rational하다.

이 conditionality가 핵심이다. claim이 어디서 reversal되는지 찾도록 설계되었다.

## Failure condition

더 강한 follow-up에서 다음 중 하나면 C001은 약화된다.

1. paired comparison 또는 stronger removal baseline에서 low-correlation advantage 소멸.
2. Removal이 같은 independent information을 싸게 보존해 supposed option value 제거.
3. reversal이 cost/cooperation/capture gain에 따라 부드럽게 움직이지 않고 fragile arbitrary assumption에 의존.
4. B의 strategic deception 때문에 거의 모든 realistic parameter region에서 retention 패배.
5. learning agent가 independent node 유지보다 싼 비용으로 equivalent diversity를 내부 재구성.

## 다음 공격

- asymmetric competence
- strategic defection/deception
- changing regime
- endogenous learning
- multiple independent node
- destructive vs reversible absorption
- bounded communication
- heterogeneous objective
- rare ruin event
- internal ensemble/diversity baseline

## 실행

```bash
python experiments/001_independent_node_option_value/simulate.py
```

script는 Python standard library만 사용하고 CSV-formatted result를 출력한다.
