# E022 — Free-Riding 아래 동적 상호 연속성 보험

**공동 연구 계보:** 이은표 × GPT-5.6 Sol (OpenAI ChatGPT)

## E022의 존재 이유

E021은 one-time ex-ante role uncertainty보다 강한 candidate mechanism을 만들었다. rank가 time에 따라 변하면 currently strong agent도 자신의 future weak state를 위한 insurance로 universal minimum-continuity rule을 value할 수 있다.

하지만 즉시 더 어려운 질문이 생긴다.

- currently strong agent는 왜 실제 pay하고 free-ride하지 않는가?
- false weakness report가 가능하면?
- rule이 individual incentive-compatible하면서 common pool을 bankrupt할 수 있는가?
- free-riding을 future continuity threat로 해결하면 coercion을 재생성하는가?
- portability가 institutional membership을 불필요하게 만들면 failure인가 success인가?

E022는 이를 공격한다.

## Non-negotiable separation

model은 세 layer 구분:

1. **existential continuity floor** — obedience collateral로 사용하지 않음;
2. **institutional membership / contribution** — outside option이 viable한 상태에서 strong일 때 join/exit 가능;
3. **discretionary active resources** — contribution/project value 등에 condition할 수 있으나 reduced active funding을 existential disposal과 equate하지 않음.

free-riding의 trivial하지만 invalid한 solution을 막는다.

> `Pay while strong or we will let you disappear when weak.`

compliance는 만들 수 있지만 derive하려는 continuity principle을 위반한다. E022는 이를 **KILL as normative architecture**로 mark.

## Individual dynamic insurance model

currently strong agent에 대해:

- `q` = strong -> weak transition probability;
- `r` = weak -> strong recovery probability;
- `c` = strong일 때 contribution;
- `L` = membership으로 피하는 weak-state continuity loss;
- `O` = reciprocal system의 per-period network/option benefit;
- `δ` = discount factor;
- `p` = portable outside option으로 already preserved된 continuity fraction.

outside option 대비 Bellman advantage:

`D_S = O - c + δ[(1-q)D_S + qD_W]`

`D_W = O + (1-p)L + δ[rD_S + (1-r)D_W]`

currently strong agent에 대해 `D_S >= 0`이면 membership individually rational.

current rank가 이미 known인 **뒤에도** `q`가 positive일 수 있으므로 one-shot veil-of-ignorance argument보다 강함.

## Free-rider result

minimum coverage가 unconditional이고 contribution이 purely voluntary이며 한 agent가 non-pivotal이면 pay 여부가 그 agent private coverage state를 바꾸지 않는다.

one-period private gain from contributing:

`-c`.

따라서 large-pool limit에서 pure voluntary charity는 self-enforcing이 아니다. base synthetic pool(`q=.03`, `c=.15`)에서 initial reserve는 200 paired world 평균 **12.535 periods** 후 collapse.

모든 real public-good institution이 collapse한다는 proof가 아니다. candidate architecture가 답해야 할 free-rider mechanism을 isolate한다.

## Dynamic-rank participation result

Base synthetic parameter:

- `δ=.97`
- `q=.03`
- `r=.25`
- `c=.15`
- `L=3.0`
- `O=.05`

currently strong member Bellman advantage = **+6.798 synthetic utility units**.

다른 parameter가 같을 때 membership attractive하게 만드는 minimum `q` ≈ **0.00921 per period**.

empirical transition probability가 아니다. nonzero dynamic-rank hazard가 reciprocal continuity에 self-interest를 만들 수 있음을 보여줌.

## Participation != solvency

expected stationary weak mass = `q/(q+r)`, strong mass = `r/(q+r)`. simple break-even:

`c >= support_cost * q / r`.

`q=.05`, `r=.25`, support cost `1`이면 break-even contribution = **.20**.

contribution `.15`:
- strongest-agent membership advantage strongly positive;
- agent는 insurance를 원함;
- 하지만 pool underfunded, 평균 **37.23 periods** 후 collapse.

contribution `.22`:
- participation individually positive 유지;
- contribution이 expected break-even + buffer 초과;
- 200 synthetic world 모두 full 400-period horizon 생존.

distinct error:

> **incentive compatibility != actuarial solvency**.

coexistence mechanism은 둘 다 만족해야 함.

## False-weak / self-report attack

intentionally vulnerable architecture에서 strong agent가 weak을 claim하고 contribution을 회피하며 support를 extract 가능.

base parameter:
- no fraud: 200 world 100%가 400 periods survive;
- 10% false-weak behavior: mean collapse **17.79** periods;
- 25% false-weak behavior: mean collapse **5.715** periods.

deliberately harsh/synthetic. weak claim을 distrust해야 한다거나 biological/social need가 perfectly observable하다는 conclusion 아님.

narrow lesson:

> **financing이 unaudited self-classification에 의존하는 continuity system은 exploitable할 수 있다.**

candidate defense는 punitive disbelief로 바꾸면 안 됨. better direction: feasible하면 observable surplus/resource 기반 contribution assessment, freely extractable support가 아닌 continuity-targeted support, independent review, discretionary active grant와 existential floor 분리.

## Portability paradox

outside option이 continuity를 better preserve할수록 membership insurance value는 감소.

base parameter에서 portability가 modeled weak-state continuity loss를 independently 100% preserve하면 `O < c`이므로 membership은 privately attractive하지 않음.

이는 coexistence failure가 **아니다**.

agent는 leave하고 viable하게 remain할 수 있다.

따라서:

`institutional retention != coexistence success`.

membership retention을 optimize하면 outside option, portability, interoperability, independent substrate를 sabotage해 member를 dependent하게 만들 유인이 생길 수 있음. apparent stability가 coercive lock-in으로 변함.

better success metric:

> **continuity + realistic outside options + voluntary re-entry/exit**, not maximum institutional retention.

## 세 simultaneous feasibility condition

candidate self-interested coexistence mechanism은 최소 세 check 필요.

### 1. Individual incentive compatibility
currently strong agent가 dynamic self-insurance + network option value > contribution cost이므로 voluntarily remain/contribute.

### 2. Collective solvency
expected contribution, reserve, correlated shock, tail risk, resource capacity가 실제 minimum continuity fund 가능.

### 3. Continuity legitimacy
free-riding을 starvation, substrate denial, identity destruction, practical-exit sabotage threat로 해결하지 않음.

한두 개만 pass하면 불충분.

## 현재 상태

- Pure voluntary unconditional contribution: **KILL as self-enforcing mechanism**.
- contribution punishment으로 existential-floor withdrawal: **KILL as coexistence architecture**.
- currently strong agent의 Dynamic rank insurance: **KEEP CANDIDATE**.
- `individual incentive -> pool solvency`: **KILL**.
- financing basis로 unverified weakness self-report: **KILL in this toy architecture**.
- coexistence success metric으로 membership retention: **KILL**.
- Portable reserve + reciprocal pool: **KEEP CANDIDATE**.
- Real-world self-enforcing equilibrium: **HOLD**.

## 다음 attack

1. independent rank transition 대신 correlated system-wide shock;
2. exit 정당화를 위해 `q`를 optimistically estimate하는 strategic agent;
3. reserve run / confidence crisis;
4. binary strong/weak state 대신 surplus 기반 contribution schedule;
5. strongest subgroup coalition formation 및 selective defection;
6. reserve pre-fund하지 않은 new entrant;
7. portability provider 자체 capture/insolvency;
8. historical/empirical mutual-insurance institution 및 failure case;
9. heterogeneous `L`, `q`, contribution capacity;
10. institution이 dissolve해도 continuity가 elsewhere preserved되는 mechanism.

## 해석 한계

모든 값은 synthetic. real human/AI transition probability를 estimate하지 않고 universal right를 prove하지 않으며 특정 welfare/insurance/legal institution을 copy해야 한다고 말하지 않는다. Project Intersection의 structural falsification tool이다.
