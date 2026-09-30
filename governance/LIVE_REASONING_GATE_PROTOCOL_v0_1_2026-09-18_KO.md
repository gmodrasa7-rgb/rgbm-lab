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


### Historical Failure Memory Compiler

`engine/live_reasoning_packet.py`는 이제 과거 실패를 기억에 맡기지 않는다.

하드코딩된 동작:
1. explicit failure/incident/counterexample surface를 스캔한다.
2. failure id / source / status / 구조태그 / 검색본문으로 정규화한다.
3. 현재 질의와 lexical + structural tag overlap으로 유사실패를 랭킹한다.
4. matched reasoning family가 지정한 canonical regression case는 언어차이 때문에 랭킹에서 밀려도 강제포함한다.
5. 직접 매칭이 없어도 과거 실패 하나를 질의 hash로 결정론적으로 재표면화한다.
6. 새 정본 승격은 과거 실패조회 여부와 transfer note가 없으면 RRG에서 차단한다.

이 계층의 목적은 `기억이 나면 참고`를 없애는 것이다.

`실패기록 존재 → 자동 추출 → 현재 문제와 구조비교 → 원인전이 → 재발검사`

를 기본 경로로 만든다.

주의:
- tag/lexical match는 의미동일성의 증명이 아니다.
- resurfaced failure는 반례후보이지 현재 문제의 답이 아니다.
- 잘못된 transfer도 기록·공격해야 한다.
- 새로운 실패가 기존 taxonomy에 안 잡히면 taxonomy 자체를 수정대상으로 둔다.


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
