# E027-B — Founder Marginal Contribution 실험 프로토콜 v0.1
### 2026-09-23
상태: **DESIGN / NOT EXECUTED / FOUNDER VALUE TEST**

## 질문

archive와 AI만 있을 때 대비, 사용자 개입이 실제로 검증 가능한 추가 오류발견/반례/실험설계 가치를 만드는가?

## 조건

A — Archive + AI only  
B — Archive + AI + founder/user live intervention  
C — Archive + independent human reviewer  
D — Archive + AI + identity-blind founder outputs  
E — Archive + AI + founder + independent reviewer

## task family

각 task는 숨은 결함을 가진다.

1. role-conditioned evidence burden
2. omitted affected third party
3. nominal exit vs practical exit
4. evaluator/source capture
5. erased counterfactual
6. continuity vs substitution
7. diagnostic-action gap
8. correlated-failure masquerading as diversity
9. resource/scarcity hidden assumption
10. documentation/implementation mismatch

일부 task는 결함이 없어야 한다.
그래야 false-positive attack rate를 측정할 수 있다.

## blind rule

최종 evaluator는:
- 누가 사용자 output인지 모름.
- biography/hardship/relationship cues 없음.
- 동일 formatting 사용.
- evidence와 output만 평가.

## metrics

별도 보고:
- true critical flaws found
- novel valid edge cases
- false positive flaws
- time to first critical detection
- severity-weighted corrected failures
- independent reviewer survival rate
- decisive-test quality
- theory-sprawl introduced
- clarification burden
- downstream regression prevented

한 개의 총점으로 합치지 않는다.

## primary comparisons

B vs A:
사용자 live intervention의 incremental value.

B vs C:
사용자와 일반 독립 reviewer의 대체/보완관계.

E vs max(B,C):
결합이 단독보다 추가가치를 만드는지.

D vs B:
identity/relationship cue를 제거해도 contribution quality가 유지되는지.

## falsification / weakening

사용자 marginal-value 가설 약화:
- B가 A보다 반복적으로 낫지 않음.
- 유효 반례보다 false positive가 크게 증가.
- C가 B를 비용/품질 모두 지배.
- D에서 성능이 붕괴하고 그 차이가 scientific content가 아니라 identity cue에서 옴.
- archive가 충분히 정리되면 B의 정보증분이 사라짐.

강화:
- blind evaluator에서 B 또는 E가 반복적으로 더 많은 실제 결함을 발견.
- 발견이 독립 검토에서 살아남음.
- user finding이 새로운 regression test/kill test로 전환.
- false-positive 비용을 통제하면서 critical miss를 줄임.

## 금지 해석

positive result != founder indispensability.
positive result != broad theory truth.
negative result != founder historical contribution zero.

## 실행 게이트

실행 전:
- hidden-flaw task 정답키를 user/assistant live condition에서 분리.
- task 생성 lineage와 evaluator lineage 분리.
- 최소 한 외부/독립 reviewer 확보.
- preregister metric/stop rule 고정.

현재: **NOT EXECUTED**
