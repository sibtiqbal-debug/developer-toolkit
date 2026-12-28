
#!/usr/bin/env python3
"""A lightweight text analysis utility."""

import argparse
import re
from collections import Counter
from pathlib import Path


def analyze_text(text: str) -> dict:
    """Return useful statistics about a text."""
    words = re.findall(r"\b[\w'-]+\b", text.lower())
    sentences = re.findall(r"[.!?]+", text)
    paragraphs = [p for p in text.split("\n") if p.strip()]

    return {
        "characters": len(text),
        "characters_without_spaces": len(re.sub(r"\s", "", text)),
        "words": len(words),
        "sentences": len(sentences),
        "paragraphs": len(paragraphs),
        "reading_time_minutes": round(len(words) / 200, 1),
        "most_common_words": Counter(words).most_common(10),
    }


def main():
    parser = argparse.ArgumentParser(
        description="Analyze text and display useful statistics."
    )
    parser.add_argument(
        "file",
        nargs="?",
        help="Path to a text file. Reads from standard input if omitted."
    )
    args = parser.parse_args()

    if args.file:
        text = Path(args.file).read_text(encoding="utf-8")
    else:
        import sys
        text = sys.stdin.read()

    results = analyze_text(text)

    print("\nTEXT ANALYSIS")
    print("=" * 35)

    for key, value in results.items():
        if key == "most_common_words":
            print("\nMost common words:")
            for word, count in value:
                print(f"  {word}: {count}")
        else:
            print(f"{key.replace('_', ' ').title()}: {value}")

    print("=" * 35)


if __name__ == "__main__":
    main()
