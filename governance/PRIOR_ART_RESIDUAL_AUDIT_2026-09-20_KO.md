# Project Intersection 선행이론 잔차 감사 — 2026-09-20 — 한국어 원본1

상태: **BIAS-CONTROL T1/T2 보조 감사 / MODIFY·NARROW**

## 질문
Project Intersection의 핵심 설명력이 기존 이론·제도를 조합하는 것 이상으로 남는가?

## 외부 독립 제약

1. Hirschman 계열 Exit–Voice–Loyalty 연구는 이미 exit와 voice를 조직 성과·통제에 대한 별도 반응경로로 다루며, 후속 형식모형은 지도부가 exit/voice를 억제할 유인과 exit 비용을 명시한다. 따라서 `exit/voice가 중요하다` 자체는 Intersection의 고유 이론기여가 아니다.
2. Knight–Leveson의 N-version 실험은 동일 specification에서 독립 개발된 27개 프로그램을 100만 test에 노출했을 때 동시 실패가 통계적 독립 가정보다 훨씬 많음을 보였다. 따라서 `복수 독립 개발자/노드 = 독립 오류경로`도 Intersection 고유 발견이 아니며, 명목적 다양성과 실제 failure independence의 분리는 기존 fault-tolerance 문헌에 강한 선행근거가 있다.
3. polycentric-governance 문헌은 복수의 상호의존적 의사결정 중심을 중앙집중 거버넌스의 대안으로 이미 연구한다. 따라서 `여러 독립 중심이 중앙집중보다 조건부로 강건할 수 있다`도 그 자체로 고유 주장이 아니다.

## claim 역전파

- C002a/C002b: practical exit를 별도 측정하는 프로젝트 규약·증분측정 문제는 유지하지만, exit/voice 분리 자체의 새로움 주장은 **KILL**한다. C002b의 남는 잔차는 `기존 EVL/IR/harm 변수 위에서도 practical-exit/autonomy 측정이 held-out failure detection에 추가 정보를 주는가`로 좁힌다.
- C005: `복수 경로의 독립성이 오류수정에 중요하다`는 일반 명제의 고유성은 **NARROW**한다. 남는 잔차는 인간·AI 혼합계에서 source/evaluator/update/infrastructure lineage를 측정하고, matched-cost single-controller/self-critique 대비 실제 correction 증분을 검증하는 부분이다.
- Project-level: `exit + plurality + decentralization`의 단순 결합을 새 이론으로 주장하는 것은 **KILL 후보**다. 프로젝트의 연구가치는 기존 이론으로 설명되지 않는 operational residual이 외부 held-out test에서 남을 때만 강화될 수 있다.

## 가장 강한 반례

기존 EVL + fault-tolerance/common-mode-failure + polycentric-governance baseline이 Intersection 용어를 제거한 상태에서도 동일한 사례의 실패 탐지·복구 선택·held-out 결과를 동등하거나 더 잘 예측한다면 Intersection의 고유 이론층은 불필요하다.

## 반례의 약점

세 선행문헌을 조합했다고 해서 인간·AI·미래 지능체의 power reversal, preference integrity, evaluator capture, irreversible pruning, deep-time option value를 한 번에 설명한다는 증거는 아직 없다. 따라서 현재 결론은 프로젝트 전체 KILL이 아니라 **고유성 범위 축소**다.

## 최소 결정 실험

새 synthetic ontology를 만들지 않는다. 외부 공개 사례/benchmark에서 두 baseline을 사전 고정해 비교한다.

A. prior-art-only: EVL + common-mode/fault-independence + polycentric governance 변수만 사용.
B. A + Intersection residual 변수: practical exit quality, evaluator/update lineage independence, irreversible branch loss 등 현재 operationalizable한 잔차만 추가.

동일한 held-out target과 동일한 평가비용에서 B가 반복적으로 정보증분을 만들지 못하면 `Intersection-as-distinct-theory`를 NARROW/KILL하고, 재현·통합 benchmark 역할로 축소한다.

## 증거등급

외부 학술 선행연구에 의한 개념/고유성 제약. Intersection의 현실 효능에 대한 독립 empirical replication은 아니다.

## 판정

**MODIFY / NARROW.**
기존 분야가 이미 설명하는 부분을 Intersection의 고유 발견으로 세지 않는다. 다음 정보가치가 가장 큰 작업은 새 toy experiment가 아니라 prior-art-only baseline과 Intersection residual의 외부 held-out 비교다.
