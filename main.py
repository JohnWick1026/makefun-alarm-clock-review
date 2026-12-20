import os
from pathlib import Path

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
