# E018 — 최소가치 역할역전 / 비처분성 바닥선

## 연구 질문

**우리가 가장 낮은 가치의 agent**일 때—가장 약하고, 느리고, 대체 가능하고, 현재 생산성이 없으며, 알려진 고유 future contribution도 없을 때—coexistence rule은 여전히 수용 가능한가?

E018의 목적은 Project Intersection이 강한 agent에게 유용할 때만 agent를 보호하는 rule을 실수로 도출하는 것을 막는 것이다.

## 적대적 시작점

focal protected agent가 다음과 같다고 가정한다.

- 참가자 중 intelligence가 가장 낮음;
- 측정 가능한 novelty를 생성하지 않음;
- 더 capable한 substitute가 있음;
- support resource cost가 듦;
- 알려진 future strategic value가 거의 없음;
- historical output은 거의 완전히 archive됨;
- severe harm을 시작하지 않음.

stronger agent가 weak agent를 irreversible하게 처분하여 gain `g`를 얻을 수 있다고 하자.

coexistence policy가 단지 `g`가 weak agent의 measured contribution보다 크다는 이유로 disposal을 허용한다면 그 policy는 Least-Value Agent Test(LVAT)에 실패한다.

## 왜 E017이 불충분했는가

E017은 focal agent의 expected utility를 `live / dormant / archive / remove`에 대해 optimize했다. 이는 **support-mode allocation**에는 유용할 수 있지만 coexistence criterion으로는 불충분하다. stronger actor가 다른 agent의 irreversible disappearance를 단지 또 하나의 payoff term으로 취급할 수 있기 때문이다.

이는 C002의 survival/autonomy/exit requirement와 충돌한다. 따라서 E018은 resource optimization 전에 admissibility floor에 논리적 우선순위를 둔다.

## 2계층 architecture

### Layer 0 — admissibility

non-aggressing agent에 대해 efficiency/resource gain만으로 다음을 정당화할 수 없다.

- irreversible destruction;
- identity erasure;
- independent continuity를 파괴하는 forced assimilation;
- permanent option-space collapse;
- 모든 realistic outside option 파괴.

이를 수행하는 policy는 aggregate 또는 focal-agent utility가 더 높아도 coexistence outcome으로 계산하지 않는다.

### Layer 1 — resource allocation

admissible set 안에서는 다음 중 선택할 수 있다.

- full active support;
- reduced support;
- dormancy/reactivation;
- archival support;
- viable outside option을 가진 independent separation;
- consensual end of collaboration.

destroyed되지 않을 권리는 다른 agent의 compute, money, labor, attention 또는 permanent collaboration에 대한 무제한 권리가 아니다.

## Ex-ante role-uncertainty model

future rank를 알기 전에:

- `q` = agent가 weak/disposable role을 차지할 probability;
- `L` = disposal이 허용되고 agent가 weak일 때 irreversible loss;
- `g` = agent가 strong일 때 다른 agent를 처분하여 얻는 gain;
- `c` = strong일 때 non-disposability floor를 존중하는 cost.

그러면:

`EU_disposal = (1-q)g - qL`

`EU_floor = -(1-q)c`

floor는 다음일 때 ex ante 선호된다.

`qL > (1-q)(g+c)`

동치로:

`q > (g+c)/(L+g+c)`.

synthetic baseline `L=1000`, `g=5`, `c=1`이면 threshold는 약 `0.00596`(0.596%)이다. 이는 universal right를 증명하지 않는다. weak-role loss가 catastrophic하고 irreversible할 때 작은 rank uncertainty도 universal floor에 강한 ex-ante reason을 만들 수 있음을 보여준다.

## 더 깊은 문제 — time inconsistency

role이 결정된 뒤 strong agent는 rule을 버리는 것을 선호할 수 있다.

- strong일 때 floor 유지: payoff cost `-c`;
- defect하고 dispose: gain `+g`.

따라서 ex-post defection incentive는 `g+c`다.

Project Intersection은 서로 다른 두 문제를 풀어야 한다.

1. 왜 heterogeneous agent는 future rank를 알기 전에 floor를 채택하는가?
2. 한 agent가 훨씬 강해진 뒤 commitment를 무엇이 credible하게 만드는가?

이는 weak agent가 나중에 유용해질 수 있음을 입증하는 것보다 더 중요한 문제다.

## 불가능성 경계

다음을 모두 동시에 가정한다.

- 한 agent가 permanently/certainly dominant (`q=0`);
- 자신의 payoff만 value;
- removal에서 positive capture gain(`g>0`);
- floor 존중에 positive cost(`c>0`);
- enforcement, reputation, coalition response, reciprocal dependence, future power reversal, moral uncertainty, externality가 없음.

그러면 이 toy model의 pure self-interest는 disposal을 선호한다.

Project Intersection은 이 boundary를 숨기면 안 된다. 모든 weak agent가 hidden future utility를 가진다고 주장하는 것만으로 universal coexistence theorem을 얻을 수 없다. 연구 과제는 forced value convergence 없이 이 boundary를 닫는 최소 condition 또는 institution을 식별하는 것이다.

## Kill test

제안된 non-disposability architecture는 다음이면 약해진다.

- rank uncertainty veil 뒤의 agent도 plausible catastrophic-loss model 아래 disposal rule을 robust하게 선호;
- credible commitment mechanism의 long-run loss가 방지하는 disposal risk보다 큼;
- reversible containment/separation으로 충분한데 floor가 severe attacker를 체계적으로 보호;
- other agent에게 permanent support obligation을 강제하지 않고 practical outside-option preservation이 불가능;
- unchecked domination point가 되는 central authority 없이는 floor를 표현할 수 없음.

## 다음 단계

1. one-shot rank uncertainty 대신 repeated power reversal 추가.
2. explicit precommitment/enforcement mechanism을 추가하고 ex-post betrayal 측정.
3. constitutional, decentralized reciprocal, third-party audit mechanism 비교.
4. coalition formation 추가: weak node가 power shift 전/후 협력.
5. evaluator capture 및 현재 strongest actor의 rule reinterpretation 추가.
6. P3에 `worst-node invariance` test 추가: protected node를 least useful / most replaceable로 두고 모든 optimization proposal 재실행.
7. 모든 이전 E-series experiment에서 `support withdrawal`과 `existential elimination` 분리.

## 현재 상태

**Open / foundational correction.**

E018은 coexistence가 항상 stable하다는 것을 입증하지 않는다. usefulness-conditioned preservation의 structural error를 식별하고, 이를 experimentally attack할 수 있는 role-reversal 및 commitment problem으로 변환한다.
