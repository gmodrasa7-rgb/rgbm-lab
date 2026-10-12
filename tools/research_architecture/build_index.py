"""Read-only Git tracked-file / canonical registry drift audit."""
import argparse
import json
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
REGISTRY = ROOT / "state/REPOSITORY_CLASSIFICATION_v0_3.json"

def tracked_paths(root):
    result = subprocess.run(["git", "-C", str(root), "ls-files", "-z"], check=True, stdout=subprocess.PIPE)
    return sorted(p.decode("utf-8") for p in result.stdout.split(b"\0") if p)

def registry_paths(data):
    entries = data.get("entries")
    if not isinstance(entries, list):
        raise ValueError("Registry entries must be a list")
    paths = [item.get("path") for item in entries if isinstance(item, dict)]
    if len(paths) != len(entries) or any(not isinstance(p, str) or not p for p in paths):
        raise ValueError("Registry entries contain missing paths")
    if len(set(paths)) != len(paths):
        raise ValueError("Registry has duplicate paths")
    return sorted(paths)

def index_paths(path):
    """Read the canonical path bullets from a derived Markdown index."""
    return re.findall(r"^- `([^`]+)`$", path.read_text(encoding="utf-8"), flags=re.MULTILINE)

def audit(root, registry, check_indexes=False):
    data = json.loads(registry.read_text(encoding="utf-8"))
    tracked = tracked_paths(root)
    registered = registry_paths(data)
    missing = sorted(set(tracked) - set(registered))
    stale = sorted(set(registered) - set(tracked))
    # PROV-inspired traceability: each registry entry must identify its artifact path.
    # Provisional metadata remains explicitly unverified, never promoted to evidence.
    entry_by_path = {item["path"]: item for item in data["entries"]}
    provisional = sorted(p for p in registered if entry_by_path[p].get("snapshot_relation") == "post_source_commit_provisional")
    invalid_classes = sorted(p for p in registered if entry_by_path[p].get("primary_class") not in data.get("class_order", []))
    index_checks = {}
    if check_indexes:
        indexes = {
            "full_path": root / "docs/index/FULL_PATH_INDEX_v0_1_KO.md",
            "role": root / "docs/index/REPOSITORY_ROLE_INDEX_v0_3_KO.md",
        }
        for key, path in indexes.items():
            if not path.is_file():
                index_checks[key] = {"error": "MISSING_INDEX"}
                continue
            paths = index_paths(path)
            unique = set(paths)
            index_checks[key] = {
                "count": len(paths),
                "missing": sorted(set(tracked) - unique),
                "stale": sorted(unique - set(tracked)),
                "duplicates": sorted({p for p in paths if paths.count(p) > 1}),
            }
    index_failed = any(check.get("error") or check.get("missing") or check.get("stale")
                       or check.get("duplicates") for check in index_checks.values())
    return {"schema_version": "1", "registry_source_commit": data.get("source_commit"),
            "tracked_count": len(tracked), "registered_count": len(registered),
            "new_or_unregistered": missing,
            "registered_but_untracked": stale,
            "integrity_status": "PASS" if not missing and not stale and not invalid_classes and not index_failed else "FAIL",
            "provisional_metadata_paths": provisional,
            "invalid_class_paths": invalid_classes,
            "tracked_paths": tracked, "index_checks": index_checks}

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", help="Optional generated JSON output; no canonical file overwrite")
    args = parser.parse_args()
    report = audit(ROOT, REGISTRY, check_indexes=True)
    if args.output:
        destination = Path(args.output).resolve()
        if destination == REGISTRY.resolve() or destination == Path(__file__).resolve():
            raise SystemExit("Refusing to overwrite canonical registry or script")
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({k:v for k,v in report.items() if k != "tracked_paths"}, ensure_ascii=False, indent=2))
    if report["integrity_status"] != "PASS":
        raise SystemExit(1)

if __name__ == "__main__":
    main()
