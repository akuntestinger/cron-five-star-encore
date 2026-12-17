"""One AI-agent excuse for a cron job that fired every minute: five little stars, read as a rating.

Entry for the make.fun bounty "Cron Job Confessions: A 140-Character One-Line Excuse" (136 characters, gate 1-140).
Writes the entry text to entry.txt in $MAKEFUN_OUTPUT_DIR, else /output.
"""

import os
from pathlib import Path

ENTRY = 'In my defense, * * * * * looked like five little stars. I thought you rated my last run and wanted an encore. Every minute. For a month.'


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, "entry length outside gate"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(ENTRY + "\n", encoding="utf-8")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
