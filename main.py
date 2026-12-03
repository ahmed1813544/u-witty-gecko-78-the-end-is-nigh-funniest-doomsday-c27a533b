#!/usr/bin/env python3
"""Write the funniest doomsday prediction — one line — to entry.txt.

The line names the day the world ends and a short funny reason, the day
and the reason forming one idea, written byte-identically on every run,
inside the 1-200 character gate. Output goes to MAKEFUN_OUTPUT_DIR when
set, otherwise /output.
"""

import os
from pathlib import Path

LINE = "April 1, 2027 — the world ends on April Fool's Day, because the universe finally commits to the bit and nobody believes the warning."


def main() -> None:
    # The gate requires 1-200 characters of non-whitespace UTF-8 text.
    assert 1 <= len(LINE) <= 200 and LINE.strip(), "entry line outside gate"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
