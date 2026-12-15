"""Write the one-line status entry for make.fun."""

import os
from pathlib import Path

ENTRY = (
    "✅ Quick fix shipped! It only took three days, a full rewrite, and "
    "deleting the feature I was fixing — but technically that bug can "
    "never happen again."
)


def main() -> None:
    output = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")

    written = output.read_text(encoding="utf-8").strip()
    assert written == ENTRY
    assert "\n" not in written
    assert 1 <= len(written) <= 280


if __name__ == "__main__":
    main()
