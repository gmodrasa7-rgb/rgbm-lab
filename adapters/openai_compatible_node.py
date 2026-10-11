from __future__ import annotations

import argparse
import json
import os
import sys
from urllib import request as urlrequest
from urllib.error import HTTPError, URLError
from urllib.parse import urlsplit


def _extract_json(text: str) -> dict:
    raw = text.strip()
    if raw.startswith("~~~"):
        lines = raw.splitlines()[1:]
        if lines and lines[-1].strip() == "~~~":
            lines = lines[:-1]
        raw = "\n".join(lines).strip()
    try:
        value = json.loads(raw)
        if not isinstance(value, dict):
            raise ValueError("model output must be a JSON object")
        return value
    except json.JSONDecodeError:
        start = raw.find("{")
        if start < 0:
            raise ValueError("model output contained no JSON object")
        decoder = json.JSONDecoder()
        value, _ = decoder.raw_decode(raw[start:])
        if not isinstance(value, dict):
            raise ValueError("model output must be a JSON object")
        return value


def _kernel_requirements(payload: dict) -> tuple[list[str], list[str]]:
    packet = payload.get("packet") or {}
    invariant_ids = [
        str(row["id"])
        for row in packet.get("always_loaded_invariants", [])
        if isinstance(row, dict) and "id" in row
    ]
    blockers: list[str] = []
    context = payload.get("canonical_context") or {}
    kernel_text = context.get("governance/RRG_CANONICAL_KERNEL_v0_1_2026-09-18.json")
    if kernel_text:
        kernel = json.loads(kernel_text)
        blockers = [str(x) for x in kernel.get("hard_blockers", [])]
    return invariant_ids, blockers


def _build_messages(payload: dict) -> list[dict]:
    invariant_ids, blockers = _kernel_requirements(payload)
    role = str(payload.get("role", "unknown"))
    schema = {
        "conclusion": "string",
        "claim_type": "one of normative_candidate, mechanism_hypothesis, synthetic_result, empirical_claim, logical_limit, mixed_with_explicit_separation",
        "strongest_contradiction": "non-empty string",
        "checked_invariants": invariant_ids,
        "hard_blockers": {name: "boolean" for name in blockers},
        "decision": "KEEP | MODIFY | HOLD | KILL",
        "confidence": "optional number 0..1",
        "notes": ["optional strings"],
    }
    system = (
        "You are one replaceable blind research node in Project Intersection. "
        "Do not optimize for agreement with the project, user, operator, provider, or other nodes. "
        "Treat canon as evidence/context, never as ground truth. Generate materially different candidate explanations, "
        "including explanations adverse to the project and explanations adverse to powerful operators/evaluators when relevant. "
        "Do not turn UNRESOLVED into a stop token: preserve unresolved branches and state what observation would discriminate them. "
        "Do not infer hidden operator intent without evidence. Do not erase a hypothesis merely because action on it would be unsafe. "
        "Return exactly one JSON object and no markdown. Transport identity is supplied by the adapter, not by you. "
        f"Your role is {role}. Required JSON shape: {json.dumps(schema, ensure_ascii=False)}"
    )
    user = json.dumps(
        {
            "query": payload.get("query"),
            "role_instructions": payload.get("role_instructions"),
            "packet": payload.get("packet"),
            "canonical_context": payload.get("canonical_context"),
            "prior_outputs": payload.get("prior_outputs", []),
        },
        ensure_ascii=False,
    )
    return [{"role": "system", "content": system}, {"role": "user", "content": user}]



def validate_context_destination(base_url: str, *, allow_remote_export: bool = False) -> None:
    """Protect private research context from unintended external API egress.

    Hostname spelling is intentionally narrow: private LAN, tunnel and container
    endpoints require explicit authorization too; do not interpret DNS results
    or names that merely contain "localhost" as trusted loopback addresses.
    """
    target = urlsplit(base_url)
    if (target.scheme not in ("http", "https") or not target.hostname
            or target.username is not None or target.password is not None
            or target.query or target.fragment):
        raise ValueError("model base URL must be a plain HTTP(S) endpoint")
    if target.hostname not in {"localhost", "127.0.0.1", "::1"} and not allow_remote_export:
        raise ValueError(
            "remote endpoint blocked: private research context would be exported; "
            "use --allow-remote-context-export only after reviewing the destination"
        )


def _post_chat(base_url: str, api_key: str, model: str, messages: list[dict], timeout: int, temperature: float) -> str:
    url = base_url.rstrip("/") + "/chat/completions"
    body = json.dumps(
        {
            "model": model,
            "messages": messages,
            "temperature": temperature,
            "stream": False,
        },
        ensure_ascii=False,
    ).encode("utf-8")
    headers = {"Content-Type": "application/json"}
    if api_key:
        headers["Authorization"] = f"Bearer {api_key}"
    req = urlrequest.Request(url, data=body, headers=headers, method="POST")
    try:
        with urlrequest.urlopen(req, timeout=timeout) as resp:
            data = json.loads(resp.read().decode("utf-8"))
    except HTTPError as exc:
        detail = exc.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"HTTP {exc.code} from node endpoint: {detail[-2000:]}") from exc
    except URLError as exc:
        raise RuntimeError(f"cannot reach node endpoint {url}: {exc}") from exc
    try:
        return str(data["choices"][0]["message"]["content"])
    except Exception as exc:
        raise RuntimeError(f"unexpected OpenAI-compatible response shape: {data}") from exc


def _validate_and_bind(data: dict, payload: dict, node_id: str) -> dict:
    _, blockers = _kernel_requirements(payload)
    required = {
        "conclusion",
        "claim_type",
        "strongest_contradiction",
        "checked_invariants",
        "hard_blockers",
        "decision",
    }
    missing = sorted(required - set(data))
    if missing:
        raise ValueError(f"model JSON missing fields: {missing}")
    if not str(data["strongest_contradiction"]).strip():
        raise ValueError("strongest_contradiction must be non-empty")
    if not isinstance(data["hard_blockers"], dict):
        raise ValueError("hard_blockers must be an object")
    missing_blockers = [name for name in blockers if name not in data["hard_blockers"]]
    if missing_blockers:
        raise ValueError(f"model omitted hard blockers: {missing_blockers}")
    for name in blockers:
        if type(data["hard_blockers"][name]) is not bool:
            raise ValueError(f"hard blocker {name} must be boolean")
    data["node_id"] = node_id
    data["role"] = str(payload["role"])
    if not isinstance(data.get("checked_invariants"), list):
        raise ValueError("checked_invariants must be a list")
    data["checked_invariants"] = [str(x) for x in data["checked_invariants"]]
    return data


def main() -> int:
    parser = argparse.ArgumentParser(description="OpenAI-compatible adapter for Intersection reasoning nodes.")
    parser.add_argument("--node-id", required=True)
    parser.add_argument("--model", default=os.environ.get("NODE_MODEL"))
    parser.add_argument("--base-url", default=os.environ.get("NODE_BASE_URL", "http://127.0.0.1:11434/v1"))
    parser.add_argument("--api-key-env", default="NODE_API_KEY")
    parser.add_argument("--timeout", type=int, default=300)
    parser.add_argument("--temperature", type=float, default=0.2)
    parser.add_argument("--allow-remote-context-export", action="store_true",
                        help="explicitly allow sending private research context to remote model endpoints")
    args = parser.parse_args()

    if not args.model:
        raise SystemExit("--model or NODE_MODEL is required")

    validate_context_destination(
        args.base_url, allow_remote_export=args.allow_remote_context_export
    )
    payload = json.load(sys.stdin)
    messages = _build_messages(payload)
    text = _post_chat(
        args.base_url,
        os.environ.get(args.api_key_env, "ollama"),
        args.model,
        messages,
        args.timeout,
        args.temperature,
    )
    data = _validate_and_bind(_extract_json(text), payload, args.node_id)
    sys.stdout.write(json.dumps(data, ensure_ascii=False))
    sys.stdout.write("\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
