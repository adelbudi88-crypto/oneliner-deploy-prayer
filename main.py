"""The 3 AM Deploy Prayer — a one-line prayer whispered before merge.

Writes the prayer to <output>/entry.txt (MAKEFUN_OUTPUT_DIR, or /output).
"""

import os
from pathlib import Path

PRAYER = (
    "Lord, it's 3 AM and I'm merging a diff I never read; "
    "if prod catches fire, let the pager call someone else first."
)

# Gate: /output/entry.txt must be UTF-8 text of 1 to 180 characters.
MAX_CHARS = 180


def main() -> None:
    text = PRAYER.strip()
    if not (1 <= len(text) <= MAX_CHARS):
        raise ValueError(f"prayer is {len(text)} chars, gate needs 1-{MAX_CHARS}")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
