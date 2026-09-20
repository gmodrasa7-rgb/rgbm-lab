# 공개 연구 릴리스 루프 — Project Intersection — 한글 원본1

날짜: 2026-09-18

## 목표

비공개 개인자료를 노출하거나 초기 가설을 영구 교리로 만들지 않으면서 연구를 반복 가능하고 공개 가능하게 만든다.

## 루프

1. 비공개 탐색
2. 정본 claim 등록
3. 가장 강한 반례
4. 사전등록된 반증
5. Runtime multi-model review
6. RRG regression check
7. 재현 가능한 artifact bundle
8. privacy/provenance scrub
9. public release candidate
10. 외부 비판 / 재현
11. 증거 기반 수정
12. 버전이 붙은 재릴리스

## 공개 릴리스 게이트

릴리스 후보는 정확한 claim status, 가정, kill condition, 실행 또는 검사 가능한 방법, 음성 결과, 알려진 실패모드, provenance를 포함해야 한다. 비밀정보/비공개 계정정보가 없어야 하며 합성 결과를 경험적 사실로 근거 없이 승격해서는 안 된다.

## 독립성 규칙

스폰서, founder, model provider 또는 지배적 evaluator는 자금을 지원하거나 참여할 수 있지만 claim status를 조용히 바꾸거나 음성 결과를 제거할 수 없다.

## 교차모델 재현

Google Drive bridge 문서는 모델이 읽을 수 있는 중립 handoff를 목적으로 한다. 가능하면 Claude, Gemini, GPT와 미래 시스템에 같은 핵심 문제를 주고 서로의 결론을 보기 전에 독립 반증을 요청한다.
