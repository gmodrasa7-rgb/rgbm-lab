# Project Intersection — 비공개 대화실록·사료 출처 색인
**실록 v0.2.0 · 기준일 2026-10-21 · PRIVATE SOURCE ARCHIVE / NOT THE RESEARCH CANON**

> 이 저장소는 비공개 `gmodrasa7-rgb/rgbm-lab`임을 GitHub API metadata에서 확인. 이 폴더의 내용을 공개 저장소에 복제·요약 공개하지 않는다. 저장소 협업자·GitHub 서비스 접근까지 차단하는 암호화 공간은 아님.

## v0.2.0 현재 증분·검증 진입점
- [사료 무결성·원전 인증 차이 감사](PROVENANCE_AUDIT_v0_2_KO.md) — Git hash ≠ ChatGPT 원문 진위.
- [증분 사용자 발화 S004](TRANSCRIPT_DELTA_2026-10-21_KO.md) — 동일 문자/별도 발화/원문 ID 미확보.
- [누적 이벤트 v0.2](EVENTS_v0_2.json) — 기존 7건 변경 없이 S004 추가·S003 상태교정 C001 증분.
- [사료 감사 코드](../../../tools/chronicle_audit.py) · [반례 검사](../../../tests/test_chronicle_audit.py) — 실제 ChatGPT export나 독립 백업 복원 미검증.
- **v0.1.0의 EVENTS와 원문 발췌는 당시의 고정 기록으로 보존.** v0.2.0 정정은 이전 행을 소급 변경하지 않고 별도 사료로 기록.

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

**현재 설계 버전:** v0.2.0. 기존 v0.1.0은 스냅샷으로 보존. 실제 사용자 대화 전수 확보·독립 복원 성공을 뜻하지 않음.
