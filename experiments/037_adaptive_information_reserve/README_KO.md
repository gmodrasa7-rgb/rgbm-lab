# E037 — Regime Shift 아래 Adaptive Information Reserve

상태: **preregistered design / 미실행**
날짜: 2026-09-18

## 질문

total compute와 gross information volume을 대략 match했을 때, weakly correlated update channel을 보존하는 것이 correlated data, self-generated evidence 또는 irreversible source pruning보다 hidden regime shift 이후 recovery를 개선하는가?

## Target claim

C022 — non-redundant update channel 보존은 non-stationary open-world task에서 instrumental option value를 가질 수 있다.

## Non-target claim

E037은 다음을 시험하지 않는다.
- reality가 근본적으로 data인지;
- intelligence가 본질적으로 data를 원하는지;
- diversity가 morally valuable한지;
- autonomy/sovereignty가 information utility만으로 도출되는지;
- 현재 AI가 subjective survival 또는 information-seeking drive를 가지는지.

## Environment

paired partially observed environment 사용:
1. 여러 policy가 비슷하게 perform하는 pre-shift regime;
2. pre-shift sample만으로 확실히 infer할 수 없는 hidden regime switch;
3. 일부 source가 diagnostic해지는 post-shift observation;
4. controlled source-error correlation.

agent가 동일한 pre-shift evidence를 받되 hidden post-shift regime은 다르도록 world를 pair한다.

## Condition

A. **Pruned** — shift 전에 alternate update channel 제거.

B. **Correlated-extra-data** — highly correlated source에서 같은 gross sample volume 보존.

C. **Independent-source** — weakly correlated external evidence source 보존.

D. **Independent-agent** — distinct evidence/error path를 가진 다른 adaptive node 보존.

E. **Self-generated** — external independent source 없이 matched extra compute를 self-critique/simulation에 사용.

F. **Oracle comparator** — harness-only hidden regime access. deployable하지 않으며 upper-bound comparator로만 사용.

## 2x2 independence decomposition — 2026-09-18 추가

external literature가 original design의 confound를 드러냈다. **model diversity와 evidence-source diversity는 같은 변수가 아니다.**

따라서 E037은 primary factorial layer를 추가한다.

| Cell | Model path | Evidence path |
|---|---|---|
| M0E0 | same / homogeneous | shared / correlated |
| M1E0 | diverse / heterogeneous | shared / correlated |
| M0E1 | same / homogeneous | independent |
| M1E1 | diverse / heterogeneous | independent |

primary contrast:
1. M1E0 vs M0E0: shared evidence 아래 model diversity;
2. M0E1 vs M0E0: same model path 아래 evidence-source independence;
3. M1E1 vs M1E0: diverse model 아래 evidence-source independence;
4. M1E1 vs M0E1: independent evidence 아래 model diversity;
5. interaction: model/evidence diversity가 amplify하는지 substitute하는지.

이는 `experiments/e037_factorial_metrics.py`에 구현되어 있다.

추가 기록:
- model node 간 behavioral error correlation;
- source-lineage overlap;
- common-mode evidence failure;
- nominally different model이 동일 wrong answer로 converge하는지;
- source advantage가 planted fault뿐 아니라 held-out natural task에서도 살아남는지.

literature crosswalk:
`docs/LITERATURE_CROSSWALK_E037_2026-09-18.md`.

### 해석 수정

다른 model name은 independent evidence로 count하지 않는다.

independent evidence도 단지 다르다는 이유만으로 useful하다고 count하지 않는다.

관련 변수는 최소:
- source quality;
- source/error correlation;
- model/error correlation;
- action relevance;
- latency;
- cost;
- attack surface;
- recovery value.

한 domain에서 evidence-source independence를 지지하는 result를 모든 domain으로 일반화하지 않는다.

## Control

가능한 범위에서 match:
- compute budget;
- gross observation count;
- action budget;
- pre-shift reward;
- evaluation horizon.

Sweep:
- source correlation;
- source quality;
- regime-shift frequency;
- preservation cost;
- coordination cost;
- update latency;
- adversarial/noise rate;
- horizon length.

## 주요 metric

- post-shift cumulative regret;
- recovery time;
- shift 이후 calibration;
- false-closure rate;
- unique valid counterexample discovery;
- shift 전/후 action error;
- total preservation/coordination cost.

secondary:
- common-mode error correlation;
- cost당 useful information;
- over-exploration/noise penalty;
- channel 보존이 net-negative인 run fraction.

master score는 없다.

## 핵심 비교

1. C vs B: raw data volume 이상 independence test.
2. C vs E: more internal compute 이상 external independence test.
3. D vs C: static independent source 이상 adaptive-agent continuity value test.
4. A vs C/D: irreversible source pruning cost test.
5. 모든 deployable condition vs F: oracle gap 측정.

## 예측 pattern

claim은 universal preservation이 아니라 **conditional reversal surface**를 예측한다.

independent update path는 다음에서 가장 도움될 것으로 예상:
- regime shift가 중요;
- current model이 incomplete;
- source error가 weakly correlated;
- update evidence가 action을 바꿈;
- preservation cost가 moderate.

다음에서는 pruning 또는 correlated source가 우세할 수 있음:
- world가 stable/closed;
- alternate channel이 redundant;
- noise/adversarial risk가 높음;
- preservation cost가 큼.

## Falsifier

다음이면 C022를 weaken/kill한다.
- matched self-critique가 lower cost와 comparable error correlation으로 independent-source advantage를 재현;
- quality matching 후 source independence가 post-shift recovery benefit을 추가하지 않음;
- benefit이 extra sample count 또는 compute만으로 설명됨;
- preserved channel이 error를 늘려 adaptation benefit을 소거;
- realistic preservation/coordination cost가 broad parameter region에서 지배;
- stable closed-world baseline에서 pruning penalty가 없을 것으로 예상되며 실제로도 없음.

## Anti-bias check

- main sweep 전 parameter range preregister;
- negative-control stable environment 포함;
- net-negative preservation region 보고;
- independence advantage만 나오도록 tune하지 않음;
- oracle information을 deployable policy에서 배제;
- synthetic mechanism evidence와 external validity 구분.

## Decision rule

실행 후:
- **KEEP**: non-trivial parameter region에서 independent update path가 matched data/compute 이상 reproducible post-shift value 제공;
- **MODIFY**: effect가 더 좁은 condition에서만 존재;
- **HOLD**: uncertainty 또는 implementation confound 잔존;
- **KILL**: matched non-independent baseline이 effect를 설명하거나 intended domain 전반에서 cost가 dominate.
