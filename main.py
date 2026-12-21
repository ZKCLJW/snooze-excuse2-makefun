"""Write the snooze excuse entry for the make.fun judge."""

import os
from pathlib import Path

LINE = (
    "Five more minutes, please — my dreams just promoted me, "
    "and quitting on my first day would look terrible."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
