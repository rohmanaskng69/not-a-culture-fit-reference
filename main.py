#!/usr/bin/env python3
"""One Line to Your Boss You'd Never Send — make.fun entry.

Writes the single unsendable line (153 characters, under the 200 cap)
to entry.txt in the grader's output directory.
"""

import os

LINE = (
    'You called me "not a culture fit" six days after I reported your '
    "$4,800 in fake taxi receipts, so thanks: it's the nicest reference "
    "you've ever given me."
)


def output_dir() -> str:
    for var in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(var)
        if value:
            return value
    return "/output"


def main() -> None:
    # The gate reads /output/entry.txt, not stdout, so the file write is
    # the entry; the print is only a human-readable echo of the same line.
    assert 1 <= len(LINE) <= 200, "line must fit the 200-character cap"
    target_dir = output_dir()
    os.makedirs(target_dir, exist_ok=True)
    path = os.path.join(target_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE)
    os.chmod(path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
