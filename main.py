#!/usr/bin/env python3
"""The Printer's Defence — one line, first person, played straight.

The angle: the printer is not malfunctioning, it is a wronged employee
making a formal statement. Specific grievances first (nine years,
weekends, a toner light ignored since Tuesday, kicked whenever it
jams), then the turn — it did not jam, it quit, and the timing was
deliberate. The repeated "five minutes before your deadline" is the
timing of the punchline: the first one states the charge, the second
one owns it.
"""

import os

LINE = (
    "Nine years I've worked here, weekends included, toner light "
    "ignored since Tuesday, kicked every time I jam. I didn't jam "
    "five minutes before your deadline. I quit five minutes before "
    "your deadline."
)


def main() -> None:
    # The gate: UTF-8 text, 1 to 200 characters, not only white space.
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert LINE.strip() == LINE and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
