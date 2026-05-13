#!/usr/bin/env python3
"""Simple helper to compute weighted volume/value/feasibility scores."""

from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Score work streams for Week 2 volume x value analysis."
    )
    parser.add_argument("--input", required=True, help="CSV with stream metrics")
    parser.add_argument(
        "--output",
        required=False,
        help="Optional JSON output path (defaults to stdout only).",
    )
    parser.add_argument("--w-volume", type=float, default=0.4)
    parser.add_argument("--w-value", type=float, default=0.4)
    parser.add_argument("--w-feasibility", type=float, default=0.2)
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    input_path = Path(args.input)
    if not input_path.exists():
        raise FileNotFoundError(f"Input file not found: {input_path}")

    rows = []
    with input_path.open("r", encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle)
        for row in reader:
            stream = row["stream"]
            volume = float(row["volume"])
            value = float(row["value"])
            feasibility = float(row["feasibility"])
            score = (
                args.w_volume * volume
                + args.w_value * value
                + args.w_feasibility * feasibility
            )
            rows.append(
                {
                    "stream": stream,
                    "volume": volume,
                    "value": value,
                    "feasibility": feasibility,
                    "weighted_score": round(score, 3),
                }
            )

    ranked = sorted(rows, key=lambda item: item["weighted_score"], reverse=True)
    result = {
        "weights": {
            "volume": args.w_volume,
            "value": args.w_value,
            "feasibility": args.w_feasibility,
        },
        "ranking": ranked,
    }

    print(json.dumps(result, indent=2))
    if args.output:
        Path(args.output).write_text(json.dumps(result, indent=2), encoding="utf-8")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
