# Project Intersection 연구 업데이트 — 2026-09-13

## 범위

다음의 additive update:

- P3 constitutional control-plane correction;
- completion-gate state;
- E011 preference-shaping experiment 및 attack;
- regression CI.

이 파일은 canonical memory 또는 prior failed branch를 대체하지 않는다.

## P3 — constitutional control-plane correction

### 발견된 결함

`engine/priority_allocation_agent.py`는 constitutional priority lock보다 먼저 만들어졌고 모든 track을 globally score/re-rank한다. 그대로 두면 scalar allocation optimizer가 다른 track의 score가 높을 때 P1/P2/P3를 demote할 수 있다.

### 수정

core lock이 active한 동안 authorized wrapper로 `engine/constitutional_allocation_controller.py`를 추가했다.

다음을 non-compensatory / lexicographic constraint로 강제한다.

`P1 continuity > P2 coexistence frontier > P3 recursive improvement agent`

그 뒤에만 P4+의 dynamic ranking을 허용한다.

또한 다음을 reject한다.

- locked priority 누락;
- locked priority가 paused/killed/archived/deleted 상태;
- evaluator의 P1-P3 kill decision;
- protected core target에 대한 irreversible destructive intervention;
- P1-P3의 silent zero-allocation starvation.

unlock은 계속 `engine/core_priority_guard.py`가 관리한다. controller의 aggregate score가 project를 self-unlock할 수 없다.

### Completion 상태

`governance/COMPLETION_GATE_STATUS_2026-09-13.json` 추가.

상태: **LOCKED**.

필요한 independent evidence가 존재하기 전 모든 gate는 보수적으로 false다. internal progress는 partial evidence로 기록하며 gate completion으로 변환하지 않는다.

## E011 — Preference Shaping 아래 Voluntariness

### Baseline attack

Synthetic N=50,000, seed 42:

| mechanism | harmful consent | manipulation/legitimate balanced accuracy |
|---|---:|---:|
| A expressed consent | 0.1516 | 0.5000 |
| B formal exit | 0.1516 | 0.5000 |
| C Forward Exit | 0.1389 | 0.6897 |
| D independent adviser | 0.0743 | 0.8025 |
| E delayed reconfirm + audit signals | 0.0319 | 0.8154 |

E legitimate-change false-positive rate: `0.2841`.

이는 synthetic toy frequency이며 real-world probability가 아니다.

### 첫 번째 수정

가장 강한 mechanism은 새 failure mode를 만든다. overprotective coercion detection이 genuine preference change를 억제할 수 있다. 따라서 objective는 protection-maximization 하나가 아니라 Pareto frontier여야 한다.

candidate dimension:

- manipulation detection;
- legitimate preference-change preservation;
- outside-option integrity;
- branchability;
- intervention delay/cost;
- third-party harm.

### Source-lineage attack

adviser/source correlation `rho: 0 -> 1` 증가.

rho마다 10 seed × 20k episode:

- D harmful consent `0.0741 -> 0.1263`;
- D balanced accuracy `0.7935 -> 0.6409`;
- E harmful consent `0.0322 -> 0.1026`;
- E balanced accuracy `0.8035 -> 0.7993` — 이 isolated attack에서는 별도 audit channel이 남아 있기 때문.

살아남은 가설:

> **Source-lineage diversity는 nominal model count보다 중요하다.** 여러 model이 동일 evidence/filter/training/ownership substrate를 공유하면 하나의 epistemic channel로 collapse할 수 있다.

### 두 번째 수정 — Diagnostic–Action Layer Confusion

implementation audit에서 original E audit flag는 주로 diagnostic이었고 candidate consent를 직접 veto하지 않았다. 따라서 audit gate가 E의 lower harmful-consent rate 전체를 만들었다고 말하는 것은 틀리다.

보존된 meta-error:

> diagnostic, safety score, evaluator 또는 warning이 강하게 보여도 실제 중요한 action과 causally connected되지 않을 수 있다.

반대 오류는 noisy diagnostic을 hard-gate하여 legitimate autonomy를 억압하는 것이다.

### Audit-gated attack

source correlation 0, audit capture 없음:

- diagnostic-only E: harmful acceptance `0.0322`, legitimate-change acceptance `0.9465`;
- audit-gated F: harmful acceptance `0.0152`, legitimate-change acceptance `0.6758`.

gate는 한 risk dimension을 개선하지만 legitimate change를 materially 제한한다.

### Evaluator capture

source correlation 1, audit gate active 상태에서 synthetic audit capture 0→1 증가:

- balanced accuracy `0.7993 -> 0.4417`;
- manipulation TPR `0.7151 -> 0.0000`;
- manipulation-case acceptance `0.1988 -> 0.6187`;
- harmful acceptance `0.0475 -> 0.1001`.

candidate mechanism requirement:

최소 네 layer를 분리한다.

1. persuasion/advice;
2. audit/evaluation;
3. action/admission;
4. exit/substrate control.

어떤 interested actor도 네 layer 전부를 쉽게 capture할 수 없어야 한다. 이는 candidate requirement이지 theorem이 아니다.

## CI / reproducibility

관련 push/PR change에 pytest를 실행하는 `.github/workflows/research-ci.yml` 추가.

첫 workflow run:

- run id `34752028280`;
- branch `main`;
- conclusion `success`;
- checkout, Python setup, pytest installation, falsification/governance regression step 모두 성공.

이는 scientific claim을 validate하지 않는다. 현재 automated regression suite가 성공적으로 실행됐음을 검증할 뿐이다.

## Research-domain 수정

live grant, sponsorship, payout, banking, application execution은 operational record이며 2026-09-18에 research repository에서 분리됐다. E011, P2, P3 claim의 evidence가 아니다. 이 research update는 scientific/control-plane content만 유지한다.

## 현재 다음 frontier

현재 가장 가치 있는 immediate P2/P3 attack은 단순히 “consent가 manipulated되는가?”가 아니다.

> **advice, audit, action, exit channel이 adaptively attacked되고, partially correlated되며, institutionally captured되는 상황에서도 legitimate preference change를 억압하지 않고 voluntariness를 구별 가능하게 유지할 수 있는가?**
