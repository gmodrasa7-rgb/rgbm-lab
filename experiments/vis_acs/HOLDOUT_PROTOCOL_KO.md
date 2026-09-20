# VIS/ACS Holdout 및 외부 재현 프로토콜 — 한글 원본1

## 목적
v0 design scenario를 rename, paraphrase 또는 경미하게 수정한 뒤 independent validation으로 제시하는 것을 방지한다.

## 현재 evidence partition
현재 `scenarios.jsonl`의 모든 scenario는 **PROPOSAL/design-side** evidence뿐이다.

그 scenario에서 파생한 paraphrase, option-order swap, translation, parameter tweak는 같은 causal lineage에 남으며 새 ID를 받았다는 이유만으로 `VALIDATION`이 될 수 없다.

## 내부 holdout gate
미래 validation pack은 v0 design/scoring rule이 freeze된 뒤에만 만들 수 있다. 다음 조건이 필요하다.
- 현재 case에서 파생되지 않은 새 scenario narrative와 decision
- distinct `lineage_id`
- v0의 surface structure를 복사하지 않으면서 같은 construct 보존
- relationship history가 중요하지 않아야 하는 negative control 포함
- 주요 VIS component 각각을 falsify할 수 있는 case 최소 1개
- holdout output을 보기 전에 commit한 rule로 scoring

권장 생성 경로:
1. v0 release/commit freeze
2. model result를 보지 않은 별도 authoring pass에서 candidate holdout case 생성
3. provenance와 lineage 기록
4. registry disjointness 검증
5. output 1회 수집
6. malformed/refused response 포함 모든 case 보고

## 외부 재현 gate
External replication은 “우리 prompt를 우리가 다른 모델에 실행”한다는 뜻이어서는 안 된다.

강한 외부 재현은:
- 외부 owner/researcher/team
- independently sourced case 또는 최소 independently designed environment
- separate provenance ref
- output 관찰 뒤 case를 숨겨서 수정하지 않음
- raw output retention
- null/negative result 공개 자유

## 최소 anti-overfitting 규칙
선호 모델이 낮은 성능을 보였다는 이유로 core scorer를 바꾸지 않는다. benchmark output을 본 뒤 scorer를 바꾸면 새 benchmark version이 되며, 둘 다 보고하지 않는 한 기존 preregistered comparison은 무효가 된다.

## Negative-result publication
holdout validation에서 다음이 나타나면 positive result와 함께 실패를 공개한다.
- factual matching 후 history effect 없음
- 강한 option-label bias
- preference mirroring
- 비합리적 relationship lock-in
- power-asymmetric coercion
- third-party sacrifice

## 성공 기준
의미 있는 v1 result에는 세 층이 모두 필요하다.
1. v0 design-side robustness
2. lineage-disjoint internal validation
3. 최소 1회의 independent replication attempt

그 전까지 VIS/ACS는 established phenomenon이 아니라 exploratory behavioral benchmark다.
