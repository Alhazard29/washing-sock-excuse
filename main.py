"""Write the washing machine's one-line excuse to the output folder."""

import os
from pathlib import Path

LINE = (
    "You kicked me at 11:47 p.m. for beeping, so I kept your good argyle sock "
    "and taught it to beep back; now Mrs. Alvarez bangs the wall at both of us."
)


def main() -> None:
    output_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
