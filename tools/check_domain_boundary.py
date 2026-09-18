from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path, PurePosixPath

FORBIDDEN_TOP_LEVEL = {"funding", "fundraising", "capital"}

FORBIDDEN_PATH_PATTERNS = [
    re.compile(r"hyundai", re.I),
    re.compile(r"market_reward", re.I),
    re.compile(r"portfolio_snapshot", re.I),
    re.compile(r"deleveraging", re.I),
    re.compile(r"manifund|bluedot|bmac|buy_me_a_coffee", re.I),
    re.compile(r"payout|kyc|crowdfunding", re.I),
    re.compile(r"portfolio", re.I),
]

# Strict domain boundary: the research repository must not contain Hyundai/stock/investment language.
# Generic non-financial words remain allowed unless they are strongly finance-associated.
FORBIDDEN_CONTENT_PATTERNS = [
    re.compile(r"\b005380\b"),
    re.compile(r"\bManifund\b", re.I),
    re.compile(r"\bBlueDot\b", re.I),
    re.compile(r"GitHub Sponsors", re.I),
    re.compile(r"Buy Me a Coffee|\bBMAC\b", re.I),
    re.compile(r"Stripe Express", re.I),
    re.compile(r"grantmaking\.ai", re.I),
    re.compile(r"\bHyundai\b", re.I),
    re.compile(r"현대차|현대자동차|현대 주식|현대주식"),
    re.compile(r"공매도|대차잔고|신용잔고"),
    re.compile(r"주식|주가|증권|투자|호가창|매수세|매도세"),
    re.compile(r"\b(?:stock|stocks|investment|investor|investing|trading|brokerage)\b", re.I),
    re.compile(r"\bportfolio\b", re.I),
    re.compile(r"\bshare price\b|\bequity (?:position|holding|holdings)\b", re.I),
]

ALLOWED_EXACT = {
    "README.md",
    "docs/DOMAIN_BOUNDARY.md",
    "docs/LEGACY_BRANCH_POLICY_2026-09-18.md",
    "tools/check_domain_boundary.py",
    "tests/test_domain_boundary.py",
    "CONTRIBUTING.md",
    # Historical tamper-evident checkpoint: frozen provenance may mention pre-split domains.
    "governance/CONTINUITY_CHECKPOINT_2026-09-15_0002.json",
}

SECRET_PATTERNS = [
    re.compile(r"sk-proj-[A-Za-z0-9_-]{12,}"),
    re.compile(r"gh[pousr]_[A-Za-z0-9]{20,}"),
    re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----"),
    re.compile(
        r"(?i)(password|passwd|secret|api[_ -]?key|payout[_ -]?token)"
        r"\s*[:=]\s*['\"]?[^\s'\"]{8,}"
    ),
]


def tracked_paths() -> list[str]:
    out = subprocess.check_output(["git", "ls-files"], text=True)
    return [line.strip() for line in out.splitlines() if line.strip()]


def path_violations(paths: list[str]) -> list[str]:
    bad: list[str] = []
    for raw in paths:
        path = raw.replace("\\", "/").strip("/")
        if not path or path in ALLOWED_EXACT:
            continue
        parts = PurePosixPath(path).parts
        if parts and parts[0].lower() in FORBIDDEN_TOP_LEVEL:
            bad.append(path)
            continue
        if any(pattern.search(path) for pattern in FORBIDDEN_PATH_PATTERNS):
            bad.append(path)
    return sorted(set(bad))


def content_violations(paths: list[str]) -> list[str]:
    bad: list[str] = []
    for p in paths:
        if p in ALLOWED_EXACT:
            continue
        path = Path(p)
        if not path.is_file():
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except (UnicodeDecodeError, OSError):
            continue
        hits = [rx.pattern for rx in FORBIDDEN_CONTENT_PATTERNS if rx.search(text)]
        if hits:
            bad.append(f"{p}: operational markers {hits}")
    return bad


def secret_violations(paths: list[str]) -> list[str]:
    bad: list[str] = []
    for p in paths:
        path = Path(p)
        if not path.is_file():
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except (UnicodeDecodeError, OSError):
            continue
        if any(rx.search(text) for rx in SECRET_PATTERNS):
            bad.append(f"{p}: possible credential material")
    return bad



def manifest_violations() -> list[str]:
    manifest_path = Path("DOMAIN_MANIFEST.json")
    if not manifest_path.is_file():
        return ["DOMAIN_MANIFEST.json is missing"]
    try:
        import json
        data = json.loads(manifest_path.read_text(encoding="utf-8"))
    except Exception as exc:
        return [f"DOMAIN_MANIFEST.json is invalid: {exc}"]
    bad: list[str] = []
    if data.get("schema_version") != "1.0":
        bad.append("DOMAIN_MANIFEST.json: unsupported schema_version")
    if data.get("repository") != "gmodrasa7-rgb/rgbm-lab":
        bad.append("DOMAIN_MANIFEST.json: repository identity mismatch")
    if data.get("canonical_role") != "research":
        bad.append("DOMAIN_MANIFEST.json: canonical_role mismatch")
    if data.get("canonical") is not True:
        bad.append("DOMAIN_MANIFEST.json: canonical must be true")
    return bad

def violations(paths: list[str]) -> list[str]:
    return sorted(set(path_violations(paths) + content_violations(paths) + secret_violations(paths) + manifest_violations()))


def main() -> None:
    bad = violations(tracked_paths())
    if bad:
        print("research-domain boundary violations:", file=sys.stderr)
        for item in bad:
            print(f" - {item}", file=sys.stderr)
        raise SystemExit(1)
    print("research-domain boundary: clean")


if __name__ == "__main__":
    main()
