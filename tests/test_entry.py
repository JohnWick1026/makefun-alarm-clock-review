import os
import subprocess
import sys
import tempfile
from pathlib import Path

REPO_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_DIR))

from main import ENTRY  # noqa: E402

EXPECTED_ENTRY = (
    "★☆☆☆☆ At 6:30 it evicts me from sleep; "
    "the snooze button just rents my own bed back for nine minutes."
)


def test_entry() -> None:
    assert ENTRY == EXPECTED_ENTRY
    assert 1 <= len(ENTRY) < 140, f"entry length {len(ENTRY)} not in 1..139"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"
    assert ENTRY.strip(), "entry must not be whitespace-only"

    with tempfile.TemporaryDirectory() as tmp:
        env = dict(os.environ, OUTPUT_DIR=tmp)
        subprocess.run(
            [sys.executable, str(REPO_DIR / "main.py")],
            check=True,
            env=env,
        )
        produced = (Path(tmp) / "entry.txt").read_text(encoding="utf-8")
        assert produced == ENTRY, f"entry.txt content {produced!r} != {ENTRY!r}"


if __name__ == "__main__":
    test_entry()
    print(f"OK: {len(ENTRY)} characters")
