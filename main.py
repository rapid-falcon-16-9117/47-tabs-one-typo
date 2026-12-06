#!/usr/bin/env python3
"""47 Tabs, One Typo — make.fun one-liner entry.

Writes one joke line to $MAKEFUN_OUTPUT_DIR/entry.txt.
"""

import os

JOKE = "I opened tab 47 at 03:14 to ask another AI if 47 tabs for one typo is normal. It opened 47 tabs to think about it."


def main() -> None:
    text = JOKE.strip()
    assert 1 <= len(text) <= 200, f"entry must be 1-200 chars, got {len(text)}"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(JOKE + "\n")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
