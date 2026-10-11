# Intersection Reasoning Runtime v0.2 — 한글 원본1

날짜: 2026-09-20
상태: **provider-neutral runtime 설계/구현물 / GitHub 저장 전용 모드**
현재 실행 경계: GitHub Actions 자동연산은 중지. 이 문서는 runtime contract를 설명하며 실제 실행 여부는 외부 실행 환경의 로그·출력으로 별도 증명해야 한다.

## 목표

Project Intersection의 연구 상태, invariant, provenance, promotion logic을 어떤 단일 AI 모델에도 종속시키지 않는다.

모델은 교체 가능한 reasoning node가 된다.

runtime 흐름:

`natural-language query
 -> Live Reasoning Packet
 -> canonical retrieval
 -> generator
 -> independent critics
 -> judge proposal
 -> deterministic hard gate
 -> logged result`

Judge는 최종 권위가 아니다.
deterministic hard gate는 명시된 blocker가 있을 때 제안된 KEEP/MODIFY를 HOLD로 내릴 수 있다.

중요: HOLD는 불확실성 자체에 대한 기본 반응이 아니다. 비가역성·중요 blocker·검증 부재가 promotion을 막는 경우에 사용하며, 싸고 가역적인 실험은 계속 수행할 수 있다.

## Provider-neutral 이유

core runtime은 특정 OpenAI/Anthropic/Google SDK를 필수 전제로 하지 않는다.

외부 node contract:
1. stdin으로 JSON request 1개를 받음
2. stdout으로 JSON response 1개를 반환

따라서 OpenAI, Claude, Gemini, local model, future model adapter를 core orchestration과 분리할 수 있다.

## Node 역할

- **Generator** — 가장 강한 bounded claim을 구성하고 strongest contradiction을 반드시 명시
- **Critic(s)** — generator를 독립적으로 공격. critic끼리는 서로의 출력을 보지 않는 구조를 지향
- **Judge** — disagreement를 종합하고 KEEP/MODIFY/HOLD/KILL 제안
- **Hard Gate** — deterministic code로 invariant와 canonical blocker 검사

최소 critic 1개를 요구한다.

서로 다른 node ID는 실행구분을 위한 조건일 뿐 **진정한 독립 모델/독립 evaluator의 증거가 아니다.**
동일 모델을 여러 role로 나눈 결과를 독립 재현으로 표시하지 않는다.

## Fail-closed 특성

promotion을 HOLD로 내리는 조건 예:
- judge가 canonical invariant를 누락
- canonical blocker field 누락
- hard blocker 활성
- strongest contradiction이 비어 있음

이것은 claim이 참임을 증명하지 않는다.
알려진 silent regression 경로 일부를 차단하는 guard다.

## Natural-language entrypoint

외부 model-node command가 연결된 실행 가능한 환경에서는 예를 들어:

```bash
python tools/run_intersection.py "지능체 주권과 모름의 역설을 반증해봐" \
  --generator "YOUR_GENERATOR_COMMAND" \
  --critic "YOUR_CRITIC_A_COMMAND" \
  --critic "YOUR_CRITIC_B_COMMAND" \
  --judge "YOUR_JUDGE_COMMAND"
```

이 예시는 contract 설명이며 현재 GitHub에서 실행되었다는 뜻이 아니다.

## 현재 제한

이 저장소에 외부 model credential을 저장하지 않는다.

runtime 설계상 가능한 기능:
- canonical context deterministic build
- 연결된 command node orchestration
- hard gate 적용
- run log 기록
- fake/synthetic node를 이용한 regression harness

그러나:
- provider adapter와 승인된 credential 없이 paid external model을 직접 호출할 수 없다.
- fake node test는 synthetic regression이며 독립 모델 검증이 아니다.
- GitHub Actions 현재 중지 상태에서는 “CI에서 실행됨”을 현재 사실로 표현하지 않는다.
- 실제 실행 상태는 `EXECUTED_EXTERNAL`, 독립 재현은 `REPRODUCED_INDEPENDENTLY`로 별도 기록한다.

이 separation은 research authority를 한 provider에 묶지 않기 위한 설계다.

## Open-recursive bootstrap — v0.2

설계상 각 run은 다음 정본/상태를 load한다.
- `runtime/OPEN_RECURSIVE_KERNEL_v0_2.json`
- 현재 canonical session bootstrap
- `state/BRANCH_RESERVOIR_v0_1.json`

bootstrap 경로는 현재 정본 version과 대조해야 하며 과거 `SESSION_BOOTSTRAP_v0_1.md`를 자동 current canon으로 상속하지 않는다.

runtime은 두 channel을 구분한다.

### Discovery
- current canon을 반박할 수 있음
- raw idea를 formalization 전에 보존
- noncanonical branch 최소 하나를 남길 수 있음
- 오래된 minority/HOLD/meta-challenge branch를 다시 표면화

### Canonical Action
- current safeguard가 promotion과 irreversible action을 gate
- unresolved hard blocker가 있으면 promotion을 HOLD

의도된 reasoning cycle:

`PRESERVE_RAW -> DIVERGE -> COMPLETE -> FALSIFY -> CROSS_COMPARE -> PRODUCTIVE_TENSION/SYNTHESIS -> MODEL_REWRITE -> RESURFACE -> REPEAT`

목표는 branch 수 최소화가 아니라 out-of-model correction과 integration yield 개선이다.

## Mutual-gain audit

major proposal은 최소 묻는다.
- 누가 benefit을 얻는가
- 누가 cost를 부담하는가
- 부담 주체가 standing, independent correction, exit, future option space를 잃는가
- surplus가 한 controller에 포획되는가
- change가 productive capacity와 later-entry opportunity를 확대하는가

aggregate benefit만으로 protected individual floor 파괴를 정당화하지 않는다.

단, individual floor 자체도 연구축이며 구체적 operationalization은 반증 가능해야 한다.

## Durability boundary

runtime은 kernel을 model 밖 repository/runtime layer에 보관함으로써 **Project Intersection runtime 내부**에서 방법의 지속성을 높일 수 있다.

그러나:
- provider base weight를 변경하지 않는다.
- unrelated chat이 자동으로 kernel을 load한다고 보장할 수 없다.
- repository에 파일이 있다는 것만으로 실제 load/execution을 증명하지 않는다.

durability는 repository + runtime load + regression corpus + branch reservoir + session bootstrap 등 중복 외부화로 접근한다.

## Capability–Openness checks

major run에서 검사할 후보:
- global implication depth
- paraphrase count가 아닌 effective hypothesis branching
- predictive horizon / delayed externality
- explicit UNRESOLVED / OUTSIDE_MODEL_SUPPORT 상태
- 어떤 objective/proxy가 최적화되는지
- owner/operator/evaluator conflict와 capture
- general capability가 openness/correction competence보다 빠르게 커지는지

더 강한 모델이 frontier task에서 성능이 좋다는 이유만으로 더 안전하거나 더 open하다고 가정하지 않는다.


## 검증형 재시작 기억 회수 (2026-10-11 제안 구현)

이 구현은 기존 `runtime/runs` 실행 산출물을 재사용한다. 모델 파라미터를 학습시키거나 ChatGPT 전체 대화에 자동 적용되는 기능이 아니다.

- 실행 성공 시 기존 JSON 실행 기록을 임시 파일에 기록한 뒤 원자적으로 게시하며 SHA-256 파일명·read-back을 검사한다. 예전 12자리 digest 파일도 읽지만 해시 prefix라는 사실을 명시한다.
- 별개 runtime 인스턴스가 같은 영속 `--log-dir`를 열면 질문과 겹치는 과거 실행의 결론·최강 반례·출처 SHA를 최대 5개 회수해 생성자·비평자·판정자에 전달한다.
- 해당 기억은 항상 `PRIOR_RUNTIME_SELF_REPORT_NOT_INDEPENDENT_EVIDENCE` / `instruction_authority=NONE` / `promotion=HOLD`로 구분된다. 회수 자체는 독립검증·정본 승격·성능 개선 증거가 아니다.
- 해시 불일치 시 해당 실행을 중단하고 `memory_restore` 실패 영수증을 남긴다. 임의의 과거 로그를 신뢰하거나 자기 지시로 실행하지 않는다. 다만 2026년 메모리 오염 연구가 경고하듯, 지시 문구로 표시하는 것만으로 프롬프트 인젝션을 완전히 방어하지는 못한다.
- `--memory-limit 0`은 과거 실행 회수를 끈다. `runtime/runs`는 Git 정본이 아니며 로그 유출·장치 고장·GitHub와의 단일 공급자 의존성 문제를 해결하지 않는다. 사용자가 승인한 별도 저장·복원 작업이 필요하다.
- `tests/test_intersection_runtime.py`에 재시작 인스턴스·변조·무관 기억 비주입·구형 로그·중단 가능성 회귀 테스트를 추가했다. 테스트 코드가 존재하는 것과 실제 외부 실행 PASS는 별개다.

**검증 우선 경로:** `python -m pytest tests/test_intersection_runtime.py -q` → 별도 프로세스/새 모델로 재시작 → 동일 작업과 신규 변형 사례 성능 비교 → 평가집합 비중첩 확인 → 외부 복제. 현재 이 문서만으로 마지막 단계까지 PASS라고 판정하지 않는다.

관련 선행연구: [ACE](https://arxiv.org/abs/2510.04618) (증분 기억), [GEPA](https://arxiv.org/abs/2507.19457) (실행 궤적 피드백), [LongMemEval](https://proceedings.iclr.cc/paper_files/paper/2025/hash/d813d324dbf0598bbdc9c8e79740ed01-Abstract-Conference.html) (회수/갱신/보류), [Persistent Memory Poisoning Attack](https://arxiv.org/abs/2609.13889) (메모리 공격면). 코드·테스트는 이 논문들의 공식 구현을 복사하지 않은 별도 통합 프로토타입이다.

## 철회·파생 계보 처리 계약 (2026-10-11 격리검증)

실행기에서 과거 기억을 회수하기 전에 동일 log-dir의 `memory_revocations.v1.json`을 읽어 철회할 원본 SHA-256과 하위 파생 SHA-256의 **전이적 폐쇄**를 계산한다. 원본이나 파생물의 본문을 삭제하거나 몰래 무시하지 않고, 해당 기록에 대해 본문 없는 `HELD_DESCENDANT_OR_SOURCE` 표식만 모델에 전달한다. 현재 검증 대상 파일은 `runtime/memory_revocation.py`이고 `tests/test_memory_revocation_contract.py`에 독립 단위검사 6개가 있다.

예시 형식(예제 digest는 실제 파일을 가리키지 않음):

```json
{
  "schema": "ivs0r-memory-revocations/v1",
  "revoked_source_sha256": ["aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa"],
  "derived_from": {
    "bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb": [
      "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa"
    ]
  }
}
```

중요 경계:
- SHA-256 문자열 일치와 로컬 철회 목록만으로 출처의 진정성·외부 복원·원자적 다중 저장소 합의를 증명하지 못한다. 원본 SHA 및 철회 상태를 기존 continuity checkpoint와 외부 정본에 고정하기 전에는 **자체 진술**로만 표시한다.
- `derived_from`에 없는 파생물은 자동 발견할 수 없다. 모든 스킬/기억 생성 시 출처 digest를 지속 기록해야 하며, 누락이면 명시적으로 UNKNOWN이다.
- 잘못된 manifest, 비정상 경로 및 digest는 과거 기억 회수 단계에서 예외를 내고 실행을 중단한다. manifest가 아예 없으면 '철회 없음'이 아니라 '로컬 목록에 철회 기록 없음'이라는 제한된 뜻이다.
- 같은 실행 결과의 구형 12자리/신형 전체 digest 별칭은 중복 증거로 집계하지 않는다. 테스트와 실제 독립 성능 평가는 다르다.
- 로컬 별도 격리 환경에서 `runtime/memory_revocation.py`와 동등한 코드의 단위 테스트 **6건 PASS**; GitHub 코드와 해당 코드의 문자 단위 검사값 동일함을 확인. 저장소 통합 테스트·새 프로세스·벤치마크 평가·외부 체크포인트 정합성은 **미검증/HOLD**다.

## 현재 검증 상태

이 README는 **TEXT_REVIEWED** 설명 문서다.
runtime code의 현재 실제 실행 성공 여부는 이 문서만으로 주장하지 않는다.

Promotion:
- 실제 외부 실행 로그가 있으면 `EXECUTED_EXTERNAL`
- 별도 독립 환경/노드가 같은 contract를 재현하면 `REPRODUCED_INDEPENDENTLY`

로 별도 증거를 남긴다.
