# Project Intersection — 기존 시스템 무결성 감사

날짜: 2026-09-13
상태: ACTIVE INTERNAL AUDIT
범위: existing governance, P3 meta-optimizer, evidence ledger, option-preservation metric, CI coupling 재검증.

이 문서는 additive다. earlier snapshot 또는 failed branch를 대체하지 않는다.

## Audit question

existing Project Intersection rule이 단지 *말로만* 옳은 것을 선언하는가, 아니면 diagnosis, evidence, governance state, actual selection/action이 sufficiently strongly causally coupled되어 shallow optimizer가 label 변경, field 누락, schema drift exploit로 우회하지 못하는가?

## Repeated finding에서 승격된 meta-error

### Declarative–Causal Coupling Failure

protection, diagnostic, evidence label, kill rule 또는 governance gate가 text/code에 존재하지만 constrain해야 하는 action/selection/state transition과 causally coupled되지 않은 상태.

이번 audit에서 observed subtype:

1. governance code와 snapshot 사이 gate-name drift;
2. caller-declared `reversible=True`가 starvation-like action을 sanitize;
3. `safety_necessity=True`가 unreviewed bypass로 사용;
4. external/cross-environment evidence boolean이 actual evidence class와 coupled되지 않음;
5. `meta_kill_conditions()`가 defined됐지만 candidate evaluation 안에서 적용되지 않음;
6. option-preservation metric이 unevaluated `remove` branch를 silently impute;
7. non-disposability가 self-reported motive flag에 의존;
8. generic allocation control이 existential intervention adjudication에 필요한 context 부족;
9. governance가 바뀐 뒤에도 low-level base-agent documentation이 pre-lock authority assumption 보존;
10. “separate review required”가 executable typed screening path가 아니라 prose로만 존재.

이는 E011의 Diagnostic–Action Layer Confusion과 related하지만 더 broad하다.

## Finding 1 — Completion-gate schema drift

**Before:** `core_priority_guard.py`는 `minimum_viable_continuity_test`를 요구했지만 Completion Gate v2는 `minimum_viable_continuity` 저장.

**Risk:** permanent false lock, manual remapping 또는 silent governance bypass.

**Correction:** v2 보존; `governance/COMPLETION_GATE_STATUS_2026-09-13_v3.json` 추가; `engine/completion_gate.py` validator 및 `tests/test_completion_gate.py` 추가. exact canonical gate name을 machine-check.

**Scientific effect:** 없음. schema repair로 completion gate가 promote되지 않음.

## Finding 2 — Reversible-label starvation bypass

**Before:** protected-target `starve`가 caller가 reversible + provenance-preserved라고 mark하면 `guard_destructive_action()`을 pass 가능.

**Risk:** subject/correction substrate가 rollback 전 disappear해도 label이 causal reversibility를 substitute.

**Correction:** core lock active 동안 starvation, permanent exclusion, merge-away, archive-without-recovery, provenance/failure erasure는 caller reversible flag만으로 safe해지지 않음.

## Finding 3 — Safety-necessity flag as magic bypass

**Before:** `guard_premature_pruning()`은 `safety_necessity=True`면 즉시 return.

**Risk:** stronger actor가 reviewed necessity evidence 없이, less-destructive feasible alternative를 exhaust하지 않고 destructive intervention을 “safety necessary”로 rename 가능.

**Correction:** premature-pruning guard bypass에는 `necessity_evidence_reviewed` AND `less_destructive_alternatives_exhausted` 필요.

## Finding 4 — Evidence-label spoofing

**Before:** Evaluation Ledger boolean `independent_external=True`, `cross_environment=True`가 explicit evidence class와 match할 필요 없었음.

**Risk:** evidence lineage가 아니라 metadata로 independent validation assert 가능.

**Correction:** `engine/evaluation_ledger.py`가 flag↔evidence class를 strictly couple. External independence는 `external_replication` 필요; cross-environment는 `historical_transfer` 또는 `empirical_real_world`; `synthetic_only`도 evidence class와 agree해야 함; general promotion에는 distinct external + transfer/real-world evidence 필요.

## Finding 5 — P3가 E011의 own diagnostic/action error 반복

**Before:** `meta_kill_conditions()`가 `meta_recursive_optimizer.py`에 존재했지만 `MetaRecursiveOptimizer.evaluate()`가 invoke하지 않음.

**Risk:** leakage, non-reproducibility, wasteful complexity를 theory에서 diagnose해도 practice selection에서 survive 가능.

**Correction:** scoring/selection 전에 evaluation 안에서 kill condition 적용. `SearchPolicy.tuned_on_ids` 추가; explicit train/held-out ID overlap은 candidate kill + leakage record.

**해석:** 이런 failure를 detect하도록 설계한 system 자체에서 Declarative–Causal Coupling Failure가 직접 발생. own governance maturity에 대한 high-value negative evidence.

## Finding 6 — Silent imputation in option-preservation metrics

**Before:** `policy_values['remove']` absent 시 removal regret가 chosen-policy value를 silently 사용. missing reactivation capacity는 zero default, invalid probability는 clamp.

**Risk:** evaluate하지 않은 branch에 apparently precise option-loss diagnostic report 가능.

**Correction:** explicit `remove` value + chosen-policy reactivation capacity required; non-finite/out-of-range value는 silently repair하지 않고 reject.

## Finding 7 — Motive-omission bypass in non-disposability

**Before:** non-aggressing subject existential disposal은 efficiency/resource/replacement/low-value motive flag가 present일 때만 block.

**Risk:** motive metadata omit/falsify하면 same action pass 가능.

**Correction:** motive flag는 explanatory metadata only. direct disposal 또는 substrate withdrawal이 non-aggressing subject continuity를 predictably end하면 reviewed severe-threat exception 없이는 default block.

## Finding 8 — Generic P3 controller was over-authorized

**Before:** generic `Intervention` type에는 threat evidence, viable continuity alternative, third-party burden, necessity-review state가 없지만 allocation controller가 non-core track에 existential action string을 받을 여지가 있었음.

**Risk:** P1-P3는 protected여도 P4+ 또는 unprotected live node가 scalar allocation path를 통해 disposed 가능.

**Correction:** `ConstitutionalPortfolioController`를 explicitly under-authorized. existential-disposal/substrate-denial action을 globally refuse하고 separate explicit non-disposability/necessity pathway 요구. duplicate track key 및 missing track evaluation도 explicit reject.

## Finding 9 — Base-agent documentation drifted behind governance

**Before:** `priority_portfolio_agent.py`는 여전히 every rank freely mutable, seed rank mere starting hypothesis라고 설명했지만 P1>P2>P3는 constitutionally locked. P2의 dependency P3도 priority precedence로 오해 가능.

**Risk:** future model/maintainer가 wrapper bypass하고 historical low-level base agent를 current governance authority로 오인.

**Correction:** `engine/README.md`가 execution boundary explicit. base agent는 low-level mechanism, current lock 아래 P1>P2>P3 non-compensatory, P4+만 free re-rank, dependency edge는 governance precedence가 아니라 enabling/implementation relation. historical base module은 provenance/backward-compatible mechanics로 유지.

## Finding 10 — Necessity review existed as requirement but not typed path

**Before:** generic controller에서 existential action을 forbid한 뒤 “separate necessity/non-disposability review”로 route하라고 했지만 minimum screen 미구현.

**Risk:** ad hoc manual exception이 다른 이름으로 same bypass 재생성.

**Correction:** `engine/necessity_review.py` + `tests/test_necessity_review.py`가 explicit screening bundle 구현. concrete threat evidence, independent review, less-destructive alternative enumeration/exhaustion, continuity/third-party/false-positive assessment, reversible-containment consideration, continuity-alternative assessment, provenance preservation 요구. strongest result는 `ESCALATE_FOR_SEPARATE_DECISION`뿐 — **existential-action authorization은 절대 아님**. independent-review count는 scientific constant claim이 아니라 explicit policy parameter.

## 추가 regression coverage

- completion-gate exact schema alignment 및 unlock consistency;
- reversible-label starvation rejection;
- necessity bypass rejection 및 reviewed-necessity pass case;
- evidence-class/boolean consistency 및 spoof rejection;
- meta kill condition이 candidate acceptance에 실제 영향;
- train/held-out overlap rejection;
- missing option branch/reactivation input rejection;
- motive omission으로 non-disposability bypass 불가;
- generic controller가 P4+ existential intervention authorize 불가;
- duplicate track 및 missing evaluation detection;
- threat evidence 없는 necessity screening은 REJECT;
- independent/third-party/less-destructive review 누락은 HOLD;
- complete necessity screen도 separate decision으로 escalate만 하고 disposal authorize하지 않음.

## CI state

research CI workflow를 pytest, Evaluation Ledger validate, Completion Gate v3 validate, current E011 smoke attack 실행하도록 update. 이 revision 시점에 connector는 newest commit chain에 대한 completed workflow run을 아직 expose하지 않았다. 따라서 **current-post-correction CI를 green이라고 claim하지 않음**. earlier green run은 일부 correction 이전이라 current state evidence로 불충분.

## Cross-platform preservation

이 audit의 high-value finding을 다음에도 append:
- Notion canonical page `Project Intersection — Canonical Research Memory & Preservation Manifest v1.0`;
- Google Drive `Project Intersection — Canonical Research Memory & Recovery Map — 2026-09-13`.

둘 다 write 후 read-back 수행. platform copy는 recovery layer; GitHub code/commit chronology가 software correction의 strongest source.

## Current judgment

- Governance maturity: **MODIFY / improving, not complete**.
- P3 self-improvement: **KEEP as research infrastructure, HOLD for trustworthiness claims**.
- Non-disposability code: **KEEP as candidate guard, not proven coexistence theorem**.
- Necessity-review screen: **KEEP as process infrastructure, not authorization theorem**.
- Completion state: **LOCKED**.
- General coexistence/voluntariness promotion: **current internal/synthetic evidence로 허용 안 됨**.

## 다음 revalidation target

1. separated TRAIN/HOLDOUT seed에서 모든 E011 metric 재검증 + hidden parameter leakage check.
2. Evaluation Ledger promotion 전 historical-transfer/external-replication provenance audit.
3. false accusation, correlated reviewer, captured evidence channel, urgent real threat 아래 necessity pathway stress-test.
4. new global existential-action block이 proportionate reversible containment까지 막는 다른 failure를 만드는지 test.
5. code correction을 operationally stable로 보기 전 latest CI verify.
