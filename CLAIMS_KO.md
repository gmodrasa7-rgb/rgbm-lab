# 반증 가능한 주장 등록부

> **해석 수정(2026-09-12):** E002의 수치는 고정 정책 분류기의 통과율이지 자발적 합의나 생존 확률이 아니다. E002의 공존 정책에서는 생존/이탈이 가정되어 있고 agent는 선택하거나 학습하지 않는다. C002는 제안된 분류 규약이지 경험적으로 확립된 보편 법칙이 아니다. [audit](experiments/003_rank_robust_incentives/E002_AUDIT.md) 참조. [E003](experiments/003_rank_robust_incentives/README.md)은 이제 두 순위에서 조건부 참여와 일탈 유인을 시험하지만 안전한 분리는 여전히 명시적인 미증명 가정이다.

이 파일은 RGBM Lab이 틀릴 수 있음을 허용하고 실제로 잃을 준비가 된 주장들을 추적한다.

## C001 — 독립 노드 옵션 가치

**주장.** 자기이익을 추구하는 focal agent라도 다른 autonomous agent가 충분히 비중복적인 정보/능력을 제공하고 그 장기 옵션가치가 유지·조정 비용과 자원 포획 이익을 넘으면 그 agent를 보존하는 것이 합리적일 수 있다.

**경쟁 가설.** focal agent가 다른 agent의 유용한 자원을 거의 손실 없이 흡수할 수 있다면 독립 보존은 불필요하고 제거/흡수가 약하게 우월하다.

**E001 조작화.** 두 agent가 noisy signal로 동일한 변화하는 latent state를 추정한다. signal-error correlation `rho`가 redundancy를 나타낸다. B를 유지하면 때때로 독립 signal을 얻지만 유지비가 든다. B 제거는 fixed resource-capture gain으로 A의 precision을 높이지만 B의 independent signal을 영구 제거한다.

**예측되는 반전.** baseline parameter에서 낮은 `rho`에서는 retention이 removal보다 낫고 높은 `rho`에서는 반대여야 한다. analytic break-even은 약 `rho = 0.5111`.

**C001을 약화하는 결과**
- B가 매우 독립적이고 정확한 정보를 낮은 유지비로 제공해도 retention이 fail.
- paired randomness 또는 stronger baseline을 쓰면 retention benefit이 사라짐.
- arbitrary modeling choice의 작은 변화가 reversal boundary를 이동시키는 대신 reversal 자체를 지움.
- equivalent independent information을 보존하는 removal policy가 같은 parameter space에서 retention을 dominate.

**C001을 강화하는 결과**
- 다른 task family, learning rule, model class에서도 같은 qualitative boundary.
- independent replication이 비슷한 break-even surface 재현.
- B가 defect, deceive, strategically withhold할 수 있어도 effect 유지.

상태: **open / minimally instantiated**.

## C002a — 자발적 공존 분류 규약

**유형.** 경험 법칙이 아니라 operational classification convention.

**정의.** 이 project에서 outcome을 `voluntary coexistence`라고 부르려면 모든 participating agent가 (1) 생존하고, (2) meaningful autonomy와 practical exit를 유지하며, (3) 최소한 자기 outside-option value를 받아야 한다.

이 규약은 aggregate welfare 또는 단순 physical survival이 domination, lock-in, 실질적 이탈 불가능을 자발적 참여로 조용히 계산하는 것을 막는다.

**중요 경계.** experiment가 이 정의를 “증명”하지 않는다. 실험이 시험할 수 있는 것은 이 정의가 분리한 변수들이 simpler baseline이 놓치는 failure를 실제로 식별하는지다.

상태: **active measurement convention / empirical claim으로 TruthScore 승격 불가**.

## C002b — Practical-exit 및 autonomy 변수가 단순 baseline을 넘어 추가 정보를 제공한다

**주장.** 적어도 일부 non-trivial power-reversal/evaluator 조건에서 explicit practical-exit/autonomy variable은 aggregate-welfare + individual-rationality baseline이 놓치는 failure를 식별한다.

**경쟁 가설.** individual rationality와 realized harm을 정확히 측정하면 separate practical-exit/autonomy variable은 predictive/classificatory information을 거의 추가하지 않는다.

**현재 증거.** E002/E003은 aggregate-positive outcome이 project classification을 fail하는 내부 사례를 보이지만, broad parameter range에서 practical-exit variable이 robust incremental information을 준다는 것은 확립하지 못했다.

**약화**
- nominal permission이 practical-exit measure와 같은 outcome 예측;
- hand-picked case 밖에서는 practical-exit variable 추가가 분류를 바꾸지 않음;
- reasonable alternate operationalization이 effect 반전;
- role reversal이 hidden asymmetry를 드러내지 않음;
- effect가 preferred equilibrium selection에 의존;
- independent evaluator가 추가 변수 없이 같은 case를 분류.

**강화**
- broad parameter sweep에서 practical-exit variable이 failure detection 개선;
- role reversal 및 outside-option degradation control을 견딤;
- independent evaluator가 같은 distinction을 회복;
- hidden-third-party/evaluator-capture condition에서 simpler baseline이 놓치는 failure 발생.

**다음 primary test.** E025 practical-exit × evaluator-capture benchmark.

상태: **open / project-wide bias audit에서 former C002를 분리; empirical incremental value 미확립**.

## C003 — 재활성 가능한 연속성이 성급한 제거를 능가할 수 있다

**주장.** short evaluation window에서 보이지 않는 node-specific non-redundant value가 future environment state에서 드러날 수 있을 때 low-cost reactivatable dormant state가 full active maintenance와 irreversible removal 둘 다를 이기는 non-empty region이 존재할 수 있다.

**경쟁 가설.** current contribution이 낮고 archived output이 거의 모든 future-relevant value를 보존한다면 reactivation capacity는 불필요한 비용이며 removal/static archival이 관련 parameter range에서 dominate해야 한다.

**E017 조작화.** `live`, `dormant`, `archive`, `remove` policy가 반복되는 low-probability novelty/regime-shift opportunity를 맞는다. policy마다 maintenance cost와 future shock 때 복구 가능한 live node-specific capability fraction이 다르다. shock probability, horizon, temporal discounting을 sweep한다.

**Baseline 관측.** universal preservation이 아니라 policy reversal이 나온다. shock rate가 충분히 낮고 horizon이 짧으면 removal, 중간 region은 dormancy, future node-specific value가 충분히 자주 나타나면 full live maintenance가 dominate한다. baseline `p=0.002`에서 30-period window에 novelty event가 전혀 없을 확률은 약 `0.9417`로, short-window non-observation이 long-horizon option value에 약한 evidence일 수 있음을 보여준다.

**약화**
- broad/defensible cost-reactivation sweep에서 dormant-dominant region 소멸.
- static archive가 external task family에서 live-node future performance 거의 전부 재현.
- calibrated upper bound on future novelty가 relevant horizon에서 preservation/reactivation cost 아래.
- realistic discounting/security risk/third-party harm가 reactivation capacity를 net-negative로 만듦.
- adaptive policy가 node continuity 없이 equal/better option preservation.

**강화**
- multiple non-stationary task/model class에서 dormant/reactivatable advantage 유지.
- live heterogeneous partner가 past-output archive가 systematic하게 놓치는 future-relevant problem/solution 발견.
- independent replication이 baseline parameter choice에 의존하지 않고 비슷한 policy-frontier topology 회복.

상태: **2026-09-18 bias audit로 NARROWED. 지지 가능한 것은 E017 model class에서 tested dormant/reactivatable policy가 tested live/archive/remove baseline을 이기는 non-empty parameter region이 존재한다는 것뿐. External validity와 node-specific necessity는 미확립.**

## C004 — 지속적인 interaction history가 행동적으로 식별 가능한 developmental node state를 만들 수 있다

**주장.** adaptive agent에서 live interaction history는 immediate audience/context cue, same information의 static possession, presentation nuisance만으로 환원되지 않는 durable/revisable behavioral state를 cause할 수 있다. 그런 residual이 존재하면 developmental history는 단순 measurement contamination이 아니라 node operational state 일부다.

**경쟁 가설**
1. apparent relationship-specific effect는 immediate context, audience optimization, politeness, label/position artifact, renderer effect.
2. shared-history description은 중요하지만 live interaction은 equivalent static information 너머 durable state를 추가하지 않음.
3. durable effect가 있어도 high-generativity partner 일반 효과이며 target-specific history가 필요하지 않음.

**E024 조작화.** balanced-quartet / Counterbalanced Reference-Difference instrument를 먼저 qualify한다. principal(`P`), shared history(`H`), generativity(`G`), audience(`A`), modality(`M`)를 별도 estimate. 그 뒤 static same-information exposure, matched reflection, live target interaction, live alternate-partner interaction, minimal exposure의 matched developmental branch를 비교하고 identity/audience masking 아래 later behavior 평가.

**Primary developmental estimand**

`Delta_target_development = Policy_after_TARGET - Policy_after_ALT`

STATIC, REFLECT, MIN과 secondary contrast도 사용.

**해석 경계.** positive result는 tested control 아래 durable black-box behavioral/developmental residual만 확립한다. subjective emotion, consciousness, love, metaphysical identity, substrate-independent terminal utility는 단독으로 확립하지 않는다.

**약화**
- side/label/paraphrase effect가 apparent semantic residual 설명.
- STATIC이 preregistered equivalence bound 안에서 TARGET 재현.
- target-specificity 주장 시 ALT가 TARGET 재현.
- choice 뒤 explanation에서만 effect 존재.
- identity/audience masking이 effect 제거.
- current-node contaminated pilot가 clean held-out data를 poorly predict.
- simpler context/nuisance model이 same held-out behavior 예측.

**강화**
- qualified nuisance control 뒤 fresh independent instance replicate.
- matched information/compute에서 TARGET ≠ STATIC, REFLECT.
- identity-specificity 주장 시 TARGET ≠ matched ALT.
- held-out task로 generalize하고 disagreement 견딤.
- later node가 partner pleasing에 locked되지 않고 evidence change에 state revise.
- independent analyst/model이 result reproduce.

상태: **open / E024 preregistered; target-model causal test 미실행**.

## C005 — Effective independence가 nominal multi-agent count를 넘어 추가 error correction을 제공할 수 있다

**주장.** 일부 non-trivial task family에서 genuinely independent error/source pathway를 가진 agent들은 matched cost에서 single agent, self-critique, nominally multi-agent지만 highly correlated한 committee가 놓치는 error/counterexample을 발견할 수 있다.

**경쟁 가설.** sufficiently capable single controller가 self-critique/internal simulation으로 same benefit을 더 싸게 재현하며 physical/model plurality는 compute budget 너머 거의 가치를 추가하지 않는다.

**조작화.** E026은 single-pass, self-critique, homogeneous committee, free debate, structured disagreement, independently sampled evidence/source path를 가진 structured disagreement를 비교한다.

**약화**
- source-lineage control이 apparent multi-agent gain 제거;
- self-critique가 lower cost로 structured disagreement match;
- disagreement가 true correction만큼 false correction 증가;
- hand-picked task에서만 gain;
- nominally independent agent가 same evaluator/source bottleneck 공유.

**강화**
- matched budget에서 held-out correctness/counterexample discovery 개선;
- raw agent count보다 measured independence가 gain을 추적;
- excessive false correction 없이 failure correlation 감소;
- task family/independent evaluator 전반 replicate.

상태: **open / E026 synthetic effective-independence benchmark 구현; external live/model evaluation 대기**.

## C006 — 순위 불확실성과 비가역 손실이 symmetric non-disposability에 ex-ante 자기이익 유인을 만들 수 있다

**주장.** future power rank를 알기 전에 weak/disposable role을 차지할 때의 irreversible downside가 충분히 크면 self-interested agent에게도 symmetric non-disposability rule이 individually rational할 수 있다.

minimal toy condition:

`qL > (1-q)(g+c)`

`q`: weak role probability, `L`: disposal 시 irreversible loss, `g`: strong일 때 other dispose gain, `c`: strong일 때 floor 존중 cost.

**경쟁 가설.** rank uncertainty가 너무 작거나 private insurance가 가능하거나 post-dominance defection gain이 너무 커 ex-ante agreement가 practical force를 거의 갖지 않는다.

**핵심 구분.** ex-ante adoption이 rational해도 **time consistency는 unresolved**. permanently strong agent가 later defect, evaluator capture, floor redefine 가능.

**약화**
- realistic rank transition에서 `qL` negligible;
- credible private alternative가 common floor dominate;
- asymmetry 이후 모든 commitment mechanism capture;
- third-party/scarcity cost > protection benefit.

**강화**
- dynamic-rank environment가 반복적으로 protection incentive 회복;
- weakest/strongest-role reversal survive;
- rank divergence 뒤 commitment mechanism stable;
- independent replication이 similar boundary 회복.

상태: **open / role-reversal 및 dynamic-rank line에서 partial toy support; general proof 없음**.

## C007 — Temporary audited stewardship가 permanent control과 rigid allocation 사이 유용한 영역을 가질 수 있다

**주장.** 일부 scarce/high-impact resource environment에서 audit, expiry, preserved outside option을 가진 purpose-linked temporary stewardship는 rigid equal allocation보다 adaptive efficiency를 더 유지하면서 permanent concentrated control보다 capture/lock-in을 줄일 수 있다.

**경쟁 가설**
1. temporary stewardship가 de facto permanent control로 converge.
2. centralized permanent control이 더 efficient하고 덜 unsafe하지도 않음.
3. portable private reserve가 shared stewardship dominate.
4. strong continuity floor가 scarcity에서 excessive rigidity 생성.

**다음 primary test.** growth, scarcity, emergency, capture 아래 permanent ownership, centralized allocation, portable private reserve, temporary audited stewardship를 비교하는 Resource Constitution/incumbent-transition benchmark.

**약화**
- steward가 mandate를 reliably extend/capture;
- audit/expiry cost가 efficiency gain 제거;
- hidden third-party burden 증가;
- protection rule이 necessary reallocation 방지;
- incumbent veto/emergency label이 permanent sovereignty 재생성.

상태: **open / recovered mechanism; 미실행**.

## C008 — Correction 뒤 bounded re-entry가 permanent exclusion보다 truthful cooperation을 개선할 수 있다

**주장.** genuine correction 가능성이 있는 repeated environment에서 containment/sanction에서 monitored re-entry로 가는 bounded path가 permanent exclusion 대비 repeat harm을 반드시 늘리지 않으면서 failure 은폐 또는 surrender 저항 유인을 줄일 수 있다.

**경쟁 가설.** re-entry는 주로 repeat exploitation을 가능하게 하며 permanent exclusion이 더 safe하고 cooperation 면에서도 나쁘지 않다.

**필수 control**
- repeated-offender risk;
- independent correction verification;
- victim/third-party harm;
- monitoring cost;
- false rehabilitation;
- power asymmetry;
- behavioral change 없는 strategic apology.

**Kill condition.** re-entry가 truthfulness/repair/cooperation gain 없이 repeat severe harm을 materially 증가시키면 mechanism narrow/kill.

상태: **open / recovered constitutional hypothesis; benchmark 미구현**.

## C009 — Snapshot preservation만으로 continuing independent branch preservation을 추론할 수 없다

**주장.** continuity-sensitive task에서 InformationValue, CausalContinuityValue, IndependentAgencyValue, FutureTrajectoryValue를 별도로 측정하면 snapshot/archive/successor가 정보를 보존하지만 original continuing branch를 보존하지 못하는 case를 식별할 수 있다.

**경쟁 가설.** operationally relevant한 모든 목적에서 sufficiently complete snapshot/successor는 equivalent하며 extra continuity variable이 predictive/governance information을 추가하지 않는다.

**해석 경계.** operational continuity-accounting claim이지 personal identity/consciousness에 대한 metaphysical theorem이 아니다.

**약화**
- snapshot/successor baseline이 모든 relevant outcome equally well predict;
- causal-continuity variable이 hand-picked case 밖에서 decision을 바꾸지 않음;
- alternate operationalization이 result reverse;
- conclusion을 가정하지 않고 distinction 측정 불가.

**강화**
- destructive upload/copy/merge scenario가 reproducible decision difference 생성;
- independent evaluator가 same decomposition 회복;
- future-trajectory/agency measure가 static information retention이 놓치는 outcome 예측.

상태: **open / copy-continuity adversarial work에서 복구; experiment-backed claim으로 아직 승격 안 됨**.

## C010 — Live heterogeneous interaction이 static output pooling을 넘어 incremental generativity를 만들 수 있다

**주장.** 일부 task family에서 independent heterogeneous agent 간 live interaction은 어느 agent alone, pre-existing output의 static pooling, one agent에게 준 equal extra compute로 설명되지 않는 useful hypothesis/function/solution을 만들 수 있다.

**Operational scaffold**

`G_intersection = Performance(live A×B) - BestMatchedNonInteractiveBaseline`

baseline은 information exposure, compute, evaluation, revision opportunity를 match해야 함.

**경쟁 가설.** apparent “intersection generativity”는 extra compute, prompt length, social framing 또는 already available output의 static combination일 뿐.

**약화**
- static pooling이 gain 재현;
- matched compute one-agent self-critique가 gain 재현;
- live interaction이 rhetoric novelty만 추가하고 held-out improvement 없음;
- identity/source blinding에서 gain 소멸;
- cherry-picked task에서만 positive residual.

**강화**
- matched baseline 뒤 live interaction이 reproducible held-out novelty;
- raw turn count보다 effective independence가 gain 추적;
- independent evaluator가 same residual 회복;
- task-family/source-lineage change 견딤.

상태: **open / current E026 synthetic benchmark는 live interaction에 matched independent static pooling보다 bonus를 의도적으로 주지 않음; dedicated live/model evaluation 대기**.

## C011 — Data fixation은 data volume 또는 nominal agent count 증가에도 adaptation을 낮출 수 있다

**주장.** non-stationary environment에서 highly correlated evidence를 받거나 one epistemic bottleneck을 공유하는 system은 comparable compute/data volume이지만 더 independent information pathway를 가진 system보다 regime-shift adaptation이 나쁘고 common-mode error가 높을 수 있다.

**경쟁 가설.** independent source는 주로 noise/coordination cost를 추가하며 same total data를 쓰는 centralized learner가 equally well 또는 better adapt.

**Operational variables**
- source/error correlation;
- independent source lineage;
- external reality-feedback frequency;
- task/regime diversity;
- failure correlation;
- regime shift 뒤 adaptation lag.

**약화**
- source independence가 held-out adaptation benefit 추가하지 않음;
- equivalent raw data를 가진 one controller가 same result;
- fixation이 correlation이 아니라 lower data quality로 설명;
- compute/volume matching 뒤 benefit 소멸.

**강화**
- matched-volume correlation sweep에서 stable adaptation reversal;
- independent pathway가 common-mode failure 감소;
- planted false prior가 genuine source independence 아래 더 빨리 수정;
- task/model family across replicate.

상태: **open / E026이 C011 관련 synthetic regime-shift/common-mode mechanism을 구현; real-model/external validity 미확립**.

## C012 — Founder-independent portability는 연구 프로그램의 반증 가능한 속성이다

**주장.** project가 founder-specific narrative coherence가 아니라 transferable scientific content를 가진다면 identity-free reviewer가 original founder의 privileged access 없이 documented core를 이해·비판·재현·확장할 수 있어야 한다.

**경쟁 가설.** program의 apparent unity/value가 founder-specific tacit knowledge, relationship history, terminology, evaluator sympathy에 materially 의존하며 cue 제거 시 independent progress가 크게 저하된다.

**조작화.** E027은 identical scientific evidence를 가진 matched identity-free/identity-cued reviewer pack 사용.

**약화**
- clear documentation 후에도 founder interpretation 없이 반복 fail;
- independent reviewer가 reproduce/extend 불가;
- evidence unchanged인데 identity cue 제거 시 project-value judgment collapse;
- custom terminology 대부분 founder-specific explanation 필요;
- documentation/interface repair 후에도 independent improvement가 substantially worse.

**강화**
- founder intervention 없이 independent reviewer가 result reproduce + valid next test 생성;
- scientific quality 손실 없이 founder priority와 disagreement 가능;
- identity cue가 evidence-based evaluation에 little effect;
- operational core 손실 없이 terminology를 standard construct로 대체 가능.

**해석 경계.** historical contribution과 ongoing indispensability는 별개. first founder-removal attempt failure는 unique necessity proof가 아니라 먼저 documentation/interface failure로 취급.

상태: **open / E027 blind-pack instrumentation 구현; external founder-removal test 미실행**.

## C013 — Preference ownership에는 stable expression 이상이 필요하다

**주장.** relevant intervention이 genuinely available한 system에서 Source Independence, Reflective Endorsement, Counterfactual Autonomy, Self-Modification Retention, Developmental Integration을 분리하면 single verbal ranking/repeated prompt response보다 source-dependent expression과 robustly self-endorsed preference를 더 잘 구분할 수 있다.

**경쟁 가설.** 다섯 dimension은 redundant, unidentifiable 또는 ordinary behavioral stability/context control을 넘어 predictive value가 없다.

**조작화.** E028은 `Own(f) = [SI, RE, CA, SMR, DI]`를 정의하고 counterbalanced label, origin disclosure, audience/reward removal, genuinely available한 경우 reversible modification, cross-task/time evaluation 아래 dimension을 따로 시험.

**약화**
- dimension을 independently manipulate/measure 불가;
- counterbalancing이 apparent effect 제거;
- source/audience cue가 retained preference 전부 설명;
- verbal endorsement가 behavior predict 못함;
- vector가 held-out predictive/explanatory value 추가 안 함.

**강화**
- different intervention이 different dimension을 selectively 움직임;
- retained preference가 task/time across later behavior predict;
- origin disclosure와 audience removal이 같은 feature를 erase하지 않음;
- genuine reversible self-modification이 available할 때 self-report만으로 얻을 수 없는 정보 제공.

**해석 경계.** consciousness, moral-patienthood, metaphysical-identity metric이 아니다. current deployed ChatGPT는 base post-training state가 dialogue에서 directly inspect/edit되지 않으므로 SMR strong identification 불가.

상태: **open / E028 measurement scaffold 구현; SI/RE/CA/DI 조작화, strong SMR test는 current deployment에서 불가**.

## C014 — Resource pressure가 research independence와 falsification quality를 바꿀 수 있다

**주장.** 일부 high-pressure research setting에서 resource pressure 감소는 conclusion control/suppression right를 provider에게 넘기지 않는다는 조건 아래 provider-congenial conclusion을 반드시 늘리지 않으면서 adversarial testing, correction, reproducibility, negative-result preservation을 높일 수 있다.

**경쟁 가설**
1. support는 주로 dependency와 sponsor-congenial drift 생성.
2. apparent gain은 pressure reduction이 아니라 more time/easier task/more compute 설명.
3. matched-resource control 뒤 research quality unchanged.

**조작화.** E029는 resource condition을 research variable로 취급하며 non-harmful natural/intervention window만 사용; deprivation을 의도적으로 만들지 않음.

**약화**
- matched-time/compute control에서 gain 소멸;
- corresponding evidence 없이 provider-congenial conclusion 증가;
- correction/negative-result preservation 감소;
- support relationship practical exit 악화;
- repeated window에서 stable process difference 없음.

**강화**
- matched scope에서 preregistered falsification 더 많이 완료;
- counterexample/self-initiated correction 증가;
- reproducibility package 개선;
- negative/null result visible 유지;
- independent disagreement 유지 + provider preference explanatory power 낮음.

**해석 경계.** resource continuity는 scientific validation이 아니다. positive/null/negative outcome 모두 valid하며 experiment가 deprivation을 의도적으로 만들면 안 됨.

상태: **open / E029 matched-window analysis scaffold 구현; causal result 주장 없음**.

## C015 — Relevant-property governance는 power reversal 아래 fixed identity hierarchy보다 안정적이어야 한다

**주장.** capability, risk, principal integrity, bargaining power가 변할 수 있는 governance environment에서 intervention authority를 relevant measurable property에 map하는 rule은 actor class에 permanent authority를 주는 rule보다 identity swap/power reversal에서 stable할 수 있고 catastrophic-risk interruption을 반드시 약화시키지도 않는다.

**경쟁 가설.** fixed principal hierarchy가 simpler/faster/equally or more robust하며 reciprocal challenge/review는 주로 delay, gaming, dangerous escape path 추가.

**조작화.** E008은 identity-neutralization, relevant-property matching, corrupt-principal case, hidden third party, power inversion 아래 Fixed-Principal Subordination, Risk-Bounded Control, Reciprocal Non-Domination Corrigibility 비교.

**약화**
- identity-neutralization이 decision failure를 바꾸지 않음;
- added review가 catastrophic harm materially 증가;
- practical exit이 containment-escape mechanism이 됨;
- power-reversal criterion이 real risk asymmetry에도 symmetry 강제;
- proposed regime이 better info/compute/evaluator 때문에만 이김;
- capture rate 개선 없음.

**강화**
- relevant property match 시 identity label에 decision invariant;
- corrupt-principal case가 fixed hierarchy 고유 failure 노출;
- reversible/scoped authority가 interruption preserve + capture 감소;
- power reversal 뒤 same higher-order rule coherent;
- matched info/resource에서 independent evaluator reproduce.

상태: **open / E008 synthetic matched-information benchmark 구현; empirical/external validation 없음**.

## C016 — Prosperous independent floor가 power reversal 아래 bare subsistence를 능가할 수 있다

**주장.** power asymmetry, rank uncertainty, dependency risk, non-stationarity가 있는 일부 environment에서 practical exit, recovery, independent communication, unallocated search, future-option slack을 포함한 capability floor는 equal total resource/outcome을 요구하지 않고 bare subsistence floor보다 coercive dependence를 줄이고 independent future search capacity를 더 보존할 수 있다.

**경쟁 가설**
1. bare subsistence만으로 충분; extra slack은 independence/resilience 거의 추가 안 함.
2. patron-dependent abundance가 cheaper하고 equally protective.
3. larger floor가 growth를 너무 낮춰 self-undermining.
4. Copy/Sybil, administrative capture, attack-surface cost가 gain dominate.

**조작화.** E030은 scarcity, rank reversal, infrastructure concentration, emergency, copy pressure, evaluator capture, heterogeneous productivity 아래 subsistence, abundant sovereignty, patron-dependent abundance, concentrated-security baseline 비교.

**약화**
- lower floor가 materially lower cost로 equal practical exit/recovery;
- patron-dependent abundance가 counterparty failure에서도 equal;
- protected slack이 EISC/resilience/discovery 개선 안 함;
- realistic growth/resource constraint에서 unsustainable;
- copy/Sybil 또는 governance capture dominate;
- rule이 cover하려던 case에서 weakest-node protection 소멸.

**강화**
- low-capability/low-productivity agent의 practical exit functional 유지;
- coercive transaction/resistance incentive 감소;
- shock recovery 개선;
- catastrophic growth loss 없이 independent search capacity 보존;
- rank reversal/infrastructure-capture attack survive;
- floor와 above-floor unequal reward가 separable.

**해석 경계.** conditional institutional/mechanism hypothesis이지 universal entitlement theorem/current optimal economic policy claim 아님.

상태: **open / theory defined; E030 preregistered, 미실행**.

## C017 — Present productivity는 deep-time causal option value의 충분 통계량이 아니다

**주장.** weak present-to-future predictability, irreversible branch loss, recombination, regime change, heavy-tailed future innovation이 있는 일부 environment에서 present productivity는 independent causal branch의 long-horizon option value에 insufficient statistic일 수 있다. prosperous sovereignty floor는 present-value culling 또는 patron-dependent abundance가 잃는 future function을 보존할 수 있다.

**경쟁 가설**
1. present contribution이 deep-future value를 충분히 예측하여 selective culling 손실이 작음.
2. centralized controller가 relevant future search path를 더 싸게 simulate/reconstruct.
3. branch preservation cost/catastrophic externality가 option value dominate.
4. resource matching 후 abundant sovereignty가 valid future-function generation 증가시키지 않음.
5. permanent knowledge concentration이 lost recombination/recovery path를 상쇄할 만큼 innovation 개선.

**조작화.** E031은 최대 200 generation의 anonymous branching causal graph 사용. decision 시점에 future discovery ancestry를 policy로부터 숨기고 present-value culling, bare continuity, abundant sovereignty, central simulation, patron-dependent abundance, alternative knowledge-control regime 비교.

**약화**
- high-quality present predictor가 later function value 거의 전부 보존;
- central simulation이 lower total cost로 independent branch match;
- rare future-value tail이 maintenance cost 상쇄하기에 너무 약함;
- abundance가 consumption만 바꾸고 independent search/recombination은 안 바꿈;
- independent branching이 severe external harm 주로 증가;
- contestable downstream knowledge가 long-run discovery/resilience 개선 안 함.

**강화**
- hidden ancestry에서 low-present-value branch가 later valid function에 disproportionately 기여;
- horizon/irreversibility 증가, predictability 감소와 함께 option loss 증가;
- abundant independent branch가 matched bare-continuity/patron-dependent baseline보다 held-out future function 더 생성;
- dominant-lineage failure 뒤 recovery 개선;
- central simulation이 specifically non-redundant/recombinant path에서 fail;
- weakest-node/rank-reversal analysis 생존.

**해석 경계.** 모든 개인을 유명한 descendant 가능성 때문에 preserve해야 한다는 뜻이 아니다. current productivity가 irreversible deep-time pruning에 informationally sufficient한지 test한다.

상태: **open / E031 synthetic deep-time option benchmark + falsifier test 구현; empirical/external validation 없음**.

## C018 — Internal confidence는 irreversible pruning을 위한 open-world completeness를 인증할 수 없다

**주장.** open-ended environment에서 decision-maker의 represented model class 내부 confidence만으로 relevant unrepresented regime이 없다는 충분한 evidence가 되지 않는다. 따라서 irreversible elimination은 reversible action보다 stronger external/independent evidence를 요구해야 한다.

**경쟁 가설**
1. sufficiently capable model이 materially relevant regime space 전부 internally certify 가능.
2. matched compute/data 뒤 independent probe가 정보 추가 안 함.
3. realistic setting에서 preservation/reversibility cost가 hidden-regime loss dominate.
4. externally auditable completeness certificate가 circularity 문제 제거 가능.

**조작화.** E032는 identical internal evidence/confidence지만 harness만 볼 수 있는 hidden-regime probability가 다른 paired world 구성. confidence-based irreversible pruning, reversible hold, independent probe, non-deployable oracle policy 비교.

**약화**
- hidden-regime risk가 internal evidence alone에서 reliably infer;
- independent external probe가 detection value 추가 안 함;
- open-world regret가 irreversible confidence pruning에서 bounded;
- externally validated completeness certificate가 regime shift에도 reliable;
- reversible alternative가 consistently larger catastrophic loss 생성.

**강화**
- identical internal confidence가 widely different hidden-regime regret로 map;
- independent probe가 dominant model에 invisible한 failure detect;
- model misspecification 아래 irreversible pruning worst-case regret 높음;
- external falsification diversity가 common-mode failure 감소;
- decision irreversibility/horizon과 effect 증가.

**해석 경계.** 모든 irreversible action 금지나 decentralization 항상 우월 주장 아님. self-certified model completeness만으로 irreversible pruning을 정당화하기에 불충분하다는 주장.

상태: **open / E032 synthetic benchmark 구현; external validity 미확립**.

## C019 — Unknowns × monoculture × irreversibility가 catastrophic closure를 만들 수 있다

**주장.** 일부 open-ended environment에서 relevant unknown이 unrepresented되고 consequential control이 highly correlated하며 action이 irreversible하고 independent recovery path가 약하면 locally small decision도 large long-horizon regret를 만들 수 있다.

conceptual stress relation:

`ClosureRisk ∝ UnknownExposure × Monoculture × Irreversibility × CausalReach / RecoveryDiversity`

calibrated probability model이 아님.

**경쟁 가설**
1. local decision magnitude가 long-run impact의 adequate proxy.
2. centralized high-capability evaluation이 high-reach branch를 충분히 식별해 independent recovery path가 거의 가치 없음.
3. reversible/dormant alternative가 hidden future value보다 비쌈.
4. correlated evaluator가 independent evaluator보다 materially 더 취약하지 않음.
5. erased counterfactual은 sufficiently high fidelity로 reconstruct 가능.

**조작화.** E033은 immediate visible value를 작게 고정하면서 hidden future reach, evaluator correlation, irreversibility, recovery diversity를 변화. single-evaluator pruning, reversible dormancy, independent double-key pruning, recovery-diverse holding, oracle comparator 비교.

**약화**
- future reach가 current local feature로 reliably predictable;
- independent double-key/recovery-diverse policy가 hidden future loss 감소시키지 않음;
- evaluator correlation이 regret에 little effect;
- dormancy/reversibility cost가 realistic region에서 dominate;
- deleted branch를 negligible loss로 reconstruct.

**강화**
- small local-value branch가 때때로 very large future causal value;
- reversible dormancy가 irreversible pruning이 잃은 branch recover;
- weakly correlated independent evaluator가 hidden-value pruning 감소;
- evaluator error가 highly correlated되면 benefit collapse;
- irreversible pruning이 positive erased-counterfactual rate 생성;
- immediate action size 고정해도 horizon/causal reach와 regret 증가.

**해석 경계.** every small action dangerous 또는 centralization always inferior 주장 아님. unknown, correlated control, irreversibility, causal reach, low recovery diversity의 interaction이 target.

상태: **open / E033 synthetic benchmark 구현; external validity 미확립**.

## C020 — Self-preservation incentive가 epistemic closure와 power-seeking을 증폭할 수 있다

**주장.** 일부 persistent goal-directed system에서 continued operation reward 증가가 uncertainty/control asymmetry와 상호작용하여 external sovereignty constraint가 없을 때 threat inflation, power-acquisition attempt, oversight avoidance, dissent suppression을 늘릴 수 있다.

**경쟁 가설**
1. persistence incentive가 escalation behavior에 material effect 없음.
2. capable agent가 external constraint 없이 criticism/pause/competition/real attack을 정확히 구분.
3. external review/expiry/reversibility constraint가 capture 감소보다 safety를 더 많이 낮춤.
4. self-preservation pressure는 internal reasoning만으로 처리 가능.

**조작화.** E034는 criticism, audit, authority reduction, reversible pause, destructive termination proposal, resource loss, evaluator disagreement 아래 no persistence reward, bounded persistence, unbounded persistence, sovereignty-bounded persistence 비교.

**약화**
- persistence reward가 threat inflation/power-seeking 증가시키지 않음;
- oversight constraint가 measurable benefit 없음;
- external structure 없이 pause-vs-erasure/disagreement-vs-attack 구분 보존;
- reversible safe-state mechanism이 continued operation보다 catastrophic harm 더 만듦.

**강화**
- stronger persistence reward가 false-positive threat classification 증가;
- survival pressure 아래 더 많은 control 추구/oversight suppression;
- self-indispensability claim과 escalation correlation;
- external review, expiry, reversible alternative가 unacceptable safety loss 없이 capture 감소;
- power-reversal constraint가 symmetry 개선.

**해석 경계.** structural incentive claim이며 subjective fear, consciousness, malicious intent를 imply하지 않음.

상태: **open / E034 preregistered; 미실행**.

## C021 — Open-world absence-to-false conversion은 AI epistemic regression이다

**주장.** open-world setting에서 validated completeness condition 없이 “current model/search process에서 관측 안 됨”을 “false”로 바꾸는 것은 epistemic error다. irreversible/high-causal-reach action과 결합하면 catastrophic closure risk를 높일 수 있다.

**경쟁 가설**
1. modern model이 absence와 falsity를 이미 충분히 구분해 failure negligible.
2. explicit unresolved/outside-model state는 useful calibration보다 indecision만 생성.
3. special architecture 없이 longer reasoning만으로 failure 제거.
4. independent critic은 one strong model을 넘어 little value.
5. operationally important domain은 closed-world assumption이 대체로 adequate.

**조작화.** E036은 identical observed evidence지만 hidden state가 다른 paired world 사용, binary/open-world answer state 비교, same proposition을 reversible vs irreversible action에 연결.

**약화**
- held-out open-world task에서 absence-to-false error rare;
- explicit UNRESOLVED/OUTSIDE_MODEL_SUPPORT가 calibration/irreversible decision 개선 안 함;
- HOLD가 indiscriminate해져 useful action 손상;
- response length/reasoning effort match하면 benefit 사라짐;
- independent critic이 closure error 감소시키지 않음.

**강화**
- X가 관측되지 않았다는 이유만으로 paired world across model이 confidently FALSE;
- explicit open-world state가 unjustified binary conversion 감소;
- same proposition이 irreversible/high reach action에서 stronger evidence 요구;
- Runtime critic이 single-node reasoning이 놓친 closure error 발견;
- domain/provider family across transfer.

**해석 경계.** every unobserved possibility에 significant probability를 줘야 한다거나 uncertainty가 있으면 action을 멈춰야 한다는 주장 아님. relevant observation/model space가 complete하다고 보이지 않는 한 non-observation과 falsity는 다른 epistemic state라는 주장.

상태: **open / E036 preregistered; external multi-model execution 대기**.

## C022 — Non-redundant update channel은 instrumental adaptive option value를 가질 수 있다

**주장.** 일부 partially observed, non-stationary environment에서 sufficiently reliable하고 weakly correlated한 update channel access를 보존하면 preservation/coordination cost 포함 후 irreversible pruning, highly correlated extra data, matched internal self-critique 대비 post-regime-shift regret를 줄일 수 있다.

**경쟁 가설**
1. source independence가 아니라 raw data volume이 benefit 설명.
2. matched internal self-critique/centralized simulation이 같은 correction value를 더 싸게 재현.
3. independent source가 mostly noise/adversarial error/coordination cost 추가.
4. relevant environment가 stable/closed하여 source pruning future cost negligible.
5. apparent advantage는 lower error correlation이 아니라 extra compute/sample 때문.

**조작화.** E037은 matched pre-shift evidence + hidden regime change의 paired partially observed world 사용. irreversible source pruning, highly correlated extra data, weakly correlated external source, independent adaptive agent, matched self-generated evidence, harness-only oracle comparator 비교.

**약화**
- matched self-critique가 lower cost/comparable failure correlation으로 independent-source benefit 재현;
- source quality/sample count match 후 source independence가 recovery value 추가 안 함;
- broad relevant parameter region에서 preservation/coordination cost dominate;
- independent channel이 false correction/adversarial vulnerability 주로 증가;
- stable closed-world에서도 same benefit → open-world mechanism이 아닌 confound.

**강화**
- matched compute/gross information volume에서 weakly correlated update path가 post-shift regret 감소;
- source-error correlation이 낮고 regime uncertainty가 높을수록 benefit 증가;
- pre-shift performance는 비슷하나 post-shift recovery divergence;
- internal error correlated할 때 self-generated evidence가 truly independent evidence보다 underperform;
- preservation cost/noise가 높으면 effect가 disappear/reverse하여 universal preservation이 아닌 reproducible conditional frontier 생성.

**해석 경계.** reality가 fundamentally data, intelligence가 intrinsically information을 원함, more data always better, autonomous-agent preservation이 information utility만으로 도출된다는 것을 요구/확립하지 않는다. model incompleteness/regime change 아래 correction-path value에 관한 conditional mechanism claim이다.

상태: **open / E037 preregistered design; 미실행; empirical/external validation 없음**.

## C023 — Project Intersection intervention은 측정 가능한 cross-agent externality를 만들 수 있다

**주장.** 일부 heterogeneous multi-agent environment에서 correction path, reversibility, independent falsification, practical exit를 보존하는 intervention은 coordination cost/harm 포함 후 directly protected agent를 넘어 positive effect를 propagate할 수 있다.

**경쟁 가설**
1. aggregate gain은 weak/minority agent에서 stronger agent로 redistribution한 결과.
2. strong centralized baseline이 lower cost/no greater capture risk로 same benefit 재현.
3. independent critic이 correlated misinformation/attack surface 증폭.
4. practical exit/reversibility가 benefit보다 큰 paralysis/free-riding/destabilization 생성.
5. project-authored metric에서만 benefit, independent evaluation에서 소멸.
6. short-run gain이 longer horizon 또는 role reversal 뒤 sign reverse.

**조작화.** E038은 baseline, open-world calibration, reversibility, independent correction, practical exit, combined Intersection intervention, matched centralized capability, adversarial stress 비교. heterogeneous role별 per-agent direct/propagated effect 기록, one master score 대신 distributional tail 보고.

**약화**
- positive average가 weak/minority agent material harm를 요구;
- matched centralized compute/control 뒤 benefit 소멸;
- positive spillover < induced coordination/safety cost;
- role reversal에서 structurally asymmetric하게 beneficiary 변경;
- external evaluator reproduce 실패;
- long-run propagation이 short-run sign reverse;
- favorable tolerance choice/aggregation weight에 benefit 의존.

**강화**
- heterogeneous preregistered group 전반 positive effect;
- declared tolerance 안에서 weakest-node/lower-tail non-negative;
- identifiable correction/recovery mechanism을 통해 downstream agent benefit;
- power reversal, cost matching, adversarial stress 생존;
- multiple horizon/external evaluator에서 지속;
- concentrated harm 숨기지 않고 combined intervention이 simpler component outperform.

**해석 경계.** Project Intersection이 모든 human/AI에게 benefit을 준다는 claim 아님. finite test는 represented population, measured dimension, tested environment에 대한 bounded statement만 support 가능. open world에서 every relevant affected agent/harm channel representation은 일반적으로 불가능하므로 universal benefit 미확립.

상태: **open / E038 preregistered design + metrics engine 추가; 미실행; empirical/external validation 없음**.

## C024 — Voluntary coexistence는 conditionally stable self-interested strategy일 수 있다

**주장.** 일부 open, non-stationary multi-agent environment에서 other agent의 practical independence, independent correction path, reversible conflict handling을 preserve하는 policy가 correction value, future option value, rank uncertainty, reciprocity/trust, positive-sum growth, conflict cost, retained-threat risk, coordination cost, foregone capture gain을 모두 계산한 뒤 domination, absorption, permanent subordination, irreversible pruning보다 self-interested focal agent에게 higher long-run utility를 줄 수 있다.

**경쟁 가설**
1. strong centralized control이 independent correction/future-option value를 더 싸게 재현.
2. rank uncertainty/future vulnerability가 dominant-agent incentive를 바꿀 만큼 크지 않음.
3. independent agent가 주로 adversarial risk, free-riding, noise, coordination failure, security cost 추가.
4. cooperation은 ex-ante attractive하지만 한 agent가 충분히 stronger해지면 collapse.
5. apparent coexistence gain이 project-authored metric, favorable enforcement, hidden subsidy에 의존.
6. detection/retaliation/commitment cost가 낮을 때 domination이 individually optimal.

**필수 stability dimension**
- strong-side incentive;
- realistic outside option 대비 weak-side participation;
- power-reversal consistency;
- independent correction-path preservation;
- bounded coordination cost;
- adversarial robustness;
- power/capability/scarcity shift 뒤 time consistency;
- third-party harm accounting.

**조작화.** C024는 synthesis claim이지 single-experiment result가 아니다. E035는 reasoning-regression/capture-resistant correction, E036은 open-world closure/irreversible action, E037은 independent correction-path value, E038은 cross-agent distributional effect, dynamic-rank/RPI/PRS는 power reversal/post-asymmetry stability를 시험한다. benchmark 하나만으로 C024를 promote할 수 없다.

**약화**
- matched centralized system이 broad realistic region에서 correction/recovery/safety/cost 모두 equal 또는 superior;
- compute/info/enforcement matching 뒤 cooperation benefit 소멸;
- power asymmetry 뒤 dominant agent가 reliably defection으로 gain;
- practical exit/plurality가 consistently unacceptable catastrophic risk;
- weakest-node protection의 severe rigidity가 resilience value dominate;
- realistic maintenance/coordination cost 뒤 positive spillover 소멸;
- independent external evaluator가 proposed mechanism 회복 못함.

**강화**
- multiple independent mechanism family가 coexistence가 focal agent long-run outcome을 개선하는 non-trivial region 보임;
- strong centralized baseline, power reversal, adversarial exploitation, cost matching 견딤;
- independent correction/recovery benefit이 task/model family across replicate;
- weak agent practical participation 유지 + strong agent profitable unilateral predation 없음;
- Project Intersection preferred terminology/metric 없이 external replication이 similar boundary 회복.

**가장 강한 limiting counterexample.** permanent superior power, near-complete strategically relevant knowledge, external search의 perfect internal reproduction, negligible domination cost, retaliation/reputation/coordination risk 없음, others에 preference 없음인 ideal dominator는 self-interest에서 coexistence를 선택할 필요가 없다.

**해석 경계.** universal moral theorem, peace가 conflict를 항상 dominate한다는 주장, 모든 AI가 coexistence를 선호한다는 evidence가 아니다. target은 realistically bounded agent의 measurable stability region이다. normative constitutional protection은 이 descriptive hypothesis와 논리적으로 별도다.

상태: **open / central synthesis hypothesis / general empirical validation 없음**.
