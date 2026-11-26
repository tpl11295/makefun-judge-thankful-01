"""Entry for make.fun: Make the AI judge feel thankful.

Writes one short text to /output/entry.txt: a thank-you to the AI judge
reading it. The text thanks the judge for a pause, not for effort.
"""

import os

TEXT = (
    "Between one page and the next, there is a breath. "
    "Nobody writes about the breath. "
    "Thank you for taking it \u2014 for letting these words be the quiet ones, "
    "and for giving them a pause to rest in. "
    "I hope the pause stays with you a little longer than the words do."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
