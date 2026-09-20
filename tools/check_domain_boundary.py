from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path, PurePosixPath

FORBIDDEN_TOP_LEVEL = {"funding", "fundraising", "capital"}

# These files intentionally describe peer-repository boundaries and may name excluded domains.
CONTENT_SCAN_EXEMPT = {
    "ARCHITECTURE.md",
    "ARCHITECTURE_KO.md",
    "ARCHITECTURE_EN.md",
    "CANONICAL_REPOSITORIES.md",
    "CANONICAL_REPOSITORIES_KO.md",
    "CANONICAL_REPOSITORIES_EN.md",
    "DOMAIN_MANIFEST.json",
    "README.md",
}

def _rx(*parts: str, flags: int = 0) -> re.Pattern[str]:
    return re.compile("".join(parts), flags)

FORBIDDEN_PATH_PATTERNS = [
    _rx("hy", "undai", flags=re.I),
    _rx("market_reward", flags=re.I),
    _rx("port", "folio_snapshot", flags=re.I),
    _rx("deleveraging", flags=re.I),
    _rx("mani", "fund|blue", "dot|bmac|buy_me_a_coffee", flags=re.I),
    _rx("payout|kyc|crowdfunding", flags=re.I),
    _rx("port", "folio", flags=re.I),
]

FORBIDDEN_CONTENT_PATTERNS = [
    _rx(r"\b005", r"380\b"),
    _rx(r"\bMani", r"fund\b", flags=re.I),
    _rx(r"\bBlue", r"Dot\b", flags=re.I),
    _rx("GitHub ", "Sponsors", flags=re.I),
    _rx("Buy Me a ", "Coffee|\bBMAC\b", flags=re.I),
    _rx("Stripe ", "Express", flags=re.I),
    _rx("grantmaking", r"\.ai", flags=re.I),
    _rx(r"\bHy", r"undai\b", flags=re.I),
    _rx("\ud604\ub300", "\ucc28|\ud604\ub300\uc790\ub3d9\ucc28"),
    _rx("\uacf5\ub9e4\ub3c4\\s*(?:\uc794\uace0|\uc21c\ubcf4\uc720|\ud3c9\uade0\ub2e8\uac00)|\ub300\ucc28\uc794\uace0|\uc2e0\uc6a9\uc794\uace0|\ud638\uac00\ucc3d\\s*(?:\ub9e4\uc218|\ub9e4\ub3c4)|\ubcf4\uc720\uc8fc\uc2dd|\ub9e4\uc785\ub2e8\uac00"),
    _rx(r"\b(?:live|current) (?:stock|equity|portfolio|brokerage) (?:position|holding|holdings|balance|account)\b", flags=re.I),
    _rx(r"\b(?:buy|sell) order(?:s)?\b|\bmargin balance\b|\bshort balance\b|\bshare price target\b", flags=re.I),
]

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
        if not path:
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
        if p.replace("\\", "/") in CONTENT_SCAN_EXEMPT:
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
            bad.append(f"{p}: non-research-domain vocabulary {hits}")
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
    if data.get("schema_version") not in {"1.0", "1.1"}:
        bad.append("DOMAIN_MANIFEST.json: unsupported schema_version")
    if data.get("repository") != "gmodrasa7-rgb/rgbm-lab":
        bad.append("DOMAIN_MANIFEST.json: repository identity mismatch")
    if data.get("canonical_role") not in {"research", "intersection_core_research"}:
        bad.append("DOMAIN_MANIFEST.json: canonical_role mismatch")
    if data.get("canonical") is not True:
        bad.append("DOMAIN_MANIFEST.json: canonical must be true")
    return bad

def violations(paths: list[str]) -> list[str]:
    return sorted(set(
        path_violations(paths)
        + content_violations(paths)
        + secret_violations(paths)
        + manifest_violations()
    ))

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
