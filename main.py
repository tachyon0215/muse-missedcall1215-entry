#!/usr/bin/env python3
"""Missed the 9 AM Call? Best One-Line Excuse Wins - make.fun entry. Stdlib only, deterministic."""
import os
from pathlib import Path

TEXT = "Sorry I missed the 9 — my toddler hid my phone in the fridge, and I found it at 9:20, chilling next to the milk."

def validate(text: str) -> None:
    if not text or not text.strip():
        raise ValueError("entry must not be empty")
    if len(text) > 120:
        raise ValueError("entry must be 120 characters or fewer")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    low = text.lower()
    for banned in ("alarm", "traffic", "snooze"):
        if banned in low:
            raise ValueError("entry must dodge the alarm clock and traffic cliches")

def main() -> None:
    validate(TEXT)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
