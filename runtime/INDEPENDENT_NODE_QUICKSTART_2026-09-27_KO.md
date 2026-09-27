# 독립 연구노드 실행 퀵스타트 — 한글 원본1

날짜: 2026-09-27
상태: 실행경로 추가 / 실제 외부 실행은 아직 미검증

## 목적

ChatGPT 한 세션이나 한 공급자의 메모리·하네스에 Project Intersection 전체를 묶지 않는다.

기존 Intersection Reasoning Runtime은 provider-neutral command contract를 이미 갖고 있었지만 실제 OpenAI-compatible 외부·로컬 모델 adapter가 없었다. 이번 추가는 그 실행 병목을 제거한다.

## 추가된 경로

adapters/openai_compatible_node.py

이 adapter는 stdin의 NodeRequest를 받아 OpenAI-compatible /v1/chat/completions endpoint로 보내고, strict NodeResponse JSON을 stdout으로 반환한다.

지원 가능한 예:
- Ollama 로컬 모델
- Transformers serve
- vLLM / SGLang
- OpenAI-compatible API를 제공하는 다른 독립 endpoint

## 중요한 의미

이것은 안전장치 우회기가 아니다. 연구 권위를 단일 모델 밖으로 이동시키는 실행경로다.

목표:
한 모델의 수렴 -> 전체 연구 수렴
을
서로 다른 모델계열의 blind 출력 -> 비교 -> deterministic gate -> provenance 보존
으로 바꾼다.

## 최소 실행 예시

python tools/run_intersection.py "연구 질문" \
  --generator "python adapters/openai_compatible_node.py --node-id generator-1 --model qwen3:8b" \
  --critic "python adapters/openai_compatible_node.py --node-id critic-1 --model deepseek-r1:8b" \
  --critic "python adapters/openai_compatible_node.py --node-id critic-2 --model gpt-oss:20b" \
  --judge "python adapters/openai_compatible_node.py --node-id judge-1 --model gpt-oss:20b"

기본 endpoint는 http://127.0.0.1:11434/v1 이다. 다른 endpoint는 --base-url로 지정한다.

## 독립성 주의

서로 다른 node_id는 진정한 독립성을 증명하지 않는다. 가능하면 서로 다른 모델 계열, 서로 다른 제공자·실행환경, 서로의 첫 출력을 보지 않는 blind critic을 사용한다.

같은 모델을 역할만 바꾼 결과는 independent replication으로 승격하지 않는다.

## 다음 실제 검증

1. 로컬 endpoint 1개 연결
2. 기존 회귀사례 1개 실행
3. event log 생성 확인
4. 사용자 교정 전 self-detection 여부 확인
5. 통과 후 모델계열 2~3개로 확장

실행로그가 없으면 이 파일과 adapter의 존재를 연구 성공으로 계산하지 않는다.
