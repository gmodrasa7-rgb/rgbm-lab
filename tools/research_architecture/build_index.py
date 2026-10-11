"""Non-destructive research path index and drift report. Python standard library only."""
import argparse
import json
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
REGISTRY = ROOT / "state/REPOSITORY_CLASSIFICATION_v0_3.json"

def tracked_paths():
    result = subprocess.run(["git", "-C", str(ROOT), "ls-files", "-z"], check=True, stdout=subprocess.PIPE)
    return sorted(p.decode("utf-8") for p in result.stdout.split(b"\0") if p)

def registry_paths(obj):
    """Find path fields without assuming a particular registry entry layout."""
    candidates = []
    def visit(node):
        if isinstance(node, dict):
            for key, value in node.items():
                if key in ("path", "file_path", "relative_path") and isinstance(value, str):
                    candidates.append(value.removeprefix("./"))
                else:
                    visit(value)
        elif isinstance(node, list):
            for item in node:
                visit(item)
    visit(obj)
    return sorted(set(candidates))

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", help="Write generated JSON only to this explicit path")
    args = parser.parse_args()
    data = json.loads(REGISTRY.read_text(encoding="utf-8"))
    tracked = tracked_paths()
    registered = registry_paths(data)
    report = {
        "schema_version": "1.0",
        "source_registry": str(REGISTRY.relative_to(ROOT)),
        "registry_source_commit": data.get("source_commit"),
        "tracked_files": len(tracked),
        "registered_paths_found": len(registered),
        "new_or_unregistered": sorted(set(tracked) - set(registered)) if registered else [],
        "registered_but_untracked": sorted(set(registered) - set(tracked)) if registered else [],
        "registry_path_extraction_supported": bool(registered),
        "paths": tracked,
    }
    if args.output:
        destination = Path(args.output).resolve()
        if destination == REGISTRY.resolve():
            raise SystemExit("Refusing to overwrite canonical registry")
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({k:v for k,v in report.items() if k != "paths"}, ensure_ascii=False, indent=2))
    if not registered:
        raise SystemExit("Registry path schema not recognized; drift comparison not certified")

if __name__ == "__main__":
    main()
