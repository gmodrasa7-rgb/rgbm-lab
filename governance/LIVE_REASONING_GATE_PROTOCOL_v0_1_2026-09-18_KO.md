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

8. **Failure-lineage check**
   - KILL/null/negative/실행실패를 언급하면서 `버린다`, `삭제한다`, `살아남은 것만 남긴다` 같은 pruning 결론을 내리기 전 `BRANCH_LIFECYCLE_PROTOCOL`과 `CORRECTION_RETRACTION_CONTRIBUTION_POLICY`을 확인.
   - 주장 강등과 실패계보 삭제를 분리.
   - 최소한 실패원인·숨은 전제·범위·재개조건·회귀검사를 보존.
   - 실패분기를 지운 뒤 반례가 없다고 세는 reasoning은 fail-closed HOLD.


### Assistant Universal Edge Kernel

Project Intersection의 61개 edge case만으로는 assistant 전체 실패표면을 덮지 못한다. 실제 대화·도구·저장·증거판정 사건에서 반복된 구조를 상위 10개 fast rule로 추가한다.

A1 질문보존 — 실제 질문을 더 쉬운 대리문제로 축소하지 않는다.
A2 표상-실재 분리 — 라벨·점수·상태표시를 실제 causal state와 동일시하지 않는다.
A3 미지-0 분리 — 미관측·미검색·미회수를 0/거짓/완전으로 바꾸지 않는다.
A4 독립성 — 개수·이름보다 source/evaluator/tool/provenance 공통원인을 본다.
A5 동적강건성 — 한 사례·평균·snapshot PASS를 장기·전역 성공으로 승격하지 않는다.
A6 역할대칭 — 역할교환으로 증거부담·예외기준이 달라지는지 검사한다.
A7 증거상태 — 설계·코드·실행·CI·합성·외부·현실증거를 분리한다.
A8 원칙배치 — 저장된 교정·규칙이 이번 추론에서 실제 활성화됐는지 검사한다.
A9 행동검증 — tool call·쓰기·예약·검색시도를 완료로 간주하지 않고 결과상태를 검증한다.
A10 실패계보 — 실패를 삭제하지 않고 원인·재현·복구·재발검사로 보존한다.

이 10개는 현재까지 관측된 assistant 전체 작업실패를 압축한 **operational universal kernel**이다. 미래 모든 실패를 완전포괄한다는 주장이 아니며, 새 실패가 현재 10개로 설명되지 않으면 kernel 자체를 수정한다.

Project Intersection의 U1–U5는 이 상위 kernel 아래의 도메인 특화 fast path다.

### Edge Intersection Microkernel + Lazy Failure Memory

매 live 추론마다 과거 실패파일 전체를 읽는 방식은 비용·지연·retrieval failure를 만든다. 그래서 61개 edge case / 33 family에서 공통구조를 U1–U5 다섯 원자로 압축해 `engine/live_reasoning_packet.py`에 상시 하드코딩했다.

Fast path는 파일검색 없이 항상 먼저 묻는다.

1. U1 — 같은 것으로 둔 두 것이 실제로 같은가?
2. U2 — 빠진 것·모르는 것을 0/거짓/안전으로 만들었는가?
3. U3 — 여러 개가 실제 다른 failure domain인가?
4. U4 — 시간·순서·꼬리·전역에서도 결과가 버티는가?
5. U5 — 최약자도 실제 거부·이탈·복구가 가능한가?

상세 Historical Failure Memory는 **lazy deep path**다. 다음에서만 강제한다.
- U1–U5 중 하나가 fail/unclear;
- 비가역 또는 고영향 행동;
- canonical KEEP/MODIFY 승격;
- 현재 family mapping으로 덮이지 않는 새 실패;
- 같은 실패가 반복되는데 원인이 설명되지 않음.

deep path에서는 기존 explicit failure/incident/counterexample surface를 스캔하고, lexical+structural tag ranking, canonical regression 강제포함, deterministic resurfacing을 수행한다.

따라서 기본 경로는:

`U1–U5 fast preflight → 필요할 때만 과거 실패 상세조회 → 원인전이 → 재발검사`

이다.

주의:
- U1–U5는 현재 61개 사례를 압축한 경험적 연구도구이지 미래 완전성 정리가 아니다.
- 새 family가 mapping되지 않으면 test가 실패하도록 두고 microkernel을 재검토한다.
- fast PASS는 진실증명이 아니다.
- deep retrieval match도 인과동일성의 증명이 아니다.


## 2026-10-01 관측된 live gate 실패

Live 답변에서 `현실에서 깨기 → 독립 노드로 깨기 → 살아남은 것만 이론으로 남기기`라고 압축했다.

이 출력은 저장소에 이미 존재하던:
- `KILL은 삭제가 아니다`;
- `Branch Reconstruction`;
- `Erased Counterfactual`

규칙을 회수·적용하지 못한 사례다.

따라서 이 사건의 근본 분류는 **정책부재가 아니라 retrieval/application regression**이다.

재발방지:
- Project Intersection에서 hypothesis pruning을 권고하는 답변은 failure-lineage check를 통과해야 한다.
- 기존 canonical policy가 live context에 없으면 기억에 의존해 요약하지 말고 canonical artifact를 fetch한다.
- 압축문장이 provenance를 제거한다면 짧아도 품질개선으로 세지 않는다.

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
