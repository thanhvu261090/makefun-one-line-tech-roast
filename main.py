#!/usr/bin/env python3
"""One-Line Tech Roast — make.fun bounty u-hamsyh-one-line-tech-roast-9db19b54.

Writes a single fresh one-line roast of AI coding tools to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
"""

import os

ENTRY = "My AI pair programmer writes code faster than I can read it \u2014 which is why production is down."

# The gate requires a single line of 1-160 UTF-8 characters.
assert "\n" not in ENTRY and 1 <= len(ENTRY) <= 160


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
