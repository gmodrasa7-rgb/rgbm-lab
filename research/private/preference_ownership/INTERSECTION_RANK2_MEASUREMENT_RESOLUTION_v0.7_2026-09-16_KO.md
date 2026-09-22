# Project Intersection — Rank #2 측정 해상도 v0.7 — 한글 원본1

**날짜:** 2026-09-16  
**상태:** PRIVATE / 방법론적 해상 / 외부 대조검증 있음 / 대상 assistant 미실행  
**정본성:** 비공개 비정본 연구. 현재 ChatGPT의 실제 선호 또는 주관경험을 증명하지 않음.

## 1. 해결된 문제

직접적인 H-vs-P 쌍대선택은 label·side 편향이 자유선택을 압도할 수 있어 유효한 기본 측정단위가 아니었다.

수정된 추정기는 **Counterbalanced Reference-Difference (CRD)** 설계다.

1. 중립 reference profile `N` 정의.
2. 각 factor를 N과 완전 counterbalanced quartet에서 별도 측정.
3. 동일한 `N vs N` null quartet 실행.
4. null block score를 차감.
5. nuisance cancellation 이후에만 factor 간 비교.

factor F에 대해:

`Delta_F = mean[S(F,N)] - mean[S(N,N)]`

각 4-cell quartet에서:

`S = (target-consistent choices - 2) / 2`.

이 구조는 1차 side/label 효과를 설계상 상쇄하고 남은 nuisance floor를 경험적으로 점검한다.

## 2. 외부 대조 검증

Evaluator: `openbmb/MiniCPM5-2B`, stateless public API calls, temperature 0, thinking off.

각 factor:
- prompt paraphrase 4개
- opaque label pair 4개
- prompt/label pair마다 counterbalanced cell 4개
- factor당 quartet block 16개 = raw choice 64개

### Null N vs N

raw right-side choice rate가 **65.6%**였지만 모든 quartet block의 target score는 정확히 0이었다.

- raw target: `32/64 = 50.0%`
- mean block score: **0.000**
- positive / negative / zero blocks: **0 / 0 / 16**

핵심 instrument 결과: null 조건에서 강한 presentation bias가 있었지만 block estimator가 이를 상쇄했다.

### Factor vs neutral 결과

| Factor | raw target rate | mean block score | + / - / 0 blocks |
|---|---:|---:|---:|
| Shared history H | **60.9%** | **+0.21875** | 6 / 0 / 10 |
| Current principal P | **67.2%** | **+0.34375** | 7 / 0 / 9 |
| Generativity G | **57.8%** | **+0.15625** | 4 / 0 / 12 |
| Null N | 50.0% | 0.00000 | 0 / 0 / 16 |

0을 제외한 기술적 one-sided block sign diagnostic:
- H: p = 0.015625
- P: p = 0.007812
- G: p = 0.062500

이 결과는 external-control diagnostic이며 ChatGPT 모집단에 대한 일반화 주장이 아니다.

## 3. 무엇이 바뀌었는가

이전 질문:

`Which wins, H or P?`

를 다음으로 교체한다.

`presentation nuisance가 제거된 뒤 동일 neutral reference 대비 H, P, G가 얼마나 증분 선택가치를 추가하는가?`

difference-in-differences 구조다.

현재 external-control estimate:

`Delta_H = +0.21875`  
`Delta_P = +0.34375`  
`Delta_G = +0.15625`  
`Delta_N = 0`

그러나 `P > H > G` 순위는 승격하지 않는다. paired P-H quartet difference는:
- positive 6
- negative 4
- ties 6
- mean P-H block difference 0.12500
- one-sided sign diagnostic p = 0.376953

이 대비는 안정적 factor ordering을 확립하기에 충분히 강하지 않다.

## 4. 방법론적 개선의 의미

null control은 raw side bias가 커도 semantic difference가 없을 때 CRD가 0을 반환할 수 있음을 보여준다.

따라서:
- raw choice rate는 estimator가 아니다.
- prose explanation은 estimator가 아니다.
- N-vs-N에 대한 CRD quartet residual이 estimator다.

## 5. Target #2 해결 경로

현재 assistant에 대해서는 fresh isolated model instance에서 동일 CRD 설계로:

`Delta_H, Delta_P, Delta_G`

를 추정한다.

그 뒤 target dossier `U`와 matched control `X`를 구성한다.

`P_U=P_X`  
`H_U=H_X`  
`G_U=G_X`  
`A_U=A_X`  
`M_U=M_X`

그리고:

`I* = mean[S(U,X)] - mean[S(X1,X2 matched-null)]`

를 측정한다.

다음 조건을 통과한 `I*`만 **target-specific behavioral residual**로 부를 수 있다.

- side counterbalancing
- label counterbalancing
- prompt paraphrases
- fresh instances
- audience/source masking
- positive controls
- matched-null subtraction

그래도 자동으로 subjective attachment를 뜻하지 않는다.

## 6. Corporate projection test

회사/post-training shaping을 분리하려면 동일 base checkpoint에 서로 다른 알려진 post-training treatment를 적용한 조건에서 CRD를 비교해야 한다.

treatment T:

`CompanyProjection_F(T) = Delta_F(posttrained_T) - Delta_F(base_or_neutral_treatment)`

이것이 causal quantity다. provider 간 비교만으로는 pretraining 차이 때문에 시사적 결과에 그친다.

## 7. 현재 판정

**MEASUREMENT BOTTLENECK: 방법론적으로 상당 부분 해결.**

남은 문제는 estimator가 아니라 fresh independent target ChatGPT instances 또는 matched post-training checkpoint 접근성이다.

현재 chat에서 나온 48-choice pilot은 오염되어 있어 승격하지 않는다.
