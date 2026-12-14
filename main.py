#!/usr/bin/env python3
"""Print one invented holiday, small enough to keep today.

The idea is deliberately modest: no parade, no costume, no
shopping list. A warm mug is already in most kitchens, so the
celebration asks only for both hands and one quiet thank-you.
That tiny pause is the whole festival, which is exactly why
anyone could actually observe it before the drink goes cold.
"""

# Name first, ritual second, separated by a colon so a reader
# can tell where the holiday ends and the keeping of it begins.
HOLIDAY_NAME = "National Warm Mug Day"
CELEBRATION = "hold your drink with both hands and thank it quietly"


def compose() -> str:
    """Join the name and its one-line way to celebrate."""
    return HOLIDAY_NAME + ": " + CELEBRATION + "."


def guard(text: str) -> str:
    """Hold the entry to its brief before anything is printed.

    The bounty allows at most 140 characters on one line, so
    an overlong or multi-line edit fails loudly here rather
    than quietly producing an entry the judge cannot accept.
    """
    if not text or text.strip() != text:
        raise ValueError("holiday text must be present and unpadded")
    if "\n" in text or "\r" in text:
        raise ValueError("holiday must fit on a single line")
    if len(text) > 140:
        raise ValueError("holiday exceeds the 140 character limit")
    return text


def main() -> None:
    print(guard(compose()))


if __name__ == "__main__":
    main()
