from __future__ import annotations

from typing import Any, Mapping, Optional


class CodedInvariantError(ValueError):
    """Validation/governance failure with a stable semantic code.

    Human-readable wording is allowed to evolve. Tests and higher-level control
    logic should depend on ``code`` rather than exact prose whenever the semantic
    failure class matters. This prevents message wording from becoming an accidental
    API and makes validation-order shadowing easier to detect.
    """

    default_code = "invariant_violation"

    def __init__(
        self,
        message: str,
        *,
        code: Optional[str] = None,
        context: Optional[Mapping[str, Any]] = None,
    ) -> None:
        self.code = code or self.default_code
        self.context = dict(context or {})
        super().__init__(f"[{self.code}] {message}")


def require(
    condition: bool,
    error_type: type[CodedInvariantError],
    message: str,
    *,
    code: Optional[str] = None,
    context: Optional[Mapping[str, Any]] = None,
) -> None:
    """Raise a coded invariant error when ``condition`` is false."""

    if not condition:
        raise error_type(message, code=code, context=context)
