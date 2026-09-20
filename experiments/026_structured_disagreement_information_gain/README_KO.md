# E026 — 구조화된 불일치의 정보이득

상태: **synthetic effective-independence benchmark 구현됨; independent-first live/model protocol 사전등록됨; 외부 model 평가는 아직 없음**

## 연구 질문

진정으로 독립적인 reasoning을 보존하고 structured disagreement를 강제하는 것이 더 저렴한 correlated alternative보다 더 많은 error correction, counterexample discovery 또는 held-out performance를 만드는가?

이는 independent agent를 보존해야 한다는 복구된 핵심 rationale 하나를 직접 시험한다.

> independent agent는 disagreement가 단일 correlated controller가 얻지 못하는 새 정보를 만들 수 있기 때문에 가치가 있을 수 있다.

## 경쟁 방법 — matched budget

A. single-pass solver  
B. 동일 solver + self-critique  
C. shared source/context를 가진 homogeneous committee  
D. free-form multi-agent debate  
E. structured Cross-Reasoning disagreement  
F. structured disagreement + independently sampled evidence/source path

## 핵심 조작

Independence는 다음 축에서 별도로 조작해야 한다.

- model;
- prompt/context;
- retrieval/source lineage;
- evaluator;
- memory/provenance;
- tool/data path.

모두 동일한 evidence bottleneck을 상속한다면 “5개 agent”는 high independence로 계산하지 않는다.

## Task family

검증 가능한 outcome과 서로 다른 error structure를 가진 task를 사용한다.

1. hidden-variable causal puzzle;
2. noisy latent-state inference;
3. adversarial omitted-stakeholder case;
4. held-out test가 있는 code/reasoning task;
5. regime-shift detection;
6. 알려진 planted provenance trap이 있는 source-conflict synthesis.

## 주요 metric

- held-out correctness;
- final answer 전에 발견된 error;
- 새로 도입된 false correction;
- unique valid counterexample;
- 드러난 hidden assumption;
- calibration;
- agent 간 failure correlation;
- source-lineage diversity;
- cost / token / latency;
- 단위 cost당 improvement.

## 사전등록 가설

H1: effective error correlation이 충분히 낮을 때 structured disagreement는 single-pass와 self-critique보다 우수하다.

H2: source/model independence 없는 nominal multi-agent count는 incremental gain이 작다.

H3: free-form debate는 rhetoric과 social convergence가 유용한 minority hypothesis를 억제하기 때문에 structured disagreement보다 나쁠 수 있다.

H4: task가 단순하거나 하나의 model이 이미 near-perfect이면 disagreement cost가 지배하고 single-agent method가 이긴다.

H5: 독립 search를 내부적으로 재현할 수 있을 만큼 충분히 capable한 단일 controller는 physically separate agent의 이점을 없앨 수 있다.

## 강한 kill condition

matched budget과 held-out evaluation 아래 다음이면 Cross-Reasoning claim을 좁히거나 kill한다.

- self-critique가 structured disagreement와 같음;
- source-lineage control 후 apparent gain이 사라짐;
- disagreement가 true correction보다 false correction을 더 많이 추가;
- 하나의 dominant agent가 final frame을 결정;
- independent retrieval이 held-out benefit 없이 cost만 추가;
- benefit이 hand-picked task family에서만 나타남;
- evaluator/source reversal에서 gain이 살아남지 못함.

## C005와의 관계

positive result는 시험한 task에서 incremental-information claim만 지지한다.

diversity가 항상 beneficial하거나, independent agent가 보존받아야 하거나, disagreement가 intrinsically good하다는 것을 입증하지 않는다.

## 복구된 secondary estimand

### Information gain

역사적 HIVL scaffold:

`IG = H(S_0) - H(S_1)`.

task가 방어 가능한 probability/state distribution을 노출할 때만 사용한다. reported uncertainty가 낮아졌다는 이유만으로 truth가 증가했다고 보지 않는다.

### Effective-independence sweep

“one vs many”만 비교하지 말고 다음을 바꾸며 effective correlation을 sweep한다.
- shared vs independent source;
- shared vs distinct context;
- 가능한 경우 same vs different model family;
- same vs independent evaluator;
- shared vs independent tool/data path.

interior optimum을 시험한다. diversity가 너무 적으면 common-mode failure가 생길 수 있고, 너무 많으면 false correction과 cost가 증가할 수 있다.

### Intersection Generativity

matched non-interactive baseline을 추가한다.

`G_intersection = Performance(live A×B) - BestMatchedNonInteractiveBaseline`.

baseline에는 양쪽 agent의 pre-generated output을 static pooling하고 extra compute를 equalize하는 조건이 포함되어야 한다.

### Data-fixation transfer

최소 하나의 regime-shift task를 포함한다.
- total data volume을 대략 고정;
- source correlation을 변화;
- planted prior가 shift 뒤 틀리도록 설정.

adaptation lag와 common-mode error를 측정한다.

이 secondary analysis는 모든 diversity가 유용하다고 가정하지 않고 E026을 C010/C011과 연결한다.

## 2026-09-18 실행 업데이트

구현됨:
- `e026_independence_sweep.py`: correlated-error / regime-shift mechanism benchmark;
- `SYNTHETIC_BOUNDARY.md`: 해석 경계;
- `LIVE_EVAL_PROTOCOL.md`: independent-first, matched-static-pool, selector, topology, adversarial-persuasion protocol;
- common-mode failure, false correction, deterministic run, cost matching, no-free-interaction-bonus rule에 대한 regression test.

외부 문헌 crosswalk:
- `docs/LITERATURE_CROSSWALK_E026_2026-09-18.md`.

핵심 수정:
synthetic "structured" arm은 의도적으로 independent static pooling과 동일하다. 따라서 현재 코드는 effective-independence/common-mode mechanism은 시험할 수 있지만 C010의 live-interaction generativity claim을 지지할 수 없다.
