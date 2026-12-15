import json
import sys
from pathlib import Path


def main() -> int:
    root = Path(__file__).parents[1]
    manifest = root / "defensive-suite.json"
    try:
        data = json.loads(manifest.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as error:
        print(f"Unable to read suite manifest: {error}", file=sys.stderr)
        return 1

    print(data["name"])
    print(data["scope"])
    for tool in data["tools"]:
        print(f"- {tool['name']} ({tool.get('release', 'unreleased')}): {tool['type']}")
        print(f"  {tool['url']}")
        print(f"  {tool['command']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
