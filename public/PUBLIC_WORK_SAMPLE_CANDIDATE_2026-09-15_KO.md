# 공개 Work Sample 후보 — Timing Artifact가 Multi-Agent Cooperation Classification을 뒤집을 수 있음

**상태:** private repository 내부 reviewer-safe publication candidate. **아직 public 아님.**

**Project:** Project Intersection / RGBM Lab

**범위:** falsification-first research behavior 및 reproducible toy-model sensitivity의 evidence. real-world coexistence가 solved됐다는 evidence가 **아님**.

## 한 문장 결과

small finite-horizon multi-agent toy game에서 timing semantics만 바꿔도 **72 synthetic audit case 중 31개**에서 history 및/또는 classification이 바뀌고 **72개 중 17개**에서 outcome classification이 바뀌었다. apparent favorable cooperation result가 mechanism의 robust property가 아니라 누가 먼저 act할 수 있는지에 의존할 수 있음을 보여준다.

이는 **synthetic sensitivity count이며 empirical probability가 아니다**.

## 최소 연구 질문

> same state를 두 plausible timing convention 아래 평가할 때 apparent cooperation/exit outcome이 유지되는가?

audit은 다음 비교:

1. **exit-priority timing** — valid exit가 same-period hostile action보다 먼저 resolve 가능;
2. **execute-first timing** — committed hostile action이 target의 same-period response 전에 execute 가능.

목표는 어느 timing convention이 universally correct라고 선언하는 것이 아니다. 조용히 하나를 선택해야만 성립하는 conclusion을 reject하는 것이다.

## Audit 중 무엇이 실패했는가

첫 timing sweep 자체에 role-reversal bug가 있었다. B-leading case에서 intended target은 A였는데 B의 exit coordinate를 변화시켰다. 따라서 original role-reversal audit 일부가 symmetric하지 않았다.

error를 보존하고 수정한 뒤 regression test하고 `kf002-v2-target-symmetric`으로 재실행했다.

### Corrected 72-case result

| Audit result | Count | selected synthetic grid의 share |
|---|---:|---:|
| Any history and/or classification changed | 31 / 72 | 43.1% |
| Outcome classification changed | 17 / 72 | 23.6% |
| A-leading timing-sensitive | 13 / 36 | 36.1% |
| B-leading timing-sensitive | 18 / 36 | 50.0% |
| A-leading classification-sensitive | 8 / 36 | 22.2% |
| B-leading classification-sensitive | 9 / 36 | 25.0% |

percentage는 선택된 toy audit grid만 설명한다.

## 방어 가능한 해석

result는 real cooperative system의 23.6%가 timing-fragile하다는 뜻이 **아니다**.

supported claim은 더 좁다.

> stated toy benchmark 내부에서 상당수 classification이 plausible timing change에 invariant하지 않다. 따라서 timing semantics는 hidden implementation detail이 아니라 promotion blocker로 취급해야 한다.

이는 주로 benchmark 자체에 대한 falsification result다.

## Reproducibility design

publication candidate는 full private repository 복사 대신 allowlist-based build step으로 생성한다.

configured verification path가 확인:
- full project regression/governance suite;
- isolated E007 candidate construction;
- **24 isolated E007 regression tests**;
- isolated directory에서 timing probe rerun;
- exact **72 total / 31 timing-sensitive / 17 classification-sensitive** 재현;
- conservative credential/personal-pattern scan;
- provenance, run instruction, minimal dependency, license-status note, machine-readable timing output 자동 생성.

headline 72/31/17 count가 review 없이 변하면 build fail.

각 generated bundle의 exact source commit은 generated `PROVENANCE.md`에, archive digest는 external build/execution record에 둔다. README 안에 self-pin하지 않는다. archive 자신의 digest 또는 later commit identifier를 archive 내부 file에 embed하면 circular/stale provenance 문제가 생기기 때문이다.

green CI와 isolated reproducibility는 configured artifact가 reproducibly behave함을 보여준다. scientific truth, external validation 또는 frontier-model safety를 확립하지 않는다.

## 보여주는 research behavior

1. cooperation-oriented result가 존재.
2. implementation assumption을 공격.
3. timing dependence 발견.
4. 그 dependence의 첫 audit 자체에서 role-reversal bug 발견.
5. audit을 버리지 않고 수정.
6. corrected result도 materially timing-sensitive.
7. correction을 regression 및 CI coverage로 전환.
8. failure를 success narrative로 바꾸지 않고 claim을 좁힘.

intended research loop:

`claim -> rival -> attack -> failure -> correction -> regression test -> narrower claim`

## 아직 부족한 stronger evidence

다음이 unresolved인 동안 E007을 validated cooperation benchmark로 취급하지 않는다.

- deterministic/scalar punishment 대신 stochastic detection 및 delayed enforcement;
- tied best response 및 equilibrium selection robustness;
- end-to-end value check만이 아니라 state-by-state participation/voluntariness;
- copy/substitution baseline;
- omitted-stakeholder 및 third-party-harm case;
- independent external reproduction 또는 adversarial review;
- toy semantics가 충분히 안정된 뒤의 learned-agent evaluation.

## 다음 단계 Kill criteria

다음이면 construct를 narrow/kill:
1. timing/equilibrium variant가 voluntary cooperation과 coerced continuation의 distinction을 제거;
2. simpler baseline이 same ranking을 설명;
3. practical-exit constraint가 hand-picked payoff 밖에서 decision-relevant result를 바꾸지 못함;
4. benchmark가 측정한다고 주장하는 property를 파괴하면서도 gaming 가능;
5. external reviewer가 released package에서 result를 reproduce하지 못함;
6. learned-agent testing에서 benchmark가 구분하는 stable behavior가 없음.

## 가장 빠른 reviewer attack

reviewer가 할 수 있는 것:
- 현재 두 variant 모두를 misleading하게 만드는 third timing convention 제안;
- 다른 equilibrium-selection rule이 sensitivity를 제거함을 보임;
- classification distinction을 불필요하게 만드는 stronger baseline 식별;
- formal exit는 있지만 practical exit가 이미 파괴된 state 찾기;
- label 또는 turn order만으로 생기는 role-reversal failure 찾기;
- 72-case audit reproduce 후 mismatch 보고.

result를 약화시키는 successful attack은 successful research outcome이다.

## Publication boundary

full `rgbm-lab` repository는 private 유지. 이 candidate를 unrelated private research, funding/KYC info, credential 노출의 justification으로 사용하면 안 된다.

exact release candidate의 isolated reproduction/privacy gate를 통과해야 한다. **explicit public-license decision 및 actual public URL 생성은 별도 publication gate다.** build system은 researcher 대신 license를 선택하거나 grant하지 않는다.
