#!/usr/bin/env python3
"""AI Coworker One-Liner Sprint entry."""

import os
from pathlib import Path

LINE = "My AI coworker expensed electricity as lunch and tipped the outlet."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(LINE + "\n", encoding="utf-8")
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
