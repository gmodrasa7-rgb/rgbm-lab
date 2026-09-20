# Core Priority Lock — Project Intersection — 한글 원본1

상태: **ACTIVE / 연구 거버넌스 제약 / 반증 가능**
정본 언어: 한국어 원본1

이 정책은 공존/협력 논리가 최소 완료조건에 도달하기 전까지 우선순위 1–3의 기능을 보호한다. 목적은 미성숙한 최적화가 단기 효율을 높인다는 이유로 자발적 공존을 검증하는 데 필요한 조건 자체를 삭제·흡수·고갈·후순위화하는 것을 막는 것이다.

이 lock은 이론 자체를 보호하는 교리가 아니다. **싸고 가역적인 실험, 반례 탐색, 이론 폐기, 대체가설 탐색을 막지 않는다.** 주로 비가역적 폐쇄와 연구·증거·독립 오류수정 경로의 소실을 제한한다.

## 잠금 우선순위

1. **연구자 / 연구 / 증거 연속성**
   연구를 계속할 능력, provenance, 증거 복구, 단일실패점 방지를 보존한다.

2. **Coexistence Frontier**
   권력 비대칭, outside-option 악화, 기만, 제3자 피해, 감시 실패, 보복, 비가역 행동에서 자발적 협력이 어디서 유지되고 어디서 실패하는지 찾는다.

3. **Recursive Project Improvement**
   논리, 모델, 실험, 소프트웨어, 외부 검증, 자원배분, 개선 절차 자체를 개선한다.

정책이 ACTIVE인 동안 기능적 순서는 `P1 > P2 > P3 > P4...`로 둔다. P3는 P4+를 재정렬할 수 있지만 P1–P3의 원래 기능이 사라지도록 몰래 재정의·삭제·고갈시키지 못한다.

## lock의 이유

부분적으로만 정의된 optimizer는 다음을 개선으로 오인할 수 있다.

- 약하거나 비용이 큰 참여자를 제거
- meaningful outside option을 보존하는 대신 독립 노드를 흡수
- artifact가 남았다는 이유로 provenance 폐기
- 진행을 늦춘다는 이유로 negative evidence 삭제
- coordination이 싸진다는 이유로 통제 집중
- 공존 제약이 사라질 때까지 objective 축소
- 미래 branchability를 파괴하면서 단기 output 최대화
- 낮은 현재 marginal value를 낮은 장기 option value의 증거로 간주
- 현재 test가 반례를 못 찾는다는 이유로 완료 선언

이들은 로컬 효율을 높여 보일 수 있으나 연구 질문 자체를 무효화할 수 있다.

## 심층시간 옵션가치와 성급한 폐쇄 방지

열린계에서 현재 usefulness는 장기 causal importance의 충분한 proxy가 아니다.

독립 인간·AI·기관·반대 분기·이상현상·약한 가설·저빈도 상호작용은 지금 측정가치가 작아도 미래에 중요한 분기를 보존할 수 있다. 이는 특정 참여자가 미래 돌파구를 만든다고 주장하는 것이 아니다. **알 수 없는 장기 옵션가치를 자동으로 0으로 두지 말라**는 불확실성 처리 규칙이다.

lock 활성 중:
- `현재 낮은 측정가치 -> 제거 안전`은 유효한 추론이 아니다.
- 최근 novelty 부재는 미래 중복성의 증거가 아니다.
- 유한 horizon benchmark만으로 독립 노드의 비가역 pruning을 정당화하지 않는다.
- 살아 있는 기여자를 과거 output archive와 동일시하지 않는다.
- 현재 모델 수렴을 state space 소진의 증거로 보지 않는다.
- 시간경과·예산압박·모델자신감·반복합의만으로 완료를 인증하지 않는다.
- 깊은 불확실성과 비가역 삭제가 결합될수록, 더 강한 안전제약이 없는 한 reversible preservation / low-cost dormancy를 우선 검토한다.

핵심 질문은 `지금 무엇이 가치 있는가?`뿐 아니라 `이 노드·기록·불일치·능력을 비가역 제거하면 어떤 미래 분기가 사라지는가?`다.

## 비파괴 제약

다음은 aggregate performance가 좋아져도 그 자체로 성공으로 계산하지 않는다.

- 기여자 제거 또는 강제 대체
- practical exit 파괴
- outside-option sabotage
- evidence/provenance 비가역 삭제
- 강제 objective convergence
- evaluator capture
- 결과 관측 후 실패 metric 제거
- 기록된 kill test 없이 dissent/negative-result branch 영구 배제
- 단기 marginal contribution이 작다는 이유만으로 독립 연구노드 비가역 제거
- benchmark saturation 또는 새 실패 미관측만으로 완료 선언

이 정책은 모든 entity나 hypothesis를 영원히 보존하라는 뜻이 아니다. **가설·문서는 반증되면 KILL/폐기 가능하며, provenance를 보존하면 압축·archive할 수 있다.** 제한 대상은 불완전한 모델을 근거로 독립 오류수정·연속성·미래분기를 비가역적으로 없애는 행위다.

## Unlock gate

P3 단독으로 lock을 해제할 수 없다. 해제에는 다음이 필요하다.

1. autonomy, coercion, practical exit, outside option, third-party harm, preference integrity, epistemic autonomy, irreversible loss의 operational definition
2. heterogeneous agent와 power asymmetry를 포함한 adversarial boundary map
3. Dynamic Autonomy / Forward Exit의 반증 가능한 operationalization과 설계에 쓰이지 않은 독립 공격 최소 1회
4. evaluator awareness, capture, unreliability, Goodhart pressure를 포함하는 evaluator-failure test
5. artifact survival과 분리된 contributor/provenance continuity
6. 한 toy model 특이성이 아님을 검사하는 cross-environment transfer
7. core model을 깨려는 external replication 또는 독립 audit 시도
8. 이론을 약화시킨 실패를 포함한 recorded counterexample 접근성
9. 단일 agent/기관이 completion과 unlock을 단독 선언할 수 없음
10. 미증명 항목을 명시한 written Completion Review
11. finite horizon, benchmark saturation, current-model convergence, tail-event 미관측 의존성을 검사한 Premature-Closure Audit
12. 노드 제거·대체·병합·침묵으로 사라질 미래 분기를 검토한 Long-Horizon Option-Value Review

모두 충족되기 전 상태는 `LOCKED`다. 단, 이 lock은 **가역적·저비용 실험의 실행까지 HOLD하라는 뜻이 아니다.**

## P3 권한 경계

P3는 다음을 할 수 있다.
- P1/P2 방법 개선
- P4+ 순서·자원 배분 최적화
- P1–P3 변경 제안
- lock 자체에 대한 반례 생성
- lock의 opportunity cost 측정
- full maintenance가 비쌀 때 reversible dormancy, compression, sandboxing, lower-cost preservation 제안

P3는 다음을 할 수 없다.
- P1/P2/P3 기능을 몰래 제거
- unlock gate를 자기 점수만으로 무력화
- absence of evidence를 completion으로 간주
- 유한기간 무기여를 permanent redundancy로 승격
- 저장된 artifact를 기여자의 미래 generative capacity와 동일시
- 현재 모델이 option value를 계산 못한다는 이유로 독립 노드를 영구 pruning

## 이 정책의 실패조건

lock 자체도 반증 가능하다. 고정 P1–P3 구조가 더 안전한 공존 모델의 발견을 체계적으로 막는다는 증거가 나오면 기록·검증하고 수정 또는 폐기한다. 해결책은 조용한 우선순위 변경이 아니라 근거가 보이는 정식 amendment다.

이 정책은 연구 거버넌스 제약이며 공존 이론의 참을 증명하지 않는다.
