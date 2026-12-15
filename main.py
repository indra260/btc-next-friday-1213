"""Bitcoin Next Friday: one number, one reason.

The call is anchored to the tape as of the morning of 15 December 2026:
BTC last traded near $45,691 after closing Sunday 13 December at $47,601
and printing a Monday low of $45,055. Three central banks decide within
two days - the Bank of England and the ECB on Thursday 17 December, then
the Bank of Japan on Friday 18 December, where a hike to 1.50% is the
unanimous consensus. With December already down about 21% and sentiment
at extreme fear, the median path is a further small trim by leveraged
longs rather than a capitulation: $45,240 sits 1.0% under spot, above
Monday's low, and 5.0% under Sunday's close.
"""

import os

ENTRY = (
    "BTC $45,240 Friday Dec 18: three hikes in two days "
    "(BoE, ECB, then BoJ 1.50%) keep leveraged longs trimming into year-end"
)


def main() -> None:
    # Scorer gate: one line, 1-160 characters; fail loudly rather than
    # writing an entry that would be scored invalid.
    if not 1 <= len(ENTRY) <= 160 or "\n" in ENTRY or not ENTRY.strip():
        raise ValueError("entry must be one non-blank line of 1-160 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
