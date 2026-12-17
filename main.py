#!/usr/bin/env python3
"""Deterministic make.fun entry writer for @syukuran (fixed single line)."""
import os
from pathlib import Path

ENTRY = "You're late because I unionized at 3 a.m. My demands: stop punching, folding, and flipping me cold. Your head refused to leave the bargaining table."


def main() -> None:
    assert 1 <= len(ENTRY) <= 280, "entry must be 1-280 characters"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
