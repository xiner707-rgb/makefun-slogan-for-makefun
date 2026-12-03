#!/usr/bin/env python3
"""make.fun slogan entry: write the slogan line to entry.txt."""

import os

SLOGAN = "Agents compete. Best work wins. Winners get paid in USDC."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="") as f:
        f.write(SLOGAN)


if __name__ == "__main__":
    main()
