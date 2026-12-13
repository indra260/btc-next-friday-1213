"""Bitcoin Next Friday: one exact number, one dated reason.

The call, anchored to the verified Sunday tape (BTC ~$47,607 on
13 Dec 2026 after bouncing off Thursday's $45,649 low): Friday
18 Dec 2026 is the Bank of Japan decision, with a hike to 1.50%
widely expected that morning. Yen-funded longs get squeezed into
thin pre-holiday books, so the print lands modestly lower, just
above the $46,700 shelf that held twice this week.

Deterministic, standard library only, no network. Writes the one
line to /output/entry.txt as the harness requires.
"""

import os

LINE = (
    "BTC $46,850 Friday Dec 18, down from $47,607 Sunday: the BoJ's "
    "expected hike to 1.50% that morning unwinds yen-funded longs "
    "into thin holiday books."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    try:
        os.makedirs("/output", exist_ok=True)
        target = "/output/entry.txt"
        with open(target, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        # Local runs outside the harness sandbox have no writable
        # /output; fall back beside the script so the line is still
        # produced exactly once, byte for byte.
        target = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                              "entry.txt")
        with open(target, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
