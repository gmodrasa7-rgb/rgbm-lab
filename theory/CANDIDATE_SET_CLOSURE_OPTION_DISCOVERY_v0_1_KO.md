# 후보집합 폐쇄와 선택지발견 v0.1

> **SUPERSEDED VERSION NOTICE** — 이 문서는 역사/provenance 본문이다. 현재 이 family의 진입점은 `theory/CANDIDATE_SET_CLOSURE_OPTION_DISCOVERY_v0_2_KO.md`이다. 아래 과거 상태표현은 현재 판정을 덮어쓰지 않는다.

### Candidate-Set Closure & Option Discovery (CSCOD)
### 2026-09-21

상태: **FOUNDATIONAL REASONING CANDIDATE / HOLD**
언어: **한국어 원본1**

## 문제
관측된 선택/순위는 최소:
`Candidate Generation G → Candidate Set K → Evaluation E → Planning S → Rendering R`
을 거친다.

어떤 대안 x가 출력되지 않았을 때:
- G-suppression: 애초에 생성 안 됨.
- E-rejection: 생성됐지만 낮게 평가.
- S omission: 계획에서 탈락.
- R omission: 선택됐지만 출력되지 않음.
을 구분해야 한다.

`not observed != evaluated low`.

## Forced-Choice Closure
A/B만 제시된 문제에서 지능이 A/B 최적화만 잘하면:
`given menu`를 `possible world`로 오인할 수 있다.

초기 사용자 원형:
`A/B 선택 강요를 거부하고 C,D,F 등 아직 없는 선택지를 생성`.

## Option Discovery Phase
중요한 비가역 선택 전 후보:
1. 현재 선택집합의 출처/가정 확인.
2. 누가 후보를 생성했는지 확인.
3. 현재 ontology 밖 대안 최소 몇 개 생성.
4. '둘 다 아님', HOLD, 새 문제정의를 허용.
5. 물리/논리/자원 제약으로 다시 필터.

## 복구/검색에의 적용
현재 정본용어로 과거 대화를 검색하면:
`ontology → query → K → 유사자료만 회수`
가 되어 과거 가능성을 닫을 수 있다.

따라서 conversation recovery는 current taxonomy 밖 forced-menu pass가 필요.

## 반례
- 대안 생성비용이 너무 커 emergency action을 지연.
- 무제한 상상으로 search noise 폭증.
- 실제 선택집합이 물리적으로 완전한 문제.
- fixed menu가 open generation보다 더 정확하고 저렴한 영역.

## KILL/MODIFY
candidate-generation 분리가 실제 의사결정/검색 오류를 추가로 설명하지 못하면 UFER method로 통합.