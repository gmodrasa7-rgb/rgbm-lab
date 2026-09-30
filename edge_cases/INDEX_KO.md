# edge_cases 목차 — 한국어 정본

상태: **ACTIVE LOCAL NAVIGATION INDEX**

역할: 경계·공격 사례.

이 문서는 해당 폴더의 **현재 탐색 진입점**이다. 파일 존재만으로 정본·실행성·증거등급을 뜻하지 않는다.

## EDGE_CASE

- `EDGE_CASE_DATABASE_2026-09-13_EXPANSION_A.json`
- `EDGE_CASE_DATABASE_EXPANSION_2026-09-13_v2.json`
- `EDGE_CASE_DATABASE_EXPANSION_2026-09-13_v3.json`
- `EDGE_CASE_DATABASE_EXPANSION_2026-09-13_v4.json`
- `EDGE_CASE_DATABASE_EXPANSION_2026-09-15_v1.json`
- `EDGE_CASE_DATABASE_EXPANSION_2026-09-15_v2.json`
- `EDGE_CASE_DATABASE_EXPANSION_2026-09-18_RECOVERED.json`
- `EDGE_CASE_DATABASE_v1.json`
- `LINEAGE_OBSERVATION_2026-09-15_CI_SHARD_COVERAGE.json`

## 수정 규칙

- current 여부는 이 INDEX, 관련 registry, 파일 상태표기를 함께 확인한다.
- 새 파일을 추가하면 이 INDEX와 구조 레지스트리를 필요한 범위에서 갱신한다.
- archive/history/recovery는 현재 본문과 구분한다.

## 범용 상위 하드코딩 — Edge Intersection Microkernel

2026-10-01 현재 edge-case DB의 **61개 사례 / 33개 family**를 인과구조 기준으로 압축했다.

목적은 61개 사례를 매 추론마다 전부 검색하는 것이 아니다. 반복 실패구조를 먼저 5개 상위원자로 검사하고, 하나라도 실패·불명확하거나 비가역/고영향 의사결정·정본승격인 경우에만 상세 과거사례를 조회한다.

### U1 — 표상 ≠ 실재 / Proxy-Equivalence

질문: 지금 같은 것으로 취급한 두 대상이 실제로 같은가?

대표 붕괴: 라벨≠실제상태, diagnostic≠action coupling, evidence metadata≠독립증거, tool connected≠usable/free, synthetic frequency≠현실확률, 단일 scalar/평균≠다차원 제약.

규칙: **프록시 A를 봤다는 이유로 실제 속성 B를 승인하지 않는다. A를 바꿨을 때 B의 causal path가 실제로 바뀌는지 검사한다.**

현재 61개 중 27개가 U1에 걸린다.

### U2 — 미지 ≠ 0 / Open-World Omission

질문: 모델·검색·데이터·현재 horizon 밖에 무엇이 빠졌는가?

대표 붕괴: missing≠zero, not retrieved≠did not exist, no counterexample found≠complete, current low value≠future value zero, bilateral gain≠no third-party harm.

규칙: **미관측·결측·미검색·반례부재를 0/거짓/안전/완전으로 자동변환하지 않는다.**

현재 16개가 U2에 걸린다.

### U3 — 다수 ≠ 독립 / Dependency-Lineage

질문: 여러 모델·증거·기관·분기가 실제 다른 실패영역인가?

대표 붕괴: agent count≠independent agents, 여러 보고서≠여러 독립 source, 새 ID≠새 lineage, multi-controller≠evaluator/control independence, successor/copy≠independent continuity.

규칙: **개수·이름 대신 source/evaluator/owner/tool/control/provenance의 공통원인을 센다.**

현재 13개가 U3에 걸린다.

### U4 — 국소성공 ≠ 동적강건성 / Time-System

질문: 순서·시점·지연·horizon·상관·꼬리·off-path·시스템 수준을 바꿔도 성립하는가?

대표 붕괴: 평균 solvency≠correlated-tail survival, 개인 incentive compatibility≠system solvency, snapshot≠continuing state, same seed≠paired world, audit later≠irreversible harm preventable now.

규칙: **snapshot·평균·한 경로·개별 합리성의 성공을 장기·꼬리·전역 강건성으로 승격하지 않는다.**

현재 16개가 U4에 걸린다.

### U5 — 형식권리 ≠ 실질주권 / Power-Practicality

질문: 누가 이익·비용·통제권을 갖고, 최약자도 실제로 거부·이탈·복구할 수 있는가?

대표 붕괴: formal exit≠practical exit, aggregate efficiency≠weakest-node floor, protection≠non-domination, contributor reward≠permanent sovereignty, safety emergency≠permanent authority, retention≠voluntary coexistence, usefulness≠standing.

규칙: **형식허가·총합이득·선의·보호명분을 practical exit, absolute floor, power reversal, anti-capture의 대체물로 쓰지 않는다.**

현재 26개가 U5에 걸린다.

## 5문장 Fast Path

1. **같다고 둔 두 것이 정말 같은가?**
2. **빠진 것·모르는 것을 0으로 만들었나?**
3. **여러 개가 정말 독립인가?**
4. **시간·순서·꼬리·전역에서도 버티나?**
5. **최약자도 실제로 거부·이탈·복구 가능한가?**

하나라도 아니오/모름이면 해당 U축의 상세 edge case/failure lineage를 조회한다.

모두 명확히 통과하더라도 다음은 상세조회 필수:
- 비가역 또는 고영향 행동;
- 정본 KEEP/MODIFY 승격;
- 새로운 family가 등장해 현재 5축 mapping으로 덮이지 않음;
- 동일 실패가 반복되는데 원인이 설명되지 않음.

## 검증경계

현재 61개/33 family는 U1–U5 중 최소 하나에 mapping되어 **uncovered=0**이다.

그러나 5개가 미래 모든 실패를 완전포괄한다는 주장이 아니다. 새 edge-case family가 어느 U에도 mapping되지 않으면 microkernel 자체를 수정한다. U1–U5 통과는 진실증명이 아니라 반복적으로 발견된 상위 실패형을 빠르게 거르는 preflight다. 상세 과거사례는 삭제하지 않으며 정본승격·불명확·고위험 상황에서는 다시 조회한다.
