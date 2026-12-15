import json
import sys
from pathlib import Path


def main() -> int:
    root = Path(__file__).parents[1]
    manifest_path = root / "portfolio.json"
    suite_path = root / "defensive-suite.json"

    for path in (manifest_path, suite_path):
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as error:
            print(f"Invalid manifest {path.name}: {error}", file=sys.stderr)
            return 1
        if not isinstance(data, (dict, list)):
            print(f"Invalid manifest shape: {path.name}", file=sys.stderr)
            return 1

    portfolio = json.loads(manifest_path.read_text(encoding="utf-8"))
    names = {item["name"] for item in portfolio}
    required = {
        "sentinel-kit",
        "repo-shield",
        "proc-lens",
        "packet-scope",
        "log-sentinel",
        "event-fuse",
        "policy-lens",
        "container-lens",
        "kube-lens",
    }
    missing = sorted(required - names)
    if missing:
        print(f"Missing defensive projects: {', '.join(missing)}", file=sys.stderr)
        return 1

    print(f"Validated {len(portfolio)} portfolio projects")
    print(f"Defensive suite present: {len(required)} projects")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
