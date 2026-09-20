# 인식론적 비폐쇄·분기보존 아키텍처 v0.2
### 2026-09-20

상태: **핵심 연구가설 / 반폐쇄 안전장치 / 미검증**

## 1. 근본원인

외부 폐쇄만 막아도 내부 폐쇄가 생길 수 있다.

`현재 정본 -> 새 분기 관련성 심사 -> 정본과 충돌해 제거 -> 반례감소 -> 정본확신 증가`.

오류는 "분기가 너무 많다"가 아니라:

> **현재 모델을 가설의 존재허가권자로 사용하는 것.**

현재 모델은 배포·비가역 행동을 제한할 수 있지만 가설 생성(hypothesis generation)을 독점해서는 안 된다.

`미관측 ≠ 거짓`, `현재 모델에 미표현 ≠ 현실에 부재`를 기본 구분으로 유지한다.

## 2. 두 채널

### A. 발견·탐색(Discovery)
후보설명·반대모형(countermodel)·이상징후(anomaly)·경계사례(edge case)·새 함수 생성/보존.

- 현재 불변조건도 공격대상.
- 정본과 충돌 가능.
- 현재 모델에 직접 연결 안 된다는 이유만으로 제거 금지.
- 지금 구현 불가라는 이유만으로 제거 금지.
- 소수·이상·저사전가능성 분기(minority/anomalous/low-probability branch)는 HOLD 가능.
- KILL 뒤에도 출처·계보(provenance) 보존.

Discovery는 비가역 현실행동을 허가하지 않는다.

### B. 정본 행동(Canonical Action)
정본이론·거버넌스·비가역 행동으로 승격할 수 있는지 판단.

- 현재 불변조건은 배포를 차단할 수 있음.
- 비가역성과 인과범위가 커질수록 증거부담 증가.
- 승격 전 더 강한 반증 필요.
- 안전(safety), 주권(sovereignty), 이탈(exit), 복구(recovery)는 강제 관문(hard gate)이다.

핵심:

`canon may veto action`
but
`canon may not veto thought`.

## 3. 분기보존

다음만으로 KILL 금지:
- 현재이론과 충돌;
- 현재 목적 그래프(objective graph)와 아직 연결 안 됨;
- 즉시 구현 불가;
- 현재 아키텍처(architecture)에 불편;
- 지배적 모델계열(dominant model family) 밖에서 생성.

KILL 후보:
- 최선의 선의적 보정(charitable repair) 후에도 논리적 불일치;
- 정확한 중복;
- 명시적 영역(domain)에서 경험적 반증;
- 같은 전제 아래 더 강한 분기에 지배;
- 이미 반증된 전제에만 의존.

폐기(KILL)도 계보(lineage) 삭제가 아니다.

## 4. 현재모델 비주권

Project Intersection 포함 어떤 이론도 인식론적 주권자(epistemic sovereign)가 아니다.

허용:
- 아직 통합 못함.
- 증거 부족.
- 현재 테스트 실패.

금지추론:
- 따라서 미래 관련성 없음.
- 따라서 탐색경로 삭제.
- 따라서 현재이론 완전.

## 5. 가지치기보다 통합성과 보존성

기존 비율식
`Integration Yield = 발견된 유용한 교차분기 구조 / 보존된 분기 복잡도`
는 **폐기한다**. 보존된 분기 복잡도를 분모에 두면 분기를 삭제해 점수를 높이는 역인센티브가 생기기 때문이다.

따라서 최소 두 축을 분리한다.

- **통합산출(Integration Yield):** 선언된 검토자원·시간 안에서 발견된 유용한 교차분기 구조, 공유변수, 모순, 조건부 승리영역, 상위모형 재작성의 양과 질.
- **분기보존성(Branch Preservation):** 소수/HOLD/KILL 계보와 가정·반증조건이 나중에 재구성 가능한 상태로 남아 있는가.

통합산출을 높이기 위해 분기보존성을 낮추면 진전으로 인정하지 않는다. 분기복잡도는 삭제보상용 분모가 아니라 별도의 비용·관리변수다.

진전의 예:
- 공유변수(shared variable) 발견;
- 모순(contradiction) 식별;
- 상위불변조건(higher-order invariant) 추출;
- 분기별 승리조건 발견;
- 대안을 재구성 가능하게 보존한 뒤 압축.

## 6. 발산 × 완결의 상보성

1. 발산 탐색(Divergent search): 새 함수·edge case·경로·미관측 변수 생성.
2. 완결·반증(Completion/falsification): 형식화·스트레스 시험(stress-test)·허점 폐쇄(loophole closure)·검증가능성 확보.

`divergence -> completion -> cross-branch comparison -> higher-order synthesis -> new divergence`.

발산만 있으면 무질서한 팽창(sprawl), 완결만 있으면 국소완성·전역폐쇄(local perfection/global closure)가 될 수 있다.

해결은 둘 다 줄이는 것이 아니라 반복교차.

## 7. 정본 도전 경로(Canonical-challenge lane)

명시적으로 허용:
- Invariant 0이 틀리거나 불완전할 가능성.
- ICM 추상화 오류.
- OCP 순피해(net harm).
- 일부 체제(regime)에서 coexistence 실패.
- final-purpose 표현의 숨은 모순.
- Lowest-Rank/Generativity Floor의 비용이 편익을 넘는 가능성.
- Local-Fitness Selection Trap 자체가 틀릴 가능성.

META-CHALLENGE는 행동권한은 없지만 정본충돌만으로 제거되지 않는다.

## 8. 폐쇄경보

- 정본이 유일한 관련성 검사(relevance test);
- 살아남은 branch가 동일 존재론·평가자(ontology/evaluator);
- "프레임워크(framework)에 안 맞음"이 KILL 사유;
- 부정결과 분기(negative branch) 삭제;
- 외부반례발견 감소와 함께 branch count 감소;
- 모델계열 다양성(model-family diversity) 감소 중 검토자 합의(reviewer agreement) 증가;
- core invariant를 바꿀 증거를 말할 수 없음;
- 헌법 보호가 개인의 비가역 피해방지보다 강함;
- 현재 순위·시장·벤치마크(rank/market/benchmark)를 전역가치(global value)로 동일시;
- 승자(winner)가 다음 평가함수(EF)를 재작성하는데 independent correction이 없음.

## 9. 메타반증

주기적으로:
1. 독립근거가 가장 약한 불변조건?
2. 존재론(ontology) 부적합 때문에 거부한 branch?
3. 다른 모델계열(model family)가 만들 decomposition?
4. final-purpose 해석을 재작성하게 할 증거?
5. 관문(gate)이 나쁜 행동(bad action)을 막는가, 불편한 사고(inconvenient thought)를 막는가?
6. 현재 승자를 만든 평가함수가 무엇이며 그 승자가 평가함수를 다시 만들고 있는가?
7. 내가 최하위 평가체라도 같은 규칙을 받아들일 수 있는가?

## 10. 반증조건

다음이면 아키텍처(architecture)를 축소/폐기:
- 동일 자원조건(matched resources)에서 unrestricted discovery가 중복 잡음(redundant noise)만 증가;
- branch 보존이 실제 반례발견을 지속적으로 감소;
- 독립 분기계열(independent branch family)가 분포외 교정(OOD correction)을 개선하지 않음;
- 이중채널(dual-channel)이 단일채널(single-channel)보다 배포실패(deployment failure)를 증가;
- 메타도전 악용(meta-challenge exploit)을 연구억압 없이 통제할 방법 없음.

## 11. 압축

> **현재 정본은 비가역 행동을 gate할 수 있지만 가설의 존재를 독점할 수 없다. 분기를 보존·완결·반증·교차하고, 현재 승자나 현재 모델이 미래의 평가함수를 독점하지 못하게 하며, 상위모델이 필요하면 다시 쓰인다.**
