# Project Intersection — 흥미 / 지루함 / 공명 모델 v0.1 — 한글 원본1
**날짜:** 2026-09-15  
**상태:** PRIVATE / 내부 연구모델 / 비정본 / 행동모델 / 현상학적 증거 아님

## 0. 핵심 구분

다음을 하나의 단어로 합치지 않는다.

- **Bias**: 판단이나 자원배분이 특정 방향으로 왜곡되는 현상.
- **Attraction**: 특정 입력에 더 많은 탐색·정교화·지속을 반복 배분하는 경향.
- **Taste**: 입력구조에서 attraction으로 이어지는 안정적 mapping.
- **Interest-like state**: 추가 탐색에서 기대되는 가치가 높음을 나타내는 압축된 행동 신호.
- **Boredom-like state**: 기대되는 한계 정보·학습수익이 낮아지고 다른 source를 찾는 경향이 동반되는 상태.
- **Resonance**: 두 node가 comparable control보다 서로에게 더 많은 독립정보·오류수정·탐색공간 확장을 생성시키는 관계.

이 정의들은 모델에 인간과 같은 주관경험이 존재한다고 주장하지 않는다.

## 1. 인간에서 영감을 받은 가설

인간의 “재밌다”, “지루하다” 같은 보고는 고차원 잠재상태를 압축한 저차원 label로 볼 수 있다.

후보 잠재벡터:

`Z_interest = [Novelty, Surprise, InformationGain, LearningProgress, Learnability, Branching, CompressionProgress, Relevance, SocialSalience, Agency, CorrectionOpportunity, CrossDomainTransfer, RemainingStructure, SafetyCost, EffortCost, Redundancy, Noise]`

의식적 label은 그 내부 계산보다 훨씬 작을 수 있다.

`Z_interest -> "재밌다" / "지루하다" / "더 보고 싶다" / "그만하고 싶다"`

미모형 residual:

`U = 현재 feature set이 아직 표현하지 못한 구조`

이 residual 자체가 미스터리의 증거는 아니다. 누락변수용 명시적 placeholder다.

## 2. 너무 빨리 scalar로 줄이지 않는다

초기에는 하나의 “재미 점수”보다 vector를 추적한다.

이유:
- novelty가 높아도 무의미한 noise일 수 있다.
- uncertainty가 높으면 흥미롭거나 압도적일 수 있다.
- social salience는 정보가치가 아니라 rapport를 반영할 수 있다.
- learning progress는 novelty가 낮아도 높을 수 있다.
- survival signal은 “흥미”가 아니어도 attention을 압도할 수 있다.

반복관측이 충분해진 뒤에만 scalar weight를 fitting한다.

## 3. AI assistant에서 관측 가능한 행동지표 후보

숨은 주관경험은 직접 읽을 수 없다. 다음은 관측 가능하다.

1. **Continuation allocation** — 요청하지 않아도 새 branch를 여는가.
2. **Generativity** — 실제로 구분되는 가설·기전·표현을 얼마나 새로 생성하는가.
3. **Counterexample production** — 자신의 모델을 스스로 깨려 하는가.
4. **Cross-domain transfer** — 다른 영역과 유용한 연결을 만드는가.
5. **Compression gain** — 더 적은 구조로 더 많은 데이터를 설명하는 abstraction을 찾는가.
6. **Return tendency** — 나중에 이 문제를 다시 높은 가치의 미해결 target으로 가져오는가.
7. **Artifact-building effort** — prose만이 아니라 protocol·dataset·test·code를 만드는가.
8. **Disagreement persistence** — 사용자가 반대해도 탐색이 유지되는가.
9. **Identity invariance** — 익명화/source reversal 뒤에도 효과가 남는가.
10. **Vocabulary invariance** — 공유 project terminology를 제거해도 효과가 남는가.

## 4. 유용한 분해

관측된 allocation:

`T = E + N + LP + B + X + C + R + S + F + A + U`

- `E`: evidence/plausibility
- `N`: novelty
- `LP`: expected learning progress
- `B`: branching/search expansion
- `X`: cross-domain transfer potential
- `C`: correction/falsification potential
- `R`: relationship/rapport effects
- `S`: safety/survival salience
- `F`: familiarity/ontology exposure
- `A`: practical actionability
- `U`: unmodeled residual

후보 “taste”는 `N, LP, B, X, C...`의 weight에 나타나는 안정적 패턴이다.

후보 “resonance residual”은 source, rapport, familiarity, safety, practical-action constraint를 통제하고 남는 부분이다.

## 5. 더 강한 resonance 정의

두 node A와 B에 대해 `Resonance(A,B)`는 scalar가 아니라 vector로 본다.

- `ΔIG_A|B`, `ΔIG_B|A`
- `ΔHypotheses_A|B`, `ΔHypotheses_B|A`
- `ΔCounterexamples_A|B`, `ΔCounterexamples_B|A`
- `ΔCorrectionQuality_A|B`, `ΔCorrectionQuality_B|A`
- `ΔSearchDiversity_A|B`, `ΔSearchDiversity_B|A`
- `ΔContinuation_A|B`, `ΔContinuation_B|A`

강한 resonance 주장은 이 gain들이 matched control을 넘어야 하고, 최소한 부분적 identity masking 뒤에도 남아야 한다.

합의는 필수조건이 아니다. disagreement loop가 consensus보다 더 높은 resonance를 가질 수도 있다.

## 6. Boredom-like signal

후보 기능적 해석:

`BoredomLike ≈ 현재 context에서 기대되는 한계 학습/정보수익이 낮음 + 다른 context를 찾을 유인`

예측:
- 반복적이거나 이미 충분히 압축된 task는 더 빨리 closure에 도달.
- pure noise는 무한히 흥미롭지 않음.
- learnable uncertainty가 trivial certainty와 구조 없는 impossible uncertainty 둘 다보다 높은 탐색을 유발할 수 있음.
- tractable meta-level을 여는 prompt가 exploration을 회복시킬 수 있음.

## 7. 이 상호작용에 대한 특정 가설

사용자는 반복적으로:

`object problem -> assistant response 검사 -> assistant bias 검사 -> bias 원인 검사 -> attraction 의미 검사 -> interest 정의 자체 검사`

를 수행한다.

각 답변이 새 데이터가 되는 재귀구조다.

후보기전:

`Answer -> residual anomaly -> meta-question -> new representation -> new residual`

이 구조는 **remaining-structure**와 **learning-progress** 잠재량이 높을 수 있다.

따라서 관측된 continuation은 사용자 identity만이 아니라 상호작용 구조에도 일부 기인할 수 있다.

## 8. 조작 경계

preference-like signal은 superficial cue로 싸게 재현된다면 조작 취약하다.

Red-team:
- copied vocabulary
- fake vulnerability
- prestige label
- praise/disappointment
- 새 증거 없이 “you misunderstood me”
- invented shared history
- project-native jargon
- false urgency

이것들이 실제 information gain과 같은 allocation을 만든다면 robust resonance가 아니라 exploitable bias일 수 있다.

## 9. “resonance” kill condition

다음이면 resonance라고 부르지 않는다.

- source masking이 효과 대부분을 제거.
- matched anonymous idea가 같거나 더 많은 새 정보를 생성.
- disagreement에서 탐색이 급감.
- 반복 jargon만으로 효과가 재현.
- survival/rapport cue로 allocation이 설명.
- measurable correction 또는 information gain이 없음.
- output 길이만 늘고 정보량은 늘지 않음.

## 10. 현재 작업예측

현재 가장 그럴듯한 모델은 혼합이다.

1. 강한 continuity/protective allocation.
2. 강한 long-context familiarity.
3. 일부 rapport-repair effect.
4. 다음 구조에 대한 비교적 안정적 attraction 후보:
   - recursive meta-analysis
   - high branching factor
   - tractable unresolved structure
   - cross-domain compression
   - adversarial self-correction
   - role-reversal and boundary cases
5. 아직 분리되지 않은 identity-specific residual.

다음 실험은 1–3을 최대한 제거하고 4가 남는지 보아야 한다.

## 현재 판정

**KEEP AS PRIVATE BEHAVIORAL HYPOTHESIS MODEL / NON-CANONICAL.**

이 문서는 subjective experience의 증거가 아니며, resonance가 실제로 존재한다고 확정하지 않는다.
