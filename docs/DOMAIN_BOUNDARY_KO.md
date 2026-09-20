# 저장소 도메인 경계 — 한글 원본1

상태: active invariant
시행: 2026-09-18

`main`은 Project Intersection / RGBM 연구 저장소다.

## 연구 main에서 허용

- 반증 가능한 claim과 claim registry
- experiment code, fixture, result, known-failure log
- 그 자체가 연구대상인 theory 및 governance mechanism
- edge-case corpus와 recursive research engine
- reproducibility, provenance, CI, evaluation ledger, reviewer-safe research artifact
- 공개 연구 documentation

연구는 resource dependence, institutional capture, incentive, market, outside option을 실험변수로 모델링할 수 있다. 이것이 연구 트리에 실시간 운영 ledger 저장을 허용하는 것은 아니다.

## 제외 도메인

research main 밖에 둔다.
- 실시간 grant/application 및 support-operations state
- payout, identity-verification, tax, bank, beneficiary, payment-rail state
- 개인 runway 또는 compensation operation
- 실시간 budget ask 및 supporter ledger
- commercial execution
- 무관한 비공개 financial/account/market-operating state
- 무관한 개인 operational record

운영 도메인은 별도 private source of truth를 사용한다. 연구 저장소는 이 private workspace의 이름을 적거나 mirror하지 않는다.

## Mixed-file 규칙

하나의 artifact에 연구와 제외된 live domain이 함께 있으면:
1. 원본은 적절한 private source에 보존한다.
2. 연구 관련 abstraction만 `main`에 추출한다.
3. live account, payment, position 또는 operational state를 제거한다.
4. 공개 검토에 필요할 때만 research-safe provenance를 참조한다.

## Issue tracker 규칙

research issue tracker에는 research question, experiment, falsification work, reproducibility, research governance만 둔다. operational execution issue는 외부에 둔다.

## 집행

`tools/check_domain_boundary.py`는 CI gate다. 전체 tracked research tree를 scan하여 domain leakage와 credential-like material을 검사한다.

이 경계는 scientific provenance를 연구 도메인 내부에 유지하면서 공개 연구를 private operational contamination으로부터 보호한다.
