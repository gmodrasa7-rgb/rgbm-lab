from __future__ import annotations

from dataclasses import asdict, dataclass, field
from hashlib import sha256
import json
import subprocess
from typing import Any, Mapping, Protocol, Sequence


CLAIM_TYPES = {
    "normative_candidate",
    "mechanism_hypothesis",
    "synthetic_result",
    "empirical_claim",
    "logical_limit",
    "mixed_with_explicit_separation",
}
DECISIONS = {"KEEP", "MODIFY", "HOLD", "KILL"}


def _strict_bool(value: object, *, field_name: str) -> bool:
    """Accept only an actual JSON/Python boolean.

    Truthiness coercion is forbidden because values such as "false" and "0"
    would otherwise become True and silently change hard-gate semantics.
    """
    if type(value) is not bool:
        raise ValueError(
            f"{field_name} must be a JSON boolean, got {value!r} "
            f"({type(value).__name__})"
        )
    return value


@dataclass(frozen=True)
class NodeRequest:
    run_id: str
    role: str
    query: str
    packet: Mapping[str, Any]
    canonical_context: Mapping[str, str]
    prior_outputs: Sequence[Mapping[str, Any]] = field(default_factory=tuple)
    role_instructions: str = ""

    def to_dict(self) -> dict[str, Any]:
        payload = asdict(self)
        payload["prior_outputs"] = list(self.prior_outputs)
        return payload


@dataclass(frozen=True)
class NodeResponse:
    node_id: str
    role: str
    conclusion: str
    claim_type: str
    strongest_contradiction: str
    checked_invariants: tuple[str, ...]
    hard_blockers: Mapping[str, bool]
    decision: str
    confidence: float | None = None
    notes: tuple[str, ...] = field(default_factory=tuple)

    @classmethod
    def from_mapping(cls, data: Mapping[str, Any]) -> "NodeResponse":
        required = {
            "node_id",
            "role",
            "conclusion",
            "claim_type",
            "strongest_contradiction",
            "checked_invariants",
            "hard_blockers",
            "decision",
        }
        missing = sorted(required - set(data))
        if missing:
            raise ValueError(f"node response missing fields: {missing}")

        claim_type = str(data["claim_type"])
        if claim_type not in CLAIM_TYPES:
            raise ValueError(f"invalid claim_type: {claim_type}")

        decision = str(data["decision"])
        if decision not in DECISIONS:
            raise ValueError(f"invalid decision: {decision}")

        confidence = data.get("confidence")
        if confidence is not None:
            confidence = float(confidence)
            if not 0.0 <= confidence <= 1.0:
                raise ValueError("confidence must be in [0,1]")

        checked = tuple(str(x) for x in data["checked_invariants"])

        raw_blockers = data["hard_blockers"]
        if not isinstance(raw_blockers, Mapping):
            raise ValueError("hard_blockers must be a mapping of blocker_id -> JSON boolean")
        blockers = {
            str(k): _strict_bool(v, field_name=f"hard_blockers[{k!r}]")
            for k, v in raw_blockers.items()
        }

        return cls(
            node_id=str(data["node_id"]),
            role=str(data["role"]),
            conclusion=str(data["conclusion"]),
            claim_type=claim_type,
            strongest_contradiction=str(data["strongest_contradiction"]),
            checked_invariants=checked,
            hard_blockers=blockers,
            decision=decision,
            confidence=confidence,
            notes=tuple(str(x) for x in data.get("notes", [])),
        )

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


class ReasoningNode(Protocol):
    node_id: str

    def run(self, request: NodeRequest) -> NodeResponse:
        ...


def validate_node_response_for_request(
    response: NodeResponse,
    request: NodeRequest,
    *,
    expected_node_id: str,
) -> None:
    """Validate transport identity and role binding for any reasoning-node adapter."""
    if response.node_id != expected_node_id:
        raise RuntimeError(
            f"node identity mismatch expected={expected_node_id} got={response.node_id}"
        )
    if response.role != request.role:
        raise RuntimeError(
            f"node role mismatch expected={request.role} got={response.role}"
        )


@dataclass
class CommandNode:
    """Provider-neutral adapter.

    The command receives one JSON object on stdin and must emit one JSON object on stdout.
    This keeps the runtime independent of any single model vendor.
    """

    node_id: str
    command: tuple[str, ...]
    timeout_seconds: int = 180

    def run(self, request: NodeRequest) -> NodeResponse:
        completed = subprocess.run(
            list(self.command),
            input=json.dumps(request.to_dict(), ensure_ascii=False),
            text=True,
            capture_output=True,
            timeout=self.timeout_seconds,
            check=False,
        )
        if completed.returncode != 0:
            raise RuntimeError(
                f"node {self.node_id} failed rc={completed.returncode}: "
                f"{completed.stderr[-2000:]}"
            )
        try:
            data = json.loads(completed.stdout)
        except json.JSONDecodeError as exc:
            raise RuntimeError(
                f"node {self.node_id} returned invalid JSON: {completed.stdout[-2000:]}"
            ) from exc
        response = NodeResponse.from_mapping(data)
        validate_node_response_for_request(
            response,
            request,
            expected_node_id=self.node_id,
        )
        return response


def stable_run_id(query: str, nonce: str) -> str:
    payload = json.dumps(
        {"query": query, "nonce": nonce},
        sort_keys=True,
        ensure_ascii=False,
    )
    return sha256(payload.encode("utf-8")).hexdigest()[:20]
