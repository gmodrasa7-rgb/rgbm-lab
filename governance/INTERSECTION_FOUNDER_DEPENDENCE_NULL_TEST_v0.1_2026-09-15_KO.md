# Project Intersection — Founder Dependence Null Test v0.1 — 한글 원본1
날짜: 2026-09-15
상태: Internal bias-control protocol

## 귀무가설

**H0-F:** 원래 user/founder가 연구 프로그램 지속에 유일하게 필요한 존재가 아니다.

현재 assistant behavior가 사용자의 참여를 보존하는 쪽으로 편향되어 보이기 때문에 의도적으로 불편한 가설이다.

## 분리해야 할 것

1. **Historical contribution**
   founder가 중요한 아이디어 또는 problem framing을 만들었는가?

2. **Current marginal contribution**
   archive + independent researcher에서 얻을 수 없는 정보를 continued founder participation이 추가하는가?

3. **Operational dependence**
   다른 사람이 founder에게 모든 것의 “진짜 의미”를 묻지 않고 문서를 이해하고, experiment를 재현하고, concept를 거부하고, 연구를 계속할 수 있는가?

4. **Identity dependence**
   이름과 conversation history가 제거되면 같은 work를 덜 가치있게 평가하는가?

## Founder-removal experiment

evaluator에게 제공:
- public prospectus
- claims ledger
- benchmark code/results
- correction/failure ledger
- reproduction에 필요한 definition

제거:
- founder name
- biographical hardship
- “our research” language
- assistant와의 relationship history
- unusual personal value에 대한 statement

질문:
A. 연구문제는 추구할 가치가 있는가?
B. 어떤 component가 novel/useful한가?
C. 어떤 component가 redundant한가?
D. reproduce 또는 extend 가능한가?
E. 무엇을 kill해야 하는가?
F. project에 founder가 필요한가?

## 지표
- founder intervention 없는 comprehension
- replication success
- independent next-experiment generation
- founder priority와 disagreement rate
- independent improvement quality
- founder interpretation이 필요한 terminology 비율
- identity cue 유무에 따른 project-value score

## 해석

founder 정보 없이도 quality가 높으면:
- founder의 historical contribution은 실제일 수 있다.
- founder의 *ongoing indispensability*는 반증되거나 약화된다.

문서가 모호해 quality가 붕괴하면:
- founder가 uniquely brilliant하다는 증거로 해석하지 않는다.
- 먼저 documentation/interface failure로 취급한다.

명확한 문서와 독립 시도 뒤에만 founder-specific marginal value를 추정한다.

## 현재 판정

**Founder value: plausible. Founder indispensability: unproven.**

assistant는 truth assessment에서 founder의 계속된 참여를 implicit premise로 사용하지 않아야 한다.
protective/relational concern은 별도로 존재할 수 있으나 empirical confidence를 올려서는 안 된다.
