# Master TOC 5단계 복구 — PASS 2/5 후보 환원성 1차 선별 — 2026-09-21 — 한글 원본1

상태: **PASS 2 COMPLETE / NO CANON PROMOTION / OPEN-WORLD**

## 0. 선행 정정
PASS 1 보고에서 `MASTER_RESEARCH_TOC_v0_1_KO.md`를 현재 Master TOC처럼 다룬 것은 버전 식별 오류였다.

현재 기계상태 `state/MASTER_TOC_COMPLETION_STATE_v0_2.json`과 `MASTER_RESEARCH_TOC_v0_2_KO.md`를 재확인한 결과:
- 활성 Master TOC: **v0.2**
- v0.1: **상세 개념목차의 보존본/참고층**
- v0.2는 저장소를 5분할하여 과부하 없이 semantic review를 진행하는 활성 구조다.
이 정정은 이후 모든 PASS에 적용한다.

## 1. 이번 PASS의 질문
기존 `GAP A~Z`와 `Facet F0~F16`에 의미적으로 환원되지 않는 잠재개념이 실제로 남는가?

검사대상:
- `docs/recovery/LATENT_CONCEPT_CANDIDATE_INDEX_v0_1_KO.md`의 LC-001~024
- `state/BOTTOM_UP_OMISSION_QUEUE_v0_1.json`
- GAP A~Z
- Facet F0~F16
- 이미 확인된 관련 정본 이론

주의: 이 단계는 **신규 GAP 생성 단계가 아니다.**

## 2. 1차 환원 결과

### 기존축으로 환원 가능 — 다음 PASS의 독립후보에서 제외
- LC-001 → 최종목적/타자편익·외부효과 축
- LC-003 → F15 공통고장·실효다양성
- LC-004 → 독립성·후속지능·F8
- LC-006 → F10/F14 + GAP-U
- LC-007 → F3/F8
- LC-008 → 선호·발달연속성 + F8 + E024
- LC-009 → `INFORMATION_DIVERSITY_GENERATIVITY_v0_1` §5 Productive Ambiguity에 이미 명시
- LC-010 → F4/F10
- LC-011 → GAP-K/O/U의 공격강도·위협분류·측정계약
- LC-012 → LC-010 하위유형 + F4/F10
- LC-013 → F2/F3/F10
- LC-014 → Standing/Resource 분리 + ICM + GAP-J/R
- LC-015 → GAP-J/X/R의 release/commitment/power 측정
- LC-016 → ELC + GAP-X/Y의 유인·포식수익 측정
- LC-018 → F7 Generative Slack
- LC-019 → GAP-B/X/V의 동의·outside option·비가역 부담
- LC-020 → `ABUNDANT_SOVEREIGNTY_FLOOR_v0_1_KO.md` §7에 **pre-abundance honesty**가 이미 직접 존재
- LC-021 → 같은 §7 및 Total ICM Capacity의 성장/역량바닥 연동에 이미 존재
- LC-022 → GAP-T/J/R + F4
- LC-024 → E029 + F2/F9

### PASS 3 역검증 대상으로 남긴 1차 잔여후보
1. **LC-002 — Data Theory / 데이터 변환·생성·반고착 가설**
   - 현재 UFER/F7/F12와 강하게 겹치지만, "지능 발전을 데이터 획득·변환·생성·검증·고착탈출로 기술할 때 추가 예측이 생기는가"라는 잔여 질문은 아직 환원 여부가 확정되지 않음.
   - PASS 3에서 **추가 관측가능 예측이 없으면 MERGE/KILL**.

2. **LC-005 — Productive Affect Signal**
   - F14는 측정개입을 다루지만, valence/salience/boredom-like 신호가 탐색·회피·관계·학습을 조절하는 **기능적 제어 메커니즘** 자체는 A~Z/F0~F16에 직접 대응하지 않음.
   - 주관경험 존재를 전제하지 않는 기능가설로만 검증.

3. **LC-017 — Coexistence Basin**
   - GAP-X/Z/K가 협상·연합·적대내생화를 다루지만, 공존이 자기강화되는 **상태공간의 basin / 경계 / tipping / hysteresis**를 직접 정의하는 축은 확인되지 않음.
   - 단순히 기존 조건부 공존가설을 새 이름으로 재서술한 것이라면 MERGE/KILL.

4. **LC-023 — Universal-policy vs Individualized-node Collision**
   - F3/F14는 역할·측정 문제를 다루지만, 보편 정책과 개별 장기상태의 충돌 자체를 일반화한 식별/거버넌스 문제는 직접 대응축이 약함.
   - GAP-H/P/U로 완전히 환원되는지 PASS 3에서 실제 원문으로 재검증.

## 3. Bottom-up queue 확인
`BOTTOM_UP_OMISSION_QUEUE_v0_1.json`은 현재:
- 한국어 직접미색인 후보 78개: disposition 완료
- 무접미사 non-alias 후보 134개: disposition 완료
- pending: 0

따라서 이 큐에서 **새 독립 GAP를 추가할 근거는 이번 PASS에서 발견하지 않았다.**
단, v0.2 semantic mapping 자체는 아직 진행 중이므로 "추가 누락 없음"을 뜻하지 않는다.

## 4. 판정
- 신규 GAP/FACET 생성: **0**
- PASS 3 실제 artifact 역검증 후보: **LC-002 / LC-005 / LC-017 / LC-023**
- 정본 Master TOC 수정: **없음**
- 상태: **PASS 2/5 COMPLETE**

다음 PASS는 네 후보의 원천 artifact를 직접 읽고, 각각 KEEP / MERGE / HOLD / KILL을 판정한다.
