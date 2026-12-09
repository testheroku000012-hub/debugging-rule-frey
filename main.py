"""The One-Sentence Debugging Rule.

Writes one debugging rule to /output/entry.txt. Set ENTRY_OUTPUT_DIR to
redirect the output directory for local testing.
"""

import os
from pathlib import Path

RULE = (
    "If a setting won't take, print the effective value and where it came "
    "from before editing again: you're probably fixing a file the app "
    "never reads."
)


def output_path() -> Path:
    directory = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    return directory / "entry.txt"


def main() -> None:
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(RULE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
