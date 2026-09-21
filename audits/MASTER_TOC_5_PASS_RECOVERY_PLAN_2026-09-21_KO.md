# Master TOC 5단계 복구 작업 계획 — 2026-09-21 — 한글 원본1

상태: ACTIVE / SMALL-BATCH / FAIL-CLOSED

목적: Master TOC의 의미론적 누락을 줄이되, 대규모 일괄수정으로 인한 중단·충돌·잘못된 승격을 피한다.

## 5단계
1. 현재 정본·다면색인·coverage·기존 R1~R5 감사와 전체 tree를 읽기 전용으로 대조한다. **완료.**
2. 기존 GAP A~Z와 다면색인 F0~F16에 환원되지 않는 후보만 1차 선별한다. 새 이론으로 승격하지 않는다.
3. 선별 후보를 실제 artifact 내용과 역대조하여 KEEP / MERGE / HOLD / KILL 판정한다.
4. KEEP/MERGE만 Master TOC·Facet Index·Coverage Matrix에 최소 수정으로 반영하고 한글 원본1→영어 원본2 순서로 동기화한다.
5. 최종 역감사: 중복, 링크, 버전, 한영 의미보존, 목차→실제 파일 도달성, 미승격 RAW 보존을 검수한다.

## 단계별 중지 규칙
- 각 사용자 지시당 한 단계만 진행한다.
- 각 단계 종료 시 실제 GitHub 상태를 재확인한다.
- 관측되지 않은 항목을 자동으로 “없음” 처리하지 않는다.
- 후보명 증가를 진전으로 보지 않는다. 기존 축으로 환원 가능하면 병합/폐기한다.
- 단계 1에서는 정본 목차 자체를 수정하지 않는다.

## 단계 1 확인
- 저장소: gmodrasa7-rgb/rgbm-lab, main.
- Master TOC, Facet Index, Research Axis Coverage Matrix, Research Map 확인.
- Markdown artifact 711개 및 핵심 research/theory/governance/reviews/audits 경로를 역탐색.
- 기존 R5가 이미 “단일 계층 목차의 누락”을 발견해 다면색인을 도입했음을 확인.
- 현재 GAP A~Z는 모두 확정 이론이 아니라 서로 다른 gap type의 후보/통합/측정/실행 부채가 섞여 있으므로 다음 단계에서 신규성·환원가능성을 먼저 공격한다.

판정: PASS 1/5 COMPLETE.