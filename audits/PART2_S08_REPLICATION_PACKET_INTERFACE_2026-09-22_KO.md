# PART 2 S08 재현 패킷·독립 복제 인터페이스 감사 — 한글 원본1
### 2026-09-22

상태: **INTERFACE DEFINED / LEGACY REPRODUCTION CLASSIFIED / EXECUTION VERIFICATION HOLD**

## 질문

외부 개체가 Project Intersection의 결과를 다시 실행하거나 독립적으로 복제했을 때, 무엇을 최소한 기록해야 하며 어떤 경우에만 독립 외부검증 후보가 될 수 있는가?

S07까지는 출처계보·support scope·falsification boundary를 요구했지만, 실제 전달 패킷의 형식과 **reproduction / replication** 경계가 충분히 고정되지 않았다.

## 핵심 발견 — 외부 실행자 ≠ 독립 구현

기존 E007 공개 번들은 상당히 강한 재현성 자료다.

- 소스 commit 고정
- archive SHA-256 고정
- isolated test
- 실행 명령
- expected summary 고정
- publication boundary 검사
- 외부 post-download verification 기록

그러나 외부 검증자가 **동일한 프로젝트 코드·테스트·timing grid**를 실행한다. 따라서 이것은 다음을 지지한다.

> 공급된 E007 artifact가 선언된 환경에서 계산적으로 재현된다.

하지만 다음을 자동으로 지지하지 않는다.

> 독립 구현 계보에서도 같은 메커니즘/결론이 재현된다.

같은 구현의 버그가 외부 실행에서도 그대로 재현될 수 있기 때문이다.

## 세 등급 분리

1. **EXTERNAL_REPRODUCTION**
   - 프로젝트 제공 code/data/artifact를 외부에서 재실행.
   - 계산 재현성 확인.
   - 독립 positive support 불가.

2. **INDEPENDENT_SYNTHETIC_REPLICATION**
   - 외부 계보가 구현을 독립적으로 재구성하고 사전고정 synthetic claim을 검사.
   - 성공해도 구성된 model/benchmark 범위만 지지.

3. **INDEPENDENT_EMPIRICAL_REPLICATION**
   - 외부 계보가 현실 자료/관측으로 사전고정 claim을 검사.
   - 성공해도 명시된 population/domain·endpoint·protocol 범위만 지지.

## S08 packet 최소계약

기계 스키마: `state/PART2_S08_REPLICATION_PACKET_SCHEMA_v0_1.json`

validator: `engine/replication_packet.py`

필수 축:
- claim/version/support scope/falsification boundary
- 결과 해석 전 endpoint·analysis rule 고정
- source snapshot 및 input artifact integrity
- runtime/dependency/command/randomness policy
- executor·source lineage·implementation/data/evaluator independence
- shared-lineage disclosure
- result class와 output integrity
- negative/null 보존
- provenance

## 사전고정 무결성

단순히 문서에 “미리 정했다”고 적는 것만으로는 약하다.

따라서 future positive 후보는:
- `PROSPECTIVE_PINNED` precommitment,
- 결과 전 고정된 integrity reference,
- 결과 record가 동일 integrity reference를 보존

해야 한다.

과거 자료를 S08 형식으로 나중에 옮긴 `LEGACY_RECONSTRUCTED` packet은 provenance에는 유용하지만 positive 후보가 될 수 없다.

## E007 worked example

`state/PART2_S08_E007_EXTERNAL_REPRODUCTION_PACKET_v0_1.json`

판정:
- mode: **EXTERNAL_REPRODUCTION**
- result: **REPRODUCED**
- implementation independence: **NO**
- independent external replication: **false**
- positive-support eligible: **false**
- precommitment record: **LEGACY_RECONSTRUCTED**

즉 E007의 기존 재현 성과를 깎는 것이 아니라, 그 성과가 실제로 증명하는 범위를 정확히 제한한다.

## 실패/null 결과

packet은 성공증명서가 아니다.

다음도 정상적인 완료 결과로 보존한다.
- NULL
- NEGATIVE
- CONTRADICTORY
- MIXED
- INCONCLUSIVE

negative/null을 없애야 packet이 통과하는 구조라면 publication bias를 코드로 내장하게 된다.

## 가장 강한 반례

조건을 너무 엄격하게 만들면 실제로 유용한 외부검증이 문서 미비 때문에 버려질 수 있다.

반대로 느슨하면:
- 같은 코드,
- 같은 데이터,
- 같은 evaluator,
- 같은 benchmark,
- 같은 분석 pipeline

을 다른 실행자 이름만 붙여 “독립복제”로 세탁할 수 있다.

따라서 S08 validator는 **형식·계보 일관성만 검사**하고 다음을 의도적으로 하지 않는다.

- 현실 독립성 인증
- positive support 자동 활성화
- scientific truth 판정

구조적으로 유효한 positive 후보도 별도 S06/S07 검토로 넘긴다.

## 현재 인식론적 상태

- reproduction/replication 분리: **TRUE_SUPPORTED**
- validator 저장: **TRUE_SUPPORTED**
- 회귀테스트 저장: **TRUE_SUPPORTED**
- 현재 저장소에서 실제 테스트 실행 PASS: **UNRESOLVED**
- E007 독립 외부복제: **FALSE_SUPPORTED**
- 실제 외부 lineage 독립성: **OUTSIDE_REPOSITORY_METADATA_SUPPORT**
- 현재 positive-support edge/type: **0 / 0**

## 판정

- reproduction/replication 분리: **KEEP**
- 외부 재실행 → 독립 support 승격: **KILL**
- packet 형식 → 현실 독립성 증명: **KILL**
- prospective precommitment integrity: **KEEP**
- negative/null 보존: **KEEP**
- 현재 positive support 활성화: **KILL**

## 다음 관문

**PART 2 S09 — Replication Packet Attack Audit & First Prospective Pilot Selection**

S08 interface를 공격해 우회경로를 찾고, 기존 실험 중 하나를 최초 prospective independent-replication 후보로 선정한다.
