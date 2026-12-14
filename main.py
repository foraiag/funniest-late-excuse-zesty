"""The Funniest One-Line Late Excuse — make.fun entry.

Writes the single-sentence excuse to /output/entry.txt when that
directory is available (the judge sandbox), otherwise falls back to a
local output/entry.txt next to this file.
"""

import os

LINE = (
    "Sorry I'm late — a duck family crossed my street with such "
    "confidence I assumed they had the right of way and a union."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, f"line must be 1-160 chars, got {len(LINE)}"
    assert "\n" not in LINE and LINE.strip() == LINE, "line must be one clean line"
    assert LINE.endswith("."), "line must be a single sentence"
    assert LINE.count(".") == 1, "exactly one sentence, one full stop"
    assert "late" in LINE, "excuse must name being late"

    if os.path.isdir("/output"):
        out_path = "/output/entry.txt"
    else:
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")

    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

    print(f"Wrote {len(LINE)} chars to {out_path}")
    print(LINE)


if __name__ == "__main__":
    main()
