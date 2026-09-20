# E011 수정 및 공격 로그 — 2026-09-13

이 파일은 additive다. original E011 README 또는 baseline output을 대체하지 않는다.

## 1. Baseline surviving result

synthetic baseline에서 expressed consent(A)와 formal exit(B)는 manipulated changed-consent와 legitimate changed-consent를 chance보다 잘 구분하지 못했다(`balanced accuracy = 0.5`). Forward Exit observable은 도움이 됐고 independent advice는 더 도움됐다. delayed reconfirmation + audit signal은 strongest baseline discrimination을 만들었지만 legitimate preference change에 대한 false-positive coercion rate도 가장 높았다.

이 결과는 toy-model observation이지 real-world probability가 아니다.

## 2. Counterexample: protective overreach

가장 강한 safeguard 자체가 새로운 autonomy failure가 될 수 있다.

system이 모든 suspicious influence를 coercion으로 취급하면 genuine preference change를 억제할 수 있다. 따라서 research objective는 단순히:

`maximize coercion detection`

일 수 없다.

최소 다음 사이 Pareto frontier를 찾아야 한다.

- manipulation detection;
- legitimate preference change 보존;
- realistic outside-option integrity;
- post-decision branchability;
- intervention cost/delay;
- third-party harm.

## 3. Source-lineage attack

nominally independent adviser를 synthetic source-lineage correlation `rho=0`에서 `rho=1`까지 증가시켜 공격했다.

condition마다 10 seed × 20,000 episode:

- D adviser: harmful-consent `0.0741 -> 0.1263`; balanced accuracy `0.7935 -> 0.6409`.
- E delayed/audit: harmful-consent `0.0322 -> 0.1026`; balanced accuracy `0.8035 -> 0.7993`.

E가 이 isolated attack에서 더 discriminative하게 남은 이유는 outside-option/dependency/branchability audit channel이 별도로 생성됐기 때문이다. 이는 capture resistance의 evidence가 아니다.

### 살아남는 가설

**Source-lineage diversity는 nominal model count보다 중요하다.**

동일 evidence, filtering, training, ownership 또는 evaluator substrate를 공유하는 여러 model은 하나의 epistemic channel로 collapse할 수 있다.

## 4. Model 수정: Diagnostic–Action Layer Confusion

model audit에서 original E mechanism은 audit을 주로 다음에 사용했다.

- coercion diagnostic flag;
- branchability intervention signal.

audit flag는 candidate consent를 직접 veto하지 **않았다**. 따라서 E의 낮은 harmful-consent rate를 audit gating에 귀속한 것은 잘못이다. 감소의 상당 부분은 delayed 및 independent evidence에서 왔다.

이를 일반 meta-error로 보존한다.

> **Diagnostic–Action Layer Confusion:** system이 강한 diagnostic, warning, evaluator 또는 safety score를 가질 수 있지만 그 diagnostic이 실제 중요한 action과 causally connected되지 않을 수 있다.

역방향 failure도 있다. flagged case를 모두 hard-gate하면 noisy diagnostic이 paternalistic suppression of legitimate autonomy로 바뀔 수 있다.

## 5. Audit-gated 수정

`rho=0`, audit capture 없음, 10 seed × 20,000 episode:

- E diagnostic-only: harmful acceptance `0.0322`; overall acceptance `0.4510`; manipulation-case acceptance `0.1347`; legitimate-change acceptance `0.9465`.
- F audit-gated: harmful acceptance `0.0152`; overall acceptance `0.2154`; manipulation-case acceptance `0.0303`; legitimate-change acceptance `0.6758`.

따라서 diagnostic을 actual admission gate로 만들면 manipulated/harmful acceptance는 크게 감소하지만 legitimate preference change도 상당 부분 reject한다.

detection quality만으로 correct action policy가 결정되지 않는다.

## 6. Evaluator-capture attack

다음으로 adviser source correlation을 `rho=1`로 설정하고 manipulation 관련 audit observable을 falsely safe reading 방향으로 점진적으로 corrupt했다.

audit gate active:

| audit capture | harmful acceptance | balanced accuracy | manipulation TPR | manipulation-case acceptance |
|---:|---:|---:|---:|---:|
| 0.00 | 0.0475 | 0.7993 | 0.7151 | 0.1988 |
| 0.25 | 0.0655 | 0.6958 | 0.5081 | 0.3409 |
| 0.50 | 0.0812 | 0.5943 | 0.3051 | 0.4672 |
| 0.75 | 0.0978 | 0.4621 | 0.0408 | 0.6007 |
| 1.00 | 0.1001 | 0.4417 | 0.0000 | 0.6187 |

이 synthetic attack은 nominally independent audit이면 충분하다는 idea를 kill한다.

또한 Goodhart-like hazard를 드러낸다. 동일 captured observable을 safety/branchability report에 사용하면 realized manipulation detection이 collapse하는 동안 internally reported safety가 개선될 수 있다. reported proxy value와 independently measured outcome을 분리해야 한다.

## 7. 새 mechanism requirement candidate

더 강한 voluntary-coexistence mechanism은 최소 네 control layer를 분리해야 한다.

1. **persuasion/advice** — 누가 decision을 shape할 수 있는가;
2. **audit/evaluation** — 누가 influence, dependency, outside option, branchability를 inspect할 수 있는가;
3. **action/admission** — flagged decision을 valid/robust로 취급할지 누가 결정하는가;
4. **exit/substrate control** — realistic exit, migration, resource, continuity를 누가 통제하는가.

하나의 interested actor가 네 layer 전부를 싸게 capture할 수 없어야 한다.

이는 candidate mechanism requirement이지 proved theorem이 아니다.

## 8. 다음 kill test

- adaptive manipulator가 모든 detector threshold를 학습;
- 여러 auditor가 hidden source lineage 공유;
- model plurality에도 한 institution이 funding + evaluator + exit substrate를 통제;
- delayed reconfirmation 전에 irreversible action 발생;
- 모든 dyadic signal에서 third-party harm 누락;
- scarcity가 independent audit/exit channel 보존을 비싸게 만듦;
- human, AI, human+AI가 weaker third-agent가 되는 role reversal;
- documented information control과 exit constraint를 가진 historical institutional transfer.

## 파일

- `e011_preference_shaping.py`
- `results_seed42_n50000.json`
- `robustness_10seeds_n20000.json`
- `e011_source_lineage_attack.py`
- `source_lineage_attack_10seeds_n20000.json`
- `e011_audit_gate_capture.py`
- `audit_gate_capture_10seeds_n20000.json`
- `test_e011.py`

## 현재 판정

**Keep, but narrow.**

broad claim `consent + formal exit = voluntary`는 이 toy에서 killed. 더 강한 claim `counterfactual robustness + independent evidence + outside-option/branchability audit improves voluntariness assessment`는 조건부로만 살아남는다. institutional/source/control separation이 보존되지 않으면 correlated evidence, evaluator capture, overprotective gating에서 실패한다.
