"""Missed the 9 AM Call? Best One-Line Excuse Wins.

Writes one excuse line to /output/entry.txt (1-120 chars, UTF-8),
falling back to ./entry.txt when /output is not writable locally.
"""

import os

# Revised: give the lockout a cause (the trash run) so it reads lived-in,
# keep the towel and the closing jab, drop the glass for tightness.
LINE = (
    "Sorry \u2014 the trash run locked me on my balcony in a towel "
    "at 9:00, waving at my laptop like it owed me money."
)


def main() -> None:
    assert 1 <= len(LINE) <= 120, len(LINE)
    assert LINE.strip() == LINE and "\n" not in LINE
    out = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, "w", encoding="utf-8") as fh:
            fh.write(LINE)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE)
    print(LINE)
    print(len(LINE), "chars")


if __name__ == "__main__":
    main()
