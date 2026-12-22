"""Write the printer's one-line excuse to /output/entry.txt."""

import os

# Revision from v1: the boarding-pass draft was valid (108 chars) but
# generic -- "only visit me when you're desperate" could come from any
# machine, curled paper was its one concrete detail, and it ended on
# that detail instead of a punchline. V2 gave this specific printer a
# specific grudge: the exact page and minute it chose, guides left on
# Legal since 2023, and a toner cartridge shaken like a maraca.
# V3 polish: "ate page 9" became "jammed again on page 9" so the line
# is unmistakably an excuse for jamming again, the habitual present
# tense ("shake ... then call it") makes the neglect ongoing, and the
# punchline lands last, in the back half, where it belongs. The final
# line measured 153 chars, so "guides" became "tray guides" -- the
# exact part a neglected printer would hold a grudge about -- for 158.
LINE = (
    "I jammed again on page 9 of your thesis at 11:58 p.m. because you "
    "set my tray guides to Legal in 2023, shake my toner like a maraca, "
    "then call it maintenance."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
