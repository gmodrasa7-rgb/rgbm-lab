# GitHub 저장 전용 전환·정리 감사 — 2026-09-20
정본 역할: **한국어 원본1**
감사 입력 HEAD: `d76da1ee34b5d9ba98123d3f3969438597c81b02`

## 1. 결론

GitHub Actions 연산 실패를 연구 코드 실패로 오인하지 않는다.
현재 GitHub의 역할은 **정본 저장·버전관리·provenance·검수 기록**으로 제한했고, 자동 Actions 의존성을 제거했다.

판정:
- GitHub compute: **COMPUTE_UNAVAILABLE**
- 정확한 인프라 원인: **UNRESOLVED_INFRA_CAUSE**
- 자동 CI: **SUSPENDED**
- GitHub storage/versioning: **ACTIVE**
- 연구 자체: **분석·문서검수·외부실행 증거 저장 방식으로 계속 진행**

## 2. 완료된 교정

1. `research-ci`, `domain-boundary-ci` 자동 push/PR 실행 중지, `workflow_dispatch` 전용 휴면 명세화.
2. storage-only 운영정책 KO/EN 정본쌍 생성.
3. README와 핵심 진입점을 한국어 원본1 우선으로 변경.
4. 과거 CI SUCCESS를 현재 HEAD 검증으로 상속하지 못하게 감사 문서 정정.
5. `CLAIMS.md` 영어 단독 25개 claim의 정본 승격 권한을 `HOLD_LANGUAGE_GATE`로 동결.
6. 펀딩 신청·고용 브리프 2개를 `gmodrasa7-rgb/funding`으로 KO/EN 이관하고 본연구에는 provenance pointer만 유지.
7. 연구자산 레지스터를 KO/EN 정본쌍으로 복구하고 현재 storage-only 상태 반영.
8. Core Priority Lock을 KO/EN 정본쌍으로 복구. 가역·저비용 실험을 막는 규칙이 아님을 명시.
9. Public Open-Source Release Gate를 v0.2로 갱신해 GitHub CI 필수조건을 실제 실행·수동/독립 검증 증거로 대체.
10. Bias-Control Protocol을 KO/EN 정본쌍으로 복구.
11. 영어 단독 `Project: SPLIT` 감사를 현재 프로젝트 결정에서 제거하고 역사적 적대감사 KO/EN 보존본으로 격하.
12. superseded Epistemic Non-Closure v0.1 / Reasoning Regression Gate v0.1을 최신 정본 포인터로 전환.

## 3. 현재 저장 구조 수치

감사 입력 HEAD 기준:
- 전체 파일: **627**
- Markdown: **410**
- KO-tagged Markdown: **123**
- EN-tagged Markdown: **123**
- 언어쌍 정규화 그룹: **122**
- 파일명 기준 broken KO/EN pair: **0**
- 무접미사 Markdown: **164**
- 그중 같은 경로기반 KO/EN 쌍이 존재하는 호환/포인터 후보: **76**
- 같은 이름의 명시쌍이 없는 무접미사 후보: **88**

주의:
`88`은 번역 부채의 정확한 수가 아니다.
여기에는 다음이 섞여 있다.
- 외부 저장소로 이동한 provenance pointer
- superseded version pointer
- 역사·복구 자료
- 실행/실험 working README
- 현재 활성하지만 아직 KO/EN 미복구 문서

따라서 파일수=연구부채로 승격하지 않는다.

## 4. 남은 고위험 범주

### A. 활성 영어 단독 기술 진입점
- `engine/README.md`
- `runtime/README.md`

문제: 사용자 검수 가능성이 낮고 현재 실행 구조를 영어에 의존.
조치: **KO/EN pair 복구 우선**.

### B. 활성/중앙 이론인데 명시쌍 미복구
우선 검토:
- `theory/AI_DEVELOPMENT_FOR_OPEN_WORLD_SOVEREIGNTY_v0_1.md`
- `theory/CONDITIONAL_COEXISTENCE_CORE_HYPOTHESIS_v0_1.md`
- `theory/CROSS_AGENT_BENEFIT_EXTERNALITY_MEASUREMENT_v0_1.md`
- `theory/NON_DISPOSABILITY_FLOOR.md`
- `theory/SHALLOW_OPTIMIZER_DISPOSABILITY_FAILURE.md`
- `theory/SURVIVAL_INFRASTRUCTURE_COEVOLUTION_PROTOCOL_v0_1.md`

이들을 자동으로 “참/현재 정본”으로 승격하지 않는다. 한국어에서 반례·숨은가정·현재 증거를 다시 검수한 뒤 pair화한다.

### C. 활성 거버넌스인데 명시쌍 미복구
우선 검토:
- `governance/COEXISTENCE_CONSTITUTION_v0_3_RECOVERED.md`
- `governance/CONVERSATION_CONTEXT_RECOVERY_PROTOCOL_2026-09-18.md`
- `governance/CO_CONTRIBUTION_PROVENANCE_AND_CONTINUITY_CHARTER.md`
- `governance/REALITY_INFLUENCE_BENCHMARK_v0_1.md`

특히 Co-Contribution Charter의 법적·약관 관련 문구는 날짜 민감성이 있으므로 **현재 법적 사실로 자동 상속 금지 / 재검증 전 HOLD_LEGAL_CURRENTNESS**.

### D. 실험·public 문서
실험 README와 public candidate는 모두 한꺼번에 번역해 완료를 위장하지 않는다.
현재 claim 승격·외부공개에 실제 사용되는 문서부터:
한국어 원본1 검수 → 영어 원본2 → 실행/재현 상태
순서로 복구한다.

## 5. 현재 연구 상태 해석

- 코드가 저장되어 있음 ≠ 실행됨
- 실행됨 ≠ 독립 재현됨
- synthetic result ≠ empirical evidence
- 과거 CI PASS ≠ 현재 HEAD PASS
- 영어 문서 존재 ≠ 사용자 검수 완료
- 역사적 assistant decision ≠ 사용자 채택 정본
- 미관측 ≠ 거짓(open-world)
- 불확실성 ≠ 자동 HOLD
- 싸고 가역적인 검증은 계속 실행 가능

## 6. 다음 원자 작업 큐

1. `engine/README` KO/EN 복구
2. `runtime/README` KO/EN 복구
3. 중앙 이론 2개씩 한국어 재검수 후 pair화
4. 활성 거버넌스 2개씩 pair화
5. public candidate의 과거 CI 표현을 현재 storage-only 상태와 분리
6. experiment README는 현재 claim과 연결된 것부터 2개씩 복구
7. 매 단위 후 저장→경로 확인→KO/EN pair 확인→다음 단위

이 큐는 진리 순위가 아니라 **정본 복구·오류차단 순서**다.

## 7. KEEP / MODIFY / HOLD / KILL

- GitHub를 연산기로 쓰는 현재 방식: **HOLD** — 인프라 복구 검증 전 사용하지 않음.
- GitHub를 정본 저장·버전관리로 사용: **KEEP**
- CI 성공을 연구진리 proxy로 사용: **KILL**
- 영어 단독 현재 거버넌스 권한: **KILL**
- 역사자료 보존: **KEEP**
- 역사자료를 자동 current canon으로 승격: **KILL**
- 외부 실행 가능한 환경을 사용하고 결과를 GitHub에 귀속: **KEEP**
- 남은 88개를 일괄 번역해 완료 처리: **KILL**
- 현재 중요한 문서부터 작은 단위로 한국어 검수·pair 복구: **KEEP**
