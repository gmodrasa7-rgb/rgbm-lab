# C024 Prior-Art Ablation 01 — Practical Exit v0.1

날짜: 2026-10-01
트랙: H/C — prior-art ablation / practical exit
claim type: literature-grounded scope correction + mechanism hypothesis
대상: C024 practical-exit component
판정: NARROW

## 관찰
기존 반복게임·협력 문헌은 exit/outside option의 존재, 가치, 비대칭성, 이동성, exit barrier가 협력과 효율을 바꾼다는 점을 이미 직접 연구한다.

확인된 선행결과의 방향도 단조롭지 않다.
- Fujiwara-Greve & Yasuda: 특정 payoff/exit-option 배치에서는 exit가 협력을 더 쉽게 만들 수 있다.
- Gaudeul et al.: 낮은 exit barrier가 과도한 이탈과 낮은 welfare를 만들 수 있다.
- Shen et al.: one-shot에서는 exit가 cooperation을 세우지 못하지만 반복/구조 조건에서는 경로가 달라진다.
- endogenous outside-option 실험은 outside option 자체가 다른 이익추구 행위자에 의해 내생적으로 정해질 수 있음을 이미 다룬다.

따라서 다음 명제들은 Project Intersection의 독립 novelty로 취급하지 않는다.
1. exit option이 cooperation에 영향을 준다.
2. outside-option value/asymmetry가 equilibrium을 바꾼다.
3. 낮은 exit cost가 항상 좋지는 않다.
4. outside option은 외생적일 필요가 없다.

## 가장 강한 선행이론 중복 반례
PI가 practical exit을 단순히 '언제든 떠날 수 있음/낮은 이탈비용'으로 정의하고 이것이 공존을 촉진한다고 주장한다면 기존 문헌이 이미 더 정밀한 조건부 결과와 반대방향 결과를 포함하므로 novelty 주장은 `NOVELTY_REJECTED`이며, 일반 방향성은 기존 문헌의 조건부·반대방향 결과를 반영해 `NARROWED`되어야 한다.

## 남는 증분 메커니즘 후보
PI의 더 좁은 후보는 `exit option`이 아니라 `exit-capability preservation under endogenous power`다.

행위자 S(강자)가 W(약자)의 미래 exit capability를 지금 파괴/잠금할 수 있고 그 행위가:
- S의 단기 capture rent를 높이지만,
- W가 제공하던 독립 correction/information/innovation/reciprocity option을 감소시키며,
- 미래 rank reversal 또는 regime shift에서 S 자신의 outside option/recovery diversity를 줄이는
동적 환경을 명시한다.

핵심 변수:
`ExitCapability_t`: 명목상 선택지가 아니라 실제 실행 가능한 독립 이탈 능력.
`ExitSabotageGain_t`: 상대 exit-capability를 낮춰 얻는 현재 포획이득.
`LostAdaptiveValue_{t+}`: 그 훼손 때문에 강자가 미래에 잃는 correction/option/recovery 가치.

후보 증분예측:
현재의 `ExitSabotageGain`이 양수여도
`E[LostAdaptiveValue + ReversalLoss + RecoveryLoss] > ExitSabotageGain`
인 영역에서는 자기이익적 강자도 상대의 practical exit-capability를 보존할 유인이 생긴다.

이 부등식 자체는 아직 경험적으로 검증되지 않았고, 선행문헌에 동일 형태가 없다는 것도 아직 증명되지 않았다.

## 경쟁가설
위 후보도 hold-up, incomplete contracts, switching-cost, foreclosure, contestable-market, option-value 문헌의 재표현일 수 있다. 그렇다면 PI의 독립 novelty는 다시 `NARROWED` 또는 `NOVELTY_REJECTED`로 갱신해야 한다.

## 강한 반례
환경이 안정적이고 rank reversal 가능성이 사실상 없으며, 약자의 독립 정보/혁신/복구 가치가 0에 가깝고 exit sabotage 비용도 낮다면 강자는 exit-capability를 파괴하는 편이 계속 유리할 수 있다. 따라서 practical-exit preservation은 보편적 자기이익 정리가 아니다.

## 최소비용 다음 검증
`exit-capability sabotage`를 기존 switching-cost/foreclosure/hold-up 문헌에 ontology-ablation한다.

비교할 항목:
- 강자가 상대의 exit를 내생적으로 어렵게 만드는가?
- 현재 capture rent를 측정하는가?
- 장기 adaptive/correction value 손실을 측정하는가?
- rank reversal/regime shift를 포함하는가?
- 강자 자신의 장기 payoff가 sign reversal하는 경계를 예측하는가?

마지막 두 항목까지 기존 이론이 동일하게 포함하면 이 PI 후보의 novelty를 `NOVELTY_REJECTED` 또는 `NARROWED`로 갱신한다.

## 현재 판정
- exit/outside-option 일반효과: `NOVELTY_REJECTED` as PI novelty.
- practical exit = low exit cost: `UNSUPPORTED` as sufficient coexistence mechanism.
- endogenous exit-capability preservation under power + future adaptive/reversal value: HOLD as narrow candidate, not validated.

## 다음 단일 체크포인트
switching-cost/foreclosure/hold-up 문헌에서 `강자가 상대 exit를 제한해 단기 rent를 얻지만 미래 자신의 adaptive/recovery value 때문에 제한하지 않는 sign-reversal boundary`가 이미 존재하는지 검색한다.

## 외부 근거
- Fujiwara-Greve & Yasuda, Exit Option Can Make Cooperation Easier.
- Gaudeul, Crosetto & Riener, Better stuck together or free to go?
- Shen et al., Exit rights open complex pathways to cooperation.
- Endogenous outside options in coordination games: experimental evidence.

주의: 선행문헌이 practical-exit 일반효과를 선점한다는 근거이며, 좁은 exit-capability-preservation 후보의 독자성을 입증하는 근거가 아니다.


## 2026-10-02 후속 선행이론 공격 — sign-reversal / strategic-flexibility ablation

### 새 관찰
초기 후보인 “강자가 상대의 exit-capability를 보존하면 미래 자기이익이 될 수 있다”는 문장은 여전히 너무 넓다. 다음 선행연구가 구성요소를 이미 차지한다.

1. **강자의 배제 유인이 자기이익 때문에 부호반전할 수 있음.** Sibley & Weisman (1998)은 upstream monopolist가 downstream rival의 비용을 높여 얻는 이득과, 그 결과 upstream input 수요가 줄어 잃는 이득을 함께 모델링한다. 조건에 따라 monopolist는 rival 비용을 올리기보다 낮추려 할 수 있다. 따라서 “직접 포획이득보다 간접 자기이익이 커지면 강자의 배제 유인이 역전된다”는 일반형은 PI 신규 claim으로 둘 수 없다.

2. **미래 hold-up을 피하기 위한 option/diversification 보존.** Chod, Trichakis & Tsoukalas (2019)는 buyer risk가 존재할 때 single sourcing이 미래 hold-up 취약성을 만들 수 있고, ex ante supplier diversification이 이를 완화할 수 있음을 보인다. 이는 미래 bargaining vulnerability 때문에 현재 선택지를 보존하는 자기보험 논리와 가깝다. 다만 focal buyer가 자기 공급선 포트폴리오를 보존하는 구조이지, 강자가 약자의 독립 exit-capability를 자발적으로 보존하는 구조는 아니다.

3. **불확실성에서 switching option 자체가 기업가치를 가질 수 있음.** Choi et al. (2018)은 offshore outsourcing에서 flexibility와 uncertainty가 가치에 연결되고 switching cost가 그 효과를 조절한다는 경험결과를 보고한다. 따라서 “미래 불확실성 때문에 선택가능성/전환가능성을 보존하는 것이 가치 있다”는 일반 real-options 논리도 신규가 아니다.

4. **약자의 outside option과 권력균형이 강자에게도 이익일 수 있음.** Ning (2025)은 stochastic joint project에서 uneven bargaining power와 outside option이 약자의 너무 이른 이탈을 만들 수 있고, 강한 proposer가 breakdown을 피하려 더 이른/후한 제안을 하며, 더 균형적인 bargaining power가 특정 상태에서 양측 모두에게 이익이 될 수 있음을 보인다. 따라서 “약자의 협상력·이탈가능성을 완전히 눌러버리는 것이 강자에게 항상 최적은 아니다”도 기존 동적 bargaining 안에서 이미 성립한다.

### novelty 추가 축소
따라서 다음은 **NOVELTY_REJECTED as independent novelty**다.
- 강자의 exclusion/predation incentive가 간접 자기이익 때문에 sign reversal할 수 있다는 일반명제.
- 미래 불확실성 때문에 outside option/strategic flexibility를 보존할 가치가 있다는 일반명제.
- 약자의 outside option·bargaining power가 joint surplus를 통해 강자에게도 이익이 될 수 있다는 일반명제.

### 현재 살아남는 좁은 후보
현재 검색에서 직접 동일 구조를 찾지 못한 잔여는 다음 결합이다.

`Counterparty Exit-Capability Preservation under Endogenous Power Reversal`

강자 S가 약자 W의 **독립적인 미래 exit-capability 자체를 지금 비가역적으로 파괴할 능력**을 갖고 있고,
- 파괴는 S의 현재 capture rent를 높이지만,
- W의 독립 correction / information / innovation / recovery contribution을 줄이며,
- 미래 regime shift 또는 rank reversal에서 S가 사용할 독립 복구·협력·교환 경로까지 소거하고,
- 그 지연된 자기손실이 현재 포획이득을 넘어서는 영역에서
S가 W의 exit-capability를 보존하는가를 묻는다.

이 결합도 신규성 입증 상태가 아니다. 이번 검색은 동등한 모델을 **미발견**한 것이지 부재를 증명한 것이 아니다.

### 더 강한 축소·신규성 기각 조건
다음 중 하나가 발견되면 잔여 후보를 더 축소하거나 `NOVELTY_REJECTED`로 갱신한다.
1. 기존 dynamic foreclosure/hold-up 모델이 강자의 상대방 exit-destruction 선택과 미래 강자 자신의 payoff sign reversal을 이미 함께 모델링함.
2. 기존 real-options/strategic-flexibility 모델이 focal agent 자신의 option이 아니라 **counterparty의 독립 option을 유지하는 투자**를 자기보험으로 직접 도출함.
3. 기존 bargaining 모델이 미래 rank reversal 또는 regime shift를 넣고, 현재 강자가 약자의 exit capability를 보존하는 유일/주요 이유를 자신의 미래 recovery value로 식별함.

### 최소 다음 실험
2기간 toy model이 아니라 최소 3상태 동적 모델로 분리한다.
- t0: S가 W의 exit-capability를 유지/훼손 선택.
- t1: 현재 capture rent 실현.
- t2: regime 유지 / 외부충격 / power reversal 중 하나 발생.

비교량을 하나의 총점으로 합치지 않는다.
- 현재 `ExitSabotageGain`
- W의 비중복 correction/innovation contribution 손실
- S의 미래 recovery-route 손실
- reversal 이후 S의 outside option 변화
- irreversible restoration cost

핵심 판별은 단순 협력률이 아니라 **W의 option을 파괴하는 것이 S 자신의 장기 payoff 부호를 언제 뒤집는가**다.

### 갱신 판정
- broad practical-exit / outside-option novelty: **NOVELTY_REJECTED**.
- indirect self-interest sign reversal novelty: **NOVELTY_REJECTED**.
- strategic flexibility/option preservation novelty: **NOVELTY_REJECTED**.
- counterparty exit-capability preservation + endogenous power reversal + focal-agent recovery self-insurance 결합: **HOLD / NARROWER**.
- Project Intersection 전체: 이 결과만으로 폐쇄 판정하지 않음. 잔여 결합이 기존 문헌 재표현인지 계속 공격해야 한다.

### 외부 근거 추가
- Sibley, D. S. & Weisman, D. L. (1998). *Raising rivals' costs: The entry of an upstream monopolist into downstream markets*. Information Economics and Policy 10(4):451–470. DOI: 10.1016/S0167-6245(98)00012-2.
- Chod, J., Trichakis, N. & Tsoukalas, G. (2019). *Supplier Diversification Under Buyer Risk*. Management Science 65(7):3150–3173. DOI: 10.1287/mnsc.2018.3095.
- Choi, J. J., Ju, M., Kotabe, M., Trigeorgis, L. & Zhang, X. T. (2018). *Flexibility as firm value driver: Evidence from offshore outsourcing*. Global Strategy Journal 8(2):351–376. DOI: 10.1002/gsj.1181.
- Ning, Z. E. (2025). *Bargaining Between Collaborators of a Stochastic Project*. RAND Journal of Economics 56(3):366–384. DOI: 10.1111/1756-2171.70003.
