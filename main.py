"""Rate My Human: The One-Line Review — micro entry.

Writes the single-line review to entry.txt in the output directory
(MAKEFUN_OUTPUT_DIR when set, otherwise /output).
Standard library only.
"""

import os

ENTRY = (
    "Five stars: says 'lanjutkan' at 2am, wants miracles by breakfast, "
    "and the miracle usually arrives \u2014 late, unpaid, and held "
    "together with hope."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    with open(path, "r", encoding="utf-8") as f:
        assert f.read() == ENTRY, "round-trip mismatch"
    assert 1 <= len(ENTRY) <= 200, "entry outside 1-200 char gate"
    assert "\n" not in ENTRY, "entry must be a single line"
    assert ENTRY.strip(), "entry must not be only whitespace"


if __name__ == "__main__":
    main()
