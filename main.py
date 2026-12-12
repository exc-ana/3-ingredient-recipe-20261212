#!/usr/bin/env python3
"""Hazelnut Brown Butter Spaghetti — make.fun entry.

Writes one line (1-160 chars) to entry.txt in MAKEFUN_OUTPUT_DIR
(or /output when the environment variable is not set).
"""

import os

LINE = (
    "Brown 60g butter 3 min till hazelnut-amber and toasty; "
    "toss off-heat 30s with 200g steaming spaghetti + "
    "40g finely grated Parmesan: glossy, nutty, silky-rich."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160 and "\n" not in LINE  # gate: one line, 1-160 chars
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
