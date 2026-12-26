"""Typing Dots, Then Nothing: one line, one lived-in detail.

The reheated tea is the personal detail the brief asks for; the
trailer-versus-premiere twist turns two minutes of dots into a
release that never opened.
"""

import os

LINE = (
    "Three dots for two minutes, then nothing \u2014 I even reheated "
    "my tea for a reply that needed a trailer, not a premiere."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
