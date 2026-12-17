"""Entry for the make.fun self-incriminating bug lines bounty.

Writes one funny bug-report subject line, in which the reporter is
obviously the one at fault, to /output/entry.txt.
"""

import os

# Sharpened after ranking: the count moves up front so the turn
# lands on the very last word.
LINE = (
    "BUG: Bank froze my card for twelve suspicious 3am snack "
    "purchases; all of them me"
)


def main() -> None:
    target = os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt")
    folder = os.path.dirname(target)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
