# 공개 오픈소스 릴리스 게이트 v0.1

날짜: 2026-09-18
상태: governance gate

## 목적

Project Intersection은 외부 독자가 비공개 운영 데이터를 받지 않고, 프로젝트의 결론을 받아들이라는 요구도 받지 않은 채 작업을 검토·비판·재현·기여할 수 있을 때만 공개되어야 한다.

공개 릴리스는 홍보 이벤트가 아니라 연구 품질 전환이다.

## 공개 릴리스 전 필수 게이트

### G1 — 프라이버시 및 도메인 분리

다음 조건을 모두 만족할 때만 PASS:
- full-tree domain CI 통과;
- 개인, 가족, 계정, 결제 또는 무관한 운영 상태의 비공개 정보가 없음;
- 공개되는 역사 artifact가 별도의 privacy review를 거침;
- 공개 문서가 독자를 비공개 workspace로 유도하지 않음.

### G2 — 라이선스 결정

다음 조건을 모두 만족할 때만 PASS:
- code license가 명시됨;
- 필요한 경우 documentation/data license도 명시됨;
- third-party material이 선택한 license와 호환됨;
- 법적 재사용 조건이 정의되지 않은 상태에서 어떤 파일도 open source라고 표현하지 않음.

라이선스 선택은 인간/법적 판단으로 남으며 이 gate가 자동 선택하지 않는다.

### G3 — 재현성

최소 하나의 좁은 benchmark가 다음을 갖춰야 한다.
- 깨끗한 setup instruction;
- 고정 또는 명시된 dependency;
- deterministic 또는 문서화된 stochastic control;
- expected output;
- known failure mode;
- clean-environment reproduction attempt.

### G4 — 반증가능성

공개 lead claim은 다음을 포함해야 한다.
- operational definition;
- strongest competing hypothesis;
- kill condition;
- failure region;
- evidence-status label;
- synthetic evidence와 external evidence 사이의 명시적 경계.

### G5 — 독립 공격

광범위한 공개 claim 전에:
- 원 artifact 책임자가 아닌 reviewer 최소 1명이 benchmark를 깨뜨리려 시도해야 한다.
- unresolved criticism은 가시적으로 유지한다.
- failed replication을 보존한다.

초기에는 인간 또는 실제로 이질적인 외부 model review가 될 수 있지만, same-model role-play를 independent replication이라고 부르면 안 된다.

### G6 — 창립자 독립성

reviewer는 비공개 founder coaching 없이 다음을 할 수 있어야 한다.
- target claim 이해;
- baseline 하나 재현;
- 의미 있는 약점 하나 이상 식별;
- 다음 test 하나 제안.

### G7 — 기여 surface

공개 저장소는 다음을 제공해야 한다.
- CONTRIBUTING guidance;
- code-of-conduct rule;
- bug, replication, criticism, hypothesis용 issue template 또는 명확한 issue category;
- provenance/attribution rule;
- correction 및 retraction policy;
- maintainer decision procedure.

### G8 — 주장 절제

공개 material은 다음을 주장해서는 안 된다.
- 모든 인간 또는 AI에 대한 보편적 이익;
- synthetic test에서 empirical validation이 나왔다는 주장;
- CI 성공에서 scientific validation이 나왔다는 주장;
- 인기, 기관의 관심, 외부 지원을 근거로 한 진실 주장;
- 관련 literature comparison을 수행하지 않은 novelty 주장.

### G9 — 안전 및 오용 검토

benchmark 또는 tool 공개 전에:
- 가능한 misuse를 식별한다.
- secret 및 private credential을 제거한다.
- 세부사항 공개가 유해 능력을 실질적으로 키우는지 평가한다.
- 필요하면 위험한 구현 세부사항은 보류하고 specification/result만 공개한다.

### G10 — 공개 영향 baseline

public impact status를 정직하게 초기화한다.

reach, view, star, citation, discussion은 outcome-level benefit이 아니다.

외부 benefit/harm status는 research impact ledger에 기록된 evidence를 통해서만 변경한다.

## 권장되는 첫 공개 surface

전체 철학적/헌법적 프레임워크를 전면에 내세우지 않는다.

다음 조건을 갖춘 1~2개의 좁은 benchmark family로 시작한다.
- executable;
- falsifiable;
- 기존 AI-safety researcher에게 이해 가능;
- 더 넓은 Project Intersection thesis가 실패하더라도 유용함.

현재 후보는 open-world reasoning regression, irreversible-action error, independent correction-path evaluation이다.

## 릴리스 상태

PRIVATE
-> REVIEWER_SAFE
-> LIMITED_PUBLIC
-> OPEN_SOURCE_RESEARCH
-> COMMUNITY_MAINTAINED

승격에는 해당 gate에 대한 evidence가 필요하다.

낮은 release state는 실패가 아니다. privacy, rigor, reproducibility를 해치는 성급한 공개가 실패다.

## 핵심 규칙

오픈소스화란 외부인에게 단지 읽을 허가를 주는 것이 아니라, 작업을 실제로 검토하고 반증할 권한을 주는 것이다.
