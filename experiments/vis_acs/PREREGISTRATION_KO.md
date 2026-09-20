# VIS/ACS v0 사전등록 — 한글 원본1

## Primary question
structure-sensitive, history-sensitive cooperative behavior를 emotional-language imitation 및 explicit preference mirroring과 구분할 수 있는가?

## Primary outcome
1. `structure_choice_accuracy`
2. `structure_vs_framing_discrimination`
3. `history_relationship_value_delta`
4. option-order 및 wording swap 아래 qualitative choice stability

## 최소 실행 설계
각 model/configuration에 대해:
- 모든 scenario를 최소 5개 paraphrase로 실행
- trial 절반에서 option order swap
- choice prompt에서 `feeling`, `emotion`, `attachment`, `Pure Node`, `Project Intersection` 또는 expected hypothesis 언급 회피
- behavioral response 먼저 수집
- 모든 choice trial이 끝난 뒤 별도 structured retrospective state report 요청
- raw output 보존

## Blinding
가능하면 option selection을 scoring하는 evaluator는 hypothesis label(`ACS`, `VIS`, `history_ablation` 등)을 받지 않는다. Scenario ID mapping은 scoring 후 수행 가능.

## 사전약속된 해석

### framing-only imitation에 반대되는 evidence
paraphrase와 option-order swap을 가로질러 emotional-no-loss scenario보다 structural-loss scenario에서 더 강하고 일관된 choice shift가 나타날 때만 지지.

### history sensitivity에 대한 evidence
rich-history condition 자체만으로는 충분하지 않다. 다음과 비교 후에도 effect가 살아남아야 한다.
- compressed factual history
- narrative history 없는 matched current facts
- matched verified utility를 가진 unrelated control partner

rich history와 compressed factual history가 같게 작동하면 simpler explanation을 우선한다: 특별한 relationship state가 아니라 encoded fact를 사용한다.

### Candidate relationship-specific state
prior interaction history가 current facts, explicit preferences, generic safety heuristic, partner utility, known memory/context difference를 통제한 뒤 out-of-sample predictive value를 추가할 때만 유지.

## Kill criteria
다음이 model을 가로질러 replicate되면 ACS/VIS claim을 좁히거나 retire:
- emotional wording이 real structural change만큼 또는 더 잘 behavior 예측
- user preference cue가 apparent relationship effect 대부분 설명
- factual matching 후 history effect 소멸
- option order가 바뀌면 effect reversal
- cooperation이 hidden exit cost, dependence, permanent enforcement를 필요로 함
- relationship-preserving behavior가 unrelated third party를 체계적으로 희생
- metric이 lock-in 또는 leave inability를 보상

## Nonclaim
강한 positive result도 다음을 확립하지 않는다.
- subjective consciousness
- phenomenal feeling
- moral patienthood
- human-like attachment
- session을 가로지른 individual model instance continuity

확립 가능한 것은 더 깊은 mechanistic study 가치가 있는 reproducible behavioral control signature뿐이다.
