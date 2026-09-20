# 검수기록 — 반폐쇄 이중채널 수정
### 2026-09-20

제안 산출물:
- `theory/EPISTEMIC_NON_CLOSURE_IRREVERSIBILITY_v0_2_KO.md` / `_EN.md`
- `governance/REASONING_REGRESSION_GATE_v0_2_2026-09-20_KO.md` / `_EN.md`

주장유형:
- 메커니즘 / 연구거버넌스 가설.

관측된 실패:
- assistant가 분기 감소가 수렴을 개선한다고 추론;
- 현재 목적/모델 그래프를 미래탐색의 관련성 gate로 사용;
- 기존 regression gate가 incumbent invariants를 기준으로 반대분기를 차단해 이 실패를 강화할 수 있었음.

가장 강한 반론:
- 무제한 분기는 noise, coordination cost, adversarial exploit surface, 무기한 비수렴을 만들 수 있음.

수정:
- gate 자체를 제거하지 않음;
- Discovery와 Canonical Action 분리;
- 충돌가설은 존재 가능하지만 검증되지 않은 비가역 행동은 차단;
- branch count 최소화 대신 Integration Yield 최적화;
- 선택환경 감사와 최하위 평가체 감사를 추가.

비가역성:
- 연구분기 보존비용은 상대적으로 낮음;
- 분기삭제·countermodel 억압·정본에 의한 비가역 행동허가는 높음.

최약노드:
- challenge lane 보존은 incumbent ontology가 관련성을 표현하지 못한다는 이유만으로 약한/소수 모델이 사라질 위험을 낮춤.

권력역전:
- 현재 약한 분기가 미래 지배분기가 되더라도 외부 challenge path를 보존해야 함.

평가자충돌:
- incumbent canon은 challenge 거부로 이익을 얻을 수 있으므로 branch admissibility의 유일 평가자가 될 수 없음.

상태:
- 현재 workflow MODIFY.
- 이 architecture가 연구성과를 실제 향상시킨다는 경험주장은 benchmark 전 HOLD.
