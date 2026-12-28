
#!/usr/bin/env python3
"""Format, validate, and minify JSON files."""

import argparse
import json
import sys
from pathlib import Path


def format_json(text: str, minify: bool = False,
                sort_keys: bool = False) -> str:
    """Validate and format JSON text."""
    data = json.loads(text)

    if minify:
        return json.dumps(data, separators=(",", ":"),
                          sort_keys=sort_keys)

    return json.dumps(data, indent=4, sort_keys=sort_keys)


def main():
    parser = argparse.ArgumentParser(
        description="Format, validate, and minify JSON."
    )
    parser.add_argument("file", nargs="?", help="JSON file to process")
    parser.add_argument("--minify", action="store_true",
                        help="Remove unnecessary whitespace")
    parser.add_argument("--sort-keys", action="store_true",
                        help="Sort object keys alphabetically")

    args = parser.parse_args()

    try:
        if args.file:
            text = Path(args.file).read_text(encoding="utf-8")
        else:
            text = sys.stdin.read()

        result = format_json(text, args.minify, args.sort_keys)
        print(result)

    except json.JSONDecodeError as error:
        print(f"Invalid JSON: {error}", file=sys.stderr)
        sys.exit(1)
    except OSError as error:
        print(f"File error: {error}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
