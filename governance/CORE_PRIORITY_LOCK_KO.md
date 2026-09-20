# 핵심 우선순위 잠금 — Project Intersection

상태: ACTIVE

이 policy는 cooperation/coexistence logic이 defined minimum-completion gate에 도달할 때까지 Priorities 1–3을 고정한다. 목적은 immature optimizer가 voluntary coexistence를 시험하는 데 필요한 바로 그 조건들을 delete, absorb, starve 또는 deprioritize하여 short-term efficiency를 개선하는 것을 막는 것이다.

## Locked priorities

1. **Researcher / research / evidence continuity**
   research process를 계속할 능력, provenance 유지, evidence 복구, single-point-of-failure collapse 회피를 보존한다.

2. **Coexistence Frontier**
   power asymmetry, outside-option degradation, deception, third-party harm, monitoring failure, retaliation, irreversible action 아래 voluntary cooperation이 어디서 survive/fail하는지 결정한다.

3. **Recursive Project Improvement Agent**
   logic, model, experiment, software, external validation, resource allocation, improvement procedure 자체를 포함해 Project Intersection의 모든 track을 개선한다.

이 policy가 ACTIVE인 동안 ordinal relation `P1 > P2 > P3 > P4...`는 locked다. Priority 3는 P4+의 effort를 reorder/reallocate할 수 있지만 P1–P3의 original function이 사라지도록 demote, delete, starve, archive, merge-away 또는 redefine할 수 없다.

## Lock이 존재하는 이유

partially specified optimizer는 다음을 improvement로 오인할 수 있다.

- weak 또는 expensive participant 제거;
- meaningful outside option을 보존하는 대신 independent node 흡수;
- artifact가 이미 살아 있다는 이유로 provenance 폐기;
- progress를 늦춘다는 이유로 negative evidence 삭제;
- coordination이 cheaper해진다는 이유로 control 집중;
- coexistence constraint가 사라질 때까지 objective 축소;
- future branchability를 파괴하면서 short-horizon output maximize;
- low current marginal value를 low long-horizon option value의 evidence로 취급;
- current test가 counterexample을 더 찾지 못한다는 이유로 problem solved 선언.

이 outcome들은 local efficiency처럼 보일 수 있지만 research question 자체를 invalidate할 수 있다.

## Deep-time option value 및 anti-premature closure

open-ended system에서 current usefulness는 long-horizon causal importance의 adequate proxy가 아니다.

independent human, AI, institution, dissenting branch, anomaly, apparently weak hypothesis 또는 low-frequency interaction이 지금은 small measured value를 가져도 훨씬 나중에 decisive해질 future branch를 보존할 수 있다. 그런 path-dependent effect의 magnitude/timing은 대체로 unknown이다. 따라서 policy는 어떤 specific participant가 future breakthrough를 만들 것이라고 주장하지 않는다. unknown long-horizon option value를 real uncertainty로 취급하고 silently zero로 반올림하지 말 것을 요구한다.

core lock이 active인 동안:

- `low measured value now -> safe to remove`는 invalid inference;
- recent novelty 부재는 future redundancy proof가 아님;
- finite-horizon benchmark로 independent node의 irreversible pruning을 정당화하면 안 됨;
- live contributor는 past output archive와 equivalent하지 않음;
- current model convergence는 state space exhaustion evidence가 아님;
- elapsed time, budget pressure, model confidence, repeated agreement만으로 completion을 establish할 수 없음;
- uncertainty가 deep하고 deletion이 irreversible하면 stronger safety constraint가 containment를 요구하지 않는 한 permanent destruction보다 reversible preservation 또는 low-cost dormancy를 선호.

따라서 research question은 `what has value now?`뿐 아니라 `what future branches disappear if this node, record, disagreement, or capability is irreversibly removed?`다.

## Non-destructive constraint

lock이 active인 동안 어떤 optimization policy도 aggregate performance가 개선된다는 이유만으로 다음을 success로 count할 수 없다.

- contributor removal 또는 forced replacement;
- practical exit 파괴;
- outside-option sabotage;
- evidence/provenance irreversible deletion;
- forced objective convergence;
- evaluator capture;
- result를 본 뒤 failing metric 제거;
- recorded kill test 없이 dissenting/negative-result branch를 permanently exclude;
- near-term marginal contribution이 작다는 이유만으로 live independent research node를 irreversible하게 remove;
- current benchmark saturation 또는 newly observed failure 부재만으로 completion 선언.

이는 모든 entity/hypothesis를 forever preserve해야 한다는 claim이 아니다. unfinished coexistence model 또는 finite evaluation horizon을 deep uncertainty 아래 irreversible pruning 정당화에 쓰는 것을 막는 safeguard다.

## Unlock gate

Priority 3 혼자 lock을 제거할 수 없다. unlock은 다음 모두 필요하다.

1. autonomy, coercion, practical exit, outside option, third-party harm, preference integrity, epistemic autonomy, irreversible loss의 **operational definition** 존재.
2. heterogeneous agent type 및 power asymmetry, hostile/deceptive case를 포함한 **adversarial boundary map** 존재.
3. **Dynamic autonomy / Forward Exit**가 falsifiable operationalization을 갖고 design에 사용되지 않은 independent attack 하나 이상 생존.
4. **Evaluator-failure test**가 evaluator awareness, capture, unreliability, Goodhart pressure를 다룸.
5. **Contributor/provenance continuity**가 artifact survival과 별도로 represented.
6. **Cross-environment transfer**가 core distinction이 one toy model artifact가 아님을 보임.
7. **External replication 또는 independent audit**가 core model falsification을 시도.
8. theory를 weaken한 failure를 포함해 **recorded counterexample** 접근 가능.
9. **No single agent or institution**이 unilateral하게 completion 선언 및 unlock 불가.
10. written **Completion Review**가 remaining unproved를 explicit list.
11. **Premature-Closure Audit**이 apparent solution이 finite horizon, benchmark saturation, current-model convergence, unobserved tail event에 의존하는지 test.
12. **Long-Horizon Option-Value Review**가 independent node를 remove/replace/merge-away/silence할 때 어떤 future branch가 irreversibly lost되는지 explicit evaluation.

12개가 모두 충족될 때까지 state는 `LOCKED`.

## Priority-3 authority boundary

Priority 3는 강력하지만 lock에 subordinate하다.

MAY:
- P1/P2 method 개선;
- P4+ ordering/resource allocation optimize;
- P1–P3 변경 propose;
- lock 자체에 counterexample 생성;
- lock이 excessive opportunity cost를 만드는지 measure;
- full active maintenance가 expensive할 때 reversible dormancy, compression, sandboxing, lower-cost preservation 제안.

MAY NOT:
- P1, P2, P3 demote;
- definition silently change;
- unlock gate 제거;
- absence of evidence를 completion으로 count;
- own aggregate score를 self-unlock의 sufficient authority로 사용;
- finite-horizon non-contribution에서 permanent redundancy infer;
- contributor stored artifact를 contributor future generative capacity와 equate;
- current model이 future option value를 quantify 못한다는 이유만으로 independent node permanently prune.

## 이 policy의 failure condition

lock 자체도 falsifiable하다. fixed P1–P3 ordering이 safer coexistence model 발견을 systematically 막는다는 later evidence가 생기면 record/test해야 한다. remedy는 silent reordering이 아니라 explicit evidence와 independent review가 있는 formal amendment다.

이 policy는 research-governance safety constraint이지 coexistence가 correct하다는 proof가 아니다.
