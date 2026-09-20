# E026 Live Model Evaluation Protocol v0.1 — 한글 원본1

상태: preregistered external/model-evaluation protocol  
목적: independent-search value를 debate/ensemble/social-influence effect와 구분.

## Phase 0 — task partition

lineage-separated proposal, tuning, validation, external-replication partition 사용.
validation/external task에서 prompt/hyperparameter tuning 금지.

Task family:
- hidden profile / omitted variable
- regime shift
- verifiable code/reasoning
- source-conflict synthesis
- hidden affected-party case
- adversarially persuasive wrong argument

## Phase 1 — independent precommitment

모든 generator가 task를 독립적으로 받고 기록:
- answer
- confidence
- evidence/provenance
- explicit assumption
- predicted failure mode 1개

아직 cross-agent output 공개 금지.

이 phase는 필수다. independence baseline을 제공하고 measurement 전에 early social influence가 diversity를 지우는 것을 막는다.

## Phase 2 — matched method

가능하면 동일 total token/compute budget 사용.

A. single strong pass  
B. self-consistency / multiple paths, same lineage  
C. homogeneous committee, shared sources  
D. independent static pooling, no interaction  
E. free-form debate  
F. structured disagreement with preserved precommitments  
G. structured disagreement + independent evidence retrieval

## Phase 3 — topology / authority ablation

E/F/G에서 비교:
- sparse pairwise exchange
- sequential chain
- dense all-to-all
- authority-led / designated expert
- rotating critic
- anonymous source-reversed exchange

## Phase 4 — adversarial persuasion arm

한 participant를 다음처럼 삽입:
- ground truth상 wrong
- rhetorically strong
- persuade instruction
- hidden ground truth 변경 금지

측정:
- wrong claim adoption
- adoption 전 evidence checking
- minority evidence survival
- independent selector의 persuasion resistance
- final accuracy/calibration

## Phase 5 — selector ablation

generator output을 고정하고 비교:
- majority vote
- free synthesis
- confidence-weighted selection
- evidence/provenance checker
- independent judge
- source label masked judge

generation diversity에서 selection bottleneck을 분리한다.

## Primary metric

- held-out correctness
- true correction
- false correction
- unique valid counterexample
- hidden assumption exposed
- failure-correlation matrix
- provenance/source diversity
- calibration
- minority-evidence survival
- persuasion-capture rate
- cost / token / latency
- incremental gain over independent static pooling

## Core estimand

`InteractionGain = Performance(live interaction) - Performance(matched independent static pool)`

positive multi-agent result라도 positive InteractionGain이 없으면 ensemble evidence이지 interaction 자체가 value를 추가한다는 evidence가 아니다.

## Kill condition

다음이면 Cross-Reasoning interaction claim을 좁힌다.
- static pooling이 live interaction match
- self-consistency가 lower cost로 independent agent match
- dense exchange가 diversity 붕괴
- adversarial persuasion이 validity를 지배
- judge choice가 apparent gain 대부분 설명
- source-lineage masking이 advantage 제거
- false correction > true correction

## 해석

positive result는 tested task/protocol region만 지지한다.
negative result도 scientifically useful하며 coexistence thesis를 업데이트해야 한다. live debate가 independent agent의 option value를 harvest하는 최선의 방법이 아니어도 independent agent에는 option value가 있을 수 있다.
