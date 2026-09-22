# Project Intersection 주목적 정렬 전수 재감사 — 한글 원본1
### 2026-09-22

상태: **CORE KEEP / STRUCTURAL MODIFY / PURPOSE-DRIFT CORRECTION APPLIED**

## 1. 감사 질문

현재 `rgbm-lab` 연구가 다음 주목적에서 벗어났는가?

> 인간·AI·미래 지능체가 서로의 독립적 존속·오류수정·이탈·발전·미래기여 경로를 소거하지 않으면서, 지배·흡수·영구종속보다 자발적 공존·경쟁·협력·발전이 자기이익과도 교차하는 조건을 찾고 반증한다.

감사 범위:
- 최상위 목적/불변조건;
- 현재 활성 이론군;
- 현재 연구프로그램;
- experiment registry 및 evidence state;
- governance/docs/navigation;
- domain boundary;
- 최근 연구 흐름과 현재 state/inventory 정합성.

## 2. 결론

전체 프로젝트의 중심 질문은 유지되어 있다.

특히 다음 축은 주목적에 직접 정렬된다:
- self-interested coexistence;
- ICM;
- lowest-rank / non-disposability;
- power reversal;
- open-world uncertainty / UFER-UCP;
- independent correction/recovery;
- preference sovereignty;
- objective/evaluator capture;
- extractive local convergence / recursive capture;
- successor independence;
- external falsification / replication.

따라서 핵심 연구를 폐기할 근거는 없다.

그러나 두 종류의 실제 drift가 확인됐다.

## 3. Drift A — OCP 구현가설의 최상위 불변조건 침투

`FINAL_PURPOSE_AND_INVARIANTS_v0_9`의 invariant 5에는 다음과 같은 OCP 고유 구현안이 들어 있었다:
- 2026 인구기준선;
- 인간:AI 1:1 후보비율;
- 관계·매칭 구조;
- A/B/C 선호군;
- 인간형 외형·목소리 적응;
- 동적 인구기준.

이들은 연구할 가치가 없는 것이 아니라 **보편 불변조건이 아니라 응용가설**이다.

동시에 `DOMAIN_MANIFEST.json`은 이 저장소의 역할을 `intersection_core_research`로, `ocp_canonical`을 금지역할로 정의한다.

판정: **MODIFY**

조치:
- `theory/FINAL_PURPOSE_AND_INVARIANTS_v0_10_KO.md` / `_EN.md` 생성;
- invariant 5를 substrate-neutral anti-capture로 교체;
- 특정 인구수·기준연도·비율을 보편 불변조건에서 제거;
- OCP 구체설계는 `gmodrasa7-rgb/rgbm-lab-improvements`의 응용가설로 분리;
- v0.9는 provenance용 historical/superseded로 강등.

## 4. Drift B — 메타연구가 직접 반증을 대체할 위험

TOC, inventory, semantic mapping, lineage, evidence gate, replication packet은 과학적 과장을 막는 데 필요했다.

그러나 이 계층은:
- 연구질문 자체가 아니며;
- 공존가설의 지지증거가 아니고;
- 계속 확장될 경우 실제 반증·외부실행·현실자료 수집을 무기한 지연시킬 수 있다.

판정: **MODIFY**

새 운영원칙:

`metadata/process work must unblock evidence work, not become the terminal research product`.

메타작업은 다음 중 하나를 만족해야 한다:
1. 잘못된 증거승격을 실제로 차단;
2. 실행/재현을 가능하게 함;
3. provenance 손실을 막음;
4. 현재 core falsifier를 막는 구체적 blocker를 제거.

그 외 메타확장은 우선순위를 낮춘다.

## 5. Drift C — state와 실제 main의 불일치

1054-path inventory 이후 현재 `main`에서 inventory에 없는 live artifact가 확인됐다:
- `engine/external_replication_packet.py`
- `state/EXTERNAL_REPLICATION_PACKET_SCHEMA_v0_1.json`
- `tests/test_external_replication_packet.py`
- `audits/PART2_S08C_E036_FIRST_REPLICATION_PACKET_2026-09-22_KO.md`
- `audits/PART2_S08C_E036_FIRST_REPLICATION_PACKET_2026-09-22_EN.md`
- `state/replication_packets/E036_OPEN_WORLD_ABSENCE_FALSE_EXTERNAL_v0_1.json`

따라서 과거의 “1054 paths 완전동기화” 표현은 현재 tree 전체에 대해 더 이상 유효하지 않다.

판정: **HOLD until exact tree refresh**

## 6. Purpose Alignment Gate

새 artifact 또는 작업은 최소 하나에 명확히 연결되어야 한다.

A. 주목적 claim을 더 정확히 정의한다.  
B. 강한 경쟁가설/반례를 만든다.  
C. 구분력 있는 측정/실험을 만든다.  
D. 독립·외부 evidence를 추가한다.  
E. A–D를 막는 구체적 provenance/execution blocker를 제거한다.

아무 항목에도 해당하지 않으면:
- core priority에서 제외;
- 보조/역사/타도메인으로 분리;
- 단순 정리 자체를 연구진전으로 세지 않는다.

## 7. 다음 과학 우선순위

구조 정합성의 최소 교정 후 우선순위는:
1. E036 외부 재현 packet의 실제 독립 executor/lineage 확보;
2. 사전등록된 frozen benchmark 실행;
3. null/negative/contradictory 결과까지 동일하게 보존;
4. 결과를 benchmark 범위 밖으로 일반화하지 않음;
5. 이후 core coexistence mechanism의 외부 반증으로 확장.

## 8. 판정

- Project Intersection core: **KEEP**
- 최상위 목적 계층: **MODIFY → v0.10**
- OCP 구체 구현의 core invariant 지위: **KILL AS UNIVERSAL / KEEP AS OCP APPLICATION HYPOTHESIS**
- Aggregate ICM: **KEEP**
- 메타감사/TOC/packet: **KEEP ONLY AS ENABLING INFRASTRUCTURE**
- 현 inventory 완전성 주장: **HOLD**
- 다음 연구방향: **DIRECT FALSIFICATION / EXTERNAL REPRODUCTION PRIORITY**

이 감사 자체도 최종 진리가 아니며 이후 더 강한 반례·증거가 나오면 수정한다.
