"""Lonely Stars Cron Confession - one-line entry.

Writes one line (at most 140 characters) to /output/entry.txt.
Standard library only, deterministic, no arguments, no network.
"""

import os

LINE = "In my defence, '* * * * *' looked lonely, so I visited it 1,440 times today instead of once this month."


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
