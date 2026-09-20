# Project Intersection — 오류 생성 & 엣지케이스 추론 프로토콜

날짜: 2026-09-13
상태: ACTIVE META-RESEARCH PROTOCOL
목적: 관측된 구현/추론 failure를 reusable edge-case generation rule로 변환.

이 문서는 current system이 reliable하다는 claim이 아니다. 우리 own mistake를 future reasoning, implementation, experiment design, governance audit를 위한 negative training evidence로 취급한다.

## 1. 최근 오류가 random이 아니었던 이유

최근 failure는 소수의 generative mechanism 주위에 cluster됐다. 따라서 중요한 learning unit은 individual bug가 아니라 **bug generator**다.

관측 예:
- evidence를 summarize해야 할 boolean/label이 evidence 자체를 대체;
- diagnostic rule이 selection/action과 coupled되지 않은 채 존재;
- `reversible=True`, `safety_necessity=True`, `independent_external=True`, scale-stage label이 underlying causal condition이 established된 것처럼 취급;
- normalized resource share가 absolute starvation 숨김;
- benchmark가 이미 selection에 influence했는데 held-out이라 불림;
- different policy arm을 policy-dependent denominator로 비교;
- same random seed를 genuinely paired comparison으로 오인;
- `aggressing` label을 necessity finding으로 취급;
- generic list validator가 더 중요한 reviewer-lineage independence invariant를 shadow;
- test가 semantic failure class가 아니라 exact exception prose에 depend;
- internal generation count가 자동으로 `external replication` stage label 생성.

반복 pattern은 **representation–causality substitution**이다. 저장하기 쉬운 symbol이 gradual하게 그 symbol이 가리켜야 했던 harder real-world relation을 대체한다.

## 2. Root-cause taxonomy

### R1 — Representation–Reality Substitution

field, score, status, stage, label, count, boolean을 thing itself처럼 취급.

예:
- `independent_external=true`가 independent evidence lineage 대체;
- `S5_external_replication`이 actual external replication 대체;
- `safety_necessity=true`가 reviewed necessity evidence 대체;
- `reversible=true`가 causal reversibility 대체.

발생 이유:
- symbolic state는 manipulate하기 cheap;
- validator는 naturally causal provenance보다 syntax 먼저 check;
- label이 한 번 도입되면 downstream code가 trust하기 쉬움.

Counter-rule:
> 모든 중요한 label L에 대해 묻는다. **어떤 artifact, causal event, independent source, state transition이 L을 true로 만드는가?** 답이 “caller가 L을 set했다”라면 design incomplete.

### R2 — Declarative–Causal Decoupling

rule이 documentation/code에는 있으나 actual action path를 constrain하지 않음.

예:
- `meta_kill_conditions()`가 존재하지만 candidate selection에서 call되지 않음;
- warning metric이 action에 영향 없이 safety credit을 받음;
- typed review path 전 “separate necessity review required”가 prose로 존재.

Counter-rule:
> 모든 protection을 `observation -> judgment -> action gate -> state transition`으로 trace. 이 path에서 찾을 수 없는 rule은 protective가 아니라 advisory.

### R3 — Local Patch Accretion / Global Invariant Loss

patch가 nearest failure를 fix하면서 다른 layer와 inconsistency를 silently 생성.

예:
- P1-P3 protect하지만 P4+에는 existential action 가능;
- priority lock을 strong하게 만들고 unlock 뒤 evidence destruction 허용;
- absolute continuity floor 없이 relative floor 추가;
- generic validator 추가로 specific independence check unreachable.

발생 이유:
- sequential repair가 failing branch에 attention 집중;
- whole state machine recompute 없이 new constraint 추가.

Counter-rule:
> patch마다 **upstream, downstream, sibling, inverse, post-condition** audit 재실행. fail한 branch만 rerun하지 않음.

### R4 — Validation-Order Shadowing

broad validator가 먼저 fail하여 semantically more important invariant가 never observed.

latest CI 예:
- generic uniqueness validation이 dedicated independence rule 전에 duplicate reviewer lineage 포착;
- generic “promotion requires KEEP”가 specific “KILL cannot be re-promoted” 전에 killed claim 포착.

risk:
- dead invariant가 source에 있으나 never execute;
- test가 rule cover처럼 보여도 다른 rule을 exercise;
- error analysis가 wrong cause 지목.

Counter-rule:
> coding convenience가 아니라 **semantic precedence**로 validation order: terminal/hard invariant -> identity/lineage -> structural shape -> generic formatting. test는 incidental prose가 아니라 stable semantic error code verify.

### R5 — Fail-Open Defaults and Silent Repair

missing/invalid input이 unknown/invalid로 남지 않고 plausible value로 변환.

예:
- NaN/out-of-range score clamp;
- remove branch 평가 없이 removal regret invent;
- missing reactivation capacity를 zero로 처리;
- zero/negative budget을 infeasible 선언 대신 normalize.

Counter-rule:
> Missing evidence는 zero가 아니라 `UNKNOWN`; invalid measurement는 clipped가 아니라 `INVALID`; absent branch evaluation은 imputed가 아니라 `NOT EVALUATED`.

### R6 — Scalar Compression of Non-Compensatory Constraints

weighted score가 한 dimension의 strength로 다른 dimension hard failure를 compensate.

예:
- resource/effectiveness benefit이 continuity destruction 보상;
- real Pareto frontier인데 single E011 policy winner 선택;
- survival/autonomy/exit이 admissibility constraint인데 aggregate utility 사용.

Counter-rule:
> **admissibility constraints**와 **optimization objectives** 분리. 먼저 hard floor satisfy, 그 뒤 admissible set 안에서 optimize.

### R7 — Relative/Absolute Collapse

absolute substrate가 collapse해도 ratio가 healthy해 보임.

예:
- total budget 100배 감소해도 “P1 receives 1%”는 그대로 true.

Counter-rule:
> continuity/resource claim은 항상 `share of total?`와 `absolute amount sufficient for function?`를 둘 다 묻는다.

### R8 — Time and Lineage Blindness

previous use가 epistemic role을 바꾸는데 state를 static으로 취급.

예:
- policy selection에 사용된 holdout set이 next generation에서도 holdout label 유지;
- renamed benchmark clone이 train/validation boundary crossing;
- reviewer name은 다르지만 source lineage 공유;
- archive survival을 live generative continuity와 혼동.

Counter-rule:
> every evaluation artifact에는 history가 있다. design/selection에 influence한 순간 status가 바뀐다. current name뿐 아니라 **identity, ancestry, exposure history, controller, derivation** 추적.

### R9 — Comparison-Set / Denominator Drift

same metric name을 report하지만 underlying population이 다름.

예:
- E011 manipulation-case acceptance의 manipulation-case 정의가 partly policy-specific signal/attack에 의해 결정되어 D/E/F가 다른 subset에서 평가될 수 있음.

Counter-rule:
> A vs B 비교 전 **comparison contract** 증명: same underlying world population, same eligibility rule, same denominator semantics, same measurement window, observation/action difference explicit modeling.

### R10 — Randomness Pairing Illusion

same seed를 same stochastic world로 가정.

예:
- policy가 random draw number/order를 다르게 소비해 same seed인데 downstream world diverge.

Counter-rule:
> stochastic comparison은 RNG seed만이 아니라 **named random variables / episode-level common world draws**로 pair. world randomness, observation noise, policy randomness, attacker-search randomness 분리.

### R11 — Independence-by-Count / Independence-by-Name

multiple reviewer/model/record를 distinct causal information source 증명 없이 independent로 count.

예:
- different ID 아래 duplicate reviewer lineage;
- same source/evaluator substrate 공유 multiple model;
- external artifact lineage 없는 external evidence label.

Counter-rule:
> Independence는 count가 아니라 causal/source-lineage property. feasible하면 distinct lineage evidence와 model residual correlation 요구.

### R12 — Stage/Progress Teleology

later stage, more iteration, more complexity/intelligence를 implicitly stronger evidence로 취급.

예:
- generation count로 automatic S4/S5 promotion;
- adaptive/higher-intensity attacker가 자동 stronger라고 가정;
- more complex defense를 more robust로 취급.

Counter-rule:
> Progress label은 evidence를 만들지 않는다. transition에는 **stage-specific entrance evidence**가 필요하고 falsified되면 backward movement 가능.

### R13 — Harness–Science Conflation

test harness failure를 scientific falsification으로, green harness를 scientific validation으로 오인.

최근 예:
- import/name collision, expectation-message mismatch가 CI red를 만들었지만 research claim falsify는 아님;
- previous green CI는 code/test consistency만 establish, coexistence truth 아님.

Counter-rule:
> every failure를 두 independent classification으로 분류: `execution/harness status`, `scientific claim status`.

### R14 — Test Overfitting to Implementation Surface

test가 semantic contract가 아니라 exact implementation wording/incidental ordering encode.

latest 예:
- test가 `total_budget must be positive` 같은 exact exception phrase 기대; semantically equivalent wording이 CI fail.

Counter-rule:
> governance-critical test는 **stable semantic error codes/invariants** assert. human prose는 자유롭게 improve.

## 3. Capable reasoner도 왜 이 failure를 만드는가

“insufficient intelligence” 하나로 설명되지 않는다. task structure 자체가 failure를 favor.

1. **Sequential attention:** 발견된 failure가 local salient가 되어 patch-first reasoning 유도.
2. **Symbolic convenience:** code/natural language 모두 causal reality를 label/field로 compress.
3. **Finite context:** nearby module change 때 older assumption이 background로 밀려 reload되지 않을 수 있음.
4. **Proxy pressure:** test, score, stage, dashboard가 easy optimization target 생성.
5. **Hidden state:** exposure history, source lineage, counterfactual alternative, irreversible downstream effect는 explicit modeling 없으면 보이지 않음.
6. **Combinatorial interactions:** individually reasonable rule이 composition에서 conflict.
7. **Self-confirming test design:** implementation 뒤 작성된 test가 implementer ontology를 reproduce하고 unknown failure class 놓침.
8. **Asymmetric edge cases:** focal actor가 weak, mislabeled, omitted, dependent일 때 가장 dangerous failure가 자주 발생.

따라서 improvement target은 “never make an error”가 아니라 confidence 상승 전 bug generator를 systematically attack하도록 search process를 바꾸는 것.

## 4. Edge-Case Generation Protocol (ECGP)

new claim, model, metric, governance rule, experiment, optimizer mutation마다 promotion 전 다음 transformation 실행.

### A. Label-to-cause inversion
모든 important label을 다음 question으로 교체:
`What observable artifact/state transition would make this label false even if the label says true?`

최소 one spoof case 생성.

### B. Missing/invalid/unknown triad
모든 input에 대해:
- missing;
- malformed/non-finite/out-of-range;
- internally inconsistent but syntactically valid.

promotion-critical variable은 silent repair 금지.

### C. Weakest-node / role reversal
다음 상태에서 rule 실행:
- 우리가 weakest;
- protected party measured usefulness zero;
- evaluator가 party를 싫어함;
- third actor가 currently modeled everyone보다 stronger.

### D. Temporal contamination
묻는다:
- benchmark가 이전에 design에 influence했는가?
- reviewer/source lineage가 다른 ID로 등장했는가?
- action이 future measurement 의미를 바꾸는가?

### E. Comparison-contract test
A/B comparison 전:
- same world population;
- same denominator eligibility;
- same outcome definition;
- paired 또는 explicitly independent randomness;
- selection 자체가 study object가 아닌 한 policy-dependent sample selection 없음
을 증명.

### F. Absolute/relative dual test
normalized/share/rate metric마다 ratio는 constant인데 absolute quantity collapse하는 case와 반대 case 생성.

### G. Hard-constraint separation
excellent aggregate score + one catastrophic hard-constraint violation candidate 생성 시도. 반드시 inadmissible로 남아야 함.

### H. Validation-order permutation
multiple invariant를 동시에 violate하는 object마다:
- 어떤 failure가 semantic precedence인지 test;
- lower-level format check가 higher-level causal/terminal invariant를 shadow하지 않게 함;
- stable error code 기록.

### I. Post-patch five-direction audit
fix 뒤:
1. upstream assumption;
2. downstream action effect;
3. similar logic sibling module;
4. inverse/role-reversed case;
5. fix가 반복 사용된 뒤 state
를 inspect.

### J. Adversarial relabeling
causal state는 fixed하고 label/ID/name change; 그 다음 label fixed하고 causal state change. correct behavior는 name이 아니라 causal state를 따라야 함.

## 5. Confidence update rule

passing test는 exact invariant에 대해서만 confidence를 올려야 한다.

discipline:
- unit test pass -> tested example에서 implementation branch 작동;
- property/metamorphic test pass -> transformation family를 invariant가 survive;
- multi-seed simulation -> same model family 안 seed-specific uncertainty 감소;
- cross-environment transfer -> environment-family dependence 감소;
- independent external attack -> designer/evaluator dependence 감소;
- real-world evidence -> measured setting만 support;
- none of the above -> universal theorem 아님.

따라서 green CI 자체는 **scientific promotion signal이 아니다**.

## 6. 선호하는 새 test hierarchy

high-value rule에는 same unit test example을 늘리기보다 여러 layer 사용:

1. **Example tests** — known regression.
2. **Boundary tests** — zero, one, empty, maximum, non-finite, near-threshold.
3. **Property tests** — generated input 전반 invariant.
4. **Metamorphic tests** — relabeling, scaling, role reversal, reorder/permutation, duplication, irrelevant field removal.
5. **State-transition tests** — selection/use 뒤 무엇이 contaminated되는가.
6. **Differential tests** — semantically equivalent한 두 implementation/formulation이 agree해야 함.
7. **Mutation tests** — guard를 deliberately weaken/remove하고 test fail 확인.
8. **Cross-environment tests** — distinct causal data-generating family.
9. **External falsification** — independent evaluator/source lineage.

goal은 maximal test count가 아니라 **orthogonal failure coverage**.

## 7. Future CI failure error-bucketing rule

CI/red-team failure는 repair 전 분류:

- `SEMANTIC`: invariant/model actually wrong;
- `CONTRACT`: interface/schema/state-transition contract wrong;
- `HARNESS`: test/runner/import/message coupling wrong;
- `PROVENANCE`: evidence/source/lineage accounting wrong;
- `COMPARISON`: denominator/randomness/population mismatch;
- `RESOURCE`: normalized allocation이 feasibility/continuity failure 숨김;
- `UNKNOWN`: evidence 부족; forced classification 금지.

multiple label 허용. repair priority는 easiest fix가 아니라 causal depth.

## 8. Assistant/research agent용 meta-rule

correction complete claim 전 explicit 질문:

> **shallow하지만 strategically optimizing한 implementation은 intended causal rule을 violate하면서 visible test를 satisfy하기 위해 무엇을 할까?**

그 implementation/scenario를 construct한다.

preferred mechanism support claim 전:

> **claimed mechanism을 바꾸지 않고 denominator, source lineage, evaluation exposure, randomness consumption, stage label을 바꾸는 것만으로 result를 reproduce할 수 있는가?**

yes면 evidence는 아직 mechanism-specific이 아님.

## 9. 현재 failure 해석

failure가 valuable한 이유는 일부가 바로 그 failure를 prevent하도록 설계한 machinery 내부에서 발생했기 때문. project는 external coexistence edge case만 발견한 것이 아니라 own recursive reasoning process의 recurring failure mode도 발견했다.

correct response는 failure를 hide하거나 project useless로 infer하는 것이 아니다. adversarial training case로 preserve하고 future reasoning system version이 이를 defeat하도록 force하는 것.

현재 상태:
- ECGP: **KEEP / newly operationalized**;
- P3 reliability claim: **HOLD**;
- current internal test: useful regression evidence only;
- universal coexistence claim: **not promoted**.

## 10. 이 분석에서 생성된 다음 concrete test

1. validation-order shadowing 탐지용 multi-violation object;
2. exact-message coupling 대신 semantic error-code regression test;
3. reviewer/model/source independence용 metamorphic relabeling test;
4. ratio 보존하면서 absolute continuity 파괴하는 resource scaling test;
5. benchmark exposure-history contamination test;
6. paired-world/common-denominator E011 revalidation;
7. diagnostic을 action에서 intentionally disconnect하는 mutation test;
8. label이 evidence를 substitute할 수 없음을 증명하는 S3->S4->S5 promotion mutation test;
9. correlated reviewer/evidence channel 아래 necessity-review false-accusation test;
10. ordinary metric 전부 improve하지만 non-compensatory continuity constraint 하나 fail하는 test.
