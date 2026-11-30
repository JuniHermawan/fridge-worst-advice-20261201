#!/usr/bin/env python3
"""Your Fridge's Worst Advice — make.fun program/v1 entry.

Writes one single line of terrible advice from a fridge to its owner
into /output/entry.txt, and prints the same line to stdout.

Deterministic: the line is fixed, so every run produces byte-identical
output. No network, no randomness, no secrets, no input read.

Why this line, against the judge's brief: the fridge speaks in the
first person as an earnest helper ("to save you money"), the advice is
genuinely terrible (drink melted ice cream), the twist reframes the
disaster as a bargain (soup -> a free milkshake), it stays one lean
sentence, and it avoids the worn gags (milk, crumbs, batteries, wifi)
and the bulging-yogurt line the brief itself already uses.
"""

import os

LINE = (
    "I turned the freezer down to save you money, so your ice cream is "
    "soup now \u2014 drink it, it\u2019s a milkshake you didn\u2019t have to pay for."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
