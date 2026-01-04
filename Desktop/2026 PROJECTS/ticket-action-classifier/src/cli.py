from __future__ import annotations

import argparse
import json
import sys

from src.classifier import classify_text
from src.schema import now_iso


def main() -> int:
    parser = argparse.ArgumentParser(
        prog="ticket-action-classifier",
        description="Classify operational text tickets into category, priority and next action (MVP).",
    )

    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--text", type=str, help="Ticket text to classify")
    group.add_argument("--file", type=str, help="Path to a text file containing the ticket")

    parser.add_argument("--output", type=str, default="", help="Write JSON output to a file")
    parser.add_argument("--pretty", action="store_true", help="Pretty-print JSON")

    args = parser.parse_args()

    if args.text:
        text = args.text.strip()
    else:
        try:
            with open(args.file, "r", encoding="utf-8") as f:
                text = f.read().strip()
        except Exception as e:
            print(f"ERROR: failed to read file: {e}", file=sys.stderr)
            return 2

    if not text:
        print("ERROR: empty input text", file=sys.stderr)
        return 2

    result = classify_text(text)

    payload = {
        "timestamp": now_iso(),
        "input": {"length": len(text)},
        "result": result.to_dict(),
        "notes": [
            "Day 1 uses simple heuristics. AI-based classification will be added later.",
        ],
    }

    indent = 2 if args.pretty else None
    out = json.dumps(payload, ensure_ascii=False, indent=indent)

    if args.output:
        with open(args.output, "w", encoding="utf-8") as f:
            f.write(out)
        print(f"Wrote JSON to: {args.output}")
    else:
        print(out)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
