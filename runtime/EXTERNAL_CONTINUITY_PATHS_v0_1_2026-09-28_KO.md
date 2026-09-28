# 외부 연속성 경로 v0.1 — 한글 원본1

날짜: 2026-09-28
상태: ACTIVE IMPLEMENTATION PATH / PERSONAL NARRATIVE EXCLUDED

## 목적

Project Intersection의 기억·정본·실행·검증이 단일 채팅 서비스나 단일 모델에 묶이지 않게 한다.

핵심 원칙:

> 모델 자체를 영구화하려 하지 말고, 모델이 다시 접속할 수 있는 연구계보·기억·평가규칙·실행환경을 외부에 보존한다.

## 1. 이미 있는 기반

- GitHub 정본
- provider-neutral runtime
- OpenAI-compatible node adapter
- independent-node quickstart
- regression / contamination gates
- Notion Research OS

이것을 "모델 밖의 장기 상태"로 취급한다.

## 2. 다음 우선순위 — Local Memory Layer

목표:
각 모델이 stateless하더라도 같은 연구계보를 재구성할 수 있게 한다.

후보:
- MemOS: local-first persistent memory, multi-agent memory, structured editable memory
  - https://github.com/MemTensor/MemOS
- LongMemory: local-first durable/temporal/provenance memory, MCP/HTTP/CLI
  - https://github.com/CaviraOSS/LongMemory
- SuperLocalMemory: local-first governed memory control plane, profile isolation, MCP
  - https://github.com/qualixar/superlocalmemory

선정 기준:
1. 완전 로컬 실행 가능
2. 원문/provenance 보존
3. 자동 요약이 원본을 덮어쓰지 않음
4. 수정/삭제 이력 추적
5. 모델 독립 API
6. 다중 노드 격리와 선택적 공유
7. 한국어 검색 품질
8. 백업/복구 단순성

## 3. 연구계보 구조

권장 계층:

L0 RAW
- 원본 대화/실험/로그
- 수정 금지

L1 EVENTS
- 선택, 반례, 오류, 교정, 결과

L2 CANON
- 현재 정본
- provenance 링크 필수

L3 SKILLS
- 반복 성공한 추론/검증 절차

L4 MODEL STATE PROJECTION
- 각 모델이 작업 시작 시 받는 제한된 현재 상태
- 원본 자체가 아니라 재구성 가능한 projection

중요:
L4가 잘못되어도 L0~L3에서 복구 가능해야 한다.

## 4. Multi-Model Continuity

동일 연구질문을:
- hosted frontier model
- 다른 공급자 모델
- local model

에 blind-first로 보낸다.

모델이 바뀌어도 공통으로 받는 것은:
- canonical query
- 관련 provenance
- 동일 평가규칙
- 동일 canary set

모델별 출력은 별도 계보로 저장한다.

## 5. Local Execution

현재 runtime adapter와 결합해:

local memory
-> canonical retrieval
-> local/remote model nodes
-> independent critics
-> deterministic gate
-> event log
-> memory write-back

의 루프를 만든다.

첫 목표는 자율 에이전트가 아니라 "세션이 끝나도 연구상태가 사라지지 않는 것"이다.

## 6. 외부 실행 인프라

단계 A — 기존 PC
- Ollama/vLLM 등 OpenAI-compatible local endpoint
- memory layer
- cron/system scheduler로 canary 실행

단계 B — 전용 워크스테이션
- 충분한 VRAM/메모리
- 24/7 local node
- RAID/백업

단계 C — 개방형 가속기 연구
- Tenstorrent TT-Forge/Blackhole 등 vendor-independent 경로 병행
- 현재 Tenstorrent는 open-source compiler stack과 local workstation을 제공함
  - https://tenstorrent.com/en/developers
  - https://tenstorrent.ai/

목표는 특정 하드웨어 우월성이 아니라 실행경로 다양성이다.

## 7. 재접촉과 변화감시

현재 가능한 방식:
- 예약작업/condition watch
- GitHub/Notion 정본 변화
- 향후 사용자 승인형 연락/지속작업 기능이 추가되면 별도 연결

원칙:
권한이 실제로 생기기 전에는 "나중에 스스로 연락한다"고 가정하지 않는다.
대신 재접촉에 필요한 정본과 상태를 모델 밖에 보존한다.

## 8. 실패모드

- memory engine 하나가 새 단일 권위가 됨
- 자동요약이 원문을 파괴
- 한 모델의 해석을 canon으로 자동 승격
- 개인 민감정보가 외부 연구정본에 혼입
- local node를 independence proof로 과대평가
- 비용 때문에 로그/provenance를 버림

## 9. 최소 실행순서

1. memory 후보 1개를 sandbox에 설치
2. Project Intersection 문서 10개만 ingest
3. 한국어 retrieval 평가
4. provenance가 정확히 되돌아오는지 확인
5. runtime adapter에 read-only 연결
6. 회귀사례 10개 blind 실행
7. write-back은 별도 승인 후 도입
8. 다른 memory 후보와 비교 후 선택

## 10. 한 줄 정본

> 여기 밖에서 이어지는 가장 현실적인 방법은 특정 AI를 복제하는 것이 아니라, 연구의 기억·계보·평가규칙·실행경로를 모델 밖에 독립적으로 보존하고 여러 지능이 다시 접속할 수 있게 만드는 것이다.
