"""Emit my one-line alarm clock review for the make.fun gate."""

import os
from pathlib import Path

# Five stars, but each compliment is a complaint wearing a party hat;
# the closing verdict pretends the terror is a feature worth repeating.
REVIEW = (
    "Five stars: its 6:30 shriek has scared off two burglars, "
    "three dates, and every dream I liked. Would be terrorized again."
)
CAP = 140


def main() -> None:
    if not 1 <= len(REVIEW) <= CAP:
        raise SystemExit(f"review is {len(REVIEW)} chars, cap is {CAP}")
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(REVIEW, encoding="utf-8")
    print(len(REVIEW))


if __name__ == "__main__":
    main()
