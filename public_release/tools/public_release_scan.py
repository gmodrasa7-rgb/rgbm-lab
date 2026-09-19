"""Public-release privacy/secret scan.

This scanner is intentionally conservative and only checks the curated public_release/
tree. It does not certify that the private repository is safe to publish.

It detects common credential and direct-contact formats. Semantic privacy review remains
required because automated scanning cannot reliably identify all names, addresses, or
contextual personal information.
"""

from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

PATTERNS = {
    "email_address": re.compile(r"\b[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}\b", re.I),
    "openai_key": re.compile(r"\bsk-[A-Za-z0-9_-]{16,}\b"),
    "github_token": re.compile(r"\b(?:ghp|github_pat)_[A-Za-z0-9_]{20,}\b"),
    "google_api_key": re.compile(r"\bAIza[0-9A-Za-z_-]{20,}\b"),
    "slack_token": re.compile(r"\bxox[baprs]-[A-Za-z0-9-]{10,}\b"),
    "private_key": re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----"),
    "bearer_token": re.compile(r"\bBearer\s+[A-Za-z0-9._~-]{20,}\b", re.I),
    "korean_rrn_like": re.compile(r"\b\d{6}-[1-4]\d{6}\b"),
    "credit_card_like": re.compile(r"\b(?:\d[ -]*?){13,19}\b"),
}

TEXT_SUFFIXES = {".md", ".txt", ".json", ".yaml", ".yml", ".py"}


def scan() -> list[dict[str, str]]:
    findings: list[dict[str, str]] = []
    for path in sorted(ROOT.rglob("*")):
        if not path.is_file() or path.suffix.lower() not in TEXT_SUFFIXES:
            continue
        if path.name == "public_release_scan.py":
            continue
        text = path.read_text(encoding="utf-8")
        for label, pattern in PATTERNS.items():
            for match in pattern.finditer(text):
                findings.append(
                    {
                        "file": str(path.relative_to(ROOT)),
                        "type": label,
                        "sample": "[REDACTED]",
                    }
                )
    return findings


if __name__ == "__main__":
    findings = scan()
    if findings:
        for finding in findings:
            print(finding)
        raise SystemExit(1)
    print("public_release scan: no direct-contact/credential patterns found")
