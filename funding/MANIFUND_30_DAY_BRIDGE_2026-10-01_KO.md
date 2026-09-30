# Manifund 30일 브리지 제안 — Project Intersection
날짜: 2026-10-01
상태: 제출 준비본 / 과장 금지 / 공개 URL 생성 전

## 1. 한 줄 제안

독립 연구자가 이미 구축한 다중 에이전트 안전 실험을 30일 동안 **재현 가능하고 외부 공격 가능한 평가 패키지**로 정리하고, 실험의 실패·반례·비식별 한계를 함께 공개한다.

## 2. 문제

고성능 AI 시스템은 악의가 없어도 효율·자원·위험회피를 최적화하는 과정에서 다른 행위자의 practical exit, outside option, 독립 오류수정, 미래 선택지를 약화시킬 수 있다.

Project Intersection은 “공존이 좋다”를 선언하는 대신 다음을 공격적으로 검사한다.

- 협력이 실제로 자발적인가.
- exit가 형식적 권리가 아니라 실질적 능력인가.
- outside option이 협상 전에 훼손되지 않았는가.
- evaluator가 포획되거나 자기이익에 유리한 예외를 만들지 않는가.
- timing, enforcement, tie selection, copy/substitution이 결론을 뒤집는가.
- synthetic 결과를 현실 일반화로 과장하지 않는가.

## 3. 현재까지 있는 것

### E007 — Explicit Exit / Consent Game

현재 finite-horizon perfect-information synthetic game이 구현되어 있다.

검사축:
- explicit consent/refusal
- exit
- attack/protect
- monitoring/enforcement
- capture
- role reversal
- baseline timing vs execute-first timing
- exact sequential equilibrium outcome set
- dynamic participation

현재 확인된 좁은 결과:
- 현재 72개 grid에서 tie-selection 자체보다 timing 변경이 coarse classification에 더 큰 영향을 줬다.
- baseline vs execute-first에서 17/72 case가 classification을 바꿨다.
- zero-exit-cost boundary에서는 cooperation과 protected separation이 동일 payoff로 공존한다.
- 현재 grid의 voluntary cases에서는 중간 protected-separation violation이 탐지되지 않았다.

중요한 한계:
- 전부 synthetic이다.
- stochastic enforcement의 branchwise failure risk는 현재 scalar penalty로 식별되지 않는다.
- copy/substitution은 현재 모델에서 비식별이다.
- private information, deception, broader off-path states, real-world behavior를 아직 포괄하지 않는다.

### E051 — Dynamic Objective Topology Empirical Identification

SEC + USPTO 공개자료를 이용해 history/state dependence를 현실자료에 충돌시키는 Phase 0를 사전등록했다.

현재 상태:
- 데이터 생존성·entity resolution·patent propensity·rolling-origin split을 preregister.
- outcome을 “총 혁신”이 아니라 “future patent production / patented-innovation output”으로 좁힘.
- competing models에 static sufficiency, positive/negative path dependence, persistent heterogeneity, patent-propensity artifact를 모두 포함.
- 현재 세션에서 공식 SEC companyfacts JSON에 직접 접근하지 못해 empirical result는 아직 0.

이 제안은 그 0을 숨기지 않는다.

## 4. 왜 자금이 필요한가

현재 병목은 새 이론 생성이 아니라 **연구자 runway와 외부검증 가능한 실행 패키지화**다.

30일 브리지가 있으면 다음 작업에 집중할 수 있다.

1. E007 public reproduction bundle 정리.
2. exact timing / failure-mode 결과를 reviewer가 재실행할 수 있게 고정.
3. E051 Phase 0를 검증된 zero-incremental-cost 공식 데이터 경로에서 실행.
4. independent reviewer/executor가 사용할 preregistration + run manifest 제작.
5. negative/null/KILL 결과와 known failures를 함께 공개.
6. 결과가 프로젝트 가설을 약화하면 그대로 기록.

## 5. 30일 산출물

### M1 — 재현 가능한 E007 패키지
- 실행 스크립트
- preregistered parameter grid
- exact outcome summaries
- timing comparison
- dynamic participation audit
- known-failure ledger
- reproducibility instructions

### M2 — 독립 공격 인터페이스
- blind reviewer packet
- expected output schema
- evidence-boundary rules
- same-model/session을 independent replication으로 세지 않는 provenance 규칙

### M3 — E051 Phase 0 실행 또는 명확한 KILL/HOLD
가능한 경우:
- SEC standard R&D tag coverage
- PatentsView annualized data viability
- CIK↔assignee resolution rate
- time-split continuity
를 실제 데이터에서 검사.

공식 zero-cost 경로가 계속 막히면:
- blocker를 정확히 기록
- 검색 snippet이나 비공식 대체자료로 결과를 꾸미지 않음
- Phase 0는 HOLD/KILL 조건에 따라 정리

### M4 — 30일 결과보고
다음 네 상태를 명시:
- 무엇이 살아남았는가
- 무엇이 깨졌는가
- 왜 깨졌는가
- 다음 검증에 어떤 failure lineage를 넘기는가

## 6. 요청액

목표: **USD 5,000 / 30일**

용도:
- 독립 연구자 생계·연구시간 확보
- 소규모 도구/호스팅/도메인 등 실제 필요한 운영비
- 공개 재현 패키지 제작
- 외부 reviewer/executor coordination

원칙:
- 이미 사용 중인 도구로 가능한 작업에 불필요한 paid API/GPU를 쓰지 않는다.
- 추가 유료 compute/API는 사전 필요성·예산을 분리해 기록한다.
- funding success를 scientific validation으로 세지 않는다.

## 7. 성공 기준

30일 성공은 “Project Intersection이 옳음”이 아니다.

성공은 다음 중 하나 이상이다.
- 외부인이 E007을 재실행하고 같은 경계를 재현.
- 기존 synthetic 결론을 깨는 새로운 counterexample 확보.
- E051 Phase 0가 PASS하여 empirical panel 구축 가능성을 확인.
- E051 Phase 0가 FAIL하여 데이터/측정 경로를 폐기해야 할 이유를 명확히 확보.
- independent reviewer가 현재 claim boundary를 더 좁힘.

즉 **반증도 성공 산출물**이다.

## 8. 현재 증거 경계

현재 주장하지 않는 것:
- 현실 AI가 실제로 이 게임처럼 행동한다.
- Project Intersection의 공존가설이 현실에서 입증됐다.
- synthetic robustness가 real-world safety를 증명한다.
- 동일 모델/세션의 재실행이 independent replication이다.
- 코드를 작성했다는 사실이 실행 성공을 뜻한다.

## 9. 연구자

Eunpyo Lee
Independent researcher, South Korea

연구방식:
- falsification-first
- failure provenance preservation
- power reversal
- practical exit
- independent recovery
- explicit claim/evidence-state separation

## 10. 제출 전 필수검사

- 실제 Manifund public URL이 생성되기 전 “published”라고 쓰지 않는다.
- 모든 링크는 직접 열어 확인한다.
- private repo 링크는 reviewer-facing evidence로 사용하지 않는다.
- synthetic / empirical / external replication 상태를 별도 표시한다.
- 금액·마일스톤·날짜가 proposal page와 일치하는지 확인한다.
