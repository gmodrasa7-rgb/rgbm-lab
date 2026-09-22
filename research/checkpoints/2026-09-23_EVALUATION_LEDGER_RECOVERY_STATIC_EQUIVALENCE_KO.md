# evaluation_ledger 복구본 정적 의미동등성 검수 — 한글 원본1

날짜: 2026-09-23
범위: 복구 검증 1개

## 관찰
직전 체크포인트는 `engine/evaluation_ledger.py`가 PLACEHOLDER로 일시 덮인 뒤 commit `5260b865`에서 복구되었으나, 직전 known-good `075214f8`과의 의미동등성은 HOLD했다.

이번 실행에서 GitHub의 두 실제 blob을 다시 읽었다. known-good blob은 `4a580b28298f71d0407a929913e0be2f59d57ed2`, 현재 복구 blob은 `bdb008efc16c886f27641fb28620d5955fdfc3ea`로 byte-identical하지 않다. compare에서도 `evaluation_ledger.py`가 대규모 formatting 축약으로 108 additions / 580 deletions로 잡힌다.

## 가설
복구본은 formatting·지역 변수명·주석/일부 docstring 축약 외에 known-good의 실행 의미를 보존했을 가능성이 높다.

## 숨은 가정
수동 정적 대조에서 놓친 Python 평가순서, 예외 경로, side effect 차이가 없다고 가정하면 안 된다. byte 차이가 크므로 단순 육안 일치만으로 runtime equivalence를 확정할 수 없다.

## 경쟁가설
복구본에는 formatting 외의 의미 변화가 숨어 있다.

## 가장 강한 반례
현재 blob과 known-good blob SHA가 다르고 diff 규모도 크다. 이는 의미 차이의 증명은 아니지만, closed-world에서 '동일 파일' 주장은 명백히 거짓이다. 따라서 실행 검증 없이 완전한 의미동등성을 KEEP으로 승격할 수 없다.

## 반례의 약점
재조회한 핵심 API와 invariant는 동일 구조를 유지한다: `validate_evidence_graph_gate(..., validated_packet_refs=None)`, positive packet binding, `summarize_evidence_target`의 registry 전달, raw-degree confidence 금지, ledger record 검증, promotion 조건, CLI graph/gate pair 조건이 모두 현재 복구본에 존재한다. 확인된 차이의 대부분은 압축 formatting과 지역 변수명 축약이다.

## 검증 가능한 예측
기존 `tests/test_evaluation_ledger.py`를 known-good와 복구본 양쪽에 동일하게 실행하면 결과가 같아야 한다. 결과가 하나라도 다르면 의미동등성 가설은 MODIFY/KILL 대상이다.

## 최소비용 실험
이번 connector 환경에서는 pytest 실행 자체를 관측하지 못했으므로 실행 PASS를 만들지 않았다. 대신 실제 두 blob과 compare metadata를 정적 대조해 '핵심 계약 보존, 완전 동등성 미확정'까지 범위를 좁혔다.

## 판정
**KEEP 핵심 계약 보존 / HOLD 완전 runtime equivalence**

`RESTORED_RUNTIME_PASS`는 아직 금지한다. 이번 결과는 synthetic/operational 정적 검수이며 현실 독립재현이나 empirical evidence가 아니다.

## 다음 단일 작업
`tests/test_evaluation_ledger.py`의 기존 회귀테스트를 실제 실행할 수 있는 경로(CI 또는 실행 가능한 로컬/워크플로)를 확인하고, 복구본에서 최소 1회 실행 결과를 관측한다. 실행 경로가 없으면 known-good blob으로 exact restore하는 쪽을 우선 검토한다.
