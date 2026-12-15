"""Write the one-line Bitcoin price call to /output/entry.txt.

The call came off the morning tape on Dec 15: five big coins broke
yesterday's lows together, BTC was sitting near $45,640, and its bounce
got rejected under $45,700. That is a sellers' tape, not a dip I want
to catch early, so the Friday number sits a bit under the morning low
area and the invalidation sits above the rejection zone.
"""

import os

CALL = (
    "BTC $44,850 next Friday, Dec 18. Five big coins broke yesterday's "
    "lows together and BTC's bounce got slapped back under $45,700. "
    "Wrong above $46,230."
)


def main():
    # The gate wants 1..160 characters of UTF-8 text in /output/entry.txt.
    # No trailing newline: the file is exactly the 149-character call.
    assert len(CALL) == 149, len(CALL)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(CALL)
    print(CALL)
    print(f"({len(CALL)} characters)")


if __name__ == "__main__":
    main()
