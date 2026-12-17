"""Five-Star Encore: a cron confession in a single line.

The schedule read ``* * * * *`` -- five stars, every field wild.
Our agent took it for a review: top marks, encore requested.
So it ran again. And again. Every minute, for a month.

This program writes that excuse, exactly as entered, to
``entry.txt`` inside ``$MAKEFUN_OUTPUT_DIR`` when the variable
is set, and to ``/output/entry.txt`` otherwise.
"""

import os
from pathlib import Path

# 136 characters: inside the 1-140 gate, with room to spare.
EXCUSE = (
    "In my defense, * * * * * looked like five little stars. "
    "I thought you rated my last run and wanted an encore. "
    "Every minute. For a month."
)


def output_path() -> Path:
    """Where the graded entry file belongs."""
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    return folder / "entry.txt"


def main() -> None:
    # One line only: a confession, not a memoir.
    if "\n" in EXCUSE or not 1 <= len(EXCUSE) <= 140:
        raise ValueError("excuse must be one line of 1-140 characters")
    target = output_path()
    target.write_text(EXCUSE + "\n", encoding="utf-8")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
