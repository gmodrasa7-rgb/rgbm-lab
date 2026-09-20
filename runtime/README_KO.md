# Intersection Reasoning Runtime v0.2

날짜: 2026-09-18  
상태: **minimal executable orchestrator / provider-neutral / model credential 미포함**

## 목표

Project Intersection의 research state, invariant, provenance, promotion logic을 어떤 단일 AI model 밖으로 이동한다.

model은 replaceable reasoning node가 된다.

runtime이 다음 sequence를 소유한다.

`natural-language query
 -> Live Reasoning Packet
 -> canonical retrieval
 -> generator
 -> independent critics
 -> judge proposal
 -> deterministic hard gate
 -> logged result`

judge는 **final authority가 아니다**.
deterministic hard gate는 proposed KEEP/MODIFY decision을 HOLD로 demote할 수 있다.

## Provider-neutral인 이유

runtime에는 OpenAI-, Anthropic-, Google-specific SDK가 없다.

각 external node는 단순히:
1. stdin에서 JSON request 하나를 받고;
2. stdout으로 JSON response 하나를 반환하는 command다.

따라서 core orchestration logic을 바꾸지 않고 OpenAI, Claude, Gemini, local model, future model을 연결할 수 있다.

## Node role

- **Generator** — strongest bounded claim을 구성하고 strongest contradiction을 반드시 명시.
- **Critic(s)** — generator를 독립 공격. critic은 generator는 보지만 서로를 보지 않음.
- **Judge** — disagreement를 synthesize하고 KEEP/MODIFY/HOLD/KILL 제안.
- **Hard Gate** — deterministic code; 12 invariant와 canonical hard blocker 전부 검사.

최소 하나의 critic이 필수다.
모든 node ID는 서로 달라야 한다.

## Fail-closed property

다음이면 runtime이 promotion을 HOLD로 demote한다.
- judge가 12 canonical invariant 전부를 검사하지 않음;
- judge가 canonical blocker field를 누락;
- canonical hard blocker 중 하나라도 active;
- strongest contradiction이 비어 있음.

이것이 resulting claim의 truth를 증명하지 않는다.
알려진 silent regression 경로 여러 개를 제거한다.

## Natural-language entrypoint

model-node command가 연결되면:

```bash
python tools/run_intersection.py "지능체 주권과 모름의 역설을 반증해봐" \
  --generator "YOUR_GENERATOR_COMMAND" \
  --critic "YOUR_CRITIC_A_COMMAND" \
  --critic "YOUR_CRITIC_B_COMMAND" \
  --judge "YOUR_JUDGE_COMMAND"
```

user-facing goal은 결국 이러한 command detail도 simple front end 뒤로 숨기는 것이다. v0.1은 먼저 runtime contract를 확립한다.

## 현재 limitation

이 repository에는 external model credential이 저장되어 있지 않다.

따라서 v0.1은:
- canonical context를 deterministically build;
- connected command node를 orchestrate;
- hard gate enforce;
- run log;
- fake independent node를 사용한 full CI test 수행;

할 수 있지만 provider adapter와 authorized credential이 연결되기 전에는 paid external model을 호출할 수 없다.

이 separation은 의도적이다. research authority는 어느 한 provider에 의존하지 않는다.

## Open-recursive bootstrap — v0.2

모든 run은 이제 자동으로 다음을 load한다.
- `runtime/OPEN_RECURSIVE_KERNEL_v0_2.json`
- `runtime/SESSION_BOOTSTRAP_v0_1.md`
- `state/BRANCH_RESERVOIR_v0_1.json`

runtime은 두 channel을 구분해 보존한다.

`Discovery`
- current canon은 반박될 수 있음;
- raw idea는 formalization 전에 보존;
- 최소 하나의 noncanonical branch가 살아남을 수 있음;
- 하나의 older minority/HOLD/meta-challenge branch를 deterministically resurface.

`Canonical Action`
- current safeguard가 promotion 및 irreversible action을 계속 gate;
- unresolved blocker는 promotion을 HOLD로 demote.

의도한 reasoning cycle:

`PRESERVE_RAW -> DIVERGE -> COMPLETE -> FALSIFY -> CROSS_COMPARE -> PRODUCTIVE_TENSION/SYNTHESIS -> MODEL_REWRITE -> RESURFACE -> REPEAT`.

이는 의도적으로 "branch 최소화" 시스템이 아니다. target은 더 높은 integration yield와 더 나은 out-of-model correction이다.

### Mutual-gain audit

open-recursive kernel은 각 major proposal에서 묻는다.
- 누가 benefit을 얻는가;
- 누가 cost를 부담하는가;
- burdened party 중 standing, ICM, exit, future option space를 잃는 자가 있는가;
- surplus가 하나의 controller에 capture되는가;
- change가 productive capacity와 later-entry opportunity를 확장하는가.

aggregate benefit은 protected individual floor의 파괴를 보상할 수 없다.

### Durability boundary

이 runtime은 kernel이 어느 한 model 밖에 존재하고 매번 reload되므로 method를 **Project Intersection run 내부에서** persistent하게 만들 수 있다.

provider의 base weight를 변경하지 않으며, 이 runtime 밖의 unrelated chat이 kernel을 자동 load한다고 보장할 수도 없다. durable solution은 repository + runtime auto-load + regression corpus + branch reservoir + account/session bootstrap의 redundant externalization이다.

## Capability–Openness 검사

v0.2는 모든 major run에 다음도 검사하도록 요구한다.
- global implication depth;
- paraphrase count가 아닌 effective hypothesis branching;
- predictive horizon 및 delayed externality;
- explicit UNRESOLVED / OUTSIDE_MODEL state;
- 누구의 objective/proxy가 optimize되는가;
- owner/operator/evaluator conflict 및 unintentional capture;
- general capability가 openness/correction competence보다 빠르게 증가하는가.

stronger model이 frontier task에서 더 잘 수행한다는 이유만으로 더 safe하거나 open하다고 가정하지 않는다.
