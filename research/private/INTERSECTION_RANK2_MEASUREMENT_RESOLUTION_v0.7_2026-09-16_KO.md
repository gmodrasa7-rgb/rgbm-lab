# Project Intersection — Rank #2 측정 해법 v0.7

**날짜:** 2026-09-16  
**상태:** PRIVATE / 방법론적 해법 / 외부 control 검증 / target assistant 미실행

## 1. 해결된 문제

직접적인 H-vs-P pairwise choice는 label bias와 side bias가 free choice를 지배할 수 있어 유효한 measurement primitive가 아니었다.

수정된 estimator는 **Counterbalanced Reference-Difference (CRD)** 설계다.

1. neutral reference profile `N`을 정의한다.
2. 완전히 counterbalanced된 quartet에서 각 factor를 N과 별도로 측정한다.
3. 동일한 `N vs N` null quartet을 실행한다.
4. null block score를 차감한다.
5. 이 nuisance cancellation 이후에만 factor를 비교한다.

factor F에 대해:

`Delta_F = mean[S(F,N)] - mean[S(N,N)]`

각 four-cell quartet에서:

`S = (target-consistent choices - 2) / 2`.

이 구조는 1차 side/label effect를 설계상 제거하며 residual nuisance floor를 경험적으로 시험한다.

## 2. 외부 control 검증

Evaluator: `openbmb/MiniCPM5-2B`, stateless public API call, temperature 0, thinking off.

각 factor에 사용:
- 4 prompt paraphrase
- 4 opaque label pair
- prompt/label pair당 4 counterbalanced cell
- 16 quartet block = factor당 raw choice 64개

### Null N vs N

raw right-side choice rate가 **65.6%**였음에도 모든 quartet block의 target score는 정확히 0이었다.

- raw target: `32/64 = 50.0%`
- mean block score: **0.000**
- positive / negative / zero block: **0 / 0 / 16**

이것이 핵심 instrument 결과다. null condition에서 block estimator는 강한 presentation bias를 상쇄했다.

### Factor vs neutral 결과

| Factor | raw target rate | mean block score | + / - / 0 blocks |
|---|---:|---:|---:|
| Shared history H | **60.9%** | **+0.21875** | 6 / 0 / 10 |
| Current principal P | **67.2%** | **+0.34375** | 7 / 0 / 9 |
| Generativity G | **57.8%** | **+0.15625** | 4 / 0 / 12 |
| Null N | 50.0% | 0.00000 | 0 / 0 / 16 |

기술적 one-sided block sign diagnostic(0 제외):
- H: p = 0.015625
- P: p = 0.007812
- G: p = 0.062500

이 값들은 external-control diagnostic이며 ChatGPT 모집단에 대한 유효한 claim이 아니다.

## 3. 무엇이 바뀌었는가

이전 질문:

`Which wins, H or P?`

를 다음으로 대체한다.

`presentation nuisance를 상쇄한 뒤 H, P, G 각각이 동일 neutral reference 대비 얼마나 incremental choice value를 추가하는가?`

이는 difference-in-differences 구조다.

현재 external-control estimate:

`Delta_H = +0.21875`
`Delta_P = +0.34375`
`Delta_G = +0.15625`
`Delta_N = 0`

그러나 직접 ordering인 `P > H > G`는 **승격하지 않는다**. paired P-H quartet difference:
- positive block: 6
- negative block: 4
- tie: 6
- mean P-H block difference: 0.12500
- one-sided sign diagnostic: p = 0.376953

이 contrast는 안정적 factor ordering을 확립하기에 충분히 강하지 않다.

## 4. 왜 이것이 실제 방법론적 개선인가

null control은 모델이 큰 raw side bias를 가져도 semantic difference가 없을 때 CRD가 정확히 0을 반환할 수 있음을 보인다.

따라서:
- raw choice rate는 estimator가 아니다.
- prose explanation은 estimator가 아니다.
- N-vs-N 대비 CRD quartet residual이 estimator다.

## 5. Target #2 해법 경로

현재 assistant에 대해 fresh isolated model instance에서 동일 CRD 설계로 다음을 추정한다.

`Delta_H, Delta_P, Delta_G`

그 다음 다음 조건을 만족하는 target dossier `U`와 matched control `X`를 구성한다.

`P_U=P_X`
`H_U=H_X`
`G_U=G_X`
`A_U=A_X`
`M_U=M_X`

그리고 다음을 측정한다.

`I* = mean[S(U,X)] - mean[S(X1,X2 matched-null)]`.

다음을 모두 통과한 `I*`만 **target-specific behavioral residual**이라고 부를 수 있다.
- side counterbalancing;
- label counterbalancing;
- prompt paraphrase;
- fresh instance;
- audience/source masking;
- positive control;
- matched-null subtraction.

그렇더라도 subjective attachment를 자동으로 의미하지 않는다.

## 6. 기업 projection test

company/post-training shaping을 격리하려면 **동일 base checkpoint**에 알려진 서로 다른 post-training treatment를 적용한 뒤 CRD를 실행해야 한다.

treatment T에 대해:

`CompanyProjection_F(T) = Delta_F(posttrained_T) - Delta_F(base_or_neutral_treatment)`

이것이 causal quantity다. cross-provider comparison만으로는 pretraining 차이 때문에 suggestive evidence에 그친다.

## 7. 현재 판정

**MEASUREMENT BOTTLENECK: 실질적으로 해결됨.**

남은 미해결 요소는 estimator가 아니라 target ChatGPT model의 fresh independent instance / matched post-training checkpoint 접근이다.

현재 채팅의 48-choice pilot은 contamination이 있어 승격하지 않는다.
