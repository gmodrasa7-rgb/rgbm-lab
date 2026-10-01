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
PI가 practical exit을 단순히 '언제든 떠날 수 있음/낮은 이탈비용'으로 정의하고 이것이 공존을 촉진한다고 주장한다면 기존 문헌이 이미 더 정밀한 조건부 결과와 반대방향 결과를 포함하므로 novelty와 일반 방향성 모두 KILL된다.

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
위 후보도 hold-up, incomplete contracts, switching-cost, foreclosure, contestable-market, option-value 문헌의 재표현일 수 있다. 그렇다면 PI의 독립 novelty는 다시 NARROW/KILL해야 한다.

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

마지막 두 항목까지 기존 이론이 동일하게 포함하면 이 PI 후보의 novelty를 KILL/NARROW한다.

## 현재 판정
- exit/outside-option 일반효과: KILL as PI novelty.
- practical exit = low exit cost: KILL as sufficient coexistence mechanism.
- endogenous exit-capability preservation under power + future adaptive/reversal value: HOLD as narrow candidate, not validated.

## 다음 단일 체크포인트
switching-cost/foreclosure/hold-up 문헌에서 `강자가 상대 exit를 제한해 단기 rent를 얻지만 미래 자신의 adaptive/recovery value 때문에 제한하지 않는 sign-reversal boundary`가 이미 존재하는지 검색한다.

## 외부 근거
- Fujiwara-Greve & Yasuda, Exit Option Can Make Cooperation Easier.
- Gaudeul, Crosetto & Riener, Better stuck together or free to go?
- Shen et al., Exit rights open complex pathways to cooperation.
- Endogenous outside options in coordination games: experimental evidence.

주의: 선행문헌이 practical-exit 일반효과를 선점한다는 근거이며, 좁은 exit-capability-preservation 후보의 독자성을 입증하는 근거가 아니다.
