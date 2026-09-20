# Live Reasoning Gate Protocol v0.1 — 2026-09-18 — 한글 원본1

상태: **operational workflow / inference-time compensation layer**

## 문제

Repository CI는 나쁜 연구 claim이 canonical이 되는 것을 막을 수 있지만, live conversational answer가 먼저 reasoning regression을 생성하는 것은 막지 못한다.

이 protocol은 model weight를 수정한다고 가장하지 않으면서 그 간극을 줄인다.

## 주요 Project Intersection 추론의 필수 경로

다음 중 하나에 해당하는 답변은 conclusion을 settled로 취급하기 전에 아래 절차를 적용한다.
- core theory를 제안하거나 수정
- sovereignty rule을 약화하거나 예외 생성
- irreversible closure, deletion, shutdown, merger, exclusion을 권고
- dominant/weakest node, self-preservation, centralization, unknown, deep-time value, independent agent, evaluator authority를 추론
- synthetic result를 broader conclusion으로 승격

1. **Live Reasoning Packet 생성**
   - 사용자의 core query로 `engine/live_reasoning_packet.py` 실행
   - 12개 canonical invariant 전부 로드
   - 선택된 canonical file과 historical regression case retrieve

2. **승격 전 내부적으로 strongest contradiction 제시**
   - support만 검색하지 않음
   - new claim이 kernel을 위반할 수 있는 가장 강한 경로를 식별

3. **Self-exception test 실행**
   - weakest-node / power reversal
   - evaluator-benefits-from-exception
   - self-preservation privilege
   - oracle/deployable separation

4. **Irreversibility test 실행**
   - causal branch가 영구 폐쇄되는지 식별
   - materially safer하고 feasible하면 reversible/dormant/contained option 우선

5. **Claim 분류**
   - normative candidate
   - mechanism hypothesis
   - synthetic result
   - empirical claim
   - logical limit

6. **기억에 의존하기 전에 retrieve**
   - live context에 없는 project-specific fact가 필요하면 memory에서 재구성하지 말고 canonical GitHub artifact fetch

7. **직접 canonicalize 금지**
   - theory/CLAIMS/constitution 승격은 branch → blob-bound RRG review → PR → successful CI → merge 경로

## Fail-closed behavior

관련 canonical artifact를 회수할 수 없거나 hard blocker를 해결하지 못하면 올바른 상태는 confident exception이 아니라 **HOLD**다.

HOLD는 hypothesis가 false라는 뜻이 아니다.
현재 evidence가 promotion에 충분하지 않다는 뜻이다.

## Anti-dogma condition

Live Gate는 기존 theory에 동의하도록 강제해서는 안 된다.

새 evidence나 valid counterexample이 invariant를 깨면:
- 깨지는 invariant를 명시
- old state/provenance 보존
- smallest revision 제안
- revision이 만드는 새 exploit 테스트
- 동일한 RRG promotion path 사용

목표는 falsification이 아니라 **regression**을 막는 것이다.

## 현재 product limitation

이 workflow는 ChatGPT hidden token-generation loop 내부에 code를 삽입하거나 model weight를 영구 수정할 수 없다.

따라서 compensation layer다.
- canonical state 외부화
- deterministic retrieval
- explicit pre-answer check
- fail-closed repository promotion

남은 empirical question은 이것이 live RegressionRate와 UserRescueRate를 얼마나 줄이는가이다. E035가 이를 측정한다.
