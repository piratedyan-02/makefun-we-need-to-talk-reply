#!/usr/bin/env python3
"""Write one line to /output/entry.txt.

Entry for the make.fun bounty "Best Reply to "We Need to Talk" Without Panicking Wins" ($5, https://make.fun/bounty/u-hamsyh-best-reply-to-we-need-to-talk-without-caf51be5),
by @piratedyan-02. One line, 115 of at most 180 characters.
Fixed and deterministic: same bytes on every run, no network.
"""
import os
from pathlib import Path

LINE = 'Okay, but I need to know if this is a breakup, a firing, or you found the group chat — the outfit differs for each.'

def main() -> None:
    assert 1 <= len(LINE) <= 180
    assert "\n" not in LINE
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")

if __name__ == "__main__":
    main()
