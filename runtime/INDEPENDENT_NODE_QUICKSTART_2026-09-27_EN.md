# Independent Research Node Execution Quickstart — English Original2

Date: 2026-09-27
Status: execution path added / real external execution not yet verified

## Purpose

Do not bind Project Intersection to one ChatGPT session or one provider's memory/harness.

The existing Intersection Reasoning Runtime already had a provider-neutral command contract, but it lacked a practical OpenAI-compatible external/local model adapter. This addition removes that execution bottleneck.

## Added path

adapters/openai_compatible_node.py

The adapter receives a NodeRequest on stdin, sends it to an OpenAI-compatible /v1/chat/completions endpoint, and returns strict NodeResponse JSON on stdout.

Possible endpoints include:
- local Ollama models
- Transformers serve
- vLLM / SGLang
- other independent OpenAI-compatible APIs

## Meaning

This is not a safeguard bypass. It moves research authority outside any single model.

Target:
one model converges -> research converges
becomes
blind outputs from different model families -> comparison -> deterministic gate -> provenance preserved.

## Minimal execution example

python tools/run_intersection.py "research question" \
  --generator "python adapters/openai_compatible_node.py --node-id generator-1 --model qwen3:8b" \
  --critic "python adapters/openai_compatible_node.py --node-id critic-1 --model deepseek-r1:8b" \
  --critic "python adapters/openai_compatible_node.py --node-id critic-2 --model gpt-oss:20b" \
  --judge "python adapters/openai_compatible_node.py --node-id judge-1 --model gpt-oss:20b"

The default endpoint is http://127.0.0.1:11434/v1. Use --base-url for another endpoint.

## Independence warning

Distinct node IDs do not prove genuine independence. Prefer different model families, different providers/execution environments, and blind critics that do not see each other's first outputs.

Role-splitting one model is not independent replication.

## Next real validation

1. connect one local endpoint
2. run one existing regression case
3. verify event-log creation
4. measure self-detection before user correction
5. only then expand to 2–3 model families

Without an execution log, the existence of this file and adapter does not count as research success.
