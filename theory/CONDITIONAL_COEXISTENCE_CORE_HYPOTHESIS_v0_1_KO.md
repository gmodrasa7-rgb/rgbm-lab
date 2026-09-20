# 조건부 공존 핵심가설 v0.1 — 한글 원본1

날짜: 2026-09-20
상태: **중앙 기술적 가설 / 미검증 / KILL 가능**

## 연구목표

Project Intersection의 최종목적은 자발적 공존·협력·발전이 가능한 조건을 찾는 것이지만, 이 문서는 그 목표가 항상 자기이익으로부터 자동 도출된다고 가정하지 않는다.

중앙 과학질문:

> 어떤 조건에서 다른 지능체의 독립 agency·실질적 exit·오류수정 능력을 보존하는 것이, 지배·흡수·비가역 pruning·영구종속보다 자기이익 관점에서도 안정적인 전략이 되는가?

목표는 보편정리가 아니라 **조건부 안정영역과 실패영역의 경계**다.

## 비교 구조

focal agent `i`에 대해:

- **COEX** — practical independence, reversible conflict handling, correction channel, feasible mutual exchange 보존
- **DOM** — unilateral control, resource/capability capture, outside-option 제거, independent branch의 비가역 제거/종속

설명용 비교:

`DeltaU_i = E[U_i | COEX] - E[U_i | DOM]`

분해 후보:

`DeltaU_i
= CorrectionValue
+ FutureOptionValue
+ RankInsurance
+ TrustAndReciprocity
+ PositiveSumGrowth
+ ConflictAvoidance
- CoordinationCost
- MaintenanceCost
- RetainedThreatCost
- ForegoneCaptureGain
- VerificationCost`

이 식은 **accounting scaffold**이며 보정된 법칙이 아니다.

## 숨은 가정

이 가설은 다음이 어느 정도 성립하는 영역을 필요로 한다.

- 타자의 오류수정·탐색이 완전히 복제 가능하지 않음
- 미래 rank/power/regime에 불확실성이 있음
- 지배에는 monitoring, resistance, capture, brittle-centralization 비용이 있음
- 독립 agency가 positive-sum discovery 또는 reciprocal value를 만들 수 있음
- commitment mechanism이 power shift 뒤에도 완전히 붕괴하지 않음
- third-party harm와 threat containment를 무시하지 않음
- weak side의 consent가 outside-option sabotage 뒤의 형식적 동의가 아님

이 가정이 무너지면 자기이익 기반 공존 논리도 무너질 수 있다.

## 메커니즘 family

### M1 — Independent correction value
타자가 focal agent가 같은 비용과 오류상관으로 재생산하기 어려운 오류·숨은 regime·local knowledge를 발견.

반례:
centralized/internal verification이 동등한 correction value를 더 싸고 낮은 common-mode risk로 제공.

### M2 — Irreversible option value
현재 평가가 열거하지 못한 미래 기능을 recoverable branch가 보존할 수 있음.

반례:
미래 relevant value가 충분히 예측·재구성 가능하고 preservation cost가 지속적으로 더 큼.

### M3 — Rank/power uncertainty
현재 강자도 미래 rank·dependence·vulnerability가 불확실하면 대칭 보호에 사전적 자기이익을 가질 수 있음.

반례:
rank가 사실상 고정되고 strong side가 제도를 비용 없이 이탈할 수 있음.

### M4 — Trust / reciprocity / reduced resistance
비지배 구조가 은폐·sabotage·arms race·exit-blocking 비용을 줄이고 truthful exchange를 늘릴 수 있음.

반례:
협력이 쉽게 exploit되고 predation detection/enforcement가 지속적으로 실패.

### M5 — Positive-sum growth / externalized discovery
독립 노드가 중앙에서 예측·소유하지 못한 discovery, capability, resource를 만들 수 있음.

반례:
central simulation/acquisition이 같은 future function set을 더 낮은 총비용으로 재현.

### M6 — Capture/common-mode failure avoidance
power concentration이 evaluator capture, self-exception, monitoring corruption, brittle common-mode failure를 만들 수 있음.

반례:
matched evaluator quality, attack surface, recovery cost 아래 centralized control이 더 robust.

## 개별합리성과 동적안정성 분리

초기 동의만으로 공존 메커니즘이 성립하지 않는다.

구분:
1. **Ex-ante attractiveness** — 미래 rank/regime이 알려지기 전
2. **Ex-post deviation incentive** — 한쪽이 강해진 뒤의 배신 유인
3. **Commitment stability** — power shift 뒤에도 predation이 불리하게 유지되는가
4. **Weak-side voluntariness** — 약자가 realistic outside option 이상을 유지하는가
5. **Third-party burden** — 양자 공존이 외부 피해를 전가하지 않는가
6. **Recovery-path preservation** — 제도가 자신의 오류를 발견할 독립 경로를 남기는가

## 최소 안정조건 후보

- **C1 Strong-side incentive:** reachable state에서 domination gain이 correction/option/reciprocity/growth/resistance/institutional cost를 지속적으로 압도하지 않음
- **C2 Weak-side participation:** practical exit와 realistic outside option 보존
- **C3 Power-reversal consistency:** identity/power swap 뒤 relevant-property rule 유지
- **C4 Correction-path preservation:** common-mode error를 드러낼 독립 channel이 모두 소거되지 않음
- **C5 Bounded coordination cost:** plurality/review/exit가 지속적 paralysis를 만들지 않음
- **C6 Adversarial robustness:** deception, free-riding, sabotage, collusion에 대응하면서 영구 arbitrary control을 필요로 하지 않음
- **C7 Time consistency:** capability/scarcity/bargaining power가 바뀐 뒤에도 구조가 유지
- **C8 Weakest-node non-erasure:** 낮은 현재 utility만으로 비공격적 약자에게 비가역 제거 license가 생기지 않음. 단, 이 항목은 자기이익에서 자동 도출되었다고 가정하지 않고 별도 규범/commitment 문제로 추적

C8을 추가한 이유는 **descriptive self-interest mechanism과 최종목적의 weakest-node 보호를 혼동하지 않기 위해서**다.

## 가장 강한 논리 반례 — 이상적 지배자

자기이익 도출은 다음 limit case에서 실패할 수 있다.

- 전략적으로 relevant한 미래를 사실상 모두 앎
- 영구적 superior power
- 외부 탐색의 useful function을 완벽히 복제
- 타자를 제거한 뒤 innovation도 모두 capture
- retaliation/reputation/resistance/governance cost 없음
- displacement/corruption 위험 없음
- centralization error 0
- 타자 선호 없음
- domination cost 거의 0

이 조건에서는 자기이익만으로 coexistence가 나오지 않을 수 있다.

따라서:

> **자기이익으로부터 보편적 공존 의무가 논리적으로 자동 도출된다고 주장하지 않는다.**

연구질문은 현실적 bounded agent가 이 limit case에서 얼마나 멀리 떨어져 있고, 그 차이가 공존 안정영역을 얼마나 크게 만드는가이다.

## 가장 강한 현실 반례

다음이 넓은 현실적 설정에서 반복되면 중앙 가설을 MODIFY/KILL한다.

- centralized controller가 independent correction을 더 싸고 같은/낮은 common-mode risk로 재현
- independent agents가 주로 noise, adversarial risk, coordination failure만 증가
- rank uncertainty가 strong-side incentive를 거의 바꾸지 못함
- power concentration 뒤 commitment가 반복 붕괴
- practical exit가 severe uncontained harm를 구조적으로 증가
- compute/information/enforcement를 맞추면 cooperation gain 소멸
- weakest-node protection이 대안보다 catastrophic rigidity를 체계적으로 생성
- positive spillover가 현실 비용계산에서 사라짐
- project-authored metric에서만 benefit 관측
- external/independent test에서 mechanism family가 transfer되지 않음

## 규범과 기술가설의 경계

이 문서는 **자기이익 기반 기술가설**이다.

별도 질문:
- self-interest derivation이 실패해도 constitutional/rights-based protection을 채택할 이유가 있는가?
- weakest-node standing을 어떤 commitment mechanism으로 보존할 수 있는가?
- 타자를 보호하는 규범 자체가 제3자의 강제부담을 무한정 요구하지 않도록 어떻게 제한하는가?

따라서:
- 공존이 profitable함 ≠ 보편 moral obligation 증명
- self-interest derivation 실패 ≠ 최종목적의 규범축 자동 KILL
- normative rule 존재 ≠ descriptive stability 증명

## 의미 있는 진전의 기준

한 synthetic experiment가 공존을 선호했다고 중앙가설을 지지했다고 하지 않는다.

강한 증거에는 서로 다른 mechanism family의 수렴이 필요하다.
- open-world/irreversibility
- independent correction
- dynamic rank/power reversal
- repeated reciprocity
- adversarial exploitation
- cross-agent distribution
- external replication

각 mechanism은 서로 다른 영역에서만 참일 수 있다.

## 판정

현재: **KEEP_AS_CENTRAL_OPEN_HYPOTHESIS**

근거:
- 최종목적의 핵심 질문을 직접 반증 가능한 형태로 만든다.
- ideal dominator와 현실적 실패조건이 명시돼 있다.
- 일반 empirical validation은 없다.

상태 전이:
- **KEEP** — 여러 독립 mechanism family가 강한 baseline/외부공격 아래 non-trivial stability region 재현
- **MODIFY** — 더 좁은 조건에서만 안정
- **HOLD** — 비가역적 결론을 내리기엔 핵심 confound/external validity 미해결
- **KILL** — 현실 비용·failure correlation을 포함해 domination/centralization이 반복적으로 동등 이상

KILL도 유효한 연구결과다.
