#!/usr/bin/env python3
"""Estimate timestamped voiceover segments from a text script.

This is a lightweight planner, not a TTS engine. It estimates duration from
word count and words-per-minute, then emits JSON for handoff.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path


def split_units(text: str) -> list[str]:
    # Split on blank lines first, then sentence-ish boundaries inside a block.
    blocks = re.split(r"\n\s*\n", text.strip())
    units: list[str] = []
    for block in blocks:
        block = block.strip()
        if not block:
            continue
        # Keep headings/directions together with the following text if possible;
        # here we treat each block as one unit to avoid inventing narration.
        units.append(block)
    return units


def timecode(seconds: float) -> str:
    total = max(0, int(round(seconds)))
    hours, remainder = divmod(total, 3600)
    minutes, secs = divmod(remainder, 60)
    return f"{hours:02d}:{minutes:02d}:{secs:02d}"


def main() -> int:
    parser = argparse.ArgumentParser(description="Create a timestamped voiceover JSON plan.")
    parser.add_argument("input", type=Path, help="Script text file.")
    parser.add_argument("--out", type=Path, help="Output JSON path (default: stdout).")
    parser.add_argument("--wpm", type=float, default=140.0, help="Words per minute (default: 140).")
    parser.add_argument("--voice", default="default", help="Voice/label for the handoff.")
    parser.add_argument("--language", default="id-ID", help="Language tag.")
    args = parser.parse_args()

    if args.wpm <= 0:
        print("error: --wpm must be > 0", file=sys.stderr)
        return 2
    text = args.input.read_text(encoding="utf-8")
    units = split_units(text)
    if not units:
        print("error: script is empty", file=sys.stderr)
        return 2

    segments: list[dict[str, object]] = []
    cursor = 0.0
    for index, unit in enumerate(units, 1):
        words = len(unit.split())
        duration = max(0.4, (words / args.wpm) * 60)
        segments.append(
            {
                "index": index,
                "start": round(cursor, 2),
                "duration": round(duration, 2),
                "text": unit,
                "timecode": timecode(cursor),
                "tone": None,
                "notes": None,
            }
        )
        cursor += duration

    doc = {
        "schema": "voiceover-segments/v1",
        "language": args.language,
        "voice": args.voice,
        "wpm": args.wpm,
        "segments": segments,
        "total_duration": round(cursor, 2),
    }
    payload = json.dumps(doc, ensure_ascii=False, indent=2)
    if args.out:
        args.out.write_text(payload + "\n", encoding="utf-8")
        print(f"Wrote {args.out}")
    else:
        print(payload)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
