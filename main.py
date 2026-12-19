#!/usr/bin/env python3
"""One Line From a Time Traveler — make.fun entry.

Writes a single wholesome sentence spoken by a time traveler who has
just stepped out of a portal to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt when that is set).
"""

import os
from pathlib import Path

LINE = (
    "Sorry about the portal scorch — plant a mango tree in it today, "
    "and by 2099 strangers will nap in its shade and still thank you by name."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
