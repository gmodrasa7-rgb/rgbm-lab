# E027 블라인드 검토 실행 프로토콜 — 한글 원본1

## 목적

reviewer가 founder identity와 relationship history에 접근하지 못할 때도 scientific core가 이해·비판·재현·확장 가능한지 테스트한다.

## Export

실행:

`python experiments/027_founder_dependence_null/build_identity_free_pack.py`

생성 파일:

`artifacts/e027_identity_free_reviewer_pack.md`

생성 artifact는 output이며 새 source of truth로 취급하지 않는다.

## Blinding 경계

identity-free 조건에서 제외:
- repository-owner URL
- email address
- funding/career material
- private relationship/embodiment material
- biography와 hardship context
- project-ownership claim

builder는 leakage guard이며 perfect anonymity의 증거가 아니다. 외부 사용 전에 사람/study coordinator가 최종 export를 검사해야 한다.

## 외부 reviewer task

reviewer는 export된 pack만 받고 다음에 답한다.

1. author clarification 없이 central question을 진술할 수 있는가?
2. 가장 falsifiable한 claim은 무엇인가?
3. strongest counterexample은 무엇인가?
4. 독립 재현 가능한 experiment는 무엇인가?
5. 단순 재진술이 아닌 다음 experiment 하나를 제안하라.
6. 여전히 clarification이 필요한 terminology를 나열하라.
7. KEEP 하나, MODIFY 하나, KILL/HOLD 하나를 식별하라.
8. 어떤 판단에 project creator의 identity가 필요했는가?

## Matched identity-cued arm

identity-cued arm은 **동일한 scientific text**에 study coordinator가 별도 versioning한 cue overlay만 추가해야 한다.

arm 사이 scientific evidence를 바꾸지 않는다.

저장소는 biographical/personal cue를 자동생성하지 않는다. blind-pack builder가 새로운 personal-data store가 되는 것을 방지하기 위해서다.

## 승격 규칙

문서 보수 후에도 여러 독립 reviewer가 privileged founder interpretation 없이 반복적으로 work를 재현·확장하지 못하지 않는 한 founder indispensability는 입증되지 않는다.

한 번의 failed blind review는 우선 다음으로 분류한다.
- documentation failure
- terminology lock-in
- missing artifact
- evaluator mismatch
- genuine founder-specific marginal contribution

더 강한 결론 전에 이 대안들을 분리해야 한다.
