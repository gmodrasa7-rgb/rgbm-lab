# Project Intersection — 비공개 대화실록·사료 출처 색인
**실록 v0.1.0(병합·보존) / v0.2.1(정적검증 활성) · 기준일 2026-10-21 · PRIVATE SOURCE ARCHIVE / NOT THE RESEARCH CANON**

> 이 저장소는 비공개 `gmodrasa7-rgb/rgbm-lab`임을 GitHub API metadata에서 확인. 이 폴더의 내용을 공개 저장소에 복제·요약 공개하지 않는다. 저장소 협업자·GitHub 서비스 접근까지 차단하는 암호화 공간은 아님.

## v0.2.1 증분 — 경쟁 병합 보존형 출처 검사

- [이전 원장 고정 해시·사후 교정 감사](PROVENANCE_AUDIT_v0_2_1_KO.md) — 원문 진위와 저장 무결성의 상한 구분.
- [신규 문장 직접 발췌 S005](TRANSCRIPT_DELTA_2026-10-21_KO.md) — 글자 같은 S002와 동일 메시지인지 미인증.
- [추가 사건·교정 데이터](EVENTS_v0_2_1.json) — 기존 v0.1/v0.2 원장 수정 없음.
- [잠금 사료 감사기](pi_chronicle_verify_v0_2_1.py) · [반증시험](test_pi_chronicle_verify_v0_2_1.py).
- **경쟁 작업 충돌 예방:** v0.2.0 EVENTS 원전은 이미 private main에 있었고, 겹치는 작업 PR #138은 비병합 종료. 기존 S004/A001 보존.

## PI-CHRONICLE v0.2.0 재귀개선 진입점

- [RCL 재귀개선 규약](RECURSIVE_PROTOCOL_v0_2_KO.md) — 출처·증거·반증·정정·증분 버전 관리.
- [증분 사건·정정 원장](EVENTS_v0_2.json) — v0.1.0 원장 변경 없이 S004와 A001 추가.
- [정적 감사 도구](pi_chronicle_validate_v0_2.py) — PRIVATE 여부·이전 Git blob·사료 원전·중복 식별 검사.
- [결함주입 회귀시험](test_pi_chronicle_validate_v0_2.py) — 오류 조건 8종 + 정상 1종 검증.
- [.github CI](../../../.github/workflows/pi-chronicle-integrity.yml) — 비공개 저장소 전용. 실행 사실은 별도 확인.

**현재 상태:** v0.2.1 ACTIVE_STRUCTURAL_ONLY. 비공개 PR #137 병합·GitHub CI·main 재열람 확인. 첫 재귀 정정 RCL-001 기록. 전체 대화 자동회수·독립 복구는 미구현.

## 사용 순서
1. [보존·증거 경계 규약](PROVENANCE_POLICY_v0_1_KO.md) — 원문·맥락요약·GitHub 원전 분리.
2. [현재 접근 가능한 대화 원문 발췌](TRANSCRIPT_2026-10-21_PARTIAL_KO.md) — 발화자·순서·전문 여부 명시.
3. [과거 사건 복원 연표](RECONSTRUCTED_TIMELINE_2026-09-13_2026-10-21_KO.md) — 대화 전체 원문 아님.
4. [기계판독 사건 목록](EVENTS_v0_1.json) — event_id, proof_class, source_pointer, conflict, research link.
5. 기존 [복구 규약](../LONG_TERM_MEMORY_PLATFORM_2026-09-15.md), [연구 최종목적 정본](../../../state/MASTER_FINAL_PURPOSE_EXECUTION_CANON_2026-10-09_KO.md)과 대조.

## 절대 지켜야 할 것
- 원문 보존 ≠ 요약 재작성 ≠ AI 기억. 인용은 확인된 원문에만 사용. ChatGPT 모든 과거 대화 전수 추출/백업 **아직 아님**.
- 연구 목적·논문·가설의 current는 기존 theory/research/state 정본 우선. 실록은 **연구 질문이 왜 바뀌었는지, 누가 지적했는지, 무엇을 교정했는지의 사료층**.
- 개인·가족·의료·계좌·금융 원본·비밀번호·인증정보를 이 폴더에 자동 수집하지 않음. 원문에 불가피하게 포함되면 별도 접근 정책·가림·출처 기재 필요.
- 향후 대화에서 출처 확인이 필요한 경우 GitHub **private read-back 후** 실록 사건을 인용하고, 개별 주장은 공식 연구 정본·원저자 문헌·실험 결과와 재대조.
- 사용자가 자료 삭제·공개 범위 변경을 요구하면 원장과 Git 이력의 잔존·백업 가능성까지 알릴 것. 공개 정책으로 전환되는 것은 자동화하지 않음.

**완전성:** 현재 대화의 확인된 사용자 원문 3건, 이전 대화와 연구 기록에서 회수된 사건의 **증류본**. ChatGPT 전체 과거 대화의 원본 로그·모든 메시지·모든 시각·AI 전체 답변은 미확보.

**버전 원칙:** v0.1.0은 변경 없이 보존; v0.2.0은 별도 증분·재귀 검사 계층. v0.2.0의 상태는 main 병합·read-back 후 확정.
