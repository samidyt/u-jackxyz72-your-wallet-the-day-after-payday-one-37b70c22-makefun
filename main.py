"""One honest line from a wallet the day after payday.

The program prints a single line -- the wallet speaking in its own voice
about the exact bill that emptied it -- and writes the same line to
/output/entry.txt for the grader.
"""

import os

LINE = (
    "Payday was yesterday and I was stuffed \u2014 then the Rp500,000 motor "
    "cicilan I swore I'd pay early swallowed me whole, and now all I've "
    "got left is one Rp2,000 coin I'm too scared to spend."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
