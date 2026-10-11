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

## 현재 검증 상태

이 README는 **TEXT_REVIEWED** 설명 문서다.
runtime code의 현재 실제 실행 성공 여부는 이 문서만으로 주장하지 않는다.

Promotion:
- 실제 외부 실행 로그가 있으면 `EXECUTED_EXTERNAL`
- 별도 독립 환경/노드가 같은 contract를 재현하면 `REPRODUCED_INDEPENDENTLY`

로 별도 증거를 남긴다.


## 무료 로컬 에이전트 실행 경로 (2026-10-11, 검증 전)

Ollama의 로컬 HTTP API를 사용하여 기존 generator/critic/judge, deterministic gate, 이벤트/결과 로그를 재활용한다. 추가 Python 라이브러리나 유료 API 키를 요구하지 않는다.

Windows에서 [Ollama](https://ollama.com/download/windows)를 설치한 뒤, 로컬 저장소 루트에서:

```powershell
ollama pull qwen3:8b
python tools/run_intersection.py "모름의 역설의 가장 강한 반례를 검토하라" --local-model qwen3:8b --cycles 2
```

- 한 모델의 세 역할은 서로 독립된 평가자가 **아니다**. 로컬 모드 judge 출력을 강제로 HOLD로 제한한다.
- 외부 주소 호출은 제한하고, loopback Ollama(`127.0.0.1:11434`)만 허용한다.
- 1~5회 자기비판을 선택할 수 있으며, 각 회차 결과와 로그 경로를 출력한다.
- 기존 외부 `--generator/--critic/--judge` 실행 경로는 유지한다.
- 자동 웹 수집·임의 프로그램 실행·정본 변경·모델 가중치 학습·항시 백그라운드 실행 기능은 추가되지 않았다.
- 테스트가 있더라도 실제 사용자 PC에서의 모델 호출, 독립 평가 및 cold-start 복원 성공 여부는 별도 관측 대상으로 남는다.
- 현재 이 기능은 브랜치가 main에 합쳐지기 전까지 **비정본 구현 후보**다. 기존 checkpoint/registry 권한을 대체하지 않는다.
