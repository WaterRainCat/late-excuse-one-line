#!/usr/bin/env python3
"""Write one funny excuse for being late to entry.txt."""
import os
from pathlib import Path

LINE = (
    "Sorry, my neighbor kept handing me zucchini over the fence, "
    "and refusing the fourth felt like a diplomatic incident."
)


def main() -> None:
    if not 1 <= len(LINE) <= 120 or "\n" in LINE or not LINE.strip():
        raise ValueError("entry must be one non-empty line of at most 120 characters")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    tmp = out_dir / ".entry.txt.tmp"
    with tmp.open("w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
        fh.flush()
        os.fsync(fh.fileno())
    os.replace(tmp, out_dir / "entry.txt")  # atomic, deterministic


if __name__ == "__main__":
    main()
