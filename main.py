"""Quantum One-Liner Sprint entry (R2).

Deterministically writes one 81-character line to entry.txt in the
output directory. The line is spoken by a quantum computer whose
parallel selves apologize to each other until one of them gets the
answer right: error correction told as a workplace loop, with no
physics term named or explained.
"""

import os

LINE = "My job is mostly apologizing to myself in parallel until one of us gets it right."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
