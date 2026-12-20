"""Write the one-line alarm clock review to the entry file.

The bounty contract is /output/entry.txt; OUTPUT_DIR only overrides the
directory so the tests can run the program in a temporary folder instead.
"""

import os
from pathlib import Path

# 101 characters: one line, comfortably under the 140-character cap.
ENTRY = (
    "★☆☆☆☆ At 6:30 it evicts me from sleep; "
    "the snooze button just rents my own bed back for nine minutes."
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
