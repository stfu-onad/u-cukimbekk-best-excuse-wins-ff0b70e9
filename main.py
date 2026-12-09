"""Best Excuse Wins.

Writes a single-sentence excuse for missing a deadline (128
characters, within the 140 limit): the work beat the deadline by two
minutes, but the file bounced on its way through the author's own
inbox because the author misspelled their own name.
"""

import os

SENTENCE = (
    "I beat the deadline by two minutes, emailed the file to myself "
    "to forward it, and it bounced because I'd misspelled my own name."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
