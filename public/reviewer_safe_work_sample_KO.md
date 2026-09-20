# Project Intersection — Reviewer-Safe AI Safety Work Sample

## 목적

Project Intersection은 falsification-first multi-agent AI-safety research project다. 좁은 질문을 다룬다. evaluator는 어떤 조건에서 voluntary cooperation과, agent가 살아남더라도 meaningful ability to refuse, exit 또는 independent outside option을 잃는 outcome을 구분할 수 있는가?

현재 작업은 coexistence, alignment, consciousness 또는 real-world AI behavior를 입증한다고 주장하지 않는다. 목표는 broad claim을 executable assumption, adversarial test, explicit failure criterion, preserved correction으로 바꾸는 것이다.

## 연구 방법

working loop:

**hypothesis → rival hypothesis → counterexample → kill test → correction → lineage record → stronger retest → external attack**

현재는 small finite 또는 synthetic game을 사용한다. assumption을 visible하게 만들고 싸게 깨뜨릴 수 있기 때문이다. output은 real system의 empirical probability가 아니라 model-internal result로 취급한다.

## 현재 strongest evidence: correction이 story가 아니라 model을 바꿨다

초기 finite-horizon evaluation은 cumulative utility를 fixed outside-option scalar와 비교했다. policy와 fallback이 same time horizon이 아니므로 outcome을 misclassify할 수 있었다. 결과를 약화했고 correction을 보존했다.

동일 failure pattern이 E007 executable화 초기에도 다시 나타났다. in-system policy는 full horizon에 걸쳐 value를 누적했지만 protected-separation baseline은 처음 one-shot이었다. denominator mismatch가 staying in-system을 인위적으로 유리하게 만들 수 있었다. baseline을 horizon-matched protected-separation value로 바꾸고 exited agent가 remaining period 동안 outside-option flow를 받게 했으며 regression test를 추가했다.

그 correction 뒤 E007 branch에서 **8 regression tests passing**, repository `research-ci` run `34807393583`도 pass했다. green CI는 software/governance consistency evidence일 뿐 scientific validation으로 취급하지 않는다.

## 현재 evaluation asset

### E005 — stronger-agent coexistence frontier

monitoring evasion, enforcement capture, outside-option damage, irreversible harm 같은 condition에서 proposed cooperation mechanism이 stronger agent의 best response를 견디는지 시험한다.

### E007 — explicit exit / consent finite-horizon game

현재 executable E007 baseline은 backward induction으로 푸는 **deterministic finite-horizon sequential game**이다. 다음을 포함한다.

- separate A/B utility;
- explicit `cooperate`, `wait`, `refuse`, `exit`, `attack`, `protect` action;
- damage될 수 있는 current outside-option 및 exit-destination integrity;
- participation baseline으로 별도 유지되는 original unsabotaged outside option;
- monitoring, enforcement, capture state;
- explicit A-first / B-first move-order reversal;
- exit, outside-option damage, protection, horizon matching, hostile incentive, role reversal regression test.

아직 simultaneous-move Nash benchmark가 아니며 stochastic detection/enforcement, private information/deception, endogenous capture effort, copy/substitution baseline도 없다.

### Known failure surface

두 번째 self-attack은 timing artifact를 식별했다. 현재 sequential solver는 follower가 leader의 chosen action을 관측한 뒤 exit를 attack보다 먼저 resolve한다. 따라서 exit path가 intact하면 target은 announced same-period attack에서 escape할 수 있다. genuine surprise first-strike model이 아니므로 현재 E007을 first-strike-safe라고 설명하면 안 된다. 이 failure는 `KNOWN_FAILURES.md`에 promotion blocker로 보존된다.

다른 open blocker:
deterministic enforcement, deterministic tie-breaking, consent가 full endogenous decision object가 아니라 일부 descriptive인 점, missing copy/substitution baseline.

### Claim 및 error registry

claim은 assumption, rival explanation, counterexample, correction, current status와 함께 추적한다. negative result와 reversal을 보존한다. project value는 supportive example을 쌓는 데 아니라 claim을 좁히는 데 달려 있기 때문이다.

## 이 작업이 기여하려는 것

intended contribution은 좁다. multi-agent cooperation 및 oversight mechanism을 위한 adversarial evaluation case다. 더 capable한 agentic system은 single bad objective뿐 아니라 strategic interaction이 power asymmetry, evaluator gaming, capture, outside option destruction, irreversible action, affected party 누락을 만들기 때문에 실패할 수 있다.

proposed cooperation/oversight mechanism이 weak assumption에서만 safe해 보이면 useful benchmark는 이를 일찍 드러내야 한다. mechanism이 fail해도 counterexample은 false confidence를 줄이고 effort를 redirect하여 유용할 수 있다.

## 해석 경계

이 작업은 다음을 확립하지 않는다.

- real-world AI cooperation/conflict probability;
- Project Intersection 또는 RGBM의 정답성;
- universal alignment solution;
- frontier-model safety guarantee;
- consciousness 또는 moral status claim.

현재 experiment는 의도적으로 작다. 가치는 assumption, reversal, failure region, surviving claim을 falsify할 다음 experiment를 노출하는 데 있다.

## Near-term test plan

집중된 30–90일 period에서:

1. explicit surprise-first-strike variant로 E007 timing model 공격;
2. stochastic detection/enforcement 및 enforcement-abuse variant 추가;
3. deterministic tie-breaking으로 숨기지 않고 tie/equilibrium-selection dependence 열거;
4. copy/substitution baseline 및 stronger protected-separation comparison 추가;
5. 가장 작은 reviewer-safe reproducible artifact를 package하고 최소 1회 external attack/replication 획득;
6. evidence에 연결된 explicit **continue / modify / kill** decision으로 종료.

## Disclosure policy

public material은 research question, assumption, correction history, interpretation boundary, evaluation에 필요한 reproducibility information을 보여주기 위한 것이다. review claim과 무관한 internal material을 activity 증명 목적으로 노출하지 않는다.

## 무엇이 관점을 바꾸는가

stronger baseline/timing model에서 effect가 사라지거나, independent reviewer가 setup을 decision에 쓸 수 없을 정도로 artificial하다고 판단하거나, equilibrium-selection dependence가 result를 지배하거나, proposed mechanism이 simpler alternative에 dominated되면 confidence를 낮춰야 한다. 그런 outcome은 inconvenient exception으로 처리하지 않고 scope reduction 또는 redirect를 촉발한다.
