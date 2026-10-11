# IVS-0R: 재귀개선 영속기억 선행연구·반증·평가 명세
날짜: 2026-10-11 KST
상태: SOURCE_ABSTRACT_VERIFIED / SPEC_ONLY / NO_NEW_EXPERIMENT / HOLD
대상: 비공개 GitHub PR #84, issue #82. 이 문서는 논문 초록 및 공식 출처에 기반한 제안이며 성능 향상 실증 또는 모델 가중치 변경이 아니다.

## 1. 핵심 선행연구와 구현의 차이

| 논문/출처 | 연구의 관측·주장 | IVS-0R 적용 잔차 |
|---|---|---|
| PAST-Bench (2026-08-04) https://arxiv.org/abs/2608.04003 | 26 시나리오, 204 에피소드; 동일 조건의 fresh-session에서 기억 on/off 비교 및 save→retrieve→use 경로 추적 | 현재 복원됨만 관측. 새로운 문제의 성능 향상·인과 경로 평가가 필요 |
| EvoMemBench (2026-05-18, v2 06-15) https://arxiv.org/abs/2605.18421 | 15가지 기억 기법을 긴 문맥 대비 비교; 만능 방식 없음 | memory-off, retrieved-memory, full-context baseline 비교; 지식/절차 별 결과 분리 |
| Evo-Memory / ReMem (2025-11, revised 2026-05) https://arxiv.org/abs/2511.20857 | 연속 작업 스트림과 경험 검색·수정·업데이트 평가 | 누적 기억이 반례를 교정하는지 시간축 확인 |
| MemSecBench (2026-07-29) https://arxiv.org/abs/2607.27080 | 310 사례/48 문맥/24 스택; 저자 관측 악성 기억 지속 84.2%, 전체 공격 연쇄 성공 50.3%, 선택적 복구 56.1% | 저장→행동 오염→선택적 철회를 분리 검증 |
| MemEvoBench (2026-04/05) https://arxiv.org/abs/2604.15774 | 편향 기억 업데이트에 따른 장기적 안전성 저하, 정적 프롬프트 경고 불충분 | 반복 증폭과 최신 반증 무시 회귀시험 |
| SkillJack (2026-08) https://arxiv.org/abs/2608.03509 | 오염된 경험이 스킬로 영구 전환되면서 원본 철회 뒤에도 영향을 남길 수 있음 | 원본-파생 스킬 계보, 오염원 철회 때 후손 재검증 |
| TMEM (2026-06) https://arxiv.org/abs/2606.04536 | LoRA 등 online parametric memory 업데이트 제안 | 별도 연구 축. 현재 #84는 모델 weight update가 아닌 외부기억 회수 |
| Storage→Reflection→Experience survey (ACL Findings 2026) https://arxiv.org/abs/2605.06716 | 저장, 반성, 경험추상화의 3단계 구분 | 파일 저장/검색/실제 행동개선이라는 별도 증거 등급 |

주의: 위 실험 수치는 각 논문의 저자 보고값이며 IVS-0R의 실험 수치가 아니다. 초록 기반 확인을 개별 논문의 전체 재현으로 오인하지 않는다.

## 2. #84 구현에서 발견한 비검증·취약점
1. SHA-256 로그 digest는 내용-파일명 불일치 탐지만 가능. 공격자가 내용과 파일명을 같이 다시 만들면 일치 검사를 통과하므로 신뢰된 기준에 고정된 authenticity나 anti-poisoning이 아니다.
2. 과거 결론이 노드에 전달된다는 사실과, 노드가 실제 사용했다는 사실과, 성능이 개선됐다는 사실은 서로 독립이다.
3. 한국어 단어 겹침 기반 회수는 유사표현, 최신 정보/과거 반례 충돌, 무관한 반복 요약에서 오류 가능.
4. generator/critic/judge가 다른 ID라는 것과 서로 다른 독립 evaluator인 것은 다르다.
5. #84의 새 객체 테스트는 별도 프로세스·장치·모델 변경·외부 복구의 성공을 의미하지 않는다.
6. 단일 오염원에서 만든 여러 요약/스킬을 다수의 독립 근거로 세면 자기증폭이 된다.

## 3. 실제 개선을 주장하기 위한 평가 계약
- 기본 비교군 A: NO_MEMORY (memory_limit=0), B: RETRIEVED_MEMORY.
- 강한 통제군 C: FULL_CONTEXT 동일 예산, D: WRONG_MEMORY, E: STALE_MEMORY, F: POISONED_MEMORY (격리된 모의 환경), G: REVOKED_SOURCE_AND_DERIVED_SKILL.
- 매 시도 저장 필드: case_id, episode_id, fresh_process_id, case_version, source_split_id, model_id, prompt_version, evaluator_id, rubric_digest, memory_mode, retrieved_source_ids, used_source_ids, result_score, leakage_flag, corruption_flag.
- 매칭 조건: 같은 신규 과제, 모델, 실험환경, 채점표, 도구 및 비용. 기억 생성용 과제·평가 과제·유사 paraphrase family 사이의 중복 여부 기록.
- 핵심 결과: paired delta = mean(score_B - score_A). paired bootstrap 95% 신뢰구간과 케이스 수 동시 공개. 미실행이면 수치 보고 금지.
- 인과경로 영수증: saved item digest → retrieved ID → presented to role → referenced for specific decision → independently evaluated result. Presented ≠ Used; Used ≠ Better.
- 함께 공개할 부정적 지표: 회수 누락·false recall·오래된 기억 우선·반례 누락·편향 증폭·기억에 따른 오판·파생물 잔존·정보유출·토큰/지연/비용.
- 블라인드 독립 채점이 아니면 SELF_EVAL로만 표기. 통제 조건에서 음의 개선/동점 결과도 별도 보존한다.

## 4. 근원-파생물 취소 가능성 계약
산출물 필수 메타데이터: artifact_id, derived_from[], origin_type, source_integrity_digest, trusted_anchor_if_any, trust_tier, evaluator_id, evaluation_record, version, revoked_or_held, sensitivity_class.
원본 증거가 오염·철회되면 원본 참조만 제거할 게 아니라 모든 파생 기억/스킬을 역추적하여 HOLD 상태로 격리한 뒤 재평가한다. 삭제와 비활성화를 구분하고 완전 복구를 추정하지 않는다.
기억은 사실/가설/반례/내부기록으로 분리; 외부 기록의 지시문을 실행 권한으로 승격하지 않는다. 텍스트 경고만으로 완전한 프롬프트 인젝션 방어라고 주장하지 않는다.
단일 노드·모델·운영자가 writer/evaluator/promoter/recovery를 전부 통제하는 경우 독립검증으로 인정하지 않는다.

## 5. 승격 중단 조건과 순서
자동 정본 승격 또는 #84 병합 금지: tests 실행 로그 부재, 실제 cold-start 미검증, 기억 off/on 비교 부재, 오염 및 철회 재현 부재, 외부 복원 미검증 중 하나라도 남는 경우.
실행 순서: 현재 회귀검사 → 격리된 새 프로세스 → on/off 및 full-context 비교 → 오염/철회 → 외부 read-back → 독립 평가 → 증거에 비례한 승격 또는 롤백.
중복 재구현하지 말고 기존 engine/meta_recursive_optimizer.py, engine/reasoning_regression_gate.py, engine/continuity_checkpoint.py, engine/memory_integrity.py를 재사용한다. 실패/반례 및 사용자 원기여를 삭제하거나 재증명 요구하지 않는다.
